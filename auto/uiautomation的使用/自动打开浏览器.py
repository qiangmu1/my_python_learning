import uiautomation as auto
import time

import subprocess
def main():
    # 1. 启动浏览器 (这里以 Edge 为例，也可以手动打开后让代码接管)
    # 如果浏览器已经打开，可以跳过这一步，直接找窗口
    print("正在启动 Edge 浏览器...")
    subprocess.Popen("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")
    time.sleep(2)  # 等待浏览器启动

    # 2. 获取浏览器窗口
    # 注意：Name 可能需要根据你的实际窗口标题调整，比如 "新标签页 - Microsoft Edge"
    # useRegex=True 表示支持模糊匹配
    browser = auto.WindowControl(Name="Microsoft Edge", ClassName="Chrome_WidgetWin_1", searchDepth=1)

    if not browser.Exists(maxSearchSeconds=5):
        print("未找到浏览器窗口！")
        return

    browser.SetFocus()  # 让窗口获得焦点
    print(f"已找到窗口：{browser.Name}")

    # 3. 在地址栏输入 B 站网址
    # 技巧：通常地址栏的 AutomationId 是 "addressBarRoot" 或者 Name 是 "地址和搜索栏"
    # 如果不确定，用 Inspect.exe 抓一下
    address_bar = browser.EditControl(Name="地址和搜索栏", searchDepth=10)  # 深度大一点以防嵌套

    if address_bar.Exists():
        address_bar.SetValue("https://www.bilibili.com")  # 输入网址
        address_bar.SendKeys("{Enter}")  # 模拟按回车键
        print("正在跳转 B 站...")
        time.sleep(3)  # 等待网页加载
    else:
        print("未找到地址栏，尝试使用全局快捷键 Ctrl+L")
        browser.SendKeys("{Ctrl}l")  # 选中地址栏
        time.sleep(0.5)
        browser.SendKeys("https://www.bilibili.com{Enter}")
        time.sleep(3)

    # 4. 搜索视频 (假设我们要搜 "Python 教程")
    # 同样，需要用 Inspect.exe 确认搜索框的 Name 或 ClassName
    # B 站首页搜索框通常是一个 Edit 控件
    search_box = browser.EditControl(Name="搜索", searchDepth=15)

    if search_box.Exists():
        search_box.SetValue("Python 自动化")
        search_box.SendKeys("{Enter}")
        time.sleep(3)

        # 5. 点击第一个搜索结果
        # 结果通常是一个 Hyperlink 或 Button，Name 是视频标题
        # 这里演示点击第一个包含 "Python" 字样的链接
        video_link = browser.HyperlinkControl(Name="Python*", searchDepth=15)

        if video_link.Exists():
            print(f"找到视频：{video_link.Name}")
            video_link.Click()  # 模拟点击
            time.sleep(2)

            # 6. 点击播放按钮 (如果需要)
            # 这里的 Name 必须是 Inspect.exe 里看到的真实名字，比如 "播放 (b)"
            play_btn = browser.ButtonControl(Name="播放*", searchDepth=20)
            if play_btn.Exists():
                play_btn.Click()
                print("视频已开始播放！")
            else:
                print("未找到播放按钮，可能视频自动播放了。")
        else:
            print("没找到视频链接。")
    else:
        print("没找到搜索框。")


if __name__ == "__main__":
    # 设置超时时间，防止查找太久卡死
    auto.SetGlobalSearchTimeout(10.0)
    main()