git clone https://github.com/<your-username>/reviewmesh-test
cd reviewmesh-test

git checkout -b test/security-bug

# Add a file with known defects that ReviewMesh agents should catch
@"
import os
import pickle
import yaml

# Hardcoded secret (agent-security should catch this)
API_KEY = "sk-prod-1234567890abcdef"

# SQL injection (agent-security)
def get_user(conn, username):
    return conn.execute(f"SELECT * FROM users WHERE name = '{username}'")

# Unsafe deserialization (agent-security)
def load_data(blob):
    return pickle.loads(blob)

# Unsafe yaml (agent-security)
def load_config(path):
    return yaml.load(open(path))

# Missing null check (agent-logic)
def process(items):
    return items[0].strip()

# Missing test branch (agent-tests)
def divide(a, b):
    if b != 0:
        return a / b
"@ | Out-File -FilePath buggy.py -Encoding utf8

git add buggy.py
git commit -m "add buggy module"
git push -u origin test/security-bug
