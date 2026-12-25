"""Replay the small independent tie-family and zero-tail checks."""
import json
from pathlib import Path
from word_core import exact_word,failure,enumerate_levels
rows=[]
for L in range(41):
    n=56731+2**(22+L);m=31911+9*2**(18+L)
    x,a,_=exact_word(n,9);y,b,_=exact_word(m,5)
    assert (x,a,b)==(y,6,4) and ((m-1).bit_count(),m)<((n-1).bit_count(),n)
    hn,hm=failure(n),failure(m)
    assert hn and hm and hn<=hm+4
    rows.append(dict(L=L,h_n=hn,h_m=hm))
assert failure(31911)==59
assert rows==json.loads(Path('tie-family.json').read_text())['finite']
levels,_=enumerate_levels(22)
seeds=[w.r for w in levels[22] if w.weight==11]
failures=[(failure(n),n) for n in seeds]
assert all(h for h,n in failures)
assert len(seeds)==14714 and max(h for h,n in failures)==221 and failure(2533535)==221
print('Tie family and zero-tail direct checks pass.')
