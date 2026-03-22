import tushare as ts
import time
import logging
from datetime import datetime

# 加载API密钥
with open('tushare_api_key.txt', 'r') as f:
    API_KEY = f.read().strip()

# 配置日志
logging.basicConfig(filename='monitor.log', level=logging.INFO)

# 配置股票参数
STOCKS = {
    '300409.SZ': {  # 长盈精密
        'cost': 43.57,
        'shares': 2000,
        'support': 38.5,
        'resistance': 45.2,
        'stop_loss': 35.8
    },
    '300337.SZ': {  # 银邦股份
        'cost': 18.122,
        'shares': 2300,
        'support': 17.8,
        'resistance': 19.3,
        'stop_loss': 16.5
    }
}

def check_conditions():
    pro = ts.pro_api(API_KEY)
    while True:
        try:
            for code, params in STOCKS.items():
                df = pro.realtime_quote(ts_code=code)
                price = df['price'].values[0]
                
                # 支撑位检测
                if price <= params['support']:
                    logging.info(f"{datetime.now() {code 触发支撑位买入信号: {price}")
                    # 这里可以添加买入逻辑（需券商API）
                    
                # 阻力位突破检测
                if price >= params['resistance']:
                    logging.info(f"{datetime.now() {code 触发阻力位加仓信号: {price}")
                    # 这里可以添加加仓逻辑
                    
                # 止损检测
                if price <= params['stop_loss']:
                    logging.info(f"{datetime.now() {code 触发止损信号: {price}")
                    # 这里可以添加止损逻辑
                    
            time.sleep(60)  # 每分钟检查一次
            
        except Exception as e:
            logging.error(f"监控异常: {str(e)")
            time.sleep(300)  # 出错后等待5分钟

if __name__ == '__main__':
    check_conditions()