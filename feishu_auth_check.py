import requests
import json

# Feishu Authentication Checker
APP_ID = "actual_app_id_here"
APP_SECRET = "actual_app_secret_here"

print("🔍 Validating Feishu API Configuration...")

# 1. Check token endpoint
auth_url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/"
print(f"\n1. Testing auth endpoint: {auth_url}")

# 2. Test with minimal payload
payload = {
    "app_id": APP_ID,
    "app_secret": APP_SECRET
}

print("\n2. Sending authentication request with payload:")
print(json.dumps(payload, indent=2))

try:
    response = requests.post(
        auth_url,
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=10
    )
    
    print(f"\n3. Response Status Code: {response.status_code}")
    print("\n4. Response Headers:")
    for k, v in response.headers.items():
        print(f"{k}: {v}")
    
    print("\n5. Response Body:")
    try:
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except json.JSONDecodeError:
        print(response.text)

except requests.exceptions.RequestException as e:
    print(f"\n❌ Network Error: {str(e)")