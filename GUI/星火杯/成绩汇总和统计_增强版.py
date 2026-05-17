import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np

# 导入模块
from data_manager import DataManager, all_data, subjects, exams, current_exam
from visualization import VisualizationManager
from student_image import StudentImageManager

# 创建主窗口
root = tk.Tk()
root.title('成绩汇总和统计系统')
root.geometry('1000x700+100+100')

# 创建学生图片管理器
image_manager = StudentImageManager()

# ============ 查询组件 ============
search_frame = tk.Frame(root, bg='#f0f0f0', pady=10)
search_frame.pack(fill=tk.X, side=tk.TOP, padx=10, pady=10)

# 第一行：搜索功能
search_row = tk.Frame(search_frame, bg='#f0f0f0')
search_row.pack(fill=tk.X, side=tk.TOP)

# 搜索框
search_var = tk.StringVar()
search_entry = tk.Entry(search_row, textvariable=search_var, width=40, font=('宋体', 11), relief='flat', bg='white', bd=1)
search_entry.pack(side=tk.LEFT, padx=5)

# 保存原始数据
original_data = []

# 辅助函数
def reset_search():
    """重置搜索，恢复原始数据"""
    global original_data
    if original_data:
        listbox.delete(0, tk.END)
        for item in original_data:
            listbox.insert(tk.END, item)
        original_data = []

def search_data(keyword):
    global original_data
    # 如果是第一次搜索，保存原始数据
    if not original_data:
        original_data = list(listbox.get(0, tk.END))
    
    # 过滤数据
    filtered_items = []
    selected_exam = exam_var.get()
    selected_class = filter_var.get()
    
    # 从原始数据中过滤
    data_to_filter = original_data if original_data else list(listbox.get(0, tk.END))
    for item in data_to_filter:
        parts = item.split(',')
        # 检查关键词匹配
        if keyword.lower() in item.lower():
            # 检查考试类型过滤
            if selected_exam != "全部考试":
                if len(parts) > 3 and parts[3] != selected_exam:
                    continue
            # 检查班级过滤
            if selected_class != "全部班级":
                if len(parts) > 2 and parts[2] != selected_class:
                    continue
            filtered_items.append(item)
    
    # 显示过滤结果
    listbox.delete(0, tk.END)
    for item in filtered_items:
        listbox.insert(tk.END, item)
    
    # 隐藏搜索建议
    search_suggestions.pack_forget()

# 搜索按钮
search_btn = tk.Button(search_row, text="搜索", command=lambda: search_data(search_var.get()), width=8, font=('宋体', 11), bg='#3498db', fg='white', relief='flat')
search_btn.pack(side=tk.LEFT, padx=5)

# 重置搜索按钮
reset_btn = tk.Button(search_row, text="重置", command=reset_search, width=8, font=('宋体', 11), bg='#95a5a6', fg='white', relief='flat')
reset_btn.pack(side=tk.LEFT, padx=5)

# 搜索建议列表
search_suggestions = tk.Listbox(search_frame, width=40, height=5, font=('宋体', 10), relief='flat', bd=1)
search_suggestions.pack_forget()  # 初始隐藏

# 第二行：筛选和排序功能
filter_row = tk.Frame(search_frame, bg='#f0f0f0')
filter_row.pack(fill=tk.X, side=tk.TOP, pady=5)

# 考试类型选择
exam_var = tk.StringVar()
exam_var.set("全部考试")
tk.Label(filter_row, text="考试类型:", font=('宋体', 11), bg='#f0f0f0').pack(side=tk.LEFT, padx=5)
exam_option = tk.OptionMenu(filter_row, exam_var, "全部考试")
exam_option.config(font=('宋体', 11), bg='white', relief='flat', width=10)
exam_option.pack(side=tk.LEFT, padx=5)

# 筛选下拉框
filter_var = tk.StringVar()
filter_var.set("全部班级")
tk.Label(filter_row, text="班级:", font=('宋体', 11), bg='#f0f0f0').pack(side=tk.LEFT, padx=5)
filter_option = tk.OptionMenu(filter_row, filter_var, "全部班级", "高一(1)班", "高一(2)班", "高一(3)班")
filter_option.config(font=('宋体', 11), bg='white', relief='flat', width=10)
filter_option.pack(side=tk.LEFT, padx=5)

# 排序下拉框
sort_var = tk.StringVar()
sort_var.set("默认排序")
tk.Label(filter_row, text="排序:", font=('宋体', 11), bg='#f0f0f0').pack(side=tk.LEFT, padx=5)
sort_option = tk.OptionMenu(filter_row, sort_var, "默认排序", "按姓名排序", "按学号排序", "按班级排序", "按考试类型排序", "按平均分排序")
sort_option.config(font=('宋体', 11), bg='white', relief='flat', width=12)
sort_option.pack(side=tk.LEFT, padx=5)

# 排序方向按钮
sort_order = tk.BooleanVar(value=False)  # False: 升序, True: 降序
sort_order_btn = tk.Button(filter_row, text="↑", command=lambda: toggle_sort_order(), width=3, font=('宋体', 11), bg='#e74c3c', fg='white', relief='flat')
sort_order_btn.pack(side=tk.LEFT, padx=5)

# 排序状态指示
sort_status = tk.Label(filter_row, text="", font=('宋体', 10), fg='#666', bg='#f0f0f0')
sort_status.pack(side=tk.LEFT, padx=5)

# 创建标签页
notebook = ttk.Notebook(root)
notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# ============ 页面1: 数据录入 ============
frame_input = tk.Frame(notebook)
notebook.add(frame_input, text='数据录入')

# 数据录入界面
tk.Label(frame_input, text='成绩汇总和统计系统', font=('黑体', 20, 'bold'), fg='#2c3e50').pack(pady=20)

input_frame = tk.Frame(frame_input)
input_frame.pack(pady=10)

tk.Label(input_frame, text='姓名:', font=('宋体', 12)).grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(input_frame, width=15, font=('宋体', 12))
entry_name.grid(row=0, column=1, padx=5, pady=5)

tk.Label(input_frame, text='学号:', font=('宋体', 12)).grid(row=0, column=2, padx=5, pady=5)
entry_xuehao = tk.Entry(input_frame, width=15, font=('宋体', 12))
entry_xuehao.grid(row=0, column=3, padx=5, pady=5)

tk.Label(input_frame, text='班级:', font=('宋体', 12)).grid(row=0, column=4, padx=5, pady=5)
entry_banji = tk.Entry(input_frame, width=15, font=('宋体', 12))
entry_banji.grid(row=0, column=5, padx=5, pady=5)

# 学科输入
subject_frame = tk.LabelFrame(frame_input, text="学科成绩（可选）", font=('宋体', 11))
subject_frame.pack(pady=10, padx=20, fill=tk.X)

subject_entries = {}
def update_subject_entries():
    for widget in subject_frame.winfo_children():
        widget.destroy()
    subject_entries.clear()
    
    for i, subject in enumerate(subjects):
        row = i // 3
        col = (i % 3) * 2
        tk.Label(subject_frame, text=f'{subject}:', font=('宋体', 10)).grid(row=row, column=col, padx=5, pady=5, sticky='e')
        entry = tk.Entry(subject_frame, width=10, font=('宋体', 10))
        entry.grid(row=row, column=col+1, padx=5, pady=5, sticky='w')
        subject_entries[subject] = entry

update_subject_entries()

# 辅助函数
def add_data():
    name = entry_name.get()
    xuehao = entry_xuehao.get()
    banji = entry_banji.get()
    
    if not name.strip() and not xuehao.strip():
        messagebox.showerror('错误', "姓名和学号至少填写一项")
        return
    
    # 构建数据行
    row_data = [name, xuehao, banji, current_exam]
    for subject in subjects:
        row_data.append("")
    
    data_str = ",".join(row_data)
    listbox.insert(tk.END, data_str)
    all_data.append(row_data)
    
    entry_name.delete(0, tk.END)
    entry_xuehao.delete(0, tk.END)
    entry_banji.delete(0, tk.END)

def remove_data():
    selected_indices = list(listbox.curselection())
    if not selected_indices:
        messagebox.showerror("错误", "请选择要删除的项")
        return
    for index in reversed(selected_indices):
        listbox.delete(index)
        if index < len(all_data):
            all_data.pop(index)

# 数据列表
listbox = tk.Listbox(frame_input, width=100, height=15, font=('宋体', 10))
listbox.pack(pady=10, padx=20)

button_frame = tk.Frame(frame_input)
button_frame.pack(pady=10)

tk.Button(button_frame, text="添 加", command=add_data, width=12, font=('宋体', 11), bg='#3498db', fg='white', relief='flat').pack(side=tk.LEFT, padx=8)
tk.Button(button_frame, text="删 除", command=remove_data, width=12, font=('宋体', 11), bg='#e74c3c', fg='white', relief='flat').pack(side=tk.LEFT, padx=8)
tk.Button(button_frame, text="导出到Excel", command=lambda: DataManager.export_data(listbox), width=12, font=('宋体', 11), bg='#27ae60', fg='white', relief='flat').pack(side=tk.LEFT, padx=8)

# 辅助函数
def toggle_sort_order():
    sort_order.set(not sort_order.get())
    sort_order_btn.config(text="↓" if sort_order.get() else "↑")
    update_sort_status()
    sort_data()

def update_sort_status():
    sort_type = sort_var.get()
    order = "降序" if sort_order.get() else "升序"
    if sort_type != "默认排序":
        sort_status.config(text=f"当前排序: {sort_type.split('按')[1].split('排序')[0]} {order}")
    else:
        sort_status.config(text="")

def show_search_suggestions(event):
    keyword = search_var.get().lower()
    if not keyword:
        search_suggestions.pack_forget()
        return
    
    # 生成搜索建议
    suggestions = []
    for item in listbox.get(0, tk.END):
        parts = item.split(',')
        name = parts[0] if len(parts) > 0 else ""
        xuehao = parts[1] if len(parts) > 1 else ""
        banji = parts[2] if len(parts) > 2 else ""
        
        if keyword in name.lower() or keyword in xuehao.lower() or keyword in banji.lower():
            if name and name not in suggestions:
                suggestions.append(f"姓名: {name}")
            if xuehao and xuehao not in suggestions:
                suggestions.append(f"学号: {xuehao}")
            if banji and banji not in suggestions:
                suggestions.append(f"班级: {banji}")
    
    # 显示建议
    search_suggestions.delete(0, tk.END)
    for suggestion in suggestions[:10]:  # 最多显示10个建议
        search_suggestions.insert(tk.END, suggestion)
    
    if suggestions:
        # 定位搜索建议列表
        try:
            # 尝试获取搜索框的位置和大小
            geometry = search_entry.winfo_geometry()
            parts = geometry.split('+')
            if len(parts) >= 3:
                # 获取位置信息
                x = int(parts[1])
                y = int(parts[2]) + search_entry.winfo_height() + 5
                # 设置搜索建议列表的位置和大小
                search_suggestions.place(x=x, y=y, width=search_entry.winfo_width())
        except:
            # 如果获取位置失败，使用默认方式显示
            pass
        search_suggestions.pack(side=tk.LEFT, padx=5, after=search_entry)
    else:
        search_suggestions.pack_forget()

def select_suggestion(event):
    selected = search_suggestions.curselection()
    if selected:
        suggestion = search_suggestions.get(selected[0])
        # 提取关键词
        if suggestion.startswith("姓名:"):
            keyword = suggestion.split(": ")[1]
        elif suggestion.startswith("学号:"):
            keyword = suggestion.split(": ")[1]
        elif suggestion.startswith("班级:"):
            keyword = suggestion.split(": ")[1]
        else:
            keyword = suggestion
        
        search_var.set(keyword)
        search_data(keyword)

def sort_data():
    # 获取当前数据
    items = list(listbox.get(0, tk.END))  # 转换为列表
    if not items:
        return
    
    sort_type = sort_var.get()
    reverse = sort_order.get()
    
    # 排序逻辑
    def get_sort_key(item):
        parts = item.split(',')
        if sort_type == "按姓名排序":
            return parts[0] if len(parts) > 0 else ""
        elif sort_type == "按学号排序":
            return parts[1] if len(parts) > 1 else ""
        elif sort_type == "按班级排序":
            return parts[2] if len(parts) > 2 else ""
        elif sort_type == "按考试类型排序":
            return parts[3] if len(parts) > 3 else ""
        elif sort_type == "按平均分排序":
            scores = []
            for i in range(len(subjects)):
                if i + 4 < len(parts):
                    try:
                        scores.append(float(parts[i + 4]))
                    except:
                        pass
            return sum(scores) / len(scores) if scores else 0
        else:
            return item
    
    # 排序
    items.sort(key=get_sort_key, reverse=reverse)
    
    # 更新列表
    listbox.delete(0, tk.END)
    for item in items:
        listbox.insert(tk.END, item)

# 排序按钮
sort_btn = tk.Button(filter_row, text="排序", command=sort_data, width=6, font=('宋体', 11), bg='#27ae60', fg='white', relief='flat')
sort_btn.pack(side=tk.LEFT, padx=5, after=sort_order_btn)

# 绑定事件
search_entry.bind('<KeyRelease>', show_search_suggestions)
search_suggestions.bind('<Double-Button-1>', select_suggestion)

# ============ 页面2: 纵向比较（班级对比） ============
frame_vertical = tk.Frame(notebook)
notebook.add(frame_vertical, text='纵向比较')

# 纵向比较排序选项
vertical_sort_var = tk.StringVar()
vertical_sort_var.set("按班级名称")
vertical_sort_order = tk.BooleanVar(value=False)  # False: 升序, True: 降序

# 纵向比较图表选项
vertical_chart_var = tk.StringVar()
vertical_chart_var.set("柱状图")

# 切换纵向比较排序方向
def toggle_vertical_sort_order():
    vertical_sort_order.set(not vertical_sort_order.get())
    sort_order_btn.config(text="↓" if vertical_sort_order.get() else "↑")
    calculate_class_stats()

# 显示纵向比较图表
def show_vertical_chart():
    # 获取优化后的数据
    data = DataManager.get_optimized_data(listbox)
    # 调用可视化模块
    VisualizationManager.show_vertical_chart(data, vertical_chart_var.get(), vertical_fig, vertical_canvas, vertical_sort_var, vertical_sort_order)

def calculate_class_stats():
    # 调用数据管理模块计算班级统计
    class_stats, sorted_classes = DataManager.calculate_class_stats(listbox, subjects, vertical_sort_var.get(), vertical_sort_order.get())
    
    if class_stats is None:
        messagebox.showwarning("警告", "没有足够的数据进行分析")
        return
    
    # 生成统计文本
    stats_text = "=" * 60 + "\n"
    stats_text += "班级成绩统计（纵向比较）\n"
    stats_text += "=" * 60 + "\n\n"
    
    for banji in sorted_classes:
        stats_text += f"\n【{banji}】\n"
        stats_text += "-" * 40 + "\n"
        
        for subject in subjects:
            if subject not in class_stats[banji]:
                continue
            
            stats = class_stats[banji][subject]
            stats_text += f"\n{subject}:\n"
            stats_text += f"  平均分: {stats['平均分']:.2f}\n"
            stats_text += f"  最高分: {stats['最高分']:.2f}\n"
            stats_text += f"  最低分: {stats['最低分']:.2f}\n"
            stats_text += f"  标准差: {stats['标准差']:.2f}\n"
            stats_text += f"  及格率: {stats['及格率']:.1f}%\n"
    
    text_vertical.delete(1.0, tk.END)
    text_vertical.insert(1.0, stats_text)

# 纵向比较控制框架
vertical_control_frame = tk.Frame(frame_vertical)
vertical_control_frame.pack(pady=10)

# 排序选择
tk.Label(vertical_control_frame, text="排序方式:", font=('宋体', 11)).pack(side=tk.LEFT, padx=5)
sort_option = tk.OptionMenu(vertical_control_frame, vertical_sort_var, "按班级名称", "按平均分", "按及格率")
sort_option.config(font=('宋体', 11), width=10)
sort_option.pack(side=tk.LEFT, padx=5)

# 排序方向
sort_order_btn = tk.Button(vertical_control_frame, text="↑", command=lambda: toggle_vertical_sort_order(), width=3, font=('宋体', 11), bg='#e74c3c', fg='white', relief='flat')
sort_order_btn.pack(side=tk.LEFT, padx=5)

# 计算按钮
tk.Button(vertical_control_frame, text="计算班级统计", command=calculate_class_stats, width=15, font=('宋体', 12), bg='#3498db', fg='white').pack(side=tk.LEFT, padx=10)

# 图表类型选择
tk.Label(vertical_control_frame, text="图表类型:", font=('宋体', 11)).pack(side=tk.LEFT, padx=5)
vertical_chart_var = tk.StringVar()
vertical_chart_var.set("柱状图")
chart_option = tk.OptionMenu(vertical_control_frame, vertical_chart_var, "柱状图", "折线图", "雷达图")
chart_option.config(font=('宋体', 11), width=10)
chart_option.pack(side=tk.LEFT, padx=5)

# 显示图表按钮
tk.Button(vertical_control_frame, text="显示图表", command=show_vertical_chart, width=10, font=('宋体', 11), bg='#27ae60', fg='white').pack(side=tk.LEFT, padx=5)

# 文本统计结果
text_vertical = tk.Text(frame_vertical, width=80, height=15, font=('宋体', 11))
text_vertical.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# 图表显示区域
vertical_chart_frame = tk.Frame(frame_vertical)
vertical_chart_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# 图表画布
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

vertical_fig = Figure(figsize=(8, 4), dpi=100)
vertical_canvas = FigureCanvasTkAgg(vertical_fig, master=vertical_chart_frame)
vertical_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# ============ 页面3: 横向比较（个人变化） ============
frame_horizontal = tk.Frame(notebook)
notebook.add(frame_horizontal, text='横向比较')

def analyze_person():
    name_to_find = entry_search.get().strip()
    if not name_to_find:
        messagebox.showwarning("警告", "请输入要查询的学生姓名或学号")
        return
    
    # 查找该学生的所有记录
    student_records = []
    for item in listbox.get(0, tk.END):
        parts = item.split(',')
        if len(parts) < 4:
            continue
        name, xuehao = parts[0], parts[1]
        if name_to_find in name or name_to_find in xuehao:
            scores = []
            for i in range(len(subjects)):
                if i + 4 < len(parts):
                    try:
                        scores.append(float(parts[i + 4]))
                    except:
                        scores.append(None)
            student_records.append(scores)
    
    if not student_records:
        messagebox.showwarning("警告", f"未找到学生: {name_to_find}")
        return
    
    # 统计分析
    result_text = f"学生: {name_to_find} 的成绩分析\n"
    result_text += "=" * 50 + "\n\n"
    
    for i, subject in enumerate(subjects):
        subject_scores = [r[i] for r in student_records if i < len(r) and r[i] is not None]
        
        if not subject_scores:
            continue
        
        result_text += f"【{subject}】\n"
        
        if len(subject_scores) > 1:
            change = subject_scores[-1] - subject_scores[0]
            change_pct = (change / subject_scores[0] * 100) if subject_scores[0] != 0 else 0
            trend = "↑上升" if change > 0 else ("↓下降" if change < 0 else "→持平")
            result_text += f"  成绩趋势: {trend} ({change:+.2f}, {change_pct:+.1f}%)\n"
            result_text += f"  成绩变化: {' → '.join(map(str, subject_scores))}\n"
        else:
            result_text += f"  成绩: {subject_scores[0]:.2f}\n"
        
        result_text += f"  平均分: {np.mean(subject_scores):.2f}\n"
        result_text += f"  最高分: {np.max(subject_scores):.2f}\n"
        result_text += f"  最低分: {np.min(subject_scores):.2f}\n"
        result_text += "\n"
    
    text_horizontal.delete(1.0, tk.END)
    text_horizontal.insert(1.0, result_text)

search_frame = tk.Frame(frame_horizontal)
search_frame.pack(pady=10)

tk.Label(search_frame, text="学生姓名/学号:", font=('宋体', 12)).pack(side=tk.LEFT, padx=5)
entry_search = tk.Entry(search_frame, width=20, font=('宋体', 12))
entry_search.pack(side=tk.LEFT, padx=5)
tk.Button(search_frame, text="查询", command=analyze_person, width=10, font=('宋体', 11), bg='#3498db', fg='white').pack(side=tk.LEFT, padx=5)
tk.Button(search_frame, text="查看雷达图", command=lambda: VisualizationManager.show_student_radar(root, entry_search.get(), listbox, subjects), width=12, font=('宋体', 11), bg='#9b59b6', fg='white').pack(side=tk.LEFT, padx=5)
tk.Button(search_frame, text="查看折线图", command=lambda: VisualizationManager.show_student_line(root, entry_search.get(), listbox, subjects), width=12, font=('宋体', 11), bg='#f39c12', fg='white').pack(side=tk.LEFT, padx=5)
tk.Button(search_frame, text="查看图片", command=lambda: show_student_image(), width=10, font=('宋体', 11), bg='#27ae60', fg='white').pack(side=tk.LEFT, padx=5)

text_horizontal = tk.Text(frame_horizontal, width=80, height=25, font=('宋体', 11))
text_horizontal.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# ============ 页面4: 可视化 ============
frame_viz = tk.Frame(notebook)
notebook.add(frame_viz, text='可视化')

# 全局变量用于存储可视化选项
viz_subject = tk.StringVar()
viz_stat = tk.StringVar()
viz_class = tk.StringVar()

# 初始化可视化选项
def init_viz_options():
    global viz_subject, viz_stat, viz_class
    if subjects:
        viz_subject.set(subjects[0])
    viz_stat.set("平均分")
    # 获取所有班级
    classes = set()
    for item in listbox.get(0, tk.END):
        parts = item.split(',')
        if len(parts) > 2:
            banji = parts[2] if parts[2] else "未分组"
            classes.add(banji)
    if classes:
        viz_class.set(list(classes)[0])

# 初始化可视化选项
init_viz_options()

# 显示班级对比图表
def show_class_comparison():
    VisualizationManager.show_class_comparison(listbox, subjects, viz_subject.get(), viz_stat.get(), fig, canvas)

# 显示学科雷达图
def show_subject_radar():
    VisualizationManager.show_subject_radar(listbox, subjects, viz_class.get(), fig, canvas)

# 显示学生图片
def show_student_image():
    student_name = entry_search.get().strip()
    if not student_name:
        messagebox.showwarning("警告", "请输入学生姓名或学号")
        return
    
    # 查找学生ID
    student_id = ""
    for item in listbox.get(0, tk.END):
        parts = item.split(',')
        if len(parts) < 2:
            continue
        name, xuehao = parts[0], parts[1]
        if student_name in name or student_name in xuehao:
            student_id = xuehao if xuehao else name
            break
    
    if not student_id:
        messagebox.showwarning("警告", f"未找到学生: {student_name}")
        return
    
    # 调用图片管理器显示图片
    image_manager.show_student_image(root, student_name, student_id)

import matplotlib.pyplot as plt

viz_control_frame = tk.Frame(frame_viz)
viz_control_frame.pack(pady=10)

# 第一行：班级对比控制
tk.Label(viz_control_frame, text="班级对比:", font=('宋体', 11)).pack(side=tk.LEFT, padx=5)

# 学科选择
tk.Label(viz_control_frame, text="学科:", font=('宋体', 11)).pack(side=tk.LEFT, padx=5)
# 全局变量
global subject_option
if subjects:
    subject_option = tk.OptionMenu(viz_control_frame, viz_subject, *subjects)
    subject_option.config(font=('宋体', 11), width=10)
    subject_option.pack(side=tk.LEFT, padx=5)
else:
    # 如果没有学科，创建一个默认的OptionMenu
    subject_option = tk.OptionMenu(viz_control_frame, viz_subject, "无学科")
    subject_option.config(font=('宋体', 11), width=10)
    subject_option.pack(side=tk.LEFT, padx=5)

def update_subject_options():
    """更新学科选择下拉框"""
    global subject_option
    if 'subject_option' in globals():
        menu = subject_option['menu']
        menu.delete(0, 'end')
        if subjects:
            for subject in subjects:
                menu.add_command(label=subject, command=lambda value=subject: viz_subject.set(value))
            viz_subject.set(subjects[0])
        else:
            menu.add_command(label="无学科", command=lambda value="无学科": viz_subject.set(value))
            viz_subject.set("无学科")

# 统计指标选择
tk.Label(viz_control_frame, text="统计指标:", font=('宋体', 11)).pack(side=tk.LEFT, padx=5)
stat_option = tk.OptionMenu(viz_control_frame, viz_stat, "平均分", "最高分", "最低分", "标准差", "及格率")
stat_option.config(font=('宋体', 11), width=10)
stat_option.pack(side=tk.LEFT, padx=5)

# 班级对比按钮
tk.Button(viz_control_frame, text="班级对比柱状图", command=lambda: VisualizationManager.show_class_comparison(listbox, subjects, viz_subject.get(), viz_stat.get(), fig, canvas), width=15, font=('宋体', 11), bg='#3498db', fg='white').pack(side=tk.LEFT, padx=10)

# 第二行：雷达图控制
viz_control_frame2 = tk.Frame(frame_viz)
viz_control_frame2.pack(pady=10)

# 班级选择
tk.Label(viz_control_frame2, text="雷达图班级:", font=('宋体', 11)).pack(side=tk.LEFT, padx=5)
# 全局变量
global class_option
# 动态获取班级列表
classes = set()
for item in listbox.get(0, tk.END):
    parts = item.split(',')
    if len(parts) > 2:
        banji = parts[2] if parts[2] else "未分组"
        classes.add(banji)
if not classes:
    classes.add("未分组")
class_option = tk.OptionMenu(viz_control_frame2, viz_class, *classes)
class_option.config(font=('宋体', 11), width=15)
class_option.pack(side=tk.LEFT, padx=5)

def update_class_options():
    """更新班级选择下拉框"""
    global class_option
    if 'class_option' in globals():
        menu = class_option['menu']
        menu.delete(0, 'end')
        # 动态获取班级列表
        classes = set()
        for item in listbox.get(0, tk.END):
            parts = item.split(',')
            if len(parts) > 2:
                banji = parts[2] if parts[2] else "未分组"
                classes.add(banji)
        if not classes:
            classes.add("未分组")
        for banji in sorted(classes):
            menu.add_command(label=banji, command=lambda value=banji: viz_class.set(value))
        if classes:
            viz_class.set(list(classes)[0])

# 学科雷达图按钮
tk.Button(viz_control_frame2, text="学科雷达图", command=lambda: VisualizationManager.show_subject_radar(listbox, subjects, viz_class.get(), fig, canvas), width=15, font=('宋体', 11), bg='#9b59b6', fg='white').pack(side=tk.LEFT, padx=10)

fig = Figure(figsize=(8, 6), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=frame_viz)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

# ============ 顶部菜单 ============
menubar = tk.Menu(root)
root.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="文件", menu=file_menu)
file_menu.add_command(label="导入", command=lambda: [DataManager.import_data(listbox, update_subject_entries, update_exam_options), update_subject_options(), update_class_options()])
file_menu.add_separator()
file_menu.add_command(label="退出", command=root.quit)

# 学科管理菜单
subject_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="学科管理", menu=subject_menu)

def add_subject():
    dialog = tk.Toplevel(root)
    dialog.title("添加学科")
    dialog.geometry("300x150")
    dialog.transient(root)
    dialog.grab_set()
    
    tk.Label(dialog, text="请输入学科名称:").pack(pady=20)
    entry_subject = tk.Entry(dialog, width=30)
    entry_subject.pack(pady=10)
    
    def confirm():
        new_subject = entry_subject.get().strip()
        if new_subject and new_subject not in subjects:
            subjects.append(new_subject)
            update_subject_entries()
            dialog.destroy()
        else:
            messagebox.showwarning("警告", "学科已存在或名称无效")
    
    tk.Button(dialog, text="确定", command=confirm, width=10).pack(pady=10)

subject_menu.add_command(label="添加学科", command=add_subject)
subject_menu.add_command(label="查看学科列表", command=lambda: messagebox.showinfo("学科列表", ",\n".join(subjects) if subjects else "暂无学科"))

# 考试管理菜单
exam_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="考试管理", menu=exam_menu)

def add_exam():
    dialog = tk.Toplevel(root)
    dialog.title("添加考试类型")
    dialog.geometry("300x150")
    dialog.transient(root)
    dialog.grab_set()
    
    tk.Label(dialog, text="请输入考试类型名称:").pack(pady=20)
    entry_exam = tk.Entry(dialog, width=30)
    entry_exam.pack(pady=10)
    
    def confirm():
        new_exam = entry_exam.get().strip()
        if new_exam and new_exam not in exams:
            exams.append(new_exam)
            update_exam_options()
            dialog.destroy()
        else:
            messagebox.showwarning("警告", "考试类型已存在或名称无效")
    
    tk.Button(dialog, text="确定", command=confirm, width=10).pack(pady=10)

def update_exam_options():
    # 更新考试选择下拉框
    if 'exam_var' in globals():
        menu = exam_option['menu']
        menu.delete(0, 'end')
        for exam in ['全部考试'] + exams:
            menu.add_command(label=exam, command=lambda value=exam: exam_var.set(value))

exam_menu.add_command(label="添加考试类型", command=add_exam)
exam_menu.add_command(label="查看考试列表", command=lambda: messagebox.showinfo("考试列表", ",\n".join(exams) if exams else "暂无考试"))

# 学生图片管理菜单
image_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="学生图片", menu=image_menu)
image_menu.add_command(label="批量导入图片", command=lambda: image_manager.batch_import_images(root))

# 启动主循环
root.mainloop()


