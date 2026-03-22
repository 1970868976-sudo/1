# 股票交易系统部署指南

## 一、依赖安装
```bash
# 安装必要工具
brew install jq python3@3.10

# 安装Python依赖
pip3 install requests

# 创建脚本目录
mkdir -p ~/trading_system
```

## 二、API密钥配置
```bash
# 编辑环境变量配置
nano ~/.bash_profile

# 添加以下内容（替换为您的实际密钥）
export BITABLE_TOKEN="B05vbBZeQaaNeXsdGoUcZ5MKnlc"
export EXCHANGE_API_KEY="your_exchange_api_key_here"

# 应用配置
source ~/.bash_profile
```

## 三、服务部署
```bash
# 赋予执行权限
chmod +x ~/trading_script.sh

# 后台运行脚本
nohup ./trading_script.sh > trading.log 2>&1 &

# 查看运行状态
tail -f trading.log
```

## 四、定时任务配置
```bash
# 编辑crontab
crontab -e

# 添加每分钟执行（实际使用建议5-15分钟间隔）
* * * * * cd ~/ && ./trading_script.sh

# 查看定时任务
crontab -l
```

## 五、监控与维护
```bash
# 查看内存占用
top -pid $(pgrep trading_script)

# 日志清理
truncate -s 0 trading.log
```

⚠️ 安全提示：
1. 生产环境请使用API测试密钥
2. 重要策略建议添加止损逻辑
3. 定期备份交易日志
4. 监控系统资源使用情况