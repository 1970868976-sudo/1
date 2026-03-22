import pyautogui
import time

def calibrate_position(name):
    print(f"🖱️ 请在5秒内点击 '{name}' 位置...")
    time.sleep(5)
    x, y = pyautogui.position()
    print(f"✅ 已记录 '{name}' 坐标：({x}, {y})")
    return (x, y)

if __name__ == "__main__":
    print("🌟 开始校准同花顺窗口坐标")
    coords = {
        "buy_tab": calibrate_position("买入标签页"),
        "price_input": calibrate_position("价格输入框"),
        "volume_input": calibrate_position("数量输入框"),
        "confirm_button": calibrate_position("确认按钮"),
        "success_ok": calibrate_position("成功提示确认")
    }

    # 生成配置文件
    config_content = """SCREEN_WIDTH, SCREEN_HEIGHT = 1920, 1080

THS_COORDS = {"""

    for key, (x, y) in coords.items():
        config_content += f"\n    \"{key}\": ({x}, {y}),"
    
    config_content = config_content.rstrip(',') + "\n}\n"

    with open("coords_config.py", "w") as f:
        f.write(config_content)
    
    print("💾 坐标配置已保存至 coords_config.py")