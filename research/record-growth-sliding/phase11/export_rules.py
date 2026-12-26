"""Export exact antichain from naive 8/20 sieve for independent C++ audit."""
import json
from pathlib import Path
from splice_sieve import words,prefix
P=Path(__file__).resolve().parent
d=json.loads((P/'splice-sieve-8-20.json').read_text())
# Affine data calculated independently from each literal word.
def affine(bits):
    A,C,D=1,0,1
    for b in bits:
        if b=='1': A,C=3*A,3*C+D
        D*=2
    return A,C,D
with (P/'rules-8-20.tsv').open('w') as f:
    for row in d['rows']:
        for c in row['certificates']:
            a,b,e=affine(row['bits'][:c['t']]);A,C,D=affine(c['w'])
            f.write(' '.join(map(str,(row['r'],c['mod'],c['q'],c['t'],len(c['w']),a,b,e,A,C,D)))+'\n')
