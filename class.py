from typing import Any
#创建一个字典存花语
dict_hua={}
#创建一个类
class FlowerName:
    def __init__(self, name, meaning):
        self.name=name
        self.meaning=meaning
    def add(self):
        dict_hua[self.name]=self.meaning
        return dict_hua
flower1=FlowerName('rose','love')
print(flower1.name)
#flower2=FlowerName()
#print(flower2)
#flower2.meaning='emotionally innocence'
#print(flower1.add('lofty','emotionally innocence'))
