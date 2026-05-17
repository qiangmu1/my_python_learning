#定义员工大类


#定义大类‘职员’，含姓名id工号
class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
#打印名字和工号

    def print_info(self):
        print(f'''{self.name}'''+f''',{self.id}''')
        #定义全职+月薪
class Fulltimeworker(Employee):

    def __init__(self,name,id,monthlysalary):
        super().__init__(name, id)

        self.monthlysalary=monthlysalary

    def calculate_monthly_pay(self):
        print(f'''一共要付{self.monthlysalary}''')
class Parttimeworker(Employee):

    def __init__(self,name,id, dailysalary,worker_day):

        super().__init__(name, id)
        self.dailysalary=dailysalary
        self.worker_day=worker_day
    def calculate_monthly_pay(self):
        print('工资为'+str((self.dailysalary)*(self.worker_day)))
xiaohua_1=Fulltimeworker('xiaohua','12233',5000)
lohjk=Parttimeworker('xiaoming',940950,90,30)
lohjk.print_info()
lohjk.calculate_monthly_pay()
xiaohua_1.calculate_monthly_pay()




