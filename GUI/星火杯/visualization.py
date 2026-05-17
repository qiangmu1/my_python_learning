import tkinter as tk
from tkinter import messagebox
import matplotlib
matplotlib.use('TkAgg')
# 设置中文字体
matplotlib.rcParams['font.family'] = ['SimHei', 'WenQuanYi Micro Hei', 'Heiti TC']
matplotlib.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import matplotlib.pyplot as plt

class VisualizationManager:
    @staticmethod
    def show_vertical_chart(data, chart_type, vertical_fig, vertical_canvas, vertical_sort_var, vertical_sort_order):
        """显示纵向比较图表"""
        if not data['classes']:
            messagebox.showwarning("警告", "没有足够的数据进行分析")
            return
        
        # 清空图表
        vertical_fig.clear()
        
        if chart_type == "柱状图":
            # 绘制班级平均分柱状图
            ax = vertical_fig.add_subplot(111)
            
            # 计算各班平均分
            class_avgs = {}
            for banji in data['classes']:
                total_score = 0
                count = 0
                for student_id in data['classes'][banji]['students']:
                    student = data['students'].get(student_id, {})
                    for exam in student.get('exams', {}):
                        for subject in student['exams'][exam]:
                            total_score += student['exams'][exam][subject]
                            count += 1
                if count > 0:
                    class_avgs[banji] = total_score / count
                else:
                    class_avgs[banji] = 0
            
            # 排序
            sort_by = vertical_sort_var.get()
            reverse = vertical_sort_order.get()
            
            def get_sort_key(banji):
                if sort_by == "按班级名称":
                    return banji
                elif sort_by == "按平均分":
                    return class_avgs.get(banji, 0)
                elif sort_by == "按及格率":
                    # 计算及格率
                    passing_count = 0
                    total_count = 0
                    for student_id in data['classes'][banji]['students']:
                        student = data['students'].get(student_id, {})
                        for exam in student.get('exams', {}):
                            for subject in student['exams'][exam]:
                                if student['exams'][exam][subject] >= 60:
                                    passing_count += 1
                                total_count += 1
                    return passing_count / total_count if total_count > 0 else 0
                else:
                    return banji
            
            sorted_classes = sorted(class_avgs.keys(), key=get_sort_key, reverse=reverse)
            sorted_avgs = [class_avgs[banji] for banji in sorted_classes]
            
            # 绘图
            colors = plt.cm.Set3(np.linspace(0, 1, len(sorted_classes)))
            bars = ax.bar(sorted_classes, sorted_avgs, color=colors)
            ax.set_xlabel('班级', fontsize=12)
            ax.set_ylabel('平均分', fontsize=12)
            ax.set_title('各班平均分对比', fontsize=14, fontweight='bold')
            ax.set_ylim(0, 100)
            
            # 添加数值标签
            for bar, avg in zip(bars, sorted_avgs):
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                        f'{avg:.1f}', ha='center', va='bottom', fontsize=10)
            
        elif chart_type == "折线图":
            # 绘制班级平均分折线图
            ax = vertical_fig.add_subplot(111)
            
            # 计算各班平均分
            class_avgs = {}
            for banji in data['classes']:
                total_score = 0
                count = 0
                for student_id in data['classes'][banji]['students']:
                    student = data['students'].get(student_id, {})
                    for exam in student.get('exams', {}):
                        for subject in student['exams'][exam]:
                            total_score += student['exams'][exam][subject]
                            count += 1
                if count > 0:
                    class_avgs[banji] = total_score / count
                else:
                    class_avgs[banji] = 0
            
            # 排序
            sort_by = vertical_sort_var.get()
            reverse = vertical_sort_order.get()
            
            def get_sort_key(banji):
                if sort_by == "按班级名称":
                    return banji
                elif sort_by == "按平均分":
                    return class_avgs.get(banji, 0)
                elif sort_by == "按及格率":
                    # 计算及格率
                    passing_count = 0
                    total_count = 0
                    for student_id in data['classes'][banji]['students']:
                        student = data['students'].get(student_id, {})
                        for exam in student.get('exams', {}):
                            for subject in student['exams'][exam]:
                                if student['exams'][exam][subject] >= 60:
                                    passing_count += 1
                                total_count += 1
                    return passing_count / total_count if total_count > 0 else 0
                else:
                    return banji
            
            sorted_classes = sorted(class_avgs.keys(), key=get_sort_key, reverse=reverse)
            sorted_avgs = [class_avgs[banji] for banji in sorted_classes]
            
            # 绘图
            ax.plot(sorted_classes, sorted_avgs, 'o-', linewidth=2, color='#3498db')
            ax.set_xlabel('班级', fontsize=12)
            ax.set_ylabel('平均分', fontsize=12)
            ax.set_title('各班平均分对比', fontsize=14, fontweight='bold')
            ax.set_ylim(0, 100)
            ax.grid(alpha=0.3)
            
            # 添加数值标签
            for i, avg in enumerate(sorted_avgs):
                ax.text(i, avg + 2, f'{avg:.1f}', ha='center', va='bottom', fontsize=10)
            
        elif chart_type == "雷达图":
            # 绘制班级各科平均分雷达图
            subjects = data['subjects']
            if not subjects:
                messagebox.showwarning("警告", "没有学科数据")
                return
            
            # 绘制雷达图
            ax = vertical_fig.add_subplot(111, polar=True)
            
            angles = np.linspace(0, 2 * np.pi, len(subjects), endpoint=False).tolist()
            angles += angles[:1]
            
            # 为每个班级绘制一条雷达图
            colors = plt.cm.Set3(np.linspace(0, 1, len(data['classes'])))
            for i, (banji, color) in enumerate(zip(data['classes'], colors)):
                subject_scores = {s: [] for s in subjects}
                for student_id in data['classes'][banji]['students']:
                    student = data['students'].get(student_id, {})
                    for exam in student.get('exams', {}):
                        for subject in student['exams'][exam]:
                            if subject in subjects:
                                subject_scores[subject].append(student['exams'][exam][subject])
                
                # 计算各科平均分
                avg_scores = [np.mean(subject_scores[s]) if subject_scores[s] else 0 for s in subjects]
                avg_scores += avg_scores[:1]
                
                ax.plot(angles, avg_scores, 'o-', linewidth=2, color=color, label=banji)
                ax.fill(angles, avg_scores, alpha=0.25, color=color)
            
            ax.set_xticks(angles[:-1])
            ax.set_xticklabels(subjects)
            ax.set_ylim(0, 100)
            ax.set_title('各班各科平均成绩雷达图', fontsize=14, fontweight='bold', pad=20)
            ax.legend(loc='upper right', bbox_to_anchor=(1.1, 1.1))
        
        # 更新画布
        vertical_canvas.draw()
    
    @staticmethod
    def show_class_comparison(listbox, subjects, selected_subject, selected_stat, fig, canvas):
        """显示班级对比图表"""
        # 收集数据
        class_data = {}
        for item in listbox.get(0, tk.END):
            parts = item.split(',')
            if len(parts) < 4:
                continue
            name, xuehao, banji = parts[0], parts[1], parts[2]
            if not banji:
                banji = "未分组"
            
            if banji not in class_data:
                class_data[banji] = {}
            
            # 收集各科成绩
            for i, subject in enumerate(subjects):
                if i + 4 < len(parts):
                    try:
                        score = float(parts[i + 4])
                        if subject not in class_data[banji]:
                            class_data[banji][subject] = []
                        class_data[banji][subject].append(score)
                    except:
                        pass
        
        if not class_data:
            messagebox.showwarning("警告", "没有足够的数据")
            return
        
        # 计算各班指定学科的指定统计指标
        banjis = sorted(class_data.keys())
        stat_values = []
        
        for banji in banjis:
            scores = class_data[banji].get(selected_subject, [])
            if not scores:
                stat_values.append(0)
            else:
                if selected_stat == "平均分":
                    stat_values.append(np.mean(scores))
                elif selected_stat == "最高分":
                    stat_values.append(np.max(scores))
                elif selected_stat == "最低分":
                    stat_values.append(np.min(scores))
                elif selected_stat == "标准差":
                    stat_values.append(np.std(scores))
                elif selected_stat == "及格率":
                    passing = len([s for s in scores if s >= 60]) / len(scores) * 100
                    stat_values.append(passing)
        
        # 绘图
        fig.clear()
        ax = fig.add_subplot(111)
        colors = plt.cm.Set3(np.linspace(0, 1, len(banjis)))
        bars = ax.bar(banjis, stat_values, color=colors)
        ax.set_xlabel('班级', fontsize=12)
        ax.set_ylabel(selected_stat, fontsize=12)
        ax.set_title(f'各班{selected_subject}{selected_stat}对比', fontsize=14, fontweight='bold')
        ax.set_ylim(0, 100 if selected_stat != "标准差" else 30)
        
        # 添加数值标签
        for bar, value in zip(bars, stat_values):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                    f'{value:.1f}', ha='center', va='bottom', fontsize=10)
        
        canvas.draw()
    
    @staticmethod
    def show_subject_radar(listbox, subjects, selected_class, fig, canvas):
        """显示学科雷达图"""
        # 计算该班级各科平均分
        subject_avgs = {s: [] for s in subjects}
        
        for item in listbox.get(0, tk.END):
            parts = item.split(',')
            if len(parts) < 4:
                continue
            banji = parts[2] if parts[2] else "未分组"
            if banji != selected_class:
                continue
            
            for i, subject in enumerate(subjects):
                if i + 4 < len(parts):
                    try:
                        subject_avgs[subject].append(float(parts[i + 4]))
                    except:
                        pass
        
        if not subject_avgs or not any(subject_avgs.values()):
            messagebox.showwarning("警告", "该班级没有足够的数据")
            return
        
        avg_scores = [np.mean(subject_avgs[s]) if subject_avgs[s] else 0 for s in subjects]
        
        fig.clear()
        ax = fig.add_subplot(111, polar=True)
        
        angles = np.linspace(0, 2 * np.pi, len(subjects), endpoint=False).tolist()
        angles += angles[:1]
        avg_scores += avg_scores[:1]
        
        ax.plot(angles, avg_scores, 'o-', linewidth=2, color='#3498db')
        ax.fill(angles, avg_scores, alpha=0.25, color='#3498db')
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(subjects)
        ax.set_ylim(0, 100)
        ax.set_title(f'{selected_class}各科平均成绩雷达图', fontsize=14, fontweight='bold', pad=20)
        
        canvas.draw()
    
    @staticmethod
    def show_student_radar(root, student_name, listbox, subjects):
        """显示学生个人成绩雷达图"""
        if not student_name.strip():
            messagebox.showwarning("警告", "请输入学生姓名或学号")
            return
        
        # 查找学生数据
        student_scores = []
        found = False
        
        for item in listbox.get(0, tk.END):
            parts = item.split(',')
            if len(parts) < 4:
                continue
            name, xuehao = parts[0], parts[1]
            if student_name in name or student_name in xuehao:
                # 提取各科成绩
                scores = []
                for i, subject in enumerate(subjects):
                    if i + 4 < len(parts):
                        try:
                            scores.append(float(parts[i + 4]))
                        except:
                            scores.append(0)
                    else:
                        scores.append(0)
                student_scores = scores
                found = True
                break
        
        if not found:
            messagebox.showwarning("警告", f"未找到学生: {student_name}")
            return
        
        # 创建新窗口显示雷达图
        radar_window = tk.Toplevel(root)
        radar_window.title(f'学生 {student_name} 个人成绩雷达图')
        radar_window.geometry('800x600')
        radar_window.transient(root)
        
        # 创建图表
        fig = Figure(figsize=(8, 6), dpi=100)
        ax = fig.add_subplot(111, polar=True)
        
        angles = np.linspace(0, 2 * np.pi, len(subjects), endpoint=False).tolist()
        angles += angles[:1]
        student_scores += student_scores[:1]
        
        ax.plot(angles, student_scores, 'o-', linewidth=2, color='#e74c3c')
        ax.fill(angles, student_scores, alpha=0.25, color='#e74c3c')
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(subjects)
        ax.set_ylim(0, 100)
        ax.set_title(f'学生 {student_name} 个人成绩雷达图', fontsize=14, fontweight='bold', pad=20)
        
        # 创建画布并显示
        canvas = FigureCanvasTkAgg(fig, master=radar_window)
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        canvas.draw()
    
    @staticmethod
    def show_student_line(root, student_name, listbox, subjects):
        """显示学生成绩变化折线图"""
        if not student_name.strip():
            messagebox.showwarning("警告", "请输入学生姓名或学号")
            return
        
        # 查找学生数据
        student_records = []
        found = False
        
        for item in listbox.get(0, tk.END):
            parts = item.split(',')
            if len(parts) < 4:
                continue
            name, xuehao, banji, exam = parts[0], parts[1], parts[2], parts[3]
            if student_name in name or student_name in xuehao:
                # 提取各科成绩
                scores = []
                for i, subject in enumerate(subjects):
                    if i + 4 < len(parts):
                        try:
                            scores.append(float(parts[i + 4]))
                        except:
                            scores.append(None)
                    else:
                        scores.append(None)
                student_records.append((exam, scores))
                found = True
        
        if not found:
            messagebox.showwarning("警告", f"未找到学生: {student_name}")
            return
        
        if not subjects:
            messagebox.showwarning("警告", "没有学科数据")
            return
        
        # 创建学科选择对话框
        dialog = tk.Toplevel(root)
        dialog.title("选择学科")
        dialog.geometry("300x200")
        dialog.transient(root)
        dialog.grab_set()
        
        tk.Label(dialog, text="请选择要查看的学科:", font=('宋体', 12)).pack(pady=20)
        
        subject_var = tk.StringVar(value=subjects[0])
        subject_option = tk.OptionMenu(dialog, subject_var, *subjects)
        subject_option.config(font=('宋体', 11), width=15)
        subject_option.pack(pady=10)
        
        def confirm():
            selected_subject = subject_var.get()
            dialog.destroy()
            
            # 提取该学科在不同考试中的成绩
            exam_names = []
            subject_scores = []
            
            for i, (exam, scores) in enumerate(student_records):
                # 如果考试类型为空，使用默认名称
                exam_name = exam if exam else f"考试{i+1}"
                if exam_name not in exam_names:
                    exam_names.append(exam_name)
                    subject_idx = subjects.index(selected_subject)
                    if subject_idx < len(scores) and scores[subject_idx] is not None:
                        subject_scores.append(scores[subject_idx])
                    else:
                        subject_scores.append(0)
            
            if not exam_names:
                messagebox.showwarning("警告", "该学生没有考试记录")
                return
            
            # 创建新窗口显示折线图
            line_window = tk.Toplevel(root)
            line_window.title(f'学生 {student_name} {selected_subject} 成绩变化趋势')
            line_window.geometry('800x600')
            line_window.transient(root)
            
            # 创建图表
            fig = Figure(figsize=(8, 6), dpi=100)
            ax = fig.add_subplot(111)
            
            ax.plot(exam_names, subject_scores, 'o-', linewidth=2, color='#3498db')
            ax.set_xlabel('考试类型', fontsize=12)
            ax.set_ylabel('成绩', fontsize=12)
            ax.set_title(f'学生 {student_name} {selected_subject} 成绩变化趋势', fontsize=14, fontweight='bold')
            ax.set_ylim(0, 100)
            ax.grid(alpha=0.3)
            
            # 添加数值标签
            for i, score in enumerate(subject_scores):
                ax.text(i, score + 2, f'{score:.1f}', ha='center', va='bottom', fontsize=10)
            
            # 创建画布并显示
            canvas = FigureCanvasTkAgg(fig, master=line_window)
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
            canvas.draw()
        
        tk.Button(dialog, text="确定", command=confirm, width=10, font=('宋体', 11), bg='#3498db', fg='white').pack(pady=20)
