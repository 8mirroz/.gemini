"""
Context Builder Agent - RAG-based Project Indexer
AntiQ v1.1

This agent scans the project repository, builds a searchable index,
and retrieves relevant context for tasks using embedding-based similarity.
"""

import os
import json
import hashlib
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
import asyncio


@dataclass
class FileMetadata:
    """Metadata for indexed files"""
    path: str
    size: int
    hash: str
    language: str
    category: str  # 'code', 'spec', 'knowledge', 'config'
    modified: float
    summary: Optional[str] = None


class ContextBuilder:
    """
    RAG-based Context Builder for intelligent project indexing.
    
    Implements 2026 best practices:
    - Purposeful context management (not just stuffing the window)
    - Short-term memory (trace of current session)
    - Long-term memory (project index)
    """
    
    def __init__(self, project_root: str, router=None):
        self.project_root = Path(project_root)
        self.index_path = self.project_root / ".antigravity" / "context_index.json"
        self.router = router  # For generating embeddings/summaries
        self.index: Dict[str, FileMetadata] = {}
        self.session_trace: List[str] = []  # Short-term memory
        
        # Load existing index if available
        self._load_index()
    
    def _load_index(self):
        """Load cached index from disk"""
        if self.index_path.exists():
            try:
                with open(self.index_path, 'r') as f:
                    data = json.load(f)
                    self.index = {
                        path: FileMetadata(**metadata) 
                        for path, metadata in data.items()
                    }
                print(f"   📚 Loaded context index: {len(self.index)} files")
            except Exception as e:
                print(f"   ⚠️ Failed to load index: {e}")
                self.index = {}
    
    def _save_index(self):
        """Save index to disk"""
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.index_path, 'w') as f:
            json.dump(
                {path: asdict(metadata) for path, metadata in self.index.items()},
                f,
                indent=2
            )
    
    def _get_file_hash(self, filepath: Path) -> str:
        """Calculate file hash for change detection"""
        return hashlib.md5(filepath.read_bytes()).hexdigest()
    
    def _categorize_file(self, filepath: Path) -> str:
        """Categorize file by purpose"""
        if filepath.parent.name == "specs":
            return "spec"
        elif filepath.parent.name == "knowledge":
            return "knowledge"
        elif filepath.suffix in ['.py', '.js', '.ts', '.java', '.go']:
            return "code"
        elif filepath.suffix in ['.json', '.yaml', '.toml', '.env']:
            return "config"
        else:
            return "other"
    
    def _get_language(self, filepath: Path) -> str:
        """Detect programming language"""
        ext_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.go': 'go',
            '.md': 'markdown',
            '.json': 'json',
            '.yaml': 'yaml'
        }
        return ext_map.get(filepath.suffix, 'unknown')
    
    async def scan_project(
        self, 
        force_rescan: bool = False,
        exclude_patterns: Optional[List[str]] = None
    ) -> int:
        """
        Recursively scan project and build/update index.
        
        Args:
            force_rescan: Ignore cached index and rescan everything
            exclude_patterns: Glob patterns to exclude (e.g., ['*.pyc', 'node_modules/*'])
        
        Returns:
            Number of files indexed
        """
        if exclude_patterns is None:
            exclude_patterns = [
                '*.pyc', '__pycache__', '.git', 'node_modules', 
                '.venv', 'venv', '.antigravity', 'brain'
            ]
        
        print(f"   🔍 Scanning project: {self.project_root}")
        indexed_count = 0
        
        for filepath in self.project_root.rglob('*'):
            # Skip directories and excluded patterns
            if filepath.is_dir():
                continue
            if any(pattern in str(filepath) for pattern in exclude_patterns):
                continue
            
            try:
                rel_path = str(filepath.relative_to(self.project_root))
                file_hash = self._get_file_hash(filepath)
                
                # Skip if already indexed and unchanged
                if not force_rescan and rel_path in self.index:
                    if self.index[rel_path].hash == file_hash:
                        continue
                
                # Index the file
                metadata = FileMetadata(
                    path=rel_path,
                    size=filepath.stat().st_size,
                    hash=file_hash,
                    language=self._get_language(filepath),
                    category=self._categorize_file(filepath),
                    modified=filepath.stat().st_mtime
                )
                
                self.index[rel_path] = metadata
                indexed_count += 1
                
            except Exception as e:
                print(f"   ⚠️ Failed to index {filepath}: {e}")
        
        self._save_index()
        print(f"   ✅ Indexed {indexed_count} files (total: {len(self.index)})")
        return indexed_count
    
    def retrieve_context(
        self,
        query: str,
        category_filter: Optional[str] = None,
        max_files: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant files based on query.
        
        For MVP, uses simple keyword matching.
        Future: Use embedding-based similarity via router.
        
        Args:
            query: Search query or task description
            category_filter: Filter by category ('code', 'spec', 'knowledge')
            max_files: Maximum number of files to return
        
        Returns:
            List of file metadata dicts sorted by relevance
        """
        query_lower = query.lower()
        results = []
        
        for path, metadata in self.index.items():
            # Apply category filter
            if category_filter and metadata.category != category_filter:
                continue
            
            # Simple keyword scoring (MVP)
            score = 0
            
            # Match in filename
            if any(word in path.lower() for word in query_lower.split()):
                score += 10
            
            # Match in file type (for code queries)
            if metadata.language in query_lower:
                score += 5
            
            # Prefer specs for planning tasks
            if 'spec' in query_lower and metadata.category == 'spec':
                score += 15
            
            # Prefer knowledge for B2B/domain queries
            if metadata.category == 'knowledge':
                score += 8
            
            if score > 0:
                results.append({
                    'path': metadata.path,
                    'score': score,
                    'category': metadata.category,
                    'language': metadata.language,
                    'size': metadata.size
                })
        
        # Sort by score and return top N
        results.sort(key=lambda x: x['score'], reverse=True)
        self.session_trace.append(f"Retrieved {len(results[:max_files])} files for: {query}")
        
        return results[:max_files]
    
    def get_file_content(self, rel_path: str) -> Optional[str]:
        """Read file content from disk"""
        try:
            filepath = self.project_root / rel_path
            if filepath.suffix in ['.png', '.jpg', '.gif', '.mp4']:
                return f"[Binary file: {rel_path}]"
            return filepath.read_text()
        except Exception as e:
            print(f"   ⚠️ Failed to read {rel_path}: {e}")
            return None
    
    def build_rag_prompt(
        self,
        task: str,
        include_specs: bool = True,
        include_knowledge: bool = False
    ) -> str:
        """
        Build a context-rich prompt using RAG.
        
        This replaces the old "dump everything" approach.
        """
        prompt_parts = [f"Task: {task}\n"]
        
        # Retrieve relevant files
        relevant_files = self.retrieve_context(task, max_files=3)
        
        if not relevant_files:
            prompt_parts.append("\n[No relevant context found in project index]")
            return "\n".join(prompt_parts)
        
        prompt_parts.append("\nRelevant Project Context:")
        
        for file_info in relevant_files:
            content = self.get_file_content(file_info['path'])
            if content:
                prompt_parts.append(f"\n--- {file_info['path']} ({file_info['category']}) ---")
                # Truncate large files
                if len(content) > 2000:
                    content = content[:2000] + "\n... [truncated]"
                prompt_parts.append(content)
        
        return "\n".join(prompt_parts)
    
    def get_stats(self) -> Dict[str, Any]:
        """Get index statistics"""
        categories = {}
        languages = {}
        
        for metadata in self.index.values():
            categories[metadata.category] = categories.get(metadata.category, 0) + 1
            languages[metadata.language] = languages.get(metadata.language, 0) + 1
        
        return {
            'total_files': len(self.index),
            'categories': categories,
            'languages': languages,
            'session_queries': len(self.session_trace)
        }


# CLI for testing
async def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python context_builder.py <project_path>")
        sys.exit(1)
    
    builder = ContextBuilder(sys.argv[1])
    
    # Scan project
    await builder.scan_project()
    
    # Show stats
    stats = builder.get_stats()
    print(f"\n📊 Index Stats:")
    print(f"   Total files: {stats['total_files']}")
    print(f"   Categories: {stats['categories']}")
    print(f"   Languages: {stats['languages']}")
    
    # Interactive query
    print("\n💬 Enter search query (or 'quit'):")
    while True:
        query = input("> ").strip()
        if query.lower() in ['quit', 'exit']:
            break
        
        results = builder.retrieve_context(query)
        print(f"\n🔎 Found {len(results)} relevant files:")
        for result in results:
            print(f"   [{result['score']}] {result['path']} ({result['category']})")


if __name__ == "__main__":
    asyncio.run(main())
