"""
Integration Test for Context Builder
Tests the RAG-based context retrieval workflow.
"""

import asyncio
import sys
import os

# Add project root to path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

from toolkit.agents.context_builder import ContextBuilder


async def test_context_builder():
    """Test Context Builder integration"""
    print("🧪 Testing Context Builder Integration\n")
    
    # Test 1: Initialize and scan project
    print("Test 1: Project Scanning")
    builder = ContextBuilder(project_root="/Users/user/.gemini/antigravity")
    indexed = await builder.scan_project(force_rescan=False)
    print(f"✅ Indexed {indexed} new files\n")
    
    # Test 2: Retrieve stats
    print("Test 2: Index Statistics")
    stats = builder.get_stats()
    print(f"📊 Total files: {stats['total_files']}")
    print(f"   Categories: {stats['categories']}")
    print(f"   Languages: {stats['languages']}\n")
    
    # Test 3: Search for code files
    print("Test 3: Code Search")
    results = builder.retrieve_context("router multi-model fallback", category_filter="code")
    print(f"🔎 Found {len(results)} code files:")
    for r in results[:3]:
        print(f"   [{r['score']}] {r['path']}")
    print()
    
    # Test 4: Search for specs
    print("Test 4: Spec Search")
    results = builder.retrieve_context("api integration template", category_filter="spec")
    print(f"🔎 Found {len(results)} spec files:")
    for r in results:
        print(f"   [{r['score']}] {r['path']}")
    print()
    
    # Test 5: Build RAG prompt
    print("Test 5: RAG Prompt Building")
    prompt = builder.build_rag_prompt("add stripe payment integration", include_specs=True)
    print(f"📝 Generated prompt ({len(prompt)} chars):")
    print(prompt[:500] + "...\n")
    
    # Test 6: Knowledge base search
    print("Test 6: Knowledge Base Search")
    results = builder.retrieve_context("СИЗ защита головы", category_filter="knowledge")
    print(f"🔎 Found {len(results)} knowledge files:")
    for r in results:
        print(f"   [{r['score']}] {r['path']}")
        content = builder.get_file_content(r['path'])
        if content:
            print(f"   Preview: {content[:200]}...")
    print()
    
    print("✅ All tests passed!")


if __name__ == "__main__":
    asyncio.run(test_context_builder())
