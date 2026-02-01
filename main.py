import os
import base64
from dotenv import load_dotenv

# Database Last Updated: 2026-02-01 08:33:00
load_dotenv(dotenv_path="my_secret_id.env")
MY_ID = os.getenv("MY_CELLULAR_ID")

def decrypt(secrets, key):
    if not key: return "🔒 LOCKED (No .env file found)"
    my_hint = key[:4]
    for s in secrets:
        if s["h"] == my_hint:
            data = base64.b64decode(s["d"])
            return "".join(chr(b ^ ord(key[i % len(key)])) for i, b in enumerate(data))
    return "🚫 ACCESS DENIED"

print("="*50)
print("CATALAN USER DATABASE")
print("Last Updated: 2026-02-01 08:33:00")
print(f"User Fingerprint: {MY_ID[:4] if MY_ID else 'NONE'}")
print("="*50)

users = [
    {"id": "4815", "secrets": [{"h": "DHGG", "d": "DicmKRhuNUskJVgvdGQgMSVnN1BCOlxpfAB4Z39+cHxzbg=="}, {"h": "KEY-", "d": "ASo4Q3UQJCBAXSUkeQU4JihyXVokKzwNY2VzYR4Bf3FtBA=="}, {"h": "KEY-", "d": "ASo4Q3UQJCBAXCUkeQU4JihyXVskKzwNY2VzYR4Af3FtBA=="}]},
    {"id": "1246", "secrets": [{"h": "DHGG", "d": "CSk1JBh7PVUoah4qNShtNCAoKV0NZQt6fgN4Y3R0bQ=="}, {"h": "KEY-", "d": "BiQrTnUFLD5MFGMhOEl1Iy09Q1FrdGseYWZzZRUNYg=="}]},
    {"id": "3092", "secrets": [{"h": "KEY-", "d": "ByQwTHUVICBfVzllcWg4Njc1SFwoPHluOj0xM05GYg=="}, {"h": "KEY-", "d": "ByQwTHUVICBfUDllcWg4Njc1SFsoPHluOj0xM05BYg=="}]},
]

for u in users:
    print(f"Record {u['id']}: {decrypt(u['secrets'], MY_ID)}")
print("-" * 50)
