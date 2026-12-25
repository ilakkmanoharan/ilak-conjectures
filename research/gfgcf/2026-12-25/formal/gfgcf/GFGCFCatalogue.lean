import GFGCF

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


theorem certificate_00 : explicitPremises 2 2 1
  [⟨0, 1, 0, 0⟩, ⟨1, 6, 4, 0⟩] = true := by decide

theorem certificate_01 : explicitPremises 3 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 4, 0⟩, ⟨2, 4, 3, 0⟩] = true := by decide

theorem certificate_02 : explicitPremises 3 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 4, 0⟩, ⟨2, 1, 3, 0⟩] = true := by decide

theorem certificate_03 : explicitPremises 4 2 2
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 3, 0⟩, ⟨2, 7, 4, 0⟩, ⟨3, 5, 7, 0⟩] = true := by decide

theorem certificate_04 : explicitPremises 4 2 2
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 2, 0⟩, ⟨2, 5, 6, 0⟩, ⟨3, 5, 8, 0⟩] = true := by decide

theorem certificate_05 : explicitPremises 5 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 7, 6, 0⟩, ⟨2, 8, 9, 0⟩, ⟨3, 9, 8, 0⟩, ⟨4, 1, 5, 0⟩] = true := by decide

theorem certificate_06 : explicitPremises 7 7 1
  [⟨0, 1, 0, 0⟩, ⟨1, 11, 2, 0⟩, ⟨2, 1, 6, 0⟩, ⟨3, 2, 5, 0⟩, ⟨4, 8, 12, 0⟩, ⟨5, 8, 6, 0⟩, ⟨6, 5, 9, 0⟩] = true := by decide

theorem certificate_07 : explicitPremises 8 2 3
  [⟨0, 1, 0, 0⟩, ⟨1, 3, 7, 0⟩, ⟨2, 1, 5, 0⟩, ⟨3, 1, 7, 0⟩, ⟨4, 11, 6, 0⟩, ⟨5, 9, 6, 0⟩, ⟨6, 5, 8, 0⟩, ⟨7, 5, 5, 0⟩] = true := by decide

theorem certificate_08 : explicitPremises 9 3 2
  [⟨0, 1, 0, 0⟩, ⟨1, 2, 3, 0⟩, ⟨2, 17, 5, 0⟩, ⟨3, 2, 6, 0⟩, ⟨4, 7, 9, 0⟩, ⟨5, 10, 7, 0⟩, ⟨6, 11, 13, 0⟩, ⟨7, 16, 14, 0⟩, ⟨8, 1, 5, 0⟩] = true := by decide

theorem certificate_09 : explicitPremises 6 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 16, 0⟩, ⟨2, 7, 5, 0⟩, ⟨3, 2, 8, 0⟩, ⟨4, 3, 3, 0⟩, ⟨5, 7, 10, 0⟩] = true := by decide

theorem certificate_10 : explicitPremises 7 7 1
  [⟨0, 1, 0, 0⟩, ⟨1, 2, 15, 0⟩, ⟨2, 2, 15, 0⟩, ⟨3, 1, 14, 0⟩, ⟨4, 10, 19, 0⟩, ⟨5, 5, 12, 0⟩, ⟨6, 13, 1, 0⟩] = true := by decide

theorem certificate_11 : explicitPremises 20 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 9, 18, 0⟩, ⟨2, 31, 14, 0⟩, ⟨3, 13, 8, 0⟩, ⟨4, 32, 26, 0⟩, ⟨5, 39, 33, 0⟩, ⟨6, 6, 54, 0⟩, ⟨7, 13, 53, 0⟩, ⟨8, 7, 43, 0⟩, ⟨9, 23, 10, 0⟩, ⟨10, 1, 52, 0⟩, ⟨11, 6, 13, 0⟩, ⟨12, 16, 6, 0⟩, ⟨13, 7, 58, 0⟩, ⟨14, 39, 8, 0⟩, ⟨15, 15, 46, 0⟩, ⟨16, 3, 48, 0⟩, ⟨17, 8, 37, 0⟩, ⟨18, 7, 25, 0⟩, ⟨19, 15, 21, 1⟩] = true := by decide

theorem certificate_12 : explicitPremises 3 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 6, 0⟩, ⟨2, 3, 3, 0⟩] = true := by decide

theorem certificate_13 : explicitPremises 4 2 2
  [⟨0, 1, 0, 0⟩, ⟨1, 5, 3, 0⟩, ⟨2, 4, 4, 0⟩, ⟨3, 4, 4, 1⟩] = true := by decide

theorem certificate_14 : explicitPremises 5 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 9, 8, 0⟩, ⟨2, 3, 7, 0⟩, ⟨3, 3, 4, 0⟩, ⟨4, 1, 9, 0⟩] = true := by decide

theorem certificate_15 : explicitPremises 6 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 8, 0⟩, ⟨2, 2, 9, 0⟩, ⟨3, 11, 4, 0⟩, ⟨4, 1, 6, 0⟩, ⟨5, 6, 1, 0⟩] = true := by decide

theorem certificate_16 : explicitPremises 8 2 3
  [⟨0, 1, 0, 0⟩, ⟨1, 2, 4, 0⟩, ⟨2, 1, 15, 0⟩, ⟨3, 8, 2, 0⟩, ⟨4, 1, 3, 0⟩, ⟨5, 4, 10, 0⟩, ⟨6, 3, 2, 0⟩, ⟨7, 15, 3, 0⟩] = true := by decide

theorem certificate_17 : explicitPremises 10 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 13, 17, 0⟩, ⟨2, 10, 16, 0⟩, ⟨3, 8, 1, 0⟩, ⟨4, 4, 20, 0⟩, ⟨5, 1, 9, 0⟩, ⟨6, 6, 17, 0⟩, ⟨7, 4, 12, 0⟩, ⟨8, 8, 11, 0⟩, ⟨9, 1, 14, 0⟩] = true := by decide

theorem certificate_18 : explicitPremises 12 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 9, 0⟩, ⟨2, 8, 1, 0⟩, ⟨3, 12, 1, 0⟩, ⟨4, 17, 8, 0⟩, ⟨5, 5, 16, 0⟩, ⟨6, 4, 3, 0⟩, ⟨7, 3, 5, 1⟩, ⟨8, 10, 17, 0⟩, ⟨9, 5, 8, 0⟩, ⟨10, 1, 3, 0⟩, ⟨11, 5, 1, 0⟩] = true := by decide

theorem certificate_19 : explicitPremises 20 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 8, 16, 0⟩, ⟨2, 14, 33, 0⟩, ⟨3, 10, 11, 0⟩, ⟨4, 23, 36, 0⟩, ⟨5, 1, 14, 0⟩, ⟨6, 9, 7, 0⟩, ⟨7, 3, 39, 0⟩, ⟨8, 13, 26, 0⟩, ⟨9, 6, 14, 0⟩, ⟨10, 1, 17, 0⟩, ⟨11, 12, 32, 0⟩, ⟨12, 20, 4, 1⟩, ⟨13, 15, 9, 2⟩, ⟨14, 9, 31, 0⟩, ⟨15, 13, 38, 0⟩, ⟨16, 5, 35, 3⟩, ⟨17, 5, 14, 4⟩, ⟨18, 6, 23, 0⟩, ⟨19, 17, 15, 0⟩] = true := by decide

theorem certificate_20 : explicitPremises 11 11 1
  [⟨0, 1, 0, 0⟩, ⟨1, 11, 22, 0⟩, ⟨2, 5, 17, 0⟩, ⟨3, 12, 15, 0⟩, ⟨4, 7, 17, 0⟩, ⟨5, 1, 3, 0⟩, ⟨6, 2, 7, 0⟩, ⟨7, 3, 20, 0⟩, ⟨8, 9, 1, 0⟩, ⟨9, 4, 14, 0⟩, ⟨10, 11, 8, 1⟩] = true := by decide

theorem certificate_21 : explicitPremises 13 13 1
  [⟨0, 1, 0, 0⟩, ⟨1, 8, 15, 0⟩, ⟨2, 2, 19, 0⟩, ⟨3, 6, 6, 0⟩, ⟨4, 2, 17, 0⟩, ⟨5, 8, 1, 0⟩, ⟨6, 16, 23, 0⟩, ⟨7, 5, 13, 0⟩, ⟨8, 1, 1, 0⟩, ⟨9, 6, 13, 0⟩, ⟨10, 1, 4, 0⟩, ⟨11, 7, 18, 0⟩, ⟨12, 6, 6, 0⟩] = true := by decide

theorem certificate_22 : explicitPremises 15 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 11, 0⟩, ⟨2, 5, 11, 0⟩, ⟨3, 5, 25, 1⟩, ⟨4, 14, 2, 0⟩, ⟨5, 3, 19, 0⟩, ⟨6, 11, 12, 0⟩, ⟨7, 29, 19, 0⟩, ⟨8, 5, 9, 2⟩, ⟨9, 12, 1, 0⟩, ⟨10, 3, 12, 0⟩, ⟨11, 3, 17, 0⟩, ⟨12, 11, 13, 0⟩, ⟨13, 6, 7, 0⟩, ⟨14, 7, 26, 0⟩] = true := by decide

theorem certificate_23 : explicitPremises 16 2 4
  [⟨0, 1, 0, 0⟩, ⟨1, 5, 19, 0⟩, ⟨2, 6, 10, 0⟩, ⟨3, 2, 18, 0⟩, ⟨4, 10, 21, 0⟩, ⟨5, 5, 3, 0⟩, ⟨6, 3, 21, 0⟩, ⟨7, 23, 6, 0⟩, ⟨8, 3, 4, 0⟩, ⟨9, 7, 29, 0⟩, ⟨10, 3, 16, 0⟩, ⟨11, 16, 1, 0⟩, ⟨12, 1, 28, 0⟩, ⟨13, 2, 1, 0⟩, ⟨14, 13, 5, 0⟩, ⟨15, 10, 7, 0⟩] = true := by decide

theorem certificate_24 : explicitPremises 5 5 1
  [⟨0, 1, 0, 0⟩, ⟨1, 7, 7, 0⟩, ⟨2, 3, 9, 0⟩, ⟨3, 2, 5, 0⟩, ⟨4, 4, 1, 0⟩] = true := by decide

theorem certificate_25 : explicitPremises 9 3 2
  [⟨0, 1, 0, 0⟩, ⟨1, 11, 11, 0⟩, ⟨2, 5, 13, 0⟩, ⟨3, 4, 9, 0⟩, ⟨4, 7, 3, 0⟩, ⟨5, 2, 3, 0⟩, ⟨6, 8, 2, 0⟩, ⟨7, 5, 6, 0⟩, ⟨8, 4, 7, 0⟩] = true := by decide

theorem certificate_26 : explicitPremises 3 3 1
  [⟨0, 1, 0, 0⟩, ⟨1, 4, 9, 0⟩, ⟨2, 1, 1, 0⟩] = true := by decide

theorem certificate_27 : explicitPremises 17 17 1
  [⟨0, 1, 0, 0⟩, ⟨1, 21, 16, 0⟩, ⟨2, 4, 14, 0⟩, ⟨3, 15, 34, 0⟩, ⟨4, 12, 28, 0⟩, ⟨5, 7, 2, 0⟩, ⟨6, 8, 19, 0⟩, ⟨7, 8, 6, 0⟩, ⟨8, 2, 5, 0⟩, ⟨9, 4, 33, 0⟩, ⟨10, 4, 28, 0⟩, ⟨11, 7, 14, 0⟩, ⟨12, 3, 7, 0⟩, ⟨13, 15, 4, 0⟩, ⟨14, 7, 28, 0⟩, ⟨15, 14, 3, 0⟩, ⟨16, 5, 11, 0⟩] = true := by decide

theorem certificate_28 : explicitPremises 19 19 1
  [⟨0, 1, 0, 0⟩, ⟨1, 22, 12, 0⟩, ⟨2, 3, 7, 0⟩, ⟨3, 3, 37, 0⟩, ⟨4, 5, 6, 0⟩, ⟨5, 9, 30, 0⟩, ⟨6, 2, 13, 0⟩, ⟨7, 16, 18, 0⟩, ⟨8, 13, 5, 0⟩, ⟨9, 4, 27, 0⟩, ⟨10, 13, 23, 0⟩, ⟨11, 2, 19, 0⟩, ⟨12, 2, 20, 0⟩, ⟨13, 4, 21, 0⟩, ⟨14, 16, 13, 0⟩, ⟨15, 5, 17, 0⟩, ⟨16, 2, 2, 0⟩, ⟨17, 8, 26, 0⟩, ⟨18, 5, 3, 0⟩] = true := by decide

theorem certificate_29 : explicitPremises 23 23 1
  [⟨0, 1, 0, 0⟩, ⟨1, 26, 24, 0⟩, ⟨2, 18, 16, 0⟩, ⟨3, 14, 14, 0⟩, ⟨4, 15, 39, 0⟩, ⟨5, 21, 10, 0⟩, ⟨6, 15, 10, 0⟩, ⟨7, 2, 17, 0⟩, ⟨8, 14, 25, 0⟩, ⟨9, 4, 17, 0⟩, ⟨10, 12, 24, 0⟩, ⟨11, 18, 24, 0⟩, ⟨12, 12, 42, 0⟩, ⟨13, 18, 37, 0⟩, ⟨14, 7, 17, 0⟩, ⟨15, 10, 8, 0⟩, ⟨16, 10, 3, 0⟩, ⟨17, 4, 19, 0⟩, ⟨18, 18, 26, 0⟩, ⟨19, 14, 23, 0⟩, ⟨20, 8, 9, 0⟩, ⟨21, 2, 8, 0⟩, ⟨22, 2, 12, 0⟩] = true := by decide

theorem certificate_30 : explicitPremises 8 2 3
  [⟨0, 1, 0, 0⟩, ⟨1, 9, 3, 0⟩, ⟨2, 8, 8, 0⟩, ⟨3, 8, 8, 1⟩, ⟨4, 8, 8, 2⟩, ⟨5, 8, 8, 3⟩, ⟨6, 8, 8, 4⟩, ⟨7, 8, 8, 5⟩] = true := by decide

theorem certificate_31 : explicitPremises 9 3 2
  [⟨0, 10, 0, 0⟩, ⟨1, 1, 2, 0⟩, ⟨2, 10, 4, 0⟩, ⟨3, 1, 2, 0⟩, ⟨4, 10, 6, 0⟩, ⟨5, 1, 4, 0⟩, ⟨6, 10, 8, 0⟩, ⟨7, 1, 4, 0⟩, ⟨8, 10, 10, 0⟩] = true := by decide

theorem certificate_32 : explicitPremises 3 3 1
  [⟨0, 4, 0, 0⟩, ⟨1, 1, 2, 0⟩, ⟨2, 4, 3, 0⟩] = true := by decide

theorem certificate_33 : explicitPremises 4 2 2
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 2, 0⟩, ⟨2, 1, 3, 0⟩, ⟨3, 5, 4, 0⟩] = true := by decide

theorem certificate_34 : explicitPremises 9 3 2
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 4, 0⟩, ⟨2, 1, 4, 0⟩, ⟨3, 1, 4, 0⟩, ⟨4, 10, 5, 0⟩, ⟨5, 1, 4, 0⟩, ⟨6, 1, 4, 0⟩, ⟨7, 1, 4, 0⟩, ⟨8, 1, 4, 0⟩] = true := by decide

theorem certificate_35 : explicitPremises 27 3 3
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 13, 0⟩, ⟨2, 1, 13, 0⟩, ⟨3, 1, 13, 0⟩, ⟨4, 28, 5, 0⟩, ⟨5, 1, 13, 0⟩, ⟨6, 1, 13, 0⟩, ⟨7, 1, 13, 0⟩, ⟨8, 1, 13, 0⟩, ⟨9, 1, 13, 0⟩, ⟨10, 28, 11, 0⟩, ⟨11, 1, 13, 0⟩, ⟨12, 28, 13, 0⟩, ⟨13, 28, 14, 0⟩, ⟨14, 28, 15, 0⟩, ⟨15, 1, 13, 0⟩, ⟨16, 28, 17, 0⟩, ⟨17, 1, 13, 0⟩, ⟨18, 1, 13, 0⟩, ⟨19, 1, 13, 0⟩, ⟨20, 1, 13, 0⟩, ⟨21, 1, 13, 0⟩, ⟨22, 28, 23, 0⟩, ⟨23, 1, 13, 0⟩, ⟨24, 1, 13, 0⟩, ⟨25, 1, 13, 0⟩, ⟨26, 1, 13, 0⟩] = true := by decide

theorem certificate_36 : unitFamilyPremises 81 3 4 = true := by decide

theorem certificate_37 : unitFamilyPremises 243 3 5 = true := by decide

theorem certificate_38 : unitFamilyPremises 729 3 6 = true := by decide

theorem certificate_39 : unitFamilyPremises 2187 3 7 = true := by decide

theorem certificate_40 : unitFamilyPremises 6561 3 8 = true := by decide

theorem certificate_41 : unitFamilyPremises 19683 3 9 = true := by decide

theorem certificate_42 : unitFamilyPremises 59049 3 10 = true := by decide

theorem certificate_43 : explicitPremises 4 2 2
  [⟨0, 1, 0, 0⟩, ⟨1, 5, 2, 0⟩, ⟨2, 5, 3, 0⟩, ⟨3, 1, 1, 0⟩] = true := by decide

theorem certificate_44 : explicitPremises 8 2 3
  [⟨0, 1, 0, 0⟩, ⟨1, 9, 2, 0⟩, ⟨2, 9, 3, 0⟩, ⟨3, 1, 1, 0⟩, ⟨4, 9, 5, 0⟩, ⟨5, 1, 1, 0⟩, ⟨6, 1, 1, 0⟩, ⟨7, 9, 8, 0⟩] = true := by decide

theorem certificate_45 : explicitPremises 16 2 4
  [⟨0, 1, 0, 0⟩, ⟨1, 17, 2, 0⟩, ⟨2, 17, 3, 0⟩, ⟨3, 1, 1, 0⟩, ⟨4, 17, 5, 0⟩, ⟨5, 1, 1, 0⟩, ⟨6, 1, 1, 0⟩, ⟨7, 17, 8, 0⟩, ⟨8, 17, 9, 0⟩, ⟨9, 1, 1, 0⟩, ⟨10, 1, 1, 0⟩, ⟨11, 17, 12, 0⟩, ⟨12, 1, 1, 0⟩, ⟨13, 17, 14, 0⟩, ⟨14, 17, 15, 0⟩, ⟨15, 1, 1, 0⟩] = true := by decide

theorem certificate_46 : unitFamilyPremises 32 2 5 = true := by decide

theorem certificate_47 : unitFamilyPremises 64 2 6 = true := by decide

theorem certificate_48 : unitFamilyPremises 128 2 7 = true := by decide

theorem certificate_49 : unitFamilyPremises 256 2 8 = true := by decide

theorem certificate_50 : unitFamilyPremises 512 2 9 = true := by decide

theorem certificate_51 : unitFamilyPremises 1024 2 10 = true := by decide

theorem certificate_52 : explicitPremises 6 2 1
  [⟨0, 7, 0, 0⟩, ⟨1, 7, 2, 0⟩, ⟨2, 7, 3, 0⟩, ⟨3, 1, 1, 0⟩, ⟨4, 7, 5, 0⟩, ⟨5, 1, 1, 0⟩] = true := by decide

theorem certificate_53 : explicitPremises 9 3 2
  [⟨0, 10, 0, 0⟩, ⟨1, 1, 3, 0⟩, ⟨2, 1, 3, 0⟩, ⟨3, 10, 4, 0⟩, ⟨4, 10, 5, 0⟩, ⟨5, 1, 3, 0⟩, ⟨6, 10, 7, 0⟩, ⟨7, 19, 15, 0⟩, ⟨8, 10, 9, 0⟩] = true := by decide

theorem certificate_54 : explicitPremises 13 13 1
  [⟨0, 1, 0, 0⟩, ⟨1, 14, 2, 0⟩, ⟨2, 1, 1, 0⟩, ⟨3, 1, 1, 0⟩, ⟨4, 14, 5, 0⟩, ⟨5, 1, 1, 0⟩, ⟨6, 14, 7, 0⟩, ⟨7, 1, 1, 0⟩, ⟨8, 1, 1, 0⟩, ⟨9, 14, 10, 0⟩, ⟨10, 1, 1, 0⟩, ⟨11, 1, 1, 0⟩, ⟨12, 14, 13, 0⟩] = true := by decide

theorem certificate_55 : explicitPremises 16 2 4
  [⟨0, 1, 0, 0⟩, ⟨1, 17, 2, 0⟩, ⟨2, 17, 3, 0⟩, ⟨3, 1, 8, 0⟩, ⟨4, 17, 5, 0⟩, ⟨5, 17, 6, 0⟩, ⟨6, 1, 8, 0⟩, ⟨7, 1, 8, 0⟩, ⟨8, 17, 9, 0⟩, ⟨9, 17, 10, 0⟩, ⟨10, 17, 11, 0⟩, ⟨11, 1, 8, 0⟩, ⟨12, 1, 8, 0⟩, ⟨13, 17, 14, 0⟩, ⟨14, 1, 8, 0⟩, ⟨15, 1, 8, 0⟩] = true := by decide

theorem certificate_56 : explicitPremises 5 5 1
  [⟨0, 3, 0, 0⟩, ⟨1, 3, 2, 0⟩, ⟨2, 9, 4, 0⟩, ⟨3, 3, 2, 0⟩, ⟨4, 3, 3, 0⟩] = true := by decide

theorem certificate_57 : explicitPremises 7 7 1
  [⟨0, 1, 0, 0⟩, ⟨1, 8, 2, 0⟩, ⟨2, 1, 3, 0⟩, ⟨3, 15, 7, 0⟩, ⟨4, 1, 3, 0⟩, ⟨5, 8, 6, 0⟩, ⟨6, 1, 3, 0⟩] = true := by decide

theorem certificate_58 : explicitPremises 8 2 3
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 3, 0⟩, ⟨2, 1, 3, 0⟩, ⟨3, 9, 4, 0⟩, ⟨4, 1, 3, 0⟩, ⟨5, 9, 6, 0⟩, ⟨6, 9, 7, 0⟩, ⟨7, 17, 15, 0⟩] = true := by decide

theorem certificate_59 : explicitPremises 16 2 4
  [⟨0, 1, 0, 0⟩, ⟨1, 1, 8, 0⟩, ⟨2, 17, 3, 0⟩, ⟨3, 1, 8, 0⟩, ⟨4, 1, 8, 0⟩, ⟨5, 1, 8, 0⟩, ⟨6, 17, 7, 0⟩, ⟨7, 1, 8, 0⟩, ⟨8, 33, 17, 0⟩, ⟨9, 1, 8, 0⟩, ⟨10, 17, 11, 0⟩, ⟨11, 1, 8, 0⟩, ⟨12, 1, 8, 0⟩, ⟨13, 1, 8, 0⟩, ⟨14, 17, 15, 0⟩, ⟨15, 1, 8, 0⟩] = true := by decide

#print axioms certificate_00

#print axioms certificate_01

#print axioms certificate_02

#print axioms certificate_03

#print axioms certificate_04

#print axioms certificate_05

#print axioms certificate_06

#print axioms certificate_07

#print axioms certificate_08

#print axioms certificate_09

#print axioms certificate_10

#print axioms certificate_11

#print axioms certificate_12

#print axioms certificate_13

#print axioms certificate_14

#print axioms certificate_15

#print axioms certificate_16

#print axioms certificate_17

#print axioms certificate_18

#print axioms certificate_19

#print axioms certificate_20

#print axioms certificate_21

#print axioms certificate_22

#print axioms certificate_23

#print axioms certificate_24

#print axioms certificate_25

#print axioms certificate_26

#print axioms certificate_27

#print axioms certificate_28

#print axioms certificate_29

#print axioms certificate_30

#print axioms certificate_31

#print axioms certificate_32

#print axioms certificate_33

#print axioms certificate_34

#print axioms certificate_35

#print axioms certificate_36

#print axioms certificate_37

#print axioms certificate_38

#print axioms certificate_39

#print axioms certificate_40

#print axioms certificate_41

#print axioms certificate_42

#print axioms certificate_43

#print axioms certificate_44

#print axioms certificate_45

#print axioms certificate_46

#print axioms certificate_47

#print axioms certificate_48

#print axioms certificate_49

#print axioms certificate_50

#print axioms certificate_51

#print axioms certificate_52

#print axioms certificate_53

#print axioms certificate_54

#print axioms certificate_55

#print axioms certificate_56

#print axioms certificate_57

#print axioms certificate_58

#print axioms certificate_59

end GFGCF.Catalogue
