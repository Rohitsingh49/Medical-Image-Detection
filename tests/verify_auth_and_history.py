import requests
import uuid

base = "http://127.0.0.1:8000"
email = f"test+{uuid.uuid4().hex[:8]}@example.com"
password = "TestPassword123!"
name = "Test User"

s = requests.Session()

try:
    r = s.post(f"{base}/auth/register", json={"email": email, "password": password, "name": name}, timeout=10)
    print("register:", r.status_code, r.text)
except Exception as e:
    print("register error:", e)

try:
    r = s.post(f"{base}/auth/login", json={"email": email, "password": password}, timeout=10)
    print("login:", r.status_code, r.text)
except Exception as e:
    print("login error:", e)
    raise SystemExit(1)

if r.status_code == 200:
    token = r.json().get("access_token")
    headers = {"Authorization": f"Bearer {token}"}
    try:
        rr = s.get(f"{base}/medical/history", headers=headers, timeout=10)
        print("history:", rr.status_code, rr.text)
    except Exception as e:
        print("history error:", e)
else:
    print("login failed; cannot call /medical/history")
