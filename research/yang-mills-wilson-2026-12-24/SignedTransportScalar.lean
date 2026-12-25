import Lean

/-! Exact natural-number budget lemmas supporting the signed-certificate audit.
They are not formalizations of Hellinger affinity, Wilson integration,
the spectral theorem, or the actual uniform interacting gap. -/
namespace LemmaPilot.SignedTransport

theorem split_load_budget (localMass nonlocalMass n C extra : Nat)
    (hlocal : localMass * n * n ≤ C)
    (hnonlocal : nonlocalMass ≤ extra) :
    (localMass + nonlocalMass) * n * n ≤ C + extra * n * n := by
  simp only [Nat.add_mul]
  exact Nat.add_le_add hlocal
    (Nat.mul_le_mul_right n (Nat.mul_le_mul_right n hnonlocal))

theorem long_path_load (length n count : Nat)
    (h : n ≤ length) :
    n * n * count ≤ length * length * count := by
  have hsq : n*n ≤ length*length := by
    calc
      n*n ≤ length*n := Nat.mul_le_mul_right n h
      _ ≤ length*length := Nat.mul_le_mul_left length h
  exact Nat.mul_le_mul_right count hsq

theorem capacity_split (good localMass nonlocalMass C n extra : Nat)
    (hgood : good ≤ localMass + nonlocalMass)
    (hl : localMass*n*n ≤ C) (hn : nonlocalMass ≤ extra) :
    good*n*n ≤ C+extra*n*n := by
  calc
    good*n*n ≤ (localMass+nonlocalMass)*n*n :=
      Nat.mul_le_mul_right n (Nat.mul_le_mul_right n hgood)
    _ ≤ C+extra*n*n := split_load_budget localMass nonlocalMass n C extra hl hn

theorem summed_edge_budget (xs : List Nat) (load cap : Nat → Nat)
    (h : ∀ x ∈ xs, load x ≤ cap x) :
    (xs.map load).sum ≤ (xs.map cap).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons]
    apply Nat.add_le_add
    · exact h x (by simp)
    · apply ih
      intro y hy
      exact h y (by simp [hy])

theorem spread_denominator_budget (m b l A C : Nat)
    (h : m*A ≤ C*(b*l)) :
    m*A ≤ C*b*l := by
  rw [Nat.mul_assoc]
  exact h

theorem threshold_mass_budget (overlap bad good : Nat)
    (h : overlap ≤ bad + good) (hb : bad + bad ≤ overlap) :
    overlap ≤ good + good := by omega

#print axioms split_load_budget
#print axioms long_path_load
#print axioms capacity_split
#print axioms summed_edge_budget
#print axioms spread_denominator_budget
#print axioms threshold_mass_budget

end LemmaPilot.SignedTransport
