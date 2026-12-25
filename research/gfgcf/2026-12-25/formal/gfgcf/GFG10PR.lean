import GFGCF

namespace GFGCF.CriticalPressure

-- Abstract integer-valued potentials.  The real/logarithmic application
-- is given in the research note, not asserted to be kernel formalized.
def isum (f : Nat → Int) : Nat → Int
  | 0 => 0
  | k+1 => isum f k + f k

theorem isum_sub (f g : Nat → Int) : ∀ k,
    isum (fun j => f j - g j) k = isum f k - isum g k := by
  intro k
  induction k with
  | zero => simp [isum]
  | succ k ih =>
    simp only [isum, ih]
    omega

theorem isum_split (f : Nat → Int) (a : Nat) : ∀ b,
    isum f (a+b) = isum f a + isum (fun j => f (a+j)) b := by
  intro b
  induction b with
  | zero => simp [isum]
  | succ b ih =>
    rw [Nat.add_succ]
    change isum f (a+b) + f (a+b) =
      isum f a + (isum (fun j => f (a+j)) b + f (a+b))
    rw [ih]
    omega

theorem overlapping_window_identity (f : Nat → Int) (K L : Nat) :
    isum (fun j => f (j+L)-f j) K =
    isum (fun i => f (K+i)-f i) L := by
  have h1 := isum_split f L K
  have h2 := isum_split f K L
  have h3 : (fun j => f (j+L)) = (fun j => f (L+j)) := by
    funext j
    rw [Nat.add_comm j L]
  rw [isum_sub, isum_sub, h3]
  rw [Nat.add_comm L K] at h1
  omega

def countBad (bad : Nat → Bool) : Nat → Int
  | 0 => 0
  | k+1 => countBad bad k + if bad k then 1 else 0

theorem countBad_nonneg (bad : Nat → Bool) : ∀ k, 0 ≤ countBad bad k := by
  intro k
  induction k with
  | zero => simp [countBad]
  | succ k ih =>
    cases hb : bad k <;> simp [countBad,hb] <;> omega

theorem two_level_sum_bound (f : Nat → Int) (bad : Nat → Bool) (lo hi : Int)
    (h : ∀ j, f j ≤ if bad j then hi else lo) :
    ∀ k, isum f k ≤ (k : Int)*lo + countBad bad k*(hi-lo) := by
  intro k
  induction k with
  | zero => simp [isum,countBad]
  | succ k ih =>
    have hk := h k
    cases hb : bad k
    · simp [hb] at hk
      simp [isum,countBad,hb,Int.add_mul]
      omega
    · simp [hb] at hk
      simp [isum,countBad,hb,Int.add_mul]
      omega

-- All overlapping windows taken together can force a positive count of high
-- pressure windows; no independence of consecutive trajectory states is assumed.
theorem overlapping_bad_budget (f : Nat → Int) (bad : Nat → Bool)
    (K L : Nat) (lo hi E : Int)
    (hstep : ∀ j, f (j+L)-f j ≤ if bad j then hi else lo)
    (hboundary : -E ≤ isum (fun i => f (K+i)-f i) L) :
    -E ≤ (K : Int)*lo + countBad bad K*(hi-lo) := by
  have hh := two_level_sum_bound (fun j => f (j+L)-f j) bad lo hi hstep K
  rw [overlapping_window_identity f K L] at hh
  exact Int.le_trans hboundary hh

-- Pure counting bridge: if the number of high-pressure windows inside a
-- finite magnitude cutoff is at most R, the rest require visits outside.
theorem rare_windows_force_outside (B R O K : Nat)
    (hB : K ≤ B) (hcover : B ≤ R+O) (hR : R ≤ K) :
    K-R ≤ O := by omega

#print axioms isum_sub
#print axioms isum_split
#print axioms overlapping_window_identity
#print axioms countBad_nonneg
#print axioms two_level_sum_bound
#print axioms overlapping_bad_budget
#print axioms rare_windows_force_outside

end GFGCF.CriticalPressure
