import time



dict1={1:1}
def fb(fun):
    def inner(*args,**kwargs):
        start=time.perf_counter()
        res=fun(*args,**kwargs)
        final=time.perf_counter()
        print(f"调用{fun.__name__}"+f'用了{final-start}秒')
        return res
    return inner

@fb
def jiecheng(n):
    if n in dict1.keys():
        return dict1[n]
    else :
        dict1[n]=n*jiecheng(n-1)
        return dict1[n]
for i in range(1,10):
    print(jiecheng(i))
print(dict1)


