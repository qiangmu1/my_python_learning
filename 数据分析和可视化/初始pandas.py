import pandas as pd
from pandas import DataFrame,Series
import numpy as np
# s=Series([1,2,3,np.nan,5,6,7,8,9,10])
# # print(s)
# a=np.random.randint(1,10,23)
# s=Series(a,name='Series 1')
# print(s)
# d={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8,'i':9,'j':10}
# s=Series(d,index=['a','b','c','d','e','f','g','h','i','j','k'])
# print(s[1:3])
# print(s['a':'e'])
# print(s.iloc[[1,0,6]])
# print(s[['g','b']])
# print(s[s<1])
# s=Series(1.5,index=[i for i in range(1,10)])
# print(s)

D=DataFrame(np.random.randint(1,10,(5,5)),columns =['c1','c2','c3','c4','c5'],index=[i for i in range(1,6)])
print(D.describe(include='all',percentiles=[0.5,0.2,0.4]))