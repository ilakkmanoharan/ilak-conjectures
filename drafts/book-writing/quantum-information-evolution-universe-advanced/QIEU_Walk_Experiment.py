"""Exact rational two-component walk; no numerical rounding."""
from fractions import Fraction

def evolve(state, u=3, v=4):
    out = {}
    def add(site, component, value):
        a,b = out.get(site,(0,0))
        out[site] = (a+value,b) if component==0 else (a,b+value)
    for x,(a,b) in state.items():
        add(x+1,0,u*a+v*b)
        add(x-1,1,u*b-v*a)
    return {x:p for x,p in out.items() if p!=(0,0)}

def run():
    state={0:(1,0)}
    print('t  sites  norm  min_x  max_x  return_probability')
    for t in range(21):
        total = sum(a*a+b*b for a,b in state.values())
        denominator=25**t
        assert total==denominator
        assert all(abs(x)<=t for x in state)
        if t in (0,1,2,5,10,20):
            return_weight=sum(a*a for a in state.get(0,(0,0)))
            print(t,len(state),Fraction(total,denominator),min(state),max(state),Fraction(return_weight,denominator))
        state=evolve(state)
if __name__=='__main__':
    run()
