"""Exact finite checks for the Phase V counting interfaces; never a Collatz proof."""
import json
import math
from collections import Counter
from fractions import Fraction


def poly_mul(a, b):
    c = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def block_coefficients(length, q):
    """Count words with no homogeneous aligned full q-block by total weight."""
    m, r = divmod(length, q)
    base = [0] + [math.comb(q, j) for j in range(1, q)] + [0]
    table = [1]
    for _ in range(m):
        table = poly_mul(table, base)
    return poly_mul(table, [math.comb(r,j) for j in range(r+1)])


def exact_blocks():
    cases, words = 0, 0
    for q in range(2, 6):
        mask = (1 << q)-1
        for length in range(1,15):
            observed = Counter()
            for w in range(1 << length):
                if all(((w >> i) & mask) not in (0, mask)
                       for i in range(0, length-q+1,q)):
                    observed[w.bit_count()] += 1
                words += 1
            expected = block_coefficients(length,q)
            assert expected == [observed[j] for j in range(length+1)]
            assert sum(expected) == (2**q-2)**(length//q)*2**(length%q)
            cases += 1
    return {"parameter_cases":cases,"enumerated_words":words}


def hamming_audit():
    # An error mask represents the mismatch locations for any pair of words.
    # Independently verify window sums via positional coverage counts.
    cases, windows = 0, 0
    for n in range(1,13):
        for l in range(1,n+1):
            mask=(1<<l)-1
            coverage=[max(0,min(i,n-l)-max(0,i-l+1)+1) for i in range(n)]
            for err in range(1<<n):
                dist=[((err>>i)&mask).bit_count() for i in range(n-l+1)]
                assert sum(dist)==sum(c for i,c in enumerate(coverage) if err>>i&1)
                assert sum(dist)<=l*err.bit_count()
                for q in range(1,l+1):
                    assert q*sum(d>=q for d in dist)<=sum(dist)
                cases += 1
                windows += len(dist)
    # Check exact Hamming ball volumes against a direct enumeration.
    balls=0
    for l in range(1,15):
        freq=Counter(i.bit_count() for i in range(1<<l))
        for q in range(l+1):
            assert sum(freq[i] for i in range(q+1))==sum(math.comb(l,i) for i in range(q+1))
            balls += 1
    return {"window_cases":cases,"windows":windows,"ball_cases":balls}


def H(p):
    if not 0<p<1: return 0.0
    return -p*math.log2(p)-(1-p)*math.log2(1-p)


def inverse_H(h):
    a,b=0.,.5
    for _ in range(70):
        m=(a+b)/2
        if H(m)<h: a=m
        else: b=m
    return (a+b)/2


def numerical_examples():
    alpha=math.log(2)/math.log(3); theta=H(alpha)
    # Illustrative floating point values, not certified inequalities.
    strip=[]
    for B in [0.5,1,2,3,4]:
        q=max(3,math.floor((2*B+1)/min(alpha,1-alpha))+1)
        h=theta+math.log2(1-alpha**q-(1-alpha)**q)/q
        strip.append({"B":B,"q":q,"entropy_upper":h,"growth_exponent_lower":1/h,
                      "odd_count_log_coefficient_lower":1/(h*math.log(3))})
    return {"alpha":alpha,"theta":theta,"critical_gamma":1/theta,
            "strip_examples":strip,
            "edit_density_examples":[{"gamma":g,"minimum_liminf_edit_density":inverse_H(1/g)}
                                      for g in [1/theta,1.1,1.2,1.5,2,3]]}


if __name__=="__main__":
    print(json.dumps({"scope":"exact finite combinatorial replay; numerical examples are illustrative",
                      "block_count_checks":exact_blocks(),
                      "hamming_checks":hamming_audit(),
                      "numerical_examples":numerical_examples()},indent=2,sort_keys=True))
