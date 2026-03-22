import tushare as ts
import pandas as pd
from datetime import datetime

# 加载API密钥
with open('tushare_api_key.txt', 'r') as f:
    API_KEY = f.read().strip()

# 配置股票参数
STOCKS = {
    '300409.SZ': {  # 长盈精密
        'cost': 43.57,
        'shares': 2000,
        'support': 38.5,
        'resistance': 45.2,
        'stop_loss': 35.8,
        'sector': '消费电子',
        'strategy': '突破阻力位加仓'
    },
    '300337.SZ': {  # 银邦股份
        'cost': 18.122,
        'shares': 2300,
        'support': 17.8,
        'resistance': 19.3,
        'stop_loss': 16.5,
        'sector': '新材料',
        'strategy': '跌破支撑位止损'
    },
    '603686.SS': {  # 福龙马
        'cost': 15.2,
        'shares': 3000,
        'support': 14.8,
        'resistance': 16.5,
        'stop_loss': 13.5,
        'sector': '环卫装备',
        'strategy': 'MA60均线支撑'
    },
    '603035.SS': {  # ST华达
        'cost': 10.5,
        'shares': 1500,
        'support': 9.8,
        'resistance': 12.0,
        'stop_loss': 8.5,
        'sector': 'ST重组',
        'strategy': '重整进展触发'
    }
}

def professional_judgment():
    pro = ts.pro_api(API_KEY)
    
    # 获取实时行情
    codes = list(STOCKS.keys())
    df = pro.realtime_quote(ts_code=','.join(codes))
    
    # 获取财务数据
    financials = {}
    for code in codes:
        fin = pro.fina_indicator(ts_code=code, limit=1)
        financials[code] = {
            'ROE': fin['roe'].values[0] if 'roe' in fin.columns else None,
            '毛利率': fin['grossprofit_margin'].values[0] if 'grossprofit_margin' in fin.columns else None,
            '营收增速': fin['revenue_yoy'].values[0] if 'revenue_yoy' in fin.columns else None
        }
    
    # 专业分析
    analysis = {}
    for code, params in STOCKS.items():
        price = df[df['ts_code'] == code]['price'].values[0]
        
        # 技术面分析
        if price >= params['resistance']:
            tech_signal = f"📈 突破阻力位{params['resistance']}, 触发{params['strategy']"
        elif price <= params['support']:
            tech_signal = f"📉 跌破支撑位{params['support']}, 建议{params['strategy']"
        else:
            tech_signal = f"➡️ 区间震荡，观察{params['support']}-{params['resistance']突破"
        
        # 基本面分析
        fin = financials[code]
        fin_signals = []
        if fin['ROE'] and fin['ROE'] > 15:
            fin_signals.append(f"✅ ROE {fin['ROE']% > 行业平均")
        if fin['毛利率'] and fin['毛利率'] > 30:
            fin_signals.append(f"✅ 毛利率 {fin['毛利率']% > 30%")
        if fin['营收增速'] and fin['营收增速'] > 20:
            fin_signals.append(f"✅ 营收增速 {fin['营收增速']% > 20%")
        
        # 综合判断
        signals = [tech_signal] + fin_signals
        analysis[code] = {
            'price': price,
            'signals': signals,
            'action': 'BUY' if price >= params['resistance'] else ('SELL' if price <= params['stop_loss'] else 'HOLD')
        }
    
    return analysis

if __name__ == '__main__':
    result = professional_judgment()
    for code, data in result.items():
        print(f"{code 当前价格: {data['price']}")
        for signal in data['signals']:
            print(f"  {signal}")
        print(f"  建议操作: {data['action']}")
        print("---")