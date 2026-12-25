import GFGCF

namespace GFGCF.SymbolicSeparation

-- Exact divisibility for a reduced denominator, independent of logs/entropy.
theorem denominator_dvd_gap {v u x y : Nat}
    (hc : Nat.gcd v u = 1) (he : v*y = u*x) : v ∣ x := by
  have hd : v ∣ u*x := ⟨y, he.symm⟩
  exact GFGCF.gcd_cancel_dvd hc hd

/-- Same length-L affine itinerary: common offset cancels, and the reduced
    denominator divides the absolute difference of the two integer starts. -/
theorem same_affine_denominator_dvd (g u v : Nat) (B x y X Y : Int)
    (hg : 0 < g) (hc : Nat.gcd v u = 1)
    (hx : ((g : Int)*(v : Int))*X = ((g : Int)*(u : Int))*x+B)
    (hy : ((g : Int)*(v : Int))*Y = ((g : Int)*(u : Int))*y+B) :
    v ∣ (y-x).natAbs := by
  have he : ((g : Int)*(v : Int))*(Y-X) =
      ((g : Int)*(u : Int))*(y-x) := by
    rw [Int.mul_sub, Int.mul_sub, hy, hx]
    omega
  have hh : (v : Int)*(Y-X) = (u : Int)*(y-x) := by
    apply Int.eq_of_mul_eq_mul_left (a := (g : Int)) (by omega)
    simpa only [← Int.mul_assoc] using he
  have hn : v*(Y-X).natAbs = u*(y-x).natAbs := by
    simpa only [Int.natAbs_mul, Int.natAbs_ofNat] using congrArg Int.natAbs hh
  exact denominator_dvd_gap hc hn

theorem distinct_same_cylinder_gap {Q x y : Nat}
    (hlt : x < y) (hd : Q ∣ y-x) : Q ≤ y-x := by
  exact Nat.le_of_dvd (by omega) hd

theorem same_cylinder_span {Q lo hi x y : Nat}
    (hlo : lo ≤ x) (hxy : x < y) (hhi : y ≤ hi)
    (hd : Q ∣ y-x) : Q ≤ hi-lo := by
  have hg := distinct_same_cylinder_gap hxy hd
  omega

theorem separated_sequence_span (f : Nat → Nat) (Q : Nat)
    (hs : ∀ t, f t + Q ≤ f (t+1)) :
    ∀ k, f 0 + k*Q ≤ f k := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_mul]
    have h := hs k
    omega

#print axioms denominator_dvd_gap
#print axioms same_affine_denominator_dvd
#print axioms distinct_same_cylinder_gap
#print axioms same_cylinder_span
#print axioms separated_sequence_span

end GFGCF.SymbolicSeparation
