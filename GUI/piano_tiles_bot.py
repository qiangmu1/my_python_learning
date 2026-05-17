import uiautomator2 as u2
import time
import numpy as np


class PianoTilesBotOptimized:
    def __init__(self):
        # 连接设备
        self.d = u2.connect()
        self.width, self.height = self.d.window_size()
        
        # 游戏参数
        self.columns = 4
        self.column_width = self.width // self.columns
        self.column_centers = [(i * self.column_width + self.column_width // 2) 
                               for i in range(self.columns)]
        
        # 检测区域参数
        self.detect_top = self.height // 2
        self.scan_height = 120  # 减少扫描高度，提高速度
        
        # 预计算扫描区域（只扫描列中心的1/2宽度）
        self.scan_regions = []
        for center_x in self.column_centers:
            scan_width = self.column_width // 2
            left = max(0, center_x - scan_width // 2)
            right = min(self.width, center_x + scan_width // 2)
            self.scan_regions.append((left, right))
        
        # 点击冷却（减少冷却时间）
        self.last_click_time = [0] * self.columns
        self.click_cooldown = 0.03
        
        # 性能统计
        self.click_count = 0
        self.start_time = 0
        
        # 优化参数
        self.threshold = 40  # 降低阈值，提高检测灵敏度
        self.skip_pixels = 2  # 间隔采样像素，减少计算量

    def is_black_pixel(self, pixel):
        """快速判断是否为黑色像素"""
        return pixel[0] < self.threshold and pixel[1] < self.threshold and pixel[2] < self.threshold

    def detect_blocks(self, screenshot):
        """优化的黑色方块检测算法"""
        # 将截图转换为numpy数组，提高处理速度
        img_array = np.array(screenshot)
        
        for col_idx, (left, right) in enumerate(self.scan_regions):
            # 检查冷却
            if time.time() - self.last_click_time[col_idx] < self.click_cooldown:
                continue
            
            # 只扫描列的中心区域，并且间隔采样像素
            for y in range(self.detect_top, min(self.detect_top + self.scan_height, self.height), self.skip_pixels):
                for x in range(left, right, self.skip_pixels):
                    # 快速访问像素
                    pixel = img_array[y, x]
                    if self.is_black_pixel(pixel):
                        # 计算点击位置（向下偏移15像素，减少偏移量）
                        click_y = min(y + 15, self.height - 5)
                        return col_idx, self.column_centers[col_idx], click_y
        return None, None, None

    def auto_start_game(self):
        """自动开始游戏"""
        print("尝试自动开始游戏...")
        # 点击屏幕中央开始游戏
        self.d.click(self.width // 2, self.height // 2)
        time.sleep(1)

    def run(self):
        print(f"屏幕尺寸: {self.width}x{self.height}")
        print("3秒后开始...")
        time.sleep(3)
        
        # 自动开始游戏
        self.auto_start_game()
        
        # 初始化统计
        self.click_count = 0
        self.start_time = time.time()
        
        try:
            while True:
                # 截图（使用numpy数组提高速度）
                screenshot = self.d.screenshot()
                
                # 检测并点击
                col_idx, x, y = self.detect_blocks(screenshot)
                if col_idx is not None:
                    # 快速点击
                    self.d.click(x, y)
                    self.last_click_time[col_idx] = time.time()
                    self.click_count += 1
                    
                    # 显示速度
                    if self.click_count % 30 == 0:  # 更频繁地显示速度
                        elapsed = time.time() - self.start_time
                        print(f"点击: {self.click_count} 次, 速度: {self.click_count / elapsed:.1f}/秒")
                
                # 极短延迟，提高响应速度
                time.sleep(0.005)
                
        except KeyboardInterrupt:
            elapsed = time.time() - self.start_time
            print(f"\n停止 - 共点击 {self.click_count} 次, 平均 {self.click_count / elapsed:.1f} 次/秒")


if __name__ == "__main__":
    bot = PianoTilesBotOptimized()
    bot.run()