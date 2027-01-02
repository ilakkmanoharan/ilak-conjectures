import DistinctCorrection
import PrefixClearance
namespace CSAD18

theorem orbit_eq (n k : Nat) : orbit n k = CSAD17.orbit n k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [orbit,CSAD17.orbit,ih,T,CSAD17.T]

-- R4: direct invocation of the audited CSAD-17 finite-window trichotomy.
theorem drift_and_no_repeat_clear (n N B H : Nat)
    (hn : 2≤n) (hnN : n≤N) (hNB : N≤B)
    (hw : 4*N^2*H^3 < B^2)
    (hDrift : CSAD17.Survive n B →
      ∀ j, j≤B →
        (∀ i t, i<t → t<j → orbit n i≠orbit n t) →
        3^oddCount n j≤2^j*H)
    (hCycle : CSAD17.Survive n B →
      ∀ i j, i<j → j≤B → CSAD17.orbit n i≠CSAD17.orbit n j) :
    CSAD17.Clear n B := by
  by_cases hc : CSAD17.Clear n B
  · exact hc
  · have hs := (CSAD17.survive_iff_not_clear n B).2 hc
    rcases CSAD17.finite_window_trichotomy n B with h | he | hr
    · exact h
    · obtain ⟨j,hj,hescape⟩ := he
      have hsurv : ∀ t, t<j → n≤orbit n t := by
        intro t ht
        rw [orbit_eq]
        exact hs t (by omega)
      have hinj : ∀ i t, i<t → t<j → orbit n i≠orbit n t := by
        intro i t hit ht
        rw [orbit_eq,orbit_eq]
        exact hCycle hs i t hit (by omega)
      have hb := prefix_cube_bound n j hn hsurv hinj
      have hd := hDrift hs j hj hinj
      have ho := Nat.le_trans (odd_count_le n j) hj
      have hh := escape_from_drift n (oddCount n j) (2^j) (3^oddCount n j) H (orbit n j) N B
        hn hnN hNB ho (Nat.pow_pos (by decide)) hd hb hw
      rw [orbit_eq] at hh
      omega
    · obtain ⟨i,j,hij,hj,heq⟩ := hr
      exact False.elim (hCycle hs i j hij hj heq)

#print axioms orbit_eq
#print axioms drift_and_no_repeat_clear
end CSAD18
