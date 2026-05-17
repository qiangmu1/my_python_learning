t=input("输入字符串")
h=reversed(t)
for i in range(len(t)):
    if t[i]!=h[i]:
        h=False
if h:
    print("是回文")
else:
    print('不是回文')