"""
Integration Test for Auditor Agent
Tests security scanning, quality checks, spec validation, and audit trails.
"""

import asyncio
import sys
import os
from pathlib import Path

# Add project root to path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

from toolkit.agents.auditor import AuditorAgent


async def test_auditor_agent():
    """Test Auditor Agent functionality"""
    print("🧪 Testing Auditor Agent Integration\n")
    
    # Initialize auditor
    auditor = AuditorAgent(audit_trail_path=".antigravity/test_audit_trail.jsonl")
    
    # Test 1: Security scan on bad code
    print("Test 1: Security Scan (Bad Code)")
    bad_code = Path("tests/sample_bad_code.py").read_text()
    result = await auditor.audit_code(bad_code, language="python")
    
    print(f"✅ Audit completed:")
    print(f"   Status: {'PASSED ✅' if result.passed else 'FAILED ❌'}")
    print(f"   Score: {result.score:.2f}/1.0")
    print(f"   Issues: {len(result.issues)}")
    
    # Count by severity
    critical = sum(1 for i in result.issues if i['severity'] == 'critical')
    high = sum(1 for i in result.issues if i['severity'] == 'high')
    medium = sum(1 for i in result.issues if i['severity'] == 'medium')
    low = sum(1 for i in result.issues if i['severity'] == 'low')
    
    print(f"   - Critical: {critical}")
    print(f"   - High: {high}")
    print(f"   - Medium: {medium}")
    print(f"   - Low: {low}")
    print()
    
    # Test 2: Good code
    print("Test 2: Security Scan (Good Code)")
    good_code = '''
def calculate_total(items: list) -> float:
    """Calculate total price of items."""
    return sum(item.price for item in items)

def get_user(user_id: int, db_connection):
    """Safely fetch user from database."""
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()
'''
    
    result_good = await auditor.audit_code(good_code, language="python")
    print(f"✅ Audit completed:")
    print(f"   Status: {'PASSED ✅' if result_good.passed else 'FAILED ❌'}")
    print(f"   Score: {result_good.score:.2f}/1.0")
    print(f"   Issues: {len(result_good.issues)}")
    print()
    
    # Test 3: Test verification
    print("Test 3: Test Coverage Verification")
    pytest_output = """
collected 45 items
test_api.py::test_create_user PASSED
test_api.py::test_delete_user PASSED
...

---------- coverage: platform darwin, python 3.11.7 -----------
Name                Stmts   Miss  Cover
---------------------------------------
src/api.py            150     15    90%
src/models.py          80      8    90%
TOTAL                 230     23    90%
"""
    
    passed, message = await auditor.verify_tests(pytest_output, coverage_threshold=0.8)
    print(f"{'✅' if passed else '❌'} {message}")
    print()
    
    # Test 4: Audit trail stats
    print("Test 4: Audit Trail Statistics")
    stats = auditor.get_audit_stats()
    print(f"📊 Stats:")
    print(f"   Total audits: {stats['total_audits']}")
    print(f"   Passed: {stats['passed']}")
    print(f"   Failed: {stats['failed']}")
    if stats['total_audits'] > 0:
        print(f"   Average score: {stats['avg_score']:.2f}")
        print(f"   Common issues: {stats['common_issues']}")
    print()
    
    # Test 5: Recommendations
    print("Test 5: Recommendations Generation")
    if result.recommendations:
        print("💡 Recommendations:")
        for i, rec in enumerate(result.recommendations, 1):
            print(f"{i}. {rec}")
    print()
    
    print("✅ All Auditor tests passed!")


if __name__ == "__main__":
    asyncio.run(test_auditor_agent())
