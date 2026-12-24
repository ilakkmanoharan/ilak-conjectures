import numpy as np
from math import isqrt
N=8192
x=np.arange(-N,N+1)
def floor_alpha(n):
    if n == 0: return 0
    if n < 0: return -floor_alpha(-n)-1
    return (isqrt(5*n*n)-n)//2
w=np.array([floor_alpha(int(j)+1)-floor_alpha(int(j)) for j in x])
u=np.where(w==0,3/5,12/13);v=np.where(w==0,4/5,5/13)
a=np.zeros(2*N+1);b=a.copy();a[N]=1
S=0.; prev=None
for t in range(1,N+1):
 c=u*a+v*b;d=-v*a+u*b
 a[1:]=c[:-1];a[0]=0;b[:-1]=d[1:];b[-1]=0
 p=a*a+b*b;S+=np.sum(x*x*p)
 if t in [128,256,512,1024,2048,4096,8192]:
  m=S/t
  print(t,m, 'dyadic slope/2',None if prev is None else np.log2(m/prev)/2,'norm',np.sum(p),flush=True);prev=m
