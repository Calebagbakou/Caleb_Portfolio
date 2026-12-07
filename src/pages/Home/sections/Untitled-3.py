def bissection(f,a,b,eps):
    
    if f(a)*f(b)>0 :
       print("La solution n'est pas dans [a,b]")
       return None
    else :
       i=0
       e=abs(b-a)
       while e>eps:
           c=(a+b)/2
           if f(a)*f(c)<0 :
               b=c
           else :
               a=c
           e=abs(b-a)
           i=i+1     
    return c,i      
c,i=bissection(lambda x: x**3-x-2, 1, 2, 1e-4)
print("La solution est ",c," avec ",i," itérations")
import matplotlib.pyplot as plt
import numpy as np
y=np.arange(-10,10,0.1)
plt.figure(figsize=(10,5))
plt.plot(lambda x: x**3-x-2,y)
plt.show()