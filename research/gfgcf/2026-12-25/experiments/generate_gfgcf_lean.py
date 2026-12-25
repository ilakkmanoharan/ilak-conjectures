#!/usr/bin/env python3
"""Generate compact Lean Bool certificates of exact branching-graph premises."""
from audit import CATALOGUE, materialize
from gfgcf import periodic_rigidity_certificate, deficit_certificate
from math import gcd

HEADER='''import GFGCF

namespace GFGCF.Catalogue
structure Branch where
  r : Nat
  a : Nat
  b : Nat
  rank : Nat

def basePremises (m p e : Nat) : Bool :=
  decide (0 < m) && decide (1 < p) && decide (0 < e) &&
  (List.range p).all (fun q => decide (q < 2) || !(p % q == 0)) &&
  (m % p^e == 0) && !(m % p^(e+1) == 0)

def rankPremises (m : Nat) (eqs : List Branch) : Bool :=
  eqs.all (fun x => decide (x.rank < eqs.length) &&
    eqs.all (fun y =>
      let d := Nat.gcd x.a m
      !(x.b % d == y.r % d) || decide (x.rank < y.rank)))

def explicitPremises (m p e : Nat) (xs : List Branch) : Bool :=
  (basePremises m p e &&
  (xs.map (fun x => x.r) == List.range m) &&
  xs.all (fun x => decide (0 < x.a) && !(x.a % p^(e+1) == 0))) &&
  rankPremises m (xs.filter (fun x => x.a % p^e == 0))

theorem rank_bound (m : Nat) (eqs : List Branch) (h : rankPremises m eqs = true)
    (x : Branch) (hx : x ∈ eqs) : x.rank < eqs.length := by
  unfold rankPremises at h
  have hx' := List.all_eq_true.mp h x hx
  exact of_decide_eq_true (Bool.and_eq_true_iff.mp hx').1

theorem rank_edge (m : Nat) (eqs : List Branch) (h : rankPremises m eqs = true)
    (x y : Branch) (hx : x ∈ eqs) (hy : y ∈ eqs)
    (he : x.b % (Nat.gcd x.a m) = y.r % (Nat.gcd x.a m)) :
    x.rank < y.rank := by
  unfold rankPremises at h
  have hx' := List.all_eq_true.mp h x hx
  have hpair := (Bool.and_eq_true_iff.mp hx').2
  have hy' := List.all_eq_true.mp hpair y hy
  simpa [he] using hy'

theorem modular_edge_sound (m a b q q' r : Nat) (h : a*q+b = m*q'+r) :
    b % (Nat.gcd a m) = r % (Nat.gcd a m) := by
  let d := Nat.gcd a m
  have ha : d ∣ a := Nat.gcd_dvd_left a m
  have hm : d ∣ m := Nat.gcd_dvd_right a m
  have h1 : (a*q)%d = 0 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans ha ⟨q,rfl⟩)
  have h2 : (m*q')%d = 0 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hm ⟨q',rfl⟩)
  have hl : (a*q+b)%d = b%d := by
    rw [Nat.add_mod, h1, Nat.zero_add, Nat.mod_mod]
  have hr : (m*q'+r)%d = r%d := by
    rw [Nat.add_mod, h2, Nat.zero_add, Nat.mod_mod]
  exact hl.symm.trans ((congrArg (fun n => n%d) h).trans hr)

-- Formal link: an actual path whose concrete branches all belong to the
-- equality list cannot contain more vertices than the list length.
theorem explicit_no_equality_run (m p e : Nat) (xs : List Branch)
    (h : explicitPremises m p e xs = true)
    (R : Nat → Branch)
    (hm : ∀ j, j ≤ (xs.filter (fun x => x.a % p^e == 0)).length →
      R j ∈ xs.filter (fun x => x.a % p^e == 0))
    (he : ∀ j, j < (xs.filter (fun x => x.a % p^e == 0)).length →
      ∃ q q', (R j).a*q+(R j).b = m*q'+(R (j+1)).r) : False := by
  let eqs := xs.filter (fun x => x.a % p^e == 0)
  have hr : rankPremises m eqs = true := by
    unfold explicitPremises at h
    exact (Bool.and_eq_true_iff.mp h).2
  apply GFGCF.no_full_equality_block (fun j => (R j).rank) eqs.length
  · intro j hj
    exact rank_bound m eqs hr (R j) (hm j hj)
  · intro j hj
    have hj' : j < (xs.filter (fun x => x.a % p^e == 0)).length := by simpa [eqs] using hj
    obtain ⟨q,q',hq⟩ := he j hj'
    exact rank_edge m eqs hr (R j) (R (j+1)) (hm j (by omega))
      (hm (j+1) (by omega)) (modular_edge_sound m _ _ q q' _ hq)

#print axioms explicit_no_equality_run
#print axioms modular_edge_sound

-- Generated families have only coefficients 1 and m+1, for every residue.
def unitFamilyPremises (m p e : Nat) : Bool :=
  basePremises m p e && !(1 % p^e == 0) && !((m+1) % p^e == 0)

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000
'''

def rank_eq(z,E):
    m=z["m"]
    edges={r:[t for t in E if (z["b"][r]-t)%gcd(z["a"][r],m)==0] for r in E}
    remaining=set(E);rank={}
    while remaining:
        nxt=min(r for r in remaining if all(r not in edges[t] for t in remaining))
        rank[nxt]=len(rank);remaining.remove(nxt)
    return rank


def generate():
    out=[HEADER]
    for raw in CATALOGUE:
        z=materialize(raw); c=deficit_certificate(z,periodic_rigidity_certificate(z))
        m,p,e=z["m"],c["prime"],c["valuation"]
        E=c["equal_residues"]
        name=f'certificate_{z["id"]:02d}'
        if raw.get("family"):
            assert set(z["a"]) <= {1,m+1} and E==[]
            out.append(f"theorem {name} : unitFamilyPremises {m} {p} {e} = true := by decide")
        else:
            ranks=rank_eq(z,E)
            vals=", ".join(f"⟨{r}, {a}, {z['b'][r]}, {ranks.get(r,0)}⟩" for r,a in enumerate(z['a']))
            out.append(f"theorem {name} : explicitPremises {m} {p} {e}\n  [{vals}] = true := by decide")
    for raw in CATALOGUE:
        out.append(f"#print axioms certificate_{raw['id']:02d}")
    out.append("end GFGCF.Catalogue")
    return "\n\n".join(out)+"\n"


if __name__=="__main__": print(generate(),end="")
