"""Exact rational regressions for integrated chart-label envelopes.

Discrete samples of SU(2) Wilson factors are calibrations, not actual Haar
quadrature, a 4D finite-volume simulation, or a continuum proof.
"""
from fractions import Fraction as F
from itertools import product
import unittest

from test_weak_coupling import I, mul, conj, unit, trace

def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def resolvent(A):
    n=len(A); E=eye(n)
    T=[[E[i][j]-A[i][j] for j in range(n)]+E[i] for i in range(n)]
    for i in range(n):
        k=next(k for k in range(i,n) if T[k][i])
        T[i],T[k]=T[k],T[i]
        z=T[i][i]; T[i]=[x/z for x in T[i]]
        for k in range(n):
            if k!=i:
                z=T[k][i]
                T[k]=[a-z*b for a,b in zip(T[k],T[i])]
    return [r[n:] for r in T]
def paths(M,k=F(1,8)):
    A=[[k*k*x for x in row] for row in M]
    return [[x-F(i==j) for j,x in enumerate(row)] for i,row in enumerate(resolvent(A))]
def chain(d):
    return [[F(abs(i-j)==1) for j in range(d+1)] for i in range(d+1)]
def exp_neg(x):
    # Rational enclosure using alternating Taylor on [0,1], then repeated
    # squaring. All intermediate endpoints positive.
    assert x>=0
    m=0
    while x>1: x/=2; m+=1
    t=F(1); z=t
    for n in range(1,25):
        t*=(-x)/n; z+=t
        if n==23: lo=z
    hi=z
    assert 0<lo<=hi
    for _ in range(m): lo*=lo; hi*=hi
    return lo,hi
def prod_interval(A,B): return A[0]*B[0],A[1]*B[1]
def integrated_chain(d,n,spatial=False,large_end=False):
    # Hidden variables have chart diameters <=1/(4*n). Endpoints are free
    # in the tested two-point set, including bigger chart-to-chart changes.
    beta=F(n*n); t=F(1,8*n)
    labs=[(I,unit(t,1+i%3)) for i in range(1,d)]
    end_t=F(1,2) if large_end else F(1,2*n)
    ends=(I,unit(end_t,1)),(I,unit(-end_t,2 if spatial else 1))
    # Alternating spatial/temporal: temporal trace xy^-1, spatial trace xy
    # (other two slots fixed to identity). Add fixed-reference one-site
    # factors to hidden variables; all weights positive.
    J=[]
    for x,y in product(*ends):
        lo=F(0); hi=F(0)
        for hidden in product(*labs):
            xs=(x,*hidden,y); action=F(0)
            for j,(a,b) in enumerate(zip(xs,xs[1:])):
                pair=trace([a,b,I,I]) if spatial and j%2 else mul(a,conj(b))[0]
                action+=beta*(1-pair)
            action+=sum(beta*(1-z[0]) for z in hidden)
            l,h=exp_neg(action); lo+=l; hi+=h
        J.append((lo,hi))
    return J

class LabelRG(unittest.TestCase):
    def test_resolvent_path_envelope(self):
        a=F(7,32); k=F(1,8)
        for d in range(1,11):
            M=chain(d); B=[[k*k*x for x in row] for row in M]
            S=paths(M)
            # (I-B)^-1-I = B + B S, entrywise equality.
            BS=matmul(B,S)
            self.assertEqual(S,[[B[i][j]+BS[i][j] for j in range(d+1)] for i in range(d+1)])
            self.assertTrue(all(x>=0 for row in S for x in row))
            for R in range(1,d+2):
                for i in range(d+1):
                    self.assertLessEqual(sum(S[i][j] for j in range(d+1) if abs(i-j)>=R),a**R/(1-a))
    def test_hidden_boundary_schur_envelope(self):
        k=F(1,8)
        for d in range(2,10):
            M=chain(d); H=list(range(1,d))
            A=[[k*k*M[i][j] for j in H] for i in H]
            R=resolvent(A); S=paths(M)
            entry=M[0][d]+k*k*sum(M[0][i]*R[u][v]*M[j][d]
                                  for u,i in enumerate(H) for v,j in enumerate(H))
            self.assertLessEqual(entry,S[0][d]/(k*k))
    def test_integrated_wilson_cross_ratios_18_cases(self):
        k=F(1,8)
        cases=[(d,n,s,False) for d,n,s in product((2,3,4),(1,2,4),(False,True))]
        for d,n,s,large in cases:
            J=integrated_chain(d,n,s,large)
            A=prod_interval(J[0],J[3]); B=prod_interval(J[1],J[2])
            # Use full endpoint jump diameter 2, and exact path envelope.
            D=4*n*n*paths(chain(d))[0][d]/(k*k)
            _,u=exp_neg(D)
            self.assertLessEqual(A[1]*u,B[0])
            self.assertLessEqual(B[1]*u,A[0])
    def test_large_endpoint_chart_jumps(self):
        for spatial in (False,True):
            d=4; n=2; k=F(1,8)
            J=integrated_chain(d,n,spatial,True)
            A=prod_interval(J[0],J[3]); B=prod_interval(J[1],J[2])
            D=4*n*n*paths(chain(d))[0][d]/(k*k)
            _,u=exp_neg(D)
            self.assertLessEqual(A[1]*u,B[0])
            self.assertLessEqual(B[1]*u,A[0])
    def test_finite_covariance_resolvent(self):
        # Finite positive 3-spin nearest-neighbor reference. Compute exact
        # single-site TV influence and compare all coordinate product observables.
        xs=list(product((-1,1),repeat=3))
        weights={x:F(9,10)**sum(x[i]!=x[i+1] for i in range(2)) for x in xs}
        Z=sum(weights.values()); pi={x:w/Z for x,w in weights.items()}
        D=[[F(0) for _ in range(3)] for _ in range(3)]
        for i,j in product(range(3),repeat=2):
            if i==j: continue
            other=[k for k in range(3) if k!=i]
            def p(x):
                p0=list(x); p1=list(x); p0[i]=-1; p1[i]=1
                w0,w1=weights[tuple(p0)],weights[tuple(p1)]
                return w1/(w0+w1)
            D[i][j]=max(abs(p(x)-p(tuple(-v if k==j else v for k,v in enumerate(x)))) for x in xs)
        # Actual directed TV influences need not be symmetric. Use the
        # symmetric dominating envelope required by the proof.
        raw=D
        D=[[max(raw[i][j],raw[j][i]) for j in range(3)] for i in range(3)]
        self.assertTrue(all(D[i][j]>=raw[i][j] for i,j in product(range(3),repeat=2)))
        self.assertLess(max(map(sum,D)),1)
        R=resolvent(D)
        fs=[{x:prod_sign(x,S) for x in xs} for S in product((0,1),repeat=3)]
        for f,g in product(fs,repeat=2):
            ef=sum(pi[x]*f[x] for x in xs); eg=sum(pi[x]*g[x] for x in xs)
            cov=sum(pi[x]*f[x]*g[x] for x in xs)-ef*eg
            def osc(f,i): return max(abs(f[x]-f[tuple(-v if k==i else v for k,v in enumerate(x))]) for x in xs)
            bound=sum(osc(f,i)*R[i][j]*osc(g,j) for i,j in product(range(3),repeat=2))/4
            self.assertLessEqual(abs(cov),bound)
    def test_uniform_collar_budget(self):
        alpha=F(7,32); s=F(1,4)
        for n in range(1,41):
            beta=F(n); support=3*2**(3*n)
            pref=F(2048,25)*beta*support
            R=1
            while pref*alpha**R>s: R+=1
            self.assertLessEqual(pref*alpha**R,s)
            self.assertLessEqual(R,3*n+12)
            if R>1: self.assertGreater(pref*alpha**(R-1),s)
            self.assertLessEqual(pref*alpha**(R+3),s)
        self.assertLess(F(R,2**40),F(1,1000))
    def test_center_twist_actual_SU2_plaquettes(self):
        # 2D periodic spatial sublattice, two slices. Cut at L-1 in mu=0.
        # Every plaquette, temporal factor and winding loop checked exactly.
        for L in (3,4):
            def neg(q): return tuple(-a for a in q)
            x={(t,i,j,mu):unit(F((i+j+t+mu)%5-2,7),1+(i+2*j+mu)%3)
               for t,i,j,mu in product(range(2),range(L),range(L),range(2))}
            y={key:(neg(q) if key[1]==L-1 and key[3]==0 else q) for key,q in x.items()}
            for t,i,j in product(range(2),range(L),range(L)):
                keys=[(t,i,j,0),(t,(i+1)%L,j,1),(t,i,(j+1)%L,0),(t,i,j,1)]
                self.assertEqual(trace([x[k] for k in keys]),trace([y[k] for k in keys]))
            for i,j,mu in product(range(L),range(L),range(2)):
                self.assertEqual(mul(x[0,i,j,mu],conj(x[1,i,j,mu])),
                                 mul(y[0,i,j,mu],conj(y[1,i,j,mu])))
            for t,j in product(range(2),range(L)):
                a=b=I
                for i in range(L): a=mul(a,x[t,i,j,0]); b=mul(b,y[t,i,j,0])
                self.assertEqual(b,neg(a))
    def test_sector_minorization(self):
        # Exact two-state twist projection; arbitrary slow symmetric transition
        # remains possible even with uniform twist orientation.
        for p in (F(1,100),F(1,5),F(1,2)):
            delta=2*p
            P=[[1-p,p],[p,1-p]]; Az=[[F(1,2)]*2 for _ in range(2)]
            Q=matmul(P,Az)
            self.assertTrue(all(P[i][j]>=delta*Q[i][j] for i,j in product(range(2),repeat=2)))
            self.assertEqual(P[0][0]-P[0][1],1-delta)
    def test_collar_defect_budget_and_countermodel(self):
        for s,c in product((F(1,4),F(1,2),F(9,10)),repeat=2):
            q2=s*s+(1-s*s)*c*c
            self.assertEqual(q2,1-(1-s*s)*(1-c*c))
            self.assertLess(q2,1)
        for b in (2,3,10,100,1000):
            p=F(1,b*b)
            q=(1-2*p)**b
            self.assertGreaterEqual(q,1-F(2,b))
        self.assertGreater((1-F(2,1000**2))**1000,F(99,100))

def prod_sign(x,S):
    r=1
    for v,flag in zip(x,S):
        if flag: r*=v
    return r

if __name__=="__main__": unittest.main()
