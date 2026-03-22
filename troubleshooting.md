# Feishu Messaging Troubleshooting

## Issues
1. All message sends failing with 400 error
2. Chat info lookup also failing
3. Unclear target format requirements

## Next Steps
1. Verify Feishu bot permissions include `im:message:send`
2. Check if user openId/chatId format matches Feishu API requirements
3. Test with direct Feishu API call using curl