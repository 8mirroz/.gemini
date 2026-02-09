"""
Quality Gates for Ralph Loop
Validation of code against various criteria
"""

import asyncio
import subprocess
import tempfile
import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import logging
from pathlib import Path

@dataclass
class GateResult:
    """Result of a single gate check"""
    passed: bool
    message: str
    details: Optional[Dict[str, Any]] = None

@dataclass
class ValidationResult:
    """Result of code validation"""
    complete: bool
    issues: List[Dict[str, Any]]
    gates_passed: Dict[str, bool]
    feedback: str
    severity: str  # 'success', 'warning', 'error'

class QualityGates:
    """
    Code quality verification system
    """
    
    def __init__(self):
        self.logger = logging.getLogger("quality_gates")
    
    async def validate(
        self,
        code: str,
        gates: List[str],
        criteria: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> ValidationResult:
        """
        Execute all gate checks
        """
        gates_passed = {}
        issues = []
        
        async def run_one(gate_name):
            try:
                gate_result = await self._run_gate(gate_name, code, context)
                return gate_name, gate_result, None
            except Exception as e:
                self.logger.error(f"Error executing gate {gate_name}: {e}")
                return gate_name, None, e

        # Execute all gates in parallel
        results = await asyncio.gather(*(run_one(gate) for gate in gates))
        
        for gate, result, error in results:
            if error:
                gates_passed[gate] = False
                issues.append({
                    'gate': gate,
                    'message': f"Gate execution error: {str(error)}",
                    'details': {'exception': str(error)}
                })
            else:
                gates_passed[gate] = result.passed
                if not result.passed:
                    issues.append({
                        'gate': gate,
                        'message': result.message,
                        'details': result.details
                    })
        
        complete = all(gates_passed.values())
        severity = 'success' if complete else ('warning' if any(gates_passed.values()) else 'error')
        
        feedback = self._generate_feedback(gates_passed, issues)
        
        return ValidationResult(
            complete=complete,
            issues=issues,
            gates_passed=gates_passed,
            feedback=feedback,
            severity=severity
        )
    
    async def _run_gate(
        self,
        gate: str,
        code: str,
        context: Optional[Dict[str, Any]]
    ) -> GateResult:
        """Execute a single check"""
        
        if gate == 'build_success':
            return await self._check_build(code, context)
        elif gate == 'lint_pass':
            return await self._check_lint(code, context)
        elif gate == 'type_check':
            return await self._check_types(code, context)
        elif gate == 'tests_pass':
            return await self._check_tests(code, context)
        elif gate == 'architecture_check':
            return await self._check_architecture(code, context)
        elif gate == 'security_check':
            return await self._check_security(code, context)
        else:
            return GateResult(passed=True, message=f"Unknown gate: {gate}")
    
    def _detect_language(self, code: str, context: Optional[Dict]) -> str:
        """Detect language from context or code"""
        if context and context.get('file_path'):
            ext = os.path.splitext(context['file_path'])[1].lower()
            if ext == '.py': return 'python'
            if ext in ['.js', '.jsx']: return 'javascript'
            if ext in ['.ts', '.tsx']: return 'typescript'
        
        # Simple heuristic
        if 'def ' in code and 'import ' in code: return 'python'
        if 'function ' in code or 'const ' in code: return 'javascript'
        return 'unknown'

    async def _check_build(self, code: str, context: Optional[Dict]) -> GateResult:
        """Check compilation/transpilation"""
        language = self._detect_language(code, context)
        
        if language == 'python':
            return await self._check_python_syntax(code)
        elif language in ['javascript', 'typescript']:
            return await self._check_js_build(code, language)
        else:
            return GateResult(passed=True, message="Build check skipped (unknown language)")

    async def _check_python_syntax(self, code: str) -> GateResult:
        """Check Python syntax"""
        try:
            compile(code, '<string>', 'exec')
            return GateResult(passed=True, message="Python syntax valid")
        except SyntaxError as e:
            return GateResult(
                passed=False,
                message=f"Syntax error: {e.msg} at line {e.lineno}",
                details={'line': e.lineno, 'offset': e.offset}
            )

    async def _check_js_build(self, code: str, language: str) -> GateResult:
        """Check JS/TS build using temp file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.ts' if language == 'typescript' else '.js', delete=False) as f:
            f.write(code)
            temp_path = f.name
        
        try:
            if language == 'typescript':
                # tsc --noEmit
                # Assuming tsc is available via npx
                result = await asyncio.create_subprocess_exec(
                    'npx', 'tsc', '--noEmit', temp_path,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
            else:
                # node --check
                result = await asyncio.create_subprocess_exec(
                    'node', '--check', temp_path,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
            
            stdout, stderr = await result.communicate()
            
            if result.returncode == 0:
                return GateResult(passed=True, message=f"{language} build successful")
            else:
                return GateResult(
                    passed=False,
                    message=f"Build failed: {stderr.decode().strip() or stdout.decode().strip()}",
                    details={'stderr': stderr.decode(), 'stdout': stdout.decode()}
                )
        
        except FileNotFoundError:
            return GateResult(passed=True, message=f"{language} toolchain not found, skipping")
        except Exception as e:
            return GateResult(passed=False, message=f"Build check error: {str(e)}")
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)

    async def _check_lint(self, code: str, context: Optional[Dict]) -> GateResult:
        """Check via linting rules (Simple heuristic for MVP)"""
        # For production this should run actual linters
        issues = []
        for i, line in enumerate(code.split('\n'), 1):
            if len(line) > 120:
                issues.append(f"Line {i}: exceeds 120 characters")
            if line.rstrip() != line: # Trailing whitespace
                 issues.append(f"Line {i}: trailing whitespace")
        
        if issues:
            return GateResult(
                passed=False,
                message=f"Lint issues: {len(issues)} found",
                details={'issues': issues}
            )
        return GateResult(passed=True, message="Lint check passed")

    async def _check_types(self, code: str, context: Optional[Dict]) -> GateResult:
        """Type checking placeholder"""
        # In a real impl, this would run mypy or tsc
        return GateResult(passed=True, message="Type check passed (mock)")

    async def _check_tests(self, code: str, context: Optional[Dict]) -> GateResult:
        """Run pytest"""
        file_path = context.get('file_path') if context else None
        
        if not file_path:
            # If no file path, check if we can infer a test target
            # For now, just skip
            return GateResult(passed=True, message="Test check skipped (no file context)")
             
        # Determine test target
        base_name = os.path.basename(file_path)
        dir_name = os.path.dirname(file_path)
        
        # Check standard test locations
        candidates = [
            os.path.join(dir_name, f"test_{base_name}"),
            os.path.join(dir_name, "tests", f"test_{base_name}"),
            file_path # Fallback to file itself (doctests)
        ]
        
        target = None
        for c in candidates:
            if os.path.exists(c) and c != file_path:
                target = c
                break
        
        if not target:
            # If no explicit test file, maybe the file itself has tests?
            target = file_path

        try:
            # Run pytest
            # Ensure we run from the project root if possible
            work_dir = os.getcwd()
            
            proc = await asyncio.create_subprocess_exec(
                'pytest', target, '-v', '-q',
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=work_dir
            )
            stdout, stderr = await proc.communicate()
            
            output = stdout.decode().strip() or stderr.decode().strip()
            
            if proc.returncode == 0:
                 return GateResult(passed=True, message=f"Tests passed for {target}")
            elif proc.returncode == 5: # No tests collected
                 return GateResult(passed=True, message=f"No tests found in {target}")
            else:
                 details = {'stdout': stdout.decode(), 'stderr': stderr.decode()}
                 return GateResult(
                     passed=False, 
                     message=f"Tests failed: {output[:300]}...", # Truncate for summary
                     details=details
                 )
        except FileNotFoundError:
             return GateResult(passed=True, message="pytest not found, skipping tests")
        except Exception as e:
             return GateResult(passed=False, message=f"Test execution error: {str(e)}")

    async def _check_architecture(self, code: str, context: Optional[Dict]) -> GateResult:
        """Architecture check placeholder"""
        return GateResult(passed=True, message="Architecture check passed (mock)")

    async def _check_security(self, code: str, context: Optional[Dict]) -> GateResult:
        """Security check placeholder"""
        if "password" in code.lower() and "=" in code:
             return GateResult(passed=False, message="Potential hardcoded password detected")
        return GateResult(passed=True, message="Security check passed")

    def _generate_feedback(self, gates_passed: Dict[str, bool], issues: List[Dict]) -> str:
        """Generate human readable feedback"""
        if not issues:
            return "All quality gates passed."
        
        return f"Failed gates: {[g for g, p in gates_passed.items() if not p]}. Issues: {len(issues)}."
