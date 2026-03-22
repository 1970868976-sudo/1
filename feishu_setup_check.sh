#!/bin/bash

# Feishu Setup Verification Script
APP_ID="actual_app_id_here"
APP_SECRET="actual_app_secret_here"

# Check app credentials
if [ "$APP_ID" = "your_app_id" ] || [ "$APP_SECRET" = "your_app_secret" ]; then
  echo "❌ Error: Please update APP_ID and APP_SECRET with your actual credentials"
  exit 1
fi

# Get tenant access token
TOKEN_RESPONSE=$(curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/" 
  -H "Content-Type: application/json" 
  -d '{"app_id":"'$APP_ID'","app_secret":"'$APP_SECRET'"}')

TENANT_TOKEN=$(echo $TOKEN_RESPONSE | jq -r '.tenant_access_token')

if [ "$TENANT_TOKEN" = "null" ]; then
  echo "❌ Error: Failed to get tenant access token"
  echo "Response: $TOKEN_RESPONSE"
  exit 1
fi

# Check bot permissions
PERMISSIONS_RESPONSE=$(curl -s -X GET "https://open.feishu.cn/open-apis/app/v1/permissions?access_token=$TENANT_TOKEN")

echo "✅ Tenant token retrieved successfully"
echo "Bot permissions:"
echo $PERMISSIONS_RESPONSE | jq -r '.'

# Check user existence
USER_INFO=$(curl -s -X POST "https://open.feishu.cn/open-apis/contact/v3/users/batch_get?access_token=$TENANT_TOKEN" 
  -H "Content-Type: application/json" 
  -d '{"user_ids":["ou_123456"]}')

echo "
User info for ou_123456:"
echo $USER_INFO | jq -r '.'