import finnhub
import json
import time
from datetime import datetime

class AutoTrader:
    def __init__(self):
        self.finnhub_client = finnhub.Client(api_key="your_api_key")
        self.config = self.load_config()
        self.memory_path = "MEMORY.md"

    def load_config(self):
        try:
            with open('skills/auto_trading/config.json', 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"配置加载失败: {str(e)")
            return self.default_config()

    def default_config(self):
        return {
            "symbols": ["TSLA", "NVDA"],
            "risk_ratio": 0.02,
            "news_threshold": 0.7,
            "update_interval": 60
        }

    def check_market(self):
        """实时行情监控"""
        signals = []
        for symbol in self.config['symbols']:
            quote = self.finnhub_client.quote(symbol)
            news = self.finnhub_client.company_news_summary(symbol, 3)
            
            # 简单策略示例：5日均线突破
            historical = self.finnhub_client.stock_candles(symbol, 'D', 30)
            if historical and len(historical['c']) >=5:
                ma5 = sum(historical['c'][-5:])/5
                if quote['c'] > ma5 * 1.02:
                    signals.append({
                        "symbol": symbol,
                        "signal": "BUY",
                        "price": quote['c'],
                        "timestamp": datetime.now().isoformat()
                    })
        return signals

    def generate_signal(self):
        """交易信号生成"""
        signals = self.check_market()
        if signals:
            self.record_signal(signals)
            return signals
        return []

    def record_signal(self, signals):
        """记录交易信号到记忆文件"""
        try:
            with open(self.memory_path, 'a') as f:
                for signal in signals:
                    f.write(f"\n⭐️ 交易信号: {signal['symbol'] {signal['signal'] @ {signal['price'] ({signal['timestamp']})\n")
        except Exception as e:
            print(f"记忆记录失败: {str(e)")

    def send_alert(self, signals):
        """飞书推送通知"""
        # 这里应集成feishu_chat工具
        print("发送飞书通知:", signals)

    def run(self):
        """主循环"""
        print("🚀 自动交易系统启动...")
        while True:
            signals = self.generate_signal()
            if signals:
                self.send_alert(signals)
            time.sleep(self.config['update_interval'])

if __name__ == "__main__":
    trader = AutoTrader()
    trader.run()