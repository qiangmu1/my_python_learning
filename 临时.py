class Student:
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.xuehao={'语文':'0','数学':'0','英语':'0'}
    def handon(self,yuwen,shuxue,english):
        self.xuehao['语文']=yuwen
        self.xuehao['数学'] =shuxue
        self.xuehao['英语'] =english
chen=Student('xiaochen',123523)
chen.handon(56,38,95)
print(str(chen.xuehao['语文']))

