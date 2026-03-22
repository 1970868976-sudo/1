#!/bin/bash

# Feishu API Test Script
APP_ID="your_app_id"
APP_SECRET="your_app_secret"

# Get tenant access token
TOKEN_RESPONSE=$(curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/" 
  -H "Content-Type: application/json" 
  -d '{"app_id":"'$APP_ID'","app_secret":"'$APP_SECRET'"}')

TENANT_TOKEN=$(echo $TOKEN_RESPONSE | jq -r '.tenant_access_token')

# Send message
curl -X POST "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id" 
  -H "Authorization: Bearer $TENANT_TOKEN" 
  -H "Content-Type: application/json" 
  -d '{
    "receive_id": "ou_123456",
    "msg_type": "text",
    "content": "{\"text\":\"🔔 老颜，起床赚钱了！\"}",
    "msg_type": "text"
  '