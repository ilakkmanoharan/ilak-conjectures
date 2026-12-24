import numpy as np
from math import log2
def valuations(N=3124, K=14):
    mod=5**K
    a=np.zeros(4*N+1,dtype=np.int64);b=a.copy();a[2*N]=1
    v={}
    for t in range(1,2*N+1):
        c=(3*a+4*b)%mod;d=(3*b-4*a)%mod
        a[1:]=c[:-1];a[0]=0;b[:-1]=d[1:];b[-1]=0
        if t%2==0:
            A,B=int(a[2*N]),int(b[2*N])
            z=(A*A+B*B)%mod
            if z==0: raise ValueError(f'valuation at least {K}: {t//2}')
            k=0
            while z%5==0: z//=5;k+=1
            v[t//2]=k
    count=0
    for k in range(1,5):
        M=5**k
        for n in range(1,(M+1)//2):
            assert v[M+n]==v[n],(k,n,1)
            for d in (3,4):
                assert v[d*M+n]==v[n]+2,(k,n,d)
            count+=3
    print('Mathematics: exact residues mod 5^14 for n=1..',N)
    print('Maximum observed valuation:',max(v.values()))
    print('Verified restricted prefix identities:',count,'through k=4')
    print('Counterexamples to unrestricted prefix invariance:', [(n,v[n],v[625+n]) for n in (313,314)])
    print('First 25:',[v[i] for i in range(1,26)])
if __name__=='__main__': valuations()
