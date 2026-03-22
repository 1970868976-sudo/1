import requests
import json

# Feishu Message API Test
APP_ID = "actual_app_id_here"
APP_SECRET = "actual_app_secret_here"

print("🚀 Starting Feishu Message API Test")

# 1. Get tenant access token
auth_url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/"
auth_data = {
    "app_id": APP_ID,
    "app_secret": APP_SECRET
}

print(f"\n1. Requesting tenant token from: {auth_url}")
print("Payload:", json.dumps(auth_data, indent=2))

try:
    auth_response = requests.post(auth_url, json=auth_data, timeout=10)
    auth_json = auth_response.json()
    
    print(f"\n2. Auth Response Status: {auth_response.status_code}")
    print("Headers:", dict(auth_response.headers))
    print("Body:", json.dumps(auth_json, indent=2, ensure_ascii=False))
    
    if "tenant_access_token" in auth_json:
        tenant_token = auth_json["tenant_access_token"]
        
        # 2. Send test message
        message_url = "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id"
        message_data = {
            "receive_id": "ou_123456",
            "msg_type": "text",
            "content": "{\"text\":\"🔔 老颜，起床赚钱了！\""
        }
        
        print(f"\n3. Sending message to: {message_url}")
        print("Message payload:", json.dumps(message_data, indent=2))
        
        message_response = requests.post(
            message_url,
            headers={
                "Authorization": f"Bearer {tenant_token}",
                "Content-Type": "application/json"
            },
            json=message_data,
            timeout=10
        )
        
        print(f"\n4. Message Response Status: {message_response.status_code}")
        print("Headers:", dict(message_response.headers))
        try:
            print("Body:", json.dumps(message_response.json(), indent=2, ensure_ascii=False))
        except json.JSONDecodeError:
            print("Body:", message_response.text)
            
except requests.exceptions.RequestException as e:
    print(f"\n❌ Network Error: {str(e)")