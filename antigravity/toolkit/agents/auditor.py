"""
Auditor Agent - Code Verification with Planner-Solver-Critic Pattern
AntiQ v1.1

Implements multi-agent verification: Believer (code generator) vs Skeptic (auditor).
Based on 2026 best practices for AI-assisted development.
"""

import os
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
import asyncio


@dataclass
class AuditResult:
    """Result of code audit"""
    passed: bool
    score: float  # 0.0-1.0
    issues: List[Dict[str, str]]  # [{type, severity, description, line}]
    recommendations: List[str]
    audit_time: str
    auditor_model: str


class AuditorAgent:
    """
    Auditor Agent implementing Planner-Solver-Critic pattern.
    
    Roles:
    - Believer: The agent that generated the code (e.g., Kimi/DeepSeek)
    - Skeptic: This auditor agent (e.g., Gemini Flash/Claude)
    - Judge: Test execution results + user approval
    """
    
    def __init__(self, router=None, audit_trail_path: Optional[str] = None):
        self.router = router
        self.audit_trail_path = audit_trail_path or ".antigravity/audit_trail.jsonl"
        
        # Security patterns to detect
        self.unsafe_patterns = {
            'sql_injection': [
                r'cursor\.execute\([^)]*%[^)]*\)',  # Python SQL injection
                r'db\.query\([^)]*\+[^)]*\)',       # String concatenation in queries
            ],
            'hardcoded_secrets': [
                r'(api[_-]?key|password|secret|token)\s*=\s*["\'][^"\']{8,}["\']',
                r'(AWS|GITHUB|STRIPE)_[A-Z_]*\s*=\s*["\'][^"\']+["\']',
            ],
            'eval_exec': [
                r'\beval\s*\(',
                r'\bexec\s*\(',
            ],
            'unsafe_deserialization': [
                r'pickle\.loads\(',
                r'yaml\.load\([^,]*\)',  # Without SafeLoader
            ],
            'path_traversal': [
                r'open\([^)]*\+[^)]*\)',  # Concatenated file paths
                r'os\.path\.join\([^)]*input[^)]*\)',
            ]
        }
    
    async def audit_code(
        self,
        code: str,
        spec: Optional[str] = None,
        language: str = "python"
    ) -> AuditResult:
        """
        Comprehensive code audit combining static analysis and LLM review.
        
        Args:
            code: Code to audit
            spec: Optional specification to validate against
            language: Programming language
        
        Returns:
            AuditResult with pass/fail, score, and issues
        """
        print(f"   🔍 Auditor: Analyzing {language} code...")
        
        issues = []
        
        # 1. Security scan
        security_issues = self._security_scan(code, language)
        issues.extend(security_issues)
        
        # 2. Code quality checks
        quality_issues = self._quality_scan(code, language)
        issues.extend(quality_issues)
        
        # 3. Spec validation (if provided)
        if spec and self.router:
            spec_issues = await self._validate_against_spec(code, spec)
            issues.extend(spec_issues)
        
        # Calculate score
        critical_count = sum(1 for i in issues if i['severity'] == 'critical')
        high_count = sum(1 for i in issues if i['severity'] == 'high')
        medium_count = sum(1 for i in issues if i['severity'] == 'medium')
        
        # Score formula: critical = -0.3, high = -0.15, medium = -0.05
        score = 1.0 - (critical_count * 0.3 + high_count * 0.15 + medium_count * 0.05)
        score = max(0.0, min(1.0, score))  # Clamp to [0, 1]
        
        # Generate recommendations
        recommendations = self._generate_recommendations(issues)
        
        # Determine pass/fail
        passed = critical_count == 0 and score >= 0.7
        
        result = AuditResult(
            passed=passed,
            score=score,
            issues=issues,
            recommendations=recommendations,
            audit_time=datetime.now().isoformat(),
            auditor_model=self.router.gemini_model.model_name if self.router else "static"
        )
        
        # Log to audit trail
        self._log_audit(result, code)
        
        return result
    
    def _security_scan(self, code: str, language: str) -> List[Dict[str, str]]:
        """Static security analysis"""
        issues = []
        
        for vuln_type, patterns in self.unsafe_patterns.items():
            for pattern in patterns:
                matches = re.finditer(pattern, code, re.IGNORECASE)
                for match in matches:
                    # Find line number
                    line_num = code[:match.start()].count('\n') + 1
                    
                    issues.append({
                        'type': 'security',
                        'severity': 'critical' if vuln_type in ['sql_injection', 'eval_exec'] else 'high',
                        'category': vuln_type,
                        'description': f"Potential {vuln_type.replace('_', ' ')} vulnerability",
                        'line': str(line_num),
                        'snippet': match.group(0)[:50]
                    })
        
        return issues
    
    def _quality_scan(self, code: str, language: str) -> List[Dict[str, str]]:
        """Code quality checks"""
        issues = []
        
        if language == "python":
            # Check for missing docstrings in functions
            func_pattern = r'^\s*def\s+(\w+)\s*\([^)]*\):'
            for match in re.finditer(func_pattern, code, re.MULTILINE):
                func_name = match.group(1)
                # Look ahead for docstring
                next_lines = code[match.end():match.end()+200]
                if not next_lines.strip().startswith('"""') and not next_lines.strip().startswith("'''"):
                    if not func_name.startswith('_'):  # Ignore private functions
                        line_num = code[:match.start()].count('\n') + 1
                        issues.append({
                            'type': 'quality',
                            'severity': 'low',
                            'category': 'documentation',
                            'description': f"Function '{func_name}' missing docstring",
                            'line': str(line_num)
                        })
            
            # Check for overly long functions (>100 lines)
            funcs = list(re.finditer(func_pattern, code, re.MULTILINE))
            for i, match in enumerate(funcs):
                start = match.start()
                end = funcs[i+1].start() if i+1 < len(funcs) else len(code)
                func_code = code[start:end]
                line_count = func_code.count('\n')
                
                if line_count > 100:
                    line_num = code[:start].count('\n') + 1
                    issues.append({
                        'type': 'quality',
                        'severity': 'medium',
                        'category': 'complexity',
                        'description': f"Function too long ({line_count} lines). Consider refactoring.",
                        'line': str(line_num)
                    })
        
        return issues
    
    async def _validate_against_spec(self, code: str, spec: str) -> List[Dict[str, str]]:
        """Use LLM to validate code against specification"""
        if not self.router:
            return []
        
        prompt = f"""You are a code auditor. Review this code against the specification.

SPECIFICATION:
{spec}

CODE:
{code}

Identify any discrepancies where the code does NOT implement the spec correctly.
Return JSON array of issues:
[{{"type": "spec_violation", "severity": "high|medium|low", "description": "...", "line": "approximate line number"}}]

If code matches spec perfectly, return empty array: []
"""
        
        try:
            response = await self.router.generate(
                prompt,
                system_prompt="You are a critical code reviewer. Return ONLY valid JSON."
            )
            
            # Parse JSON response
            json_text = response.strip()
            if json_text.startswith('```'):
                json_text = json_text.split('```')[1]
                if json_text.startswith('json'):
                    json_text = json_text[4:]
            
            issues = json.loads(json_text.strip())
            return issues if isinstance(issues, list) else []
            
        except Exception as e:
            print(f"   ⚠️ Spec validation failed: {e}")
            return []
    
    def _generate_recommendations(self, issues: List[Dict]) -> List[str]:
        """Generate actionable recommendations from issues"""
        recommendations = []
        
        # Group by category
        by_category = {}
        for issue in issues:
            cat = issue.get('category', 'general')
            by_category.setdefault(cat, []).append(issue)
        
        for category, cat_issues in by_category.items():
            if category == 'sql_injection':
                recommendations.append("Use parameterized queries (e.g., `cursor.execute(query, params)`) instead of string concatenation")
            elif category == 'hardcoded_secrets':
                recommendations.append("Move secrets to environment variables and use `os.getenv('SECRET_NAME')`")
            elif category == 'eval_exec':
                recommendations.append("Avoid `eval()`/`exec()`. Use safer alternatives like `ast.literal_eval()` or refactor logic")
            elif category == 'documentation':
                recommendations.append(f"Add docstrings to {len(cat_issues)} public functions")
            elif category == 'complexity':
                recommendations.append("Refactor long functions into smaller, focused functions")
        
        return recommendations
    
    def _log_audit(self, result: AuditResult, code: str):
        """Append audit result to trail"""
        try:
            audit_path = Path(self.audit_trail_path)
            audit_path.parent.mkdir(parents=True, exist_ok=True)
            
            log_entry = {
                **asdict(result),
                'code_hash': hash(code) % (2**32),  # Simple hash for tracking
                'code_length': len(code)
            }
            
            with open(audit_path, 'a') as f:
                f.write(json.dumps(log_entry) + '\n')
                
        except Exception as e:
            print(f"   ⚠️ Failed to log audit: {e}")
    
    async def verify_tests(self, test_output: str, coverage_threshold: float = 0.8) -> Tuple[bool, str]:
        """
        Verify test execution and coverage.
        
        Args:
            test_output: Raw output from pytest/jest/etc
            coverage_threshold: Minimum coverage required (0.0-1.0)
        
        Returns:
            (passed, message)
        """
        print(f"   🧪 Auditor: Verifying test coverage (threshold: {coverage_threshold*100}%)...")
        
        # Parse coverage from output
        coverage_match = re.search(r'TOTAL\s+\d+\s+\d+\s+(\d+)%', test_output)
        if coverage_match:
            coverage = int(coverage_match.group(1)) / 100.0
            passed = coverage >= coverage_threshold
            message = f"Coverage: {coverage*100:.1f}% ({'✅ PASS' if passed else '❌ FAIL'})"
            return passed, message
        
        # Fallback: check for test failures
        if 'FAILED' in test_output or 'Error' in test_output:
            return False, "Tests failed or errors detected"
        elif 'PASSED' in test_output or 'OK' in test_output:
            return True, "Tests passed (coverage unknown)"
        
        return False, "Could not parse test results"
    
    def get_audit_stats(self) -> Dict[str, Any]:
        """Get statistics from audit trail"""
        if not Path(self.audit_trail_path).exists():
            return {'total_audits': 0}
        
        stats = {
            'total_audits': 0,
            'passed': 0,
            'failed': 0,
            'avg_score': 0.0,
            'common_issues': {}
        }
        
        scores = []
        try:
            with open(self.audit_trail_path, 'r') as f:
                for line in f:
                    entry = json.loads(line)
                    stats['total_audits'] += 1
                    if entry['passed']:
                        stats['passed'] += 1
                    else:
                        stats['failed'] += 1
                    scores.append(entry['score'])
                    
                    # Count issue types
                    for issue in entry['issues']:
                        cat = issue.get('category', 'other')
                        stats['common_issues'][cat] = stats['common_issues'].get(cat, 0) + 1
            
            if scores:
                stats['avg_score'] = sum(scores) / len(scores)
        
        except Exception as e:
            print(f"   ⚠️ Failed to read audit stats: {e}")
        
        return stats


# CLI for testing
async def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python auditor.py <code_file>")
        sys.exit(1)
    
    # Read code file
    code_path = Path(sys.argv[1])
    if not code_path.exists():
        print(f"File not found: {code_path}")
        sys.exit(1)
    
    code = code_path.read_text()
    language = 'python' if code_path.suffix == '.py' else 'javascript'
    
    # Run audit
    auditor = AuditorAgent()
    result = await auditor.audit_code(code, language=language)
    
    # Print results
    print(f"\n{'='*60}")
    print(f"AUDIT RESULTS: {'✅ PASSED' if result.passed else '❌ FAILED'}")
    print(f"Score: {result.score:.2f}/1.0")
    print(f"{'='*60}\n")
    
    if result.issues:
        print(f"Issues Found ({len(result.issues)}):")
        for i, issue in enumerate(result.issues, 1):
            print(f"{i}. [{issue['severity'].upper()}] Line {issue['line']}: {issue['description']}")
    else:
        print("No issues found! ✅")
    
    if result.recommendations:
        print(f"\nRecommendations:")
        for i, rec in enumerate(result.recommendations, 1):
            print(f"{i}. {rec}")


if __name__ == "__main__":
    asyncio.run(main())
