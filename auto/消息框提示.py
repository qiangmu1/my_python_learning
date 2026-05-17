import pyautogui as pa

pa.alert(text='下面给你玩个游戏',title='',button='确定')
re=pa.confirm(text='下面给你玩个游戏,',title='<_>'*4,buttons=['玩','不玩'])
if re=='玩':
    print("交出你的qq密码")
    t=int(pa.prompt("",'玩几次？',''))
    i=0
    while i<t:
         pa.prompt(text='非诚勿扰'*i,title='并不是很喜欢你呢',default='不玩就算了')
         i+=1
else:
     pass
pa.alert('晚安','','')


