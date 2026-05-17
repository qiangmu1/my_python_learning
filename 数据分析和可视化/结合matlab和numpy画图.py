from matplotlib import pyplot as plt
import numpy as np
a=np.linspace(0,10,100)
b=np.sin(a)
plt.plot(a,b)
mask=b>=50
plt.plot(a[mask],b[mask],'ro')
mask=b<=50
plt.plot(a[mask],b[mask],'bo')
plt.show()
