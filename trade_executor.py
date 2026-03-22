import pyautogui
import time
import json
import os
from pathlib import Path

# === 屏幕分辨率配置 ===
SCREEN_WIDTH, SCREEN_HEIGHT = 1920, 1080  # 根据您提供的1920x080调整（实际应为1920x1080）

# === 同花顺窗口坐标映射 ===
THS_COORDS = {
    "buy_tab": (0.10 * SCREEN_WIDTH, 0.15 * SCREEN_HEIGHT),    # 买入标签页
    "price_input": (0.25 * SCREEN_WIDTH, 0.30 * SCREEN_HEIGHT),  # 价格输入框
    "volume_input": (0.25 * SCREEN_WIDTH, 0.35 * SCREEN_HEIGHT), # 数量输入框
    "confirm_button": (0.22 * SCREEN_WIDTH, 0.40 * SCREEN_HEIGHT),# 确认按钮
    "success_ok": (0.50 * SCREEN_WIDTH, 0.55 * SCREEN_HEIGHT)    # 成功提示确认
}

# === 交易暗桩配置 ===
ORDER_DIR = Path.home() / "trading_orders"
PASSWORD = "secret123"  # 指令验证密码（建议修改）

# === 核心交易函数 ===
def execute_order(order):
    try:
        # 激活同花顺窗口
        pyautogui.hotkey('alt', 'tab')
        time.sleep(1)

        # 点击买入标签
        pyautogui.click(*THS_COORDS["buy_tab"])
        time.sleep(0.5)

        # 输入价格
        pyautogui.click(*THS_COORDS["price_input"])
        pyautogui.write(str(order["price"]))
        time.sleep(0.3)

        # 输入数量
        pyautogui.click(*THS_COORDS["volume_input"])
        pyautogui.write(str(order["volume"]))
        time.sleep(0.3)

        # 确认下单
        pyautogui.click(*THS_COORDS["confirm_button"])
        time.sleep(2)  # 等待确认框

        # 点击成功提示确认
        pyautogui.click(*THS_COORDS["success_ok"])
        
        print("✅ 暗桩指令已执行")
        return True
    except Exception as e:
        print(f"❌ 执行失败：{str(e)")
        return False

# === 文件监听逻辑 ===
def watch_orders():
    ORDER_DIR.mkdir(exist_ok=True)
    print(f"🔍 监听目录：{ORDER_DIR}")

    while True:
        for file in ORDER_DIR.glob("*.json"):
            try:
                with file.open() as f:
                    order = json.load(f)

                # 验证密码
                if order.get("password") != PASSWORD:
                    print(f"🚫 无效密码：{file}")
                    file.unlink()
                    continue

                # 执行交易
                if execute_order(order):
                    file.unlink()  # 成功后删除文件

            except Exception as e:
                print(f"⚠️ 处理异常：{str(e)")
                file.unlink()

        time.sleep(5)  # 每5秒扫描一次

if __name__ == "__main__":
    print("""