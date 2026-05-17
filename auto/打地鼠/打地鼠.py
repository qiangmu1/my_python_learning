import time
import pyautogui as py
import threading
from pynput import keyboard
from pyautogui import ImageNotFoundException

# 设置安全模式和暂停时间
py.FAILSAFE = True
py.PAUSE = 0.05

# 配置文件路径和参数
path = r"C:\Users\29787\Pictures\mouse.png"
set_time = 0.2
confidence = 0.8

# 全局控制标志
stop_running = False


def on_press(key):
    """键盘监听回调函数"""
    global stop_running
    try:
        if key == keyboard.Key.esc or (hasattr(key, 'char') and key.char == 'q'):
            print("\n⚠️ 检测到中断按键，正在停止...")
            stop_running = True
            return False
    except Exception as e:
        print(f"键盘监听错误: {e}")


def start_keyboard_listener():
    """在后台线程中启动键盘监听"""
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()


# 启动键盘监听线程
listener_thread = threading.Thread(target=start_keyboard_listener, daemon=True)
listener_thread.start()

print("=" * 50)
print("🎯 自动化点击程序已启动")
print(f"📁 目标图片: {path}")
print(f"🎚️ 识别精度: {confidence}")
print("⌨️  按 'ESC' 或 'q' 键随时中断程序")
print("🖱️  快速移动鼠标到左上角也可紧急停止")
print("=" * 50)

# 统计信息
click_count = 0
loop_count = 0

try:
    while not stop_running:
        loop_count += 1
        positions = []

        try:
            # 查找屏幕上所有匹配的图片
            # 注意：locateAllOnScreen 找不到图片时不会抛出异常，只会返回空生成器
            # 但 locateOnScreen 会抛出异常，我们用的是 locateAllOnScreen，所以不需要 try-catch
            positions = list(py.locateAllOnScreen(
                path,
                confidence=0.58,
                grayscale=True
            ))

        except ImageNotFoundException:
            # 实际上 locateAllOnScreen 不会抛出这个异常，但为了安全保留
            print('未找到图片')
        except Exception as e:
            # 捕获其他可能的异常（比如图片文件不存在）
            if "Could not locate" in str(e):
                print(f"⚠️ 未找到目标图片，继续等待... (循环次数: {loop_count})")
            else:
                print(f"⚠️ 识别过程出错: {e}")
            time.sleep(1)  # 出错后等待1秒再继续
            continue

        # 处理找到的图片
        if positions:
            print(f"✅ 找到 {len(positions)} 个目标，开始点击...")
            for box in positions:
                if stop_running:
                    break

                # 提取中心点坐标
                center_x = box.left + box.width // 2
                center_y = box.top + box.height // 2

                # 执行点击
                py.click(center_x, center_y)
                click_count += 1
                print(f"   👆 [#{click_count}] 点击位置: ({center_x}, {center_y})")

                # 点击后等待
                time.sleep(set_time)
        else:
            # 没找到目标时，显示状态（但不会退出）
            if loop_count % 20 == 1:  # 每20次循环显示一次，避免刷屏
                print(f"🔍 正在寻找目标图片... (循环次数: {loop_count}, 已点击: {click_count})")
            time.sleep(0.5)  # 没找到时短暂休息

except py.FailSafeException:
    print("\n🛑 检测到鼠标移动到左上角，程序已紧急停止")
except KeyboardInterrupt:
    print("\n🛑 检测到 Ctrl+C，程序已停止")
except Exception as e:
    print(f"\n❌ 程序出错: {e}")
    import traceback

    traceback.print_exc()  # 打印详细错误信息，方便调试
finally:
    print(f"🏁 程序已退出")
    print(f"📊 统计信息: 共循环 {loop_count} 次，点击 {click_count} 次")