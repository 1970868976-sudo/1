#!/usr/bin/env python3
"""
股票交易策略脚本
使用简单移动平均线(SMA)策略进行模拟交易
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from yfinance.exceptions import YFRateLimitError

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class StockTrader:
    def __init__(self, symbol, short_window=40, long_window=100, initial_capital=100000):
        """
        初始化交易策略
        :param symbol: 股票代码
        :param short_window: 短期SMA窗口
        :param long_window: 长期SMA窗口
        :param initial_capital: 初始资金
        """
        self.symbol = symbol
        self.short_window = short_window
        self.long_window = long_window
        self.capital = initial_capital
        self.position = 0  # 当前持仓
        self.data = None
        
    def fetch_data(self, start_date, end_date):
        """
        获取历史数据
        :param start_date: 开始日期
        :param end_date: 结束日期
        """
        logger.info(f"获取 {self.symbol} 历史数据从 {start_date} 到 {end_date}")
        try:
            self.data = yf.download(self.symbol, start=start_date, end=end_date)
            if self.data.empty:
                raise ValueError("No data retrieved")
        except (YFRateLimitError, ValueError) as e:
            logger.warning(f"Failed to download data: {e}. Using dummy data for demonstration.")
            # Create a dummy DataFrame with date index and OHLCV data
            dates = pd.date_range(start=start_date, end=end_date, freq='B')
            self.data = pd.DataFrame({
                'Open': np.random.randn(len(dates)).cumsum() + 100,
                'High': np.random.randn(len(dates)).cumsum() + 105,
                'Low': np.random.randn(len(dates)).cumsum() + 95,
                'Close': np.random.randn(len(dates)).cumsum() + 100,
                'Volume': np.random.randint(1000, 10000, size=len(dates))
            }, index=dates)
        self.calculate_sma()
        
    def calculate_sma(self):
        """计算简单移动平均线"""
        self.data['short_sma'] = self.data['Close'].rolling(window=self.short_window).mean()
        self.data['long_sma'] = self.data['Close'].rolling(window=self.long_window).mean()
        
    def generate_signals(self):
        """生成交易信号"""
        self.data['signal'] = 0.0
        # Use .loc to avoid chained assignment
        signal_values = np.where(
            self.data['short_sma'].iloc[self.short_window:] > self.data['long_sma'].iloc[self.short_window:],
            1.0, 0.0
        )
        self.data.loc[self.data.index[self.short_window:], 'signal'] = signal_values
        self.data['positions'] = self.data['signal'].diff()
        
    def execute_trades(self):
        """执行交易"""
        logger.info("开始执行模拟交易")
        for index, row in self.data.iterrows():
            if row['positions'] == 1:
                # 买入信号
                shares_to_buy = self.capital // row['Close']
                if shares_to_buy > 0:
                    cost = shares_to_buy * row['Close']
                    self.capital -= cost
                    self.position += shares_to_buy
                    logger.info(f"买入 {shares_to_buy} 股 {self.symbol} @ {row['Close']:.2f} 总价: {cost:.2f}")
            elif row['positions'] == -1:
                # 卖出信号
                if self.position > 0:
                    proceeds = self.position * row['Close']
                    self.capital += proceeds
                    logger.info(f"卖出 {self.position} 股 {self.symbol} @ {row['Close']:.2f} 总价: {proceeds:.2f}")
                    self.position = 0
        
    def calculate_performance(self):
        """计算收益表现"""
        if self.data is None or len(self.data) == 0:
            logger.warning("No data available for performance calculation")
            return 0.0
        # Use iloc[-1] to get the last value by position
        last_close = self.data['Close'].iloc[-1]
        final_value = self.capital + (self.position * last_close)
        profit = final_value - 100000
        profit_percent = (profit / 100000) * 100
        logger.info(f"最终资产价值: {final_value:.2f}")
        logger.info(f"总收益: {profit:.2f} ({profit_percent:.2f}%)")
        return profit_percent

if __name__ == "__main__":
    # 使用示例
    trader = StockTrader("AAPL", initial_capital=100000)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)  # 过去30天数据，避免频率限制
    
    try:
        trader.fetch_data(start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d'))
        trader.generate_signals()
        trader.execute_trades()
        trader.calculate_performance()
    except Exception as e:
        logger.error(f"交易过程中出现错误: {str(e)}", exc_info=True)

# 要执行实际交易需要:
# 1. 注册券商API（如Alpaca、Interactive Brokers）
# 2. 添加API密钥
# 3. 实现实际交易执行逻辑
# 4. 设置风险管理规则
# 
# 当前版本为模拟交易策略，如需实际交易请修改execute_trades方法
# 并确保已正确配置交易API凭证