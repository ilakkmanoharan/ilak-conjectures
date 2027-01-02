"""Independent exact rational audit of public Lonely Runner case-study claims.
No floating-point arithmetic, no Lean or platform check."""
from fractions import Fraction as F

B, U, delta = F(20,361), F(9,152), F(1,19)
def compatible(v):
    return 1 <= v <= 218 and 9*v <= 8*(19*((20*v-19)//361)+18)
def clearance(t, vs):
    return min(min((t*v)%1, 1-(t*v)%1) for v in vs)
def lap_width(d,k):
    return min(U,F(k,d)+F(18,19*d))-max(B,F(k,d)+F(1,19*d))
S = [v for v in range(1,219) if compatible(v)]
# Independently derive entire-strip membership by endpoint containment in a single lap.
upper = (1-2*delta)//(U-B)
assert upper == 234
direct = [v for v in range(1,int(upper)+1)
          if any(k+delta <= v*B and v*U <= k+1-delta for k in range(0, int(v*U)+1))]
assert S == direct and len(S) == 104
assert all(v in S for v in (19,38,57))
widths = [(max(lap_width(d,k) for k in range(25)),d) for d in range(1,400)]
assert all(width >= F(1,3069) for width,d in widths)
# Check sufficient rational constants for the two analytic regimes.
assert F(1,400)+F(1,1018) <= U-B
assert F(1,1018)+F(1,8144) <= U-B
assert 13*U+F(1,8) <= 1-2*delta
assert 16*F(1018+13,1018) <= 17
print(f"Strip compatible speeds: {len(S)}; upper bound: {upper}")
print(f"Exact width minimum among d=1..399: {min(widths)}")
print("399 small-band cases passed (25 candidate laps each); 4 rational regime inequalities passed.")
for m, extras, t in [(1018,[19,38,57,17],F(1,323)),
                     (3069,[19,38,57,100000],F(143,361)),
                     (1064,[39,58,77,18],F(1,342)),
                     (1018,[1,20,37,100000],F(77,380))]:
    v=list(range(m,m+14))+extras
    got=clearance(t,v)
    assert got >= delta
    print(f"m={m}, extras={extras}, t={t}: min clearance {got}")
# Reproduce 350 finite exceptions for the *original* 1..16 subset.
for m in range(1018,1368):
    vs = list(range(m,m+14))+list(range(1,17))+[18]
    cand=[(1,19),(10,171),(19*((10*m-9+170)//171)+1,19*m),(19*(6*m//17-1)+1,19*m)]
    assert any(clearance(F(a,q),vs)>=delta for a,q in cand)
print("350/350 original-strip d=18 dominant-list certificates passed.")
