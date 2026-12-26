import Mathlib.Logic.Function.Iterate
import Mathlib.Data.Nat.Find
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic geometry of residue-affine iteration.
Research by Ilakkuvaselvi Manoharan (ORCID 0009-0008-8073-5416).
Lean drafting assisted by OpenAI ChatGPT/Codex. -/

namespace TensorGeometryRoadmap

open Function

theorem iterate_pos (T : ℕ → ℕ) (hpos : ∀ n, 0 < n → 0 < T n)
    (k n : ℕ) (hn : 0 < n) : 0 < (T^[k]) n := by
  induction k with
  | zero => simpa using hn
  | succ k ih => rw [iterate_succ_apply']; exact hpos _ ih

theorem energy_descent_implies_entry (T V : ℕ → ℕ) (C : Set ℕ)
    (hpos : ∀ n, 0 < n → 0 < T n)
    (hdesc : ∀ n, 0 < n → n ∉ C → ∃ k : ℕ,
      0 < k ∧ (V ((T^[k]) n) < V n ∨ (T^[k]) n ∈ C)) :
    ∀ n, 0 < n → ∃ k : ℕ, (T^[k]) n ∈ C := by
  have entry : ∀ e n : ℕ, V n = e → 0 < n → ∃ k : ℕ, (T^[k]) n ∈ C := by
    intro e
    induction e using Nat.strong_induction_on with
    | h e ih =>
      intro n he hn
      by_cases hc : n ∈ C
      · exact ⟨0, by simpa using hc⟩
      · obtain ⟨k, _, hk | hk⟩ := hdesc n hn hc
        · have hlt : V ((T^[k]) n) < e := by simpa only [he] using hk
          obtain ⟨j, hj⟩ := ih _ hlt _ rfl (iterate_pos T hpos k n hn)
          exact ⟨j + k, by simpa only [iterate_add_apply] using hj⟩
        · exact ⟨k, hk⟩
  exact fun n hn => entry (V n) n rfl hn

theorem eventual_descent_iff_entry (T : ℕ → ℕ) (C : Set ℕ)
    (hpos : ∀ n, 0 < n → 0 < T n) :
    (∀ n, 0 < n → n ∉ C → ∃ k : ℕ, 0 < k ∧ ((T^[k]) n < n ∨ (T^[k]) n ∈ C)) ↔
      (∀ n, 0 < n → ∃ k : ℕ, (T^[k]) n ∈ C) := by
  constructor
  · exact energy_descent_implies_entry T id C hpos
  · intro h n hn hnc
    obtain ⟨k, hk⟩ := h n hn
    cases k with
    | zero => exact (hnc (by simpa using hk)).elim
    | succ k => exact ⟨k + 1, Nat.succ_pos k, Or.inr hk⟩

theorem affine_compose (A B D a b m x y z : ℤ)
    (h₁ : D * y = A * x + B) (h₂ : m * z = a * y + b) :
    (m * D) * z = (a * A) * x + (a * B + D * b) := by
  calc
    (m * D) * z = D * (m * z) := by ring
    _ = a * (D * y) + D * b := by rw [h₂]; ring
    _ = (a * A) * x + (a * B + D * b) := by rw [h₁]; ring

theorem affine_endpoint_descends_iff (A B D n y : ℤ)
    (hD : 0 < D) (h : D * y = A * n + B) : y < n ↔ B < (D - A) * n := by
  have hm : D * y < D * n ↔ y < n := by
    constructor
    · intro hy
      by_contra! hny
      have hmul := Int.mul_le_mul_of_nonneg_left hny (Int.le_of_lt hD)
      omega
    · intro hy
      exact Int.mul_lt_mul_of_pos_left hy hD
  rw [← hm, h]
  constructor <;> intro hi <;> linarith [sub_mul D A n]

theorem affine_whole_set_descends_iff (A B D s : ℤ) (S : Set ℤ)
    (hmargin : 0 ≤ D - A) (hs : s ∈ S) (hmin : ∀ n ∈ S, s ≤ n) :
    (∀ n ∈ S, A * n + B < D * n) ↔ B < (D - A) * s := by
  constructor
  · intro h
    have hh := h s hs
    linarith [sub_mul D A s]
  · intro h n hn
    have hle := mul_le_mul_of_nonneg_left (hmin n hn) hmargin
    linarith [sub_mul D A n]

theorem affine_nat_descent (A B D s n : ℕ)
    (hs : s ≤ n) (hA : A < D) (hB : B < s * (D - A)) :
    A * n + B < D * n := by
  have hle := Nat.mul_le_mul_right (D - A) hs
  have hlt := lt_of_lt_of_le hB hle
  have hadd := Nat.add_lt_add_left hlt (A * n)
  rwa [Nat.mul_comm n (D - A), ← Nat.add_mul, Nat.add_comm A (D - A),
    Nat.sub_add_cancel (Nat.le_of_lt hA)] at hadd

theorem cycle_equation (A B D n : ℤ) : D * n = A * n + B ↔ (D - A) * n = B := by
  constructor <;> intro h <;> linarith [sub_mul D A n]

theorem least_stable_iff_common (S : ℕ → Set ℕ) (s : ℕ → ℕ)
    (hnest : ∀ {i j}, i ≤ j → S j ⊆ S i)
    (hs : ∀ k, s k ∈ S k) (hmin : ∀ k n, n ∈ S k → s k ≤ n) :
    (∃ K, ∀ j, K ≤ j → s j = s K) ↔ ∃ n, ∀ k, n ∈ S k := by
  classical
  constructor
  · rintro ⟨K, hK⟩
    refine ⟨s K, fun k => ?_⟩
    have h := hs (max k K)
    rw [hK (max k K) (le_max_right _ _)] at h
    exact hnest (le_max_left _ _) h
  · rintro ⟨n, hn⟩
    have hb : ∃ b : ℕ, ∀ k, s k ≤ b := ⟨n, fun k => hmin k n (hn k)⟩
    let b := Nat.find hb
    have hub : ∀ k, s k ≤ b := Nat.find_spec hb
    have htop : ∃ K, s K = b := by
      by_contra! hnob
      have hpos : 0 < b := by
        have h0 := hub 0
        have hne := hnob 0
        omega
      have hbelow : ∀ k, s k ≤ b - 1 := fun k => by have := hub k; have := hnob k; omega
      have hfind : b ≤ b - 1 := Nat.find_min' hb hbelow
      omega
    obtain ⟨K, hK⟩ := htop
    refine ⟨K, fun j hKj => le_antisymm ?_ (hmin K (s j) (hnest hKj (hs j)))⟩
    simpa only [hK] using hub j


end TensorGeometryRoadmap

#print axioms TensorGeometryRoadmap.energy_descent_implies_entry
#print axioms TensorGeometryRoadmap.eventual_descent_iff_entry
#print axioms TensorGeometryRoadmap.affine_compose
#print axioms TensorGeometryRoadmap.affine_endpoint_descends_iff
#print axioms TensorGeometryRoadmap.affine_whole_set_descends_iff
#print axioms TensorGeometryRoadmap.affine_nat_descent
#print axioms TensorGeometryRoadmap.cycle_equation
#print axioms TensorGeometryRoadmap.least_stable_iff_common
