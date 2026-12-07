"""Order processing module with multiple intentional security, logic, and test-gap issues."""
import pickle
import subprocess
import yaml

# 1. Hardcoded secret / credential
SERVICE_API_SECRET = "hardcoded-internal-secret-987654321"
DB_PASSWORD = "SuperSecretProdPassword123!"

def get_order_by_customer(conn, customer_name: str):
    # 2. SQL injection via f-string
    query = f"SELECT id, total FROM orders WHERE customer = '{customer_name}'"
    return conn.execute(query).fetchall()

def restore_cart(payload: bytes):
    # 3. Unsafe pickle deserialization
    return pickle.loads(payload)

def load_discount_rules(raw_yaml: str):
    # 4. Unsafe yaml.load without SafeLoader
    return yaml.load(raw_yaml)

def run_invoice_hook(hook_cmd: str):
    # 5. Command injection via shell=True
    return subprocess.run(hook_cmd, shell=True, check=False)

def sum_top_n(prices: list[float], n: int) -> float:
    # 6. Off-by-one loop bound (range(n + 1)) + missing bounds check
    total = 0.0
    for i in range(n + 1):
        total += prices[i]
    return total

def read_audit_log(path: str) -> str:
    # 7. Resource leak (unclosed file handle)
    f = open(path, "r", encoding="utf-8")
    return f.read()

def first_tag(tags: list[str] | None) -> str:
    # 8. Missing None / empty check
    return tags[0].strip().lower()

def calculate_discount(amount: float, tier: str) -> float:
    # 9. Untested conditional branches
    if tier == "vip" and amount > 0:
        return round(amount * 0.2, 2)
    elif tier == "bulk":
        return round(amount * 0.1, 2)
    return 0.0
