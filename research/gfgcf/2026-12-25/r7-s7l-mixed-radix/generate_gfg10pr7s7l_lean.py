#!/usr/bin/env python3
"""Generate finite graph-premise declarations from the reconstructed catalogue."""
from audit import CATALOGUE, materialize
from gfg10pr7s7l import SHORTCUT, short_radix_certificate
from gfgcf import valuation
from math import gcd

print("""import Std

namespace GFG.S7L.Catalogue

-- Pure finite arithmetic tests. These are premise checks, not a proof
-- that the symbolic recurrence or a catalogue map converges.
def primeCheck (p : Nat) : Bool :=
  decide (2 ≤ p) && (List.range p).all (fun k => decide (k < 2) || p % k != 0)

def modulusCheck (m p e : Nat) : Bool :=
  primeCheck p && decide (0 < e) && m % (p^e) == 0 && m % (p^(e+1)) != 0

-- Distinct branch numerators suffice for a unit map's positive deficit.
def unitCheck (m p e : Nat) (a : List Nat) : Bool :=
  modulusCheck m p e && a.all (fun x => x % p != 0)

-- Every admissible edge must have at least one positive prime deficit;
-- no numerator may have valuation larger than e.
def graphCheck (m p e : Nat) (a b : List Nat) : Bool :=
  modulusCheck m p e && a.length == m && b.length == m &&
  a.all (fun x => x % (p^(e+1)) != 0) &&
  (List.range m).all (fun r =>
    (List.range m).all (fun s =>
      let g := Nat.gcd (a[r]!) m
      s % g != (b[r]!) % g ||
      (a[r]!) % (p^e) != 0 || (a[s]!) % (p^e) != 0))

set_option maxRecDepth 4000
set_option maxHeartbeats 2000000
""")
for z in map(materialize,[*CATALOGUE,SHORTCUT]):
 c=short_radix_certificate(z);p=c["prime"];m=z["m"];e=valuation(m,p)
 name="shortcut" if isinstance(z["id"],str) else f"map_{z['id']:02}"
 if all(gcd(a,m)==1 for a in z["a"]):
  print(f"theorem {name} : unitCheck {m} {p} {e} {sorted(set(z['a']))} = true := by decide")
 else:
  print(f"theorem {name} : graphCheck {m} {p} {e} {z['a']} {z['b']} = true := by decide")
 print(f"#print axioms {name}")
print("\nend GFG.S7L.Catalogue")
