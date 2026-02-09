# Test file with intentional security issues for auditor testing

import sqlite3
import os

# ISSUE 1: Hardcoded secret
API_KEY = "sk_live_abc123xyz789"
PASSWORD = "SuperSecret123!"

def get_user(username):
    """Fetch user from database"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # ISSUE 2: SQL Injection vulnerability
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    
    return cursor.fetchone()

def execute_code(user_input):
    # ISSUE 3: Dangerous eval
    result = eval(user_input)
    return result

def read_file(filename):
    # ISSUE 4: Path traversal
    path = "/var/data/" + filename
    with open(path, 'r') as f:
        return f.read()

# ISSUE 5: Missing docstring
def process_data(data):
    results = []
    for item in data:
        # Complex processing logic here
        processed = item * 2
        results.append(processed)
    return results

# ISSUE 6: Overly long function (would be 100+ lines in real case)
def very_long_function():
    # Imagine 100+ lines of code here
    pass
