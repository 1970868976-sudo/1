import requests
import json

# Feishu API Test
APP_ID = "actual_app_id_here"
APP_SECRET = "actual_app_secret_here"

# Get tenant access token
auth_url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/"
auth_data = {
    "app_id": APP_ID,
    "app_secret": APP_SECRET
}

auth_response = requests.post(auth_url, json=auth_data)
auth_json = auth_response.json()

if "tenant_access_token" in auth_json:
    tenant_token = auth_json["tenant_access_token"]
    print("✅ Tenant token retrieved successfully")
    
    # Check bot permissions
    permissions_url = f"https://open.feishu.cn/open-apis/app/v1/permissions?access_token={tenant_token}"
    permissions_response = requests.get(permissions_url)
    print("Bot permissions:", permissions_response.json())
    
    # Check user info
    user_url = f"https://open.feishu.cn/open-apis/contact/v3/users/batch_get?access_token={tenant_token}"
    user_data = {
        "user_ids": ["ou_123456"]
    }
    user_response = requests.post(user_url, json=user_data)
    print("User info for ou_123456:", user_response.json())
else:
    print("❌ Error: Failed to get tenant access token")
    print("Response:", auth_json)