import tushare as ts
import time
import os

# 加载Tushare API token
with open('tushare_token.txt', 'r') as f:
    ts.set_token(f.read().strip())

pro = ts.pro_api()

while True:
    try:
        # 获取福龙马实时行情（603686.SS）
        df = ts.get_realtime_quotes(['603686'])
        latest_price = float(df['price'].values[0])
        ma60 = pro.query('ma', ts_code='603686.SS', ma='60').iloc[0]['ma60']
        
        print(f"\n[福龙马盘口监控] 当前价: {latest_price:.2f | MA60: {ma60:.2f}")
        
        # 贴水收敛信号（当前价接近MA60）
        if abs(latest_price - ma60) / ma60 < 0.01:
            print("🔔 贴水收敛信号: 当前价与MA60偏差＜1%")
            # 发送飞书预警
            import requests
            import json
            with open('feishu_config.py', 'r') as f:
                exec(f.read())
            
            # 飞书文档更新
            table_block_id = 'tblU3SLfQaYlKZ'# 需要实际获取的表格block_id
            url = f'https://open.feishu.cn/open-apis/docx/v1/documents/{FEISHU_DOC_TOKEN}/tables/{table_block_id}/rows'
            headers = {
                'Authorization': f'Bearer {FEISHU_BOT_TOKEN}',
                'Content-Type': 'application/json'
            }
            data = {
                "rows": [{
                    "values": [
                        {"text": time.strftime('%Y-%m-%d %H:%M')},
                        {"text": f"{latest_price:.2f}"},
                        {"text": f"{ma60:.2f}"},
                        {"text": f"{abs(latest_price - ma60)/ma60*100:.2f}%"}
                    ]
                ]
            }
            requests.post(url, headers=headers, data=json.dumps(data))
            
            # 飞书聊天推送
            chat_url = 'https://open.feishu.cn/open-apis/im/v1/messages'
            chat_data = {
                "chat_id": FEISHU_CHAT_ID,
                "msg_type": "text",
                "content": {
                    "text": f"🔔 福龙马贴水预警: 当前价{latest_price:.2f与MA60{ma60:.2f偏差＜1%"
                }
            }
            requests.post(chat_url, headers=headers, data=json.dumps(chat_data))
            
        # 每5分钟检查一次
        time.sleep(300)
        
    except Exception as e:
        print(f"Error: {str(e)")
        time.sleep(60)