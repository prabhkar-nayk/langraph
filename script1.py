import os, sqlite3, pickle
API_KEY = "sk_test_1234567890abcdef"
user = input("Enter username: ")
password = input("Enter password: ")
eval("print(user)")
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
query = "SELECT * FROM users WHERE username = '" + user + "'"
cursor.execute(query)
os.system("ping " + user)
payload = b"cos\nsystem\n(S'echo hacked'\ntR."
pickle.loads(payload)
if user == "admin"
    print("Welcome admin")
print(cursor.fetchall()
