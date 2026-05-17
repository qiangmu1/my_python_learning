import random
from openpyxl import Workbook
from datetime import datetime, timedelta

# 配置参数 - 减小数据量以避免权限问题
NUM_STUDENTS = 100   # 学生数量
NUM_CLASSES = 5     # 班级数量
NUM_TEACHERS = 3     # 教师数量
NUM_EXAMS = 3        # 考试次数
NUM_SUBJECTS = 5     # 学科数量

# 生成数据
def generate_test_data():
    # 基础数据
    subjects = ['语文', '数学', '英语', '物理', '化学']
    
    # 生成班级和教师
    classes = []
    teachers = [f'教师{i+1}' for i in range(NUM_TEACHERS)]
    
    for i in range(NUM_CLASSES):
        grade = random.randint(1, 3)  # 1-3年级
        class_num = random.randint(1, 5)  # 1-5班
        class_name = f'{grade}年级({class_num})班'
        teacher = random.choice(teachers)
        classes.append((class_name, teacher))
    
    # 生成考试类型
    exam_types = []
    base_date = datetime(2025, 3, 1)
    
    for i in range(NUM_EXAMS):
        # 随机间隔1-4周
        interval = random.randint(1, 4)
        exam_date = base_date + timedelta(weeks=interval)
        exam_name = f'{exam_date.month}月考试'
        exam_types.append((exam_name, exam_date.strftime('%Y-%m-%d')))
    
    # 创建Excel工作簿
    wb = Workbook()
    ws = wb.active
    
    # 写入表头
    headers = ['学号', '姓名', '班级', '班主任', '考试类型', '考试日期'] + subjects
    for col, header in enumerate(headers, 1):
        ws.cell(row=1, column=col, value=header)
    
    # 生成学生数据
    row_num = 2
    total_records = 0
    
    for i in range(NUM_STUDENTS):
        student_id = f'S{i+1:03d}'
        name = f'学生{i+1}'
        class_info = random.choice(classes)
        class_name, teacher = class_info
        
        # 为每个学生生成各次考试的成绩
        for exam_name, exam_date in exam_types:
            # 基础成绩分布，不同学科有不同的平均分和标准差
            subject_base = {
                '语文': (75, 12),
                '数学': (70, 15),
                '英语': (72, 13),
                '物理': (68, 14),
                '化学': (65, 16)
            }
            
            # 写入数据行
            ws.cell(row=row_num, column=1, value=student_id)
            ws.cell(row=row_num, column=2, value=name)
            ws.cell(row=row_num, column=3, value=class_name)
            ws.cell(row=row_num, column=4, value=teacher)
            ws.cell(row=row_num, column=5, value=exam_name)
            ws.cell(row=row_num, column=6, value=exam_date)
            
            # 为每个学科生成成绩
            for col, subject in enumerate(subjects, 7):
                mean, std = subject_base[subject]
                # 生成正态分布的成绩，限制在0-100之间
                score = int(max(0, min(100, random.normalvariate(mean, std))))
                ws.cell(row=row_num, column=col, value=score)
            
            row_num += 1
            total_records += 1
    
    # 保存到Excel
    output_file = 'test_data.xlsx'
    wb.save(output_file)
    print(f'成功生成测试数据，共{total_records}条记录，保存到{output_file}')

if __name__ == '__main__':
    generate_test_data()
