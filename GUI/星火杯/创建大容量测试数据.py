from openpyxl import Workbook
import random

# 创建测试数据Excel文件
wb = Workbook()
ws = wb.active
ws.title = "成绩表"

# 定义学科
subjects = ['语文', '数学', '英语', '物理', '化学']

# 写入表头
headers = ['姓名', '学号', '班级'] + subjects
for col, header in enumerate(headers, 1):
    ws.cell(row=1, column=col, value=header)

# 定义班级及其整体水平
classes = {
    '高一(1)班': {'mean': 75, 'std': 10},  # 普通班
    '高一(2)班': {'mean': 85, 'std': 8},   # 实验班
    '高一(3)班': {'mean': 65, 'std': 12}    # 基础班
}

# 学科难度系数（影响标准差）
subject_difficulty = {
    '语文': 0.8,    # 相对稳定
    '数学': 1.2,    # 差异较大
    '英语': 0.9,    # 相对稳定
    '物理': 1.3,    # 差异较大
    '化学': 1.1     # 差异中等
}

# 生成测试数据
student_id = 1001
row = 2

for class_name, class_params in classes.items():
    class_mean = class_params['mean']
    class_std = class_params['std']
    
    for i in range(200):
        name = f"学生{student_id}"
        xuehao = str(student_id)
        
        # 写入基本信息
        ws.cell(row=row, column=1, value=name)
        ws.cell(row=row, column=2, value=xuehao)
        ws.cell(row=row, column=3, value=class_name)
        
        # 生成学生基础水平（使用随机数模拟正态分布）
        random.seed(student_id)
        # 用中心极限定理模拟正态分布
        base_sum = sum(random.uniform(-1, 1) for _ in range(12))
        student_base = class_mean + base_sum * class_std / 3
        student_base = max(40, min(100, student_base))  # 限制在合理范围内
        
        # 生成各科成绩
        scores = {}
        for subject in subjects:
            # 基础分
            base_score = student_base
            
            # 考虑学科难度
            difficulty = subject_difficulty[subject]
            subject_std = class_std * difficulty
            
            # 生成随机波动
            score_sum = sum(random.uniform(-1, 1) for _ in range(6))
            score = base_score + score_sum * subject_std / 2
            score = max(0, min(100, score))  # 限制在0-100之间
            scores[subject] = score
        
        # 写入各科成绩
        for subject_idx, subject in enumerate(subjects):
            ws.cell(row=row, column=4 + subject_idx, value=round(scores[subject], 1))
        
        student_id += 1
        row += 1

# 保存文件
wb.save('大容量测试数据.xlsx')
students_per_class = 200
print("大容量测试数据文件已创建: 大容量测试数据.xlsx")
print(f"包含 {len(classes)} 个班级，每班 {students_per_class} 人，共 {len(classes)*students_per_class} 条记录")
print(f"学科: {', '.join(subjects)}")
print("\n数据特点:")
print("- 班级差异：实验班 > 普通班 > 基础班")
print("- 学科差异：物理 > 数学 > 化学 > 英语 > 语文")
print("- 成绩分布：符合正态分布，更加真实")
