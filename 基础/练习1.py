import random
import time
random.seed(time.time())
def h(m,n):
    match m-n:
        case 1|-2:
            print("胜")
        case 0:
            print("平局")
        case 2|-1:
            print('输')
for i in range(8):

    a=random.randint(0,2)

    b=random.randint(0,2)
    h(a,b)


