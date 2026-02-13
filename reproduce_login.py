import urllib.request
import urllib.parse
import json
import sys

BASE_URL = "http://localhost:8000/api/auth"

def make_request(url, data=None, method='POST'):
    try:
        headers = {'Content-Type': 'application/json'}
        req = urllib.request.Request(url, headers=headers, method=method)
        
        if data:
            json_data = json.dumps(data).encode('utf-8')
            response = urllib.request.urlopen(req, data=json_data)
        else:
            response = urllib.request.urlopen(req)
            
        print(f"Status: {response.status}")
        print(f"Body: {response.read().decode('utf-8')}")
        return True
    except urllib.error.HTTPError as e:
        print(f"Request Failed: HTTP {e.code} - {e.read().decode('utf-8')}")
        return False
    except Exception as e:
        print(f"Request Failed: {e}")
        return False

def test_api():
    print("----------------------------------------------------------------")
    print(f"Testing Backend API at {BASE_URL}")
    print("----------------------------------------------------------------")

    # 1. Test Health Check (Root)
    print("\n[GET] http://localhost:8000/health")
    try:
        with urllib.request.urlopen("http://localhost:8000/health") as response:
            print(f"Health Check: {response.status} - {response.read().decode('utf-8')}")
    except Exception as e:
        print(f"Health Check Failed: {e}")
        return

    # 2. Test Registration
    reg_url = f"{BASE_URL}/register"
    user_data = {
        "email": "debug_user_v2@example.com",
        "password": "DebugPassword123!",
        "name": "Debug User V2",
        "phone": "5550199",
        "role": "USER"
    }
    
    print(f"\n[POST] {reg_url}")
    make_request(reg_url, user_data)

    # 3. Test Login
    login_url = f"{BASE_URL}/login"
    login_data = {
        "email": "debug_user_v2@example.com",
        "password": "DebugPassword123!"
    }
    
    print(f"\n[POST] {login_url}")
    make_request(login_url, login_data)

if __name__ == "__main__":
    try:
        test_api()
    except KeyboardInterrupt:
        print("\nAborted.")
