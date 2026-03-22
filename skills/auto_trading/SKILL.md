# 自动交易技能模块

## 功能概述
集成Finnhub实时行情数据，实现自动化交易决策与执行。包含三大核心模块：
1. **实时监控**：股票/期货/加密货币行情追踪
2. **策略引擎**：基于技术指标与新闻事件的交易信号生成
3. **风险控制**：动态止损/止盈与仓位管理

## 技术架构
```mermaid
graph TD
A[Finnhub API] --> B{策略引擎}
B --> C[交易信号]
C --> D[飞书推送]
D --> E[人工确认]
E --> F[交易执行]
F --> G[交易记录]
G --> H[MEMORY.md存档]
```

## 使用指南
1. **初始化**：
```bash
python3 -m pip install finnhub-python
export FINNHUB_API_KEY='your_api_key'
```
2. **核心参数配置**：
```json
{
  "symbols": ["TSLA", "NVDA"],
  "risk_ratio": 0.02,
  "news_threshold": 0.7,
  "update_interval": 60
}
```

## 记忆管理
- 📌 每笔交易记录自动追加至MEMORY.md
- 🧠 每日22:00生成交易复盘报告
- 🗂️ 重要决策标记⭐️便于检索

## 安全规范
- ⚠️ 交易执行需人工二次确认
- 🛡️ API密钥加密存储
- 📉 最大回撤超过5%自动熔断