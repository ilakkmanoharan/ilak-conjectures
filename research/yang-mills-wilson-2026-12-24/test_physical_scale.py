"""Exact Fraction calibrations of the block-history reduction, not continuum evidence."""
from fractions import Fraction as F
from itertools import product
import unittest

def endpoints(s, signs):
    """Z2 single-link temporal-gauge Wilson strip with exterior fixed.
    Every entry of signs is a tuple of surrounding plaquette products.
    Endpoint half spatial factors; interior full spatial factors.
    w(-1)=s^2, w(+1)=1, 0<s<1.
    """
    b=len(signs)-1
    j=[[F(0),F(0)],[F(0),F(0)]]
    for path in product((0,1),repeat=b+1):
        w=F(1)
        for i,x in enumerate(path):
            for h in signs[i]:
                if x!=h:
                    w*=s**(1 if i in (0,b) else 2)
        for x,y in zip(path,path[1:]):
            if x!=y: w*=s*s
        j[path[0]][path[-1]]+=w
    return j

def rho2(j):
    a,b=j[0]; c,d=j[1]
    return (a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))

def var_energy(law, f, keys):
    """Unnormalized finite law -> normalized conditional residual energy."""
    m=sum(law.values()); groups={}
    for x,w in law.items():
        k=tuple(x[i] for i in keys)
        p,a,z=groups.get(k,(F(0),F(0),F(0)))
        g=F(f(x))
        groups[k]=(p+w,a+w*g,z+w*g*g)
    return sum(z-a*a/p for p,a,z in groups.values() if p)/m

class PhysicalScale(unittest.TestCase):
    def test_biased_boundary_cross_ratio(self):
        # Exact Wilson weights of time-varying exterior plaquette products.
        for s,b,seed in product((F(1,2),F(1,3),F(1,5)),(1,2,4,8),range(4)):
            signs=[tuple((i//2+j+seed+(i*j))%2 for j in range(1+(i+seed)%3)) for i in range(b+1)]
            j=endpoints(s,signs)
            theta=(1-s*s)/(1+s*s)
            self.assertLessEqual(rho2(j),theta**(2*b))
    def test_sharp_free_strip(self):
        for s,b in product((F(1,2),F(1,4)),(1,2,4,8)):
            self.assertEqual(rho2(endpoints(s,[()]*(b+1))),((1-s*s)/(1+s*s))**(2*b))
    def test_cross_ratio_with_tilts(self):
        for s in (F(1,2),F(1,7)):
            for a,b in product((F(1,100),F(1),F(100)),repeat=2):
                j=[[F(1),b*s*s],[a*s*s,a*b]]
                self.assertEqual(j[0][0]*j[1][1]/(j[0][1]*j[1][0]),1/s**4)
                self.assertLessEqual(rho2(j),((1-s*s)/(1+s*s))**2)
    def test_screening_exact(self):
        # H is exterior history, X tile input, Z tile output; U trivial.
        # Nontrivial screen loss even when conditioned channel is fully refreshed.
        law={(x,h,z):F((9 if x==h else 1),40) for x,h,z in product((0,1),repeat=3)}
        f=lambda t: 2*t[0]-1
        base=var_energy(law,f,())
        screen=var_energy(law,f,(1,))
        post=var_energy(law,f,(1,2))
        self.assertEqual(base,1)
        self.assertEqual(screen,F(9,25))
        self.assertEqual(post,screen)
        self.assertLessEqual(post,var_energy(law,f,(2,)))
    def test_screening_counterexample(self):
        law={(x,x,z):F(1,4) for x,z in product((0,1),repeat=2)}
        f=lambda t: 2*t[0]-1
        self.assertEqual(var_energy(law,f,()),1)
        self.assertEqual(var_energy(law,f,(1,)),0)
    def test_grouped_product_no_tile_count_penalty(self):
        # Two independent nonuniform tile pairs, integer weights.
        j1=endpoints(F(1,2),[(0,), (1,), (0,)])
        j2=endpoints(F(1,3),[(1,), (0,), (1,)])
        law={(x,y,z,w):j1[x][z]*j2[y][w] for x,y,z,w in product((0,1),repeat=4)}
        k=1-max(rho2(j1),rho2(j2))
        for coef in product((-1,0,1),repeat=4):
            f=lambda t: coef[0]+coef[1]*t[0]+coef[2]*t[1]+coef[3]*t[0]*t[1]
            self.assertGreaterEqual(var_energy(law,f,(2,3)),k*var_energy(law,f,()))
    def test_coloring_periodic_tiles(self):
        # Anchored links: each plaquette touches cubes with offsets at most one.
        for n in (2,3,4,5):
            nodes=list(product(range(n),repeat=3)); color={}
            for v in nodes:
                nbr={tuple((a+d)%n for a,d in zip(v,ds))
                     for ds in product((-1,0,1),repeat=3)}-{v}
                used={color[u] for u in nbr if u in color}
                color[v]=next(c for c in range(27) if c not in used)
                self.assertTrue(all(color[v]!=color[u] for u in nbr if u in color and u!=v))
            self.assertLessEqual(len(set(color.values())),27)

if __name__=="__main__": unittest.main()
