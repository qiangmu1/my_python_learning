import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
import os

class StudentImageManager:
    def __init__(self):
        # 存储学生图片路径的字典，格式：{student_id: image_path}
        self.student_images = {}
        # 默认图片目录
        self.image_dir = os.path.join(os.path.dirname(__file__), 'student_images')
        if not os.path.exists(self.image_dir):
            os.makedirs(self.image_dir)
    
    def add_student_image(self, student_id, image_path):
        """添加学生图片"""
        try:
            # 复制图片到学生图片目录
            if os.path.exists(image_path):
                # 生成新的文件名
                ext = os.path.splitext(image_path)[1]
                new_filename = f"{student_id}{ext}"
                new_path = os.path.join(self.image_dir, new_filename)
                
                # 复制文件
                import shutil
                shutil.copy(image_path, new_path)
                
                # 更新字典
                self.student_images[student_id] = new_path
                return True
            return False
        except Exception as e:
            print(f"添加学生图片失败: {e}")
            return False
    
    def get_student_image(self, student_id):
        """获取学生图片路径"""
        # 先检查字典中是否有
        if student_id in self.student_images:
            return self.student_images[student_id]
        
        # 检查默认目录中是否有对应文件
        for ext in ['.jpg', '.jpeg', '.png', '.gif']:
            image_path = os.path.join(self.image_dir, f"{student_id}{ext}")
            if os.path.exists(image_path):
                self.student_images[student_id] = image_path
                return image_path
        
        return None
    
    def show_student_image(self, root, student_name, student_id):
        """在单独窗口中显示学生图片"""
        # 获取图片路径
        image_path = self.get_student_image(student_id)
        
        # 创建新窗口
        image_window = tk.Toplevel(root)
        image_window.title(f'学生 {student_name} 图片')
        image_window.geometry('400x500')
        image_window.transient(root)
        
        if image_path and os.path.exists(image_path):
            try:
                # 打开并调整图片大小
                image = Image.open(image_path)
                # 调整图片大小以适应窗口
                image = image.resize((350, 400), Image.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                
                # 显示图片
                label = tk.Label(image_window, image=photo)
                label.image = photo  # 保持引用，防止被垃圾回收
                label.pack(pady=20)
                
                # 添加图片信息
                tk.Label(image_window, text=f"学生: {student_name}", font=('宋体', 12)).pack(pady=5)
                tk.Label(image_window, text=f"图片路径: {image_path}", font=('宋体', 10), fg='#666').pack(pady=5)
                
            except Exception as e:
                tk.Label(image_window, text=f"图片加载失败: {e}", font=('宋体', 12), fg='red').pack(pady=20)
        else:
            # 显示默认信息
            tk.Label(image_window, text=f"学生 {student_name} 暂无图片", font=('宋体', 12)).pack(pady=20)
            tk.Label(image_window, text="请点击下方按钮添加图片", font=('宋体', 10), fg='#666').pack(pady=5)
            
            # 添加图片按钮
            def add_image():
                file_path = filedialog.askopenfilename(
                    title="选择学生图片",
                    filetypes=[('图片文件', '*.jpg *.jpeg *.png *.gif'), ('所有文件', '*.*')]
                )
                if file_path:
                    if self.add_student_image(student_id, file_path):
                        messagebox.showinfo("成功", "图片添加成功！")
                        # 刷新窗口
                        image_window.destroy()
                        self.show_student_image(root, student_name, student_id)
                    else:
                        messagebox.showerror("错误", "图片添加失败！")
            
            tk.Button(image_window, text="添加图片", command=add_image, width=10, font=('宋体', 11), bg='#3498db', fg='white').pack(pady=20)
    
    def batch_import_images(self, root):
        """批量导入学生图片"""
        # 选择图片文件夹
        folder_path = filedialog.askdirectory(title="选择学生图片文件夹")
        if not folder_path:
            return
        
        # 遍历文件夹中的图片
        imported_count = 0
        for filename in os.listdir(folder_path):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                # 从文件名中提取学生ID（假设文件名格式为 "学生ID.扩展名"）
                student_id = os.path.splitext(filename)[0]
                image_path = os.path.join(folder_path, filename)
                if self.add_student_image(student_id, image_path):
                    imported_count += 1
        
        messagebox.showinfo("成功", f"成功导入 {imported_count} 张学生图片！")
