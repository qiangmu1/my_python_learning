import tkinter as tk
from tkinter import messagebox, filedialog
from openpyxl import Workbook
from openpyxl.reader.excel import load_workbook
import numpy as np

# 全局数据存储
all_data = []  # 存储所有导入的数据
subjects = []  # 存储学科列表
exams = []  # 存储考试类型列表
current_exam = ""  # 当前选中的考试类型

class DataManager:
    @staticmethod
    def import_data(listbox, update_subject_entries, update_exam_options):
        """导入Excel数据"""
        global subjects, exams
        filename = filedialog.askopenfilename(defaultextension='.xlsx', title='选择Excel文件', filetypes=[('Excel文件', '*.xlsx'), ('所有文件', '*.*')])
        
        if not filename:
            return
        
        name_num = 0
        xuehao_num = 0
        banji_num = 0
        exam_num = 0
        subject_cols = {}
        
        try:
            wb = load_workbook(filename)
            ws = wb.active
            temp_subjects = []

            # 查找表头
            for i in range(1, ws.max_column + 1):
                header = ws.cell(row=1, column=i).value
                if header == '姓名':
                    name_num = i
                elif header == '学号':
                    xuehao_num = i
                elif header == '班级':
                    banji_num = i
                elif header == '考试类型':
                    exam_num = i
                elif header:  # 其他列作为学科
                    subject_cols[header] = i
                    temp_subjects.append(header)
            
            # 检查格式
            if name_num == 0 and xuehao_num == 0:
                messagebox.showerror("错误", "Excel文件格式不正确！\n必须包含「姓名」或「学号」列")
                return
            
            # 更新学科列表
            if temp_subjects:
                subjects.extend([s for s in temp_subjects if s not in subjects])
                update_subject_entries()
            
            # 读取数据
            imported_count = 0
            for i in range(2, ws.max_row + 1):
                name = ws.cell(row=i, column=name_num).value if name_num > 0 else ""
                xuehao = ws.cell(row=i, column=xuehao_num).value if xuehao_num > 0 else ""
                banji = ws.cell(row=i, column=banji_num).value if banji_num > 0 else ""
                exam = ws.cell(row=i, column=exam_num).value if exam_num > 0 else ""
                
                # 添加考试类型到考试列表
                if exam and exam not in exams:
                    exams.append(exam)
                    update_exam_options()
                
                row_data = [name, xuehao, banji, exam]
                for subject in subjects:
                    col = subject_cols.get(subject, 0)
                    score = ws.cell(row=i, column=col).value if col > 0 else ""
                    row_data.append(score)
                
                if name or xuehao:
                    # 将所有元素转换为字符串
                    row_strings = [str(item) if item is not None else "" for item in row_data]
                    data_str = ",".join(row_strings)
                    listbox.insert(tk.END, data_str)
                    all_data.append(row_data)
                    imported_count += 1
            
            messagebox.showinfo("成功", f"成功导入 {imported_count} 条数据！")
            
        except Exception as e:
            messagebox.showerror("错误", f"导入失败：{str(e)}")
    
    @staticmethod
    def export_data(listbox):
        """导出数据到Excel"""
        items = listbox.get(0, tk.END)
        if not items:
            messagebox.showwarning("警告", "列表中没有数据")
            return
        
        if not messagebox.askyesno("确认", f"确定要导出 {len(items)} 条数据到Excel吗？"):
            return
        
        # 创建工作簿
        wb = Workbook()
        sheet = wb.active
        
        # 写入表头
        headers = ["姓名", "学号", "班级", "考试类型"] + subjects
        for col, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col, value=header)
        
        # 写入数据
        t = 0
        for item in items:
            parts = item.split(',')
            for col, val in enumerate(parts, 1):
                sheet.cell(row=t + 2, column=col, value=val)
            t += 1
        
        wb.save('成绩汇总.xlsx')
        messagebox.showinfo("成功", f"已成功导出 {t} 条数据到 成绩汇总.xlsx")
    
    @staticmethod
    def get_optimized_data(listbox):
        """获取优化后的数据结构"""
        optimized_data = {
            'students': {},  # 按学生ID或姓名索引
            'classes': {},   # 按班级索引
            'exams': {},     # 按考试类型索引
            'subjects': subjects  # 学科列表
        }
        
        for i, item in enumerate(listbox.get(0, tk.END)):
            parts = item.split(',')
            if len(parts) < 4:
                continue
            
            name = parts[0] if len(parts) > 0 else ""
            xuehao = parts[1] if len(parts) > 1 else ""
            banji = parts[2] if len(parts) > 2 else "未分组"
            exam = parts[3] if len(parts) > 3 else ""
            
            # 生成学生唯一标识
            student_id = xuehao if xuehao else name
            if not student_id:
                student_id = f"学生{i+1}"
            
            # 学生数据
            if student_id not in optimized_data['students']:
                optimized_data['students'][student_id] = {
                    'name': name,
                    'xuehao': xuehao,
                    'banji': banji,
                    'exams': {}
                }
            
            # 考试数据
            if exam not in optimized_data['students'][student_id]['exams']:
                optimized_data['students'][student_id]['exams'][exam] = {}
            
            # 学科成绩
            for j, subject in enumerate(subjects):
                if j + 4 < len(parts):
                    try:
                        score = float(parts[j + 4])
                        optimized_data['students'][student_id]['exams'][exam][subject] = score
                    except:
                        pass
            
            # 班级数据
            if banji not in optimized_data['classes']:
                optimized_data['classes'][banji] = {
                    'students': set(),
                    'exams': {}
                }
            optimized_data['classes'][banji]['students'].add(student_id)
            
            # 考试数据
            if exam not in optimized_data['exams']:
                optimized_data['exams'][exam] = {
                    'classes': set(),
                    'students': set()
                }
            optimized_data['exams'][exam]['classes'].add(banji)
            optimized_data['exams'][exam]['students'].add(student_id)
        
        return optimized_data
    
    @staticmethod
    def calculate_class_stats(listbox, subjects, sort_by, reverse):
        """计算班级统计数据"""
        # 解析数据
        class_data = {}
        for item in listbox.get(0, tk.END):
            parts = item.split(',')
            if len(parts) < 4:
                continue
            name, xuehao, banji, exam = parts[0], parts[1], parts[2], parts[3]
            if not banji:
                banji = "未分组"
            
            if banji not in class_data:
                class_data[banji] = {}
            
            # 读取各科成绩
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
            return None, None
        
        # 计算各班统计指标
        class_stats = {}
        for banji in class_data:
            class_stats[banji] = {}
            for subject in subjects:
                scores = class_data[banji].get(subject, [])
                if not scores:
                    continue
                
                avg = np.mean(scores)
                max_score = np.max(scores)
                min_score = np.min(scores)
                std = np.std(scores)
                passing = len([s for s in scores if s >= 60]) / len(scores) * 100
                
                class_stats[banji][subject] = {
                    '平均分': avg,
                    '最高分': max_score,
                    '最低分': min_score,
                    '标准差': std,
                    '及格率': passing
                }
        
        # 排序逻辑
        def get_sort_key(banji):
            if sort_by == "按班级名称":
                return banji
            elif sort_by == "按平均分":
                # 计算班级所有学科的平均分
                total_avg = 0
                count = 0
                for subject in subjects:
                    if subject in class_stats[banji]:
                        total_avg += class_stats[banji][subject]['平均分']
                        count += 1
                return total_avg / count if count > 0 else 0
            elif sort_by == "按及格率":
                # 计算班级所有学科的平均及格率
                total_passing = 0
                count = 0
                for subject in subjects:
                    if subject in class_stats[banji]:
                        total_passing += class_stats[banji][subject]['及格率']
                        count += 1
                return total_passing / count if count > 0 else 0
            else:
                return banji
        
        # 排序班级
        sorted_classes = sorted(class_data.keys(), key=get_sort_key, reverse=reverse)
        
        return class_stats, sorted_classes
