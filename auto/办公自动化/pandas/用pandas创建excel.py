import pandas
data={
    ('小王',11,211),
    ('小米',21,1122),
    ("山",32,221)
}
dl=pandas.DataFrame(data,columns=('name','age','num'))
dl.to_excel("妈妈.xlsx")
