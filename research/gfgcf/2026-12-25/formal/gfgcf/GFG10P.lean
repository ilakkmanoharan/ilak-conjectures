import GFGCF

namespace GFGCF.Pointwise

def prod (f : Nat → Nat) : Nat → Nat
  | 0 => 1
  | k+1 => prod f k * f k

-- y <= x permits a larger positive-offset relative correction.
theorem step_scaled_upper (m a c x y xp : Nat) (hy : y ≤ x)
    (h : m*xp ≤ a*x+c) : m*xp*y ≤ (a*y+c)*x := by
  calc
    m*xp*y ≤ (a*x+c)*y := Nat.mul_le_mul_right y h
    _ = a*x*y+c*y := by rw [Nat.add_mul]
    _ ≤ a*x*y+c*x := Nat.add_le_add_left (Nat.mul_le_mul_left c hy) _
    _ = (a*y+c)*x := by rw [Nat.add_mul]; ac_rfl

-- The exact product bound, including arbitrary positive lower-size witnesses.
theorem path_upper (m : Nat) (X Y A C : Nat → Nat)
    (hy : ∀ j, Y j ≤ X j)
    (hs : ∀ j, m*X (j+1) ≤ A j*X j+C j) :
    ∀ k, m^k*X k*prod Y k ≤ X 0*prod (fun j => A j*Y j+C j) k := by
  intro k
  induction k with
  | zero => simp [prod]
  | succ k ih =>
    simp only [Nat.pow_succ, prod]
    calc
      m^k*m*X (k+1)*(prod Y k*Y k) =
          (m^k*prod Y k)*(m*X (k+1)*Y k) := by ac_rfl
      _ ≤ (m^k*prod Y k)*((A k*Y k+C k)*X k) :=
        Nat.mul_le_mul_left _ (step_scaled_upper m (A k) (C k) (X k) (Y k) (X (k+1)) (hy k) (hs k))
      _ = (A k*Y k+C k)*(m^k*X k*prod Y k) := by ac_rfl
      _ ≤ (A k*Y k+C k)*(X 0*prod (fun j => A j*Y j+C j) k) :=
        Nat.mul_le_mul_left _ ih
      _ = X 0*(prod (fun j => A j*Y j+C j) k*(A k*Y k+C k)) := by ac_rfl

theorem survivor_product_bound (m : Nat) (X Y A C : Nat → Nat) (k : Nat)
    (hpos : 0 < X 0) (hn : X 0 ≤ X k)
    (hy : ∀ j, Y j ≤ X j) (hs : ∀ j, m*X (j+1) ≤ A j*X j+C j) :
    m^k*prod Y k ≤ prod (fun j => A j*Y j+C j) k := by
  have hh : X 0*(m^k*prod Y k) ≤ m^k*X k*prod Y k := by
    calc
      X 0*(m^k*prod Y k) = (m^k*prod Y k)*X 0 := by ac_rfl
      _ ≤ (m^k*prod Y k)*X k := Nat.mul_le_mul_left _ hn
      _ = m^k*X k*prod Y k := by ac_rfl
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans hh (path_upper m X Y A C hy hs k)) hpos

theorem weighted_upper (D : Nat) (X W : Nat → Nat)
    (hs : ∀ j, D*X (j+1) ≤ W j*X j) :
    ∀ k, D^k*X k ≤ X 0*prod W k := by
  intro k
  induction k with
  | zero => simp [prod]
  | succ k ih =>
    calc
      D^(k+1)*X (k+1) = D^k*(D*X (k+1)) := by rw [Nat.pow_succ, Nat.mul_assoc]
      _ ≤ D^k*(W k*X k) := Nat.mul_le_mul_left _ (hs k)
      _ = W k*(D^k*X k) := by ac_rfl
      _ ≤ W k*(X 0*prod W k) := Nat.mul_le_mul_left _ ih
      _ = X 0*prod W (k+1) := by simp only [prod]; ac_rfl

theorem weighted_lower (D : Nat) (X W : Nat → Nat)
    (hs : ∀ j, W j*X j ≤ D*X (j+1)) :
    ∀ k, X 0*prod W k ≤ D^k*X k := by
  intro k
  induction k with
  | zero => simp [prod]
  | succ k ih =>
    calc
      X 0*prod W (k+1) = W k*(X 0*prod W k) := by simp only [prod]; ac_rfl
      _ ≤ W k*(D^k*X k) := Nat.mul_le_mul_left _ ih
      _ = D^k*(W k*X k) := by ac_rfl
      _ ≤ D^k*(D*X (k+1)) := Nat.mul_le_mul_left _ (hs k)
      _ = D^(k+1)*X (k+1) := by rw [Nat.pow_succ, Nat.mul_assoc]

theorem cycle_product_interval (D : Nat) (X lo hi : Nat → Nat) (k : Nat)
    (hpos : 0 < X 0) (hcycle : X k = X 0)
    (hl : ∀ j, lo j*X j ≤ D*X (j+1))
    (hu : ∀ j, D*X (j+1) ≤ hi j*X j) :
    prod lo k ≤ D^k ∧ D^k ≤ prod hi k := by
  have l := weighted_lower D X lo hl k
  have u := weighted_upper D X hi hu k
  rw [hcycle, Nat.mul_comm (D^k) (X 0)] at l u
  exact ⟨Nat.le_of_mul_le_mul_left l hpos, Nat.le_of_mul_le_mul_left u hpos⟩

theorem orbit_mod_period (T : Nat → Nat) (n p : Nat) (hp : 0 < p)
    (hr : orbit T n p = n) : ∀ j, orbit T n j = orbit T n (j%p) := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    by_cases hlt : j < p
    · rw [Nat.mod_eq_of_lt hlt]
    · have he : j = p+(j-p) := by omega
      have hd : j-p < j := by omega
      have hm : j%p = (j-p)%p := by
        calc
          j%p = (p+(j-p))%p := by rw [← he]
          _ = (j-p)%p := Nat.add_mod_left p (j-p)
      calc
        orbit T n j = orbit T n (p+(j-p)) := congrArg (orbit T n) he
        _ = orbit T n (j-p) := by rw [orbit_add, hr]
        _ = orbit T n ((j-p)%p) := ih _ hd
        _ = orbit T n (j%p) := by rw [hm]

theorem competing_cycle_min_survives (T : Nat → Nat) (C : Nat → Prop)
    (n p : Nat) (hn : 0 < n) (hnC : ¬ C n) (hp : 0 < p)
    (hr : orbit T n p = n)
    (hmin : ∀ j, j < p → n ≤ orbit T n j)
    (havoid : ∀ j, j < p → ¬ C (orbit T n j)) :
    ∀ L, Survivor T C L n := by
  intro L
  refine ⟨hn, hnC, ?_⟩
  intro j _ _
  rw [orbit_mod_period T n p hp hr j]
  exact ⟨hmin _ (Nat.mod_lt _ hp), havoid _ (Nat.mod_lt _ hp)⟩

theorem finite_discharge_excludes_cycle_min (T : Nat → Nat) (C : Nat → Prop)
    (B L n p : Nat) (hfinite : ∀ s, s ≤ B → ¬ Survivor T C L s)
    (hn : 0 < n) (hnC : ¬ C n) (hp : 0 < p)
    (hr : orbit T n p = n)
    (hmin : ∀ j, j < p → n ≤ orbit T n j)
    (havoid : ∀ j, j < p → ¬ C (orbit T n j)) : B < n := by
  apply Classical.byContradiction
  intro h
  exact hfinite n (by omega) (competing_cycle_min_survives T C n p hn hnC hp hr hmin havoid L)

#print axioms step_scaled_upper
#print axioms path_upper
#print axioms survivor_product_bound
#print axioms weighted_upper
#print axioms weighted_lower
#print axioms cycle_product_interval
#print axioms orbit_mod_period
#print axioms competing_cycle_min_survives
#print axioms finite_discharge_excludes_cycle_min

end GFGCF.Pointwise
