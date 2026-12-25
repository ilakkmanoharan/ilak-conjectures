import GFGCF

namespace GFGCF.SupercriticalPressure

/-- Truncated version of the geometric difference recurrence. -/
theorem finite_power_recurrence (u d : Nat) (H : Nat → Nat) :
    ∀ k, (∀ t, t < k → d * H (t+1) = u * H t) →
      d^k * H k = u^k * H 0 := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro h
    have hh := ih (fun t ht => h t (by omega))
    calc
      d^(k+1) * H (k+1) = d^k * (d * H (k+1)) := by
        rw [Nat.pow_succ, Nat.mul_assoc]
      _ = d^k * (u * H k) := by rw [h k (by omega)]
      _ = u * (d^k * H k) := by ac_rfl
      _ = u * (u^k * H 0) := by rw [hh]
      _ = u^(k+1) * H 0 := by rw [Nat.pow_succ]; ac_rfl

theorem finite_denominator_dvd (u d : Nat) (H : Nat → Nat) (k : Nat)
    (hc : Nat.gcd d u = 1)
    (h : ∀ t, t < k → d * H (t+1) = u * H t) :
    d^k ∣ H 0 := by
  have hcp : Nat.gcd (d^k) (u^k) = 1 :=
    Nat.pow_gcd_pow_of_gcd_eq_one hc
  exact GFGCF.gcd_cancel_dvd hcp
    ⟨H k, (finite_power_recurrence u d H k h).symm⟩

/-- A finite repeated rational affine block forces a denominator power
    to divide the first endpoint displacement. h copies use k=h-1. -/
theorem repeated_block_dvd (g u d k : Nat) (B : Int) (X : Nat → Int)
    (hg : 0 < g) (hc : Nat.gcd d u = 1)
    (h : ∀ t, t ≤ k → ((g : Int)*(d : Int)) * X (t+1) =
                          ((g : Int)*(u : Int)) * X t + B) :
    d^k ∣ (X 1 - X 0).natAbs := by
  let H := fun t : Nat => X (t+1) - X t
  have hr : ∀ t, t < k → (d : Int)*H (t+1) = (u : Int)*H t := by
    intro t ht
    have he : ((g : Int)*(d : Int)) * (X (t+1+1)-X (t+1)) =
        ((g : Int)*(u : Int)) * (X (t+1)-X t) := by
      rw [Int.mul_sub, Int.mul_sub, h (t+1) (by omega), h t (by omega)]
      omega
    apply Int.eq_of_mul_eq_mul_left (a := (g : Int)) (by omega)
    simpa only [H, ← Int.mul_assoc] using he
  have hn : ∀ t, t < k → d*(H (t+1)).natAbs = u*(H t).natAbs := by
    intro t ht
    simpa only [Int.natAbs_mul, Int.natAbs_ofNat] using
      congrArg Int.natAbs (hr t ht)
  exact finite_denominator_dvd u d (fun t => (H t).natAbs) k hc hn

theorem repeated_block_bound (g u d k : Nat) (B : Int) (X : Nat → Int)
    (hg : 0 < g) (hc : Nat.gcd d u = 1)
    (h : ∀ t, t ≤ k → ((g : Int)*(d : Int)) * X (t+1) =
                          ((g : Int)*(u : Int)) * X t + B)
    (hne : X 1 ≠ X 0) :
    d^k ≤ (X 1 - X 0).natAbs := by
  apply Nat.le_of_dvd _ (repeated_block_dvd g u d k B X hg hc h)
  have hpos : (X 1 - X 0).natAbs ≠ 0 := by
    intro hz
    have he := Int.natAbs_eq_zero.mp hz
    omega
  omega

/-- Affine alignment of a complete word cylinder after one block. -/
theorem cylinder_endpoint_shift (A D : Nat) (B x y k M F : Int)
    (hA : (A : Int)*M = (D : Int)*F)
    (hx : (D : Int)*y = (A : Int)*x+B) :
    (D : Int)*(y+F*k) = (A : Int)*(x+M*k)+B := by
  rw [Int.mul_add, Int.mul_add, hx]
  have hh : (D : Int)*(F*k) = (A : Int)*(M*k) := by
    rw [← Int.mul_assoc, ← hA, Int.mul_assoc]
  rw [hh]
  omega

/-- Recurrence-count bridge: repeatedly accounting for a half-scale image
    telescopes exactly. This is finite natural-number counting only. -/
def cost (B : Nat → Nat) (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => B n + cost B (n/2) k

def halve (n : Nat) : Nat → Nat
  | 0 => n
  | k+1 => halve (n/2) k

theorem halving_count (C B : Nat → Nat)
    (h : ∀ n, C n ≤ C (n/2)+B n) :
    ∀ k n, C n ≤ C (halve n k)+cost B n k := by
  intro k
  induction k with
  | zero => intro n; simp [cost, halve]
  | succ k ih =>
    intro n
    have h1 := h n
    have h2 := ih (n/2)
    simp only [cost, halve]
    omega

/-- Arithmetic input to the packed run-length bound for neutral motifs. -/
theorem capped_run_sum (L : Nat → Nat) (b c : Nat)
    (h : ∀ j, L j ≤ b+c*j) :
    ∀ k, (List.range k).foldl (fun s j => s+L j) 0 ≤ k*(b+c*k) := by
  intro k
  have aux : ∀ (xs : List Nat) (s : Nat), (∀ j ∈ xs, j < k) →
      xs.foldl (fun a j => a+L j) s ≤ s+xs.length*(b+c*k) := by
    intro xs
    induction xs with
    | nil => intro s _; simp
    | cons j js ih =>
      intro s hj
      have h1 : j < k := hj j (by simp)
      have h2 := ih (s+L j) (fun v hv => hj v (by simp [hv]))
      have h3 := Nat.mul_le_mul_left c (Nat.le_of_lt h1)
      have h4 := h j
      simp only [List.foldl_cons, List.length_cons, Nat.add_mul]
      omega
  simpa using aux (List.range k) 0 (fun j hj => List.mem_range.mp hj)

#print axioms finite_power_recurrence
#print axioms finite_denominator_dvd
#print axioms repeated_block_dvd
#print axioms repeated_block_bound
#print axioms cylinder_endpoint_shift
#print axioms halving_count
#print axioms capped_run_sum

end GFGCF.SupercriticalPressure
