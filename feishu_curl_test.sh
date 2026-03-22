#!/bin/bash

# Feishu Auth Test with cURL
APP_ID="actual_app_id_here"
APP_SECRET="actual_app_secret_here"

# Test 1: Raw JSON post
echo "Testing raw JSON post..."
curl -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{"app_id":"$APP_ID","app_secret":"$APP_SECRET"}'

echo -e "\nTesting with properly formatted JSON..."
# Test 2: Using proper JSON formatting
data='{"app_id":"$APP_ID","app_secret":"$APP_SECRET"}'
curl -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/" \
  -H "Content-Type: application/json" \
  -d "$data"

echo -e "\nTesting with file-based JSON..."
# Test 3: Using file-based JSON
echo '{"app_id":"$APP_ID","app_secret":"$APP_SECRET"}' > /tmp/feishu.json
curl -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/" \
  -H "Content-Type: application/json" \
  -d @/tmp/feishu.json