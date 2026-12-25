import Lean

/-! Exact scaled arithmetic supporting finite gap, overlap and path budgets.
No assertion of a verified Wilson spectral gap or full analytic formalization. -/
namespace LemmaPilot.MicroscopicCollective

theorem fine_coarse_scaled (fine coarse E u v k : Nat)
    (hf : u*fine ≤ E) (hc : v*coarse ≤ k*E) :
    (u*v)*(fine+coarse) ≤ (v+u*k)*E := by
  calc
    (u*v)*(fine+coarse) = (u*v)*fine+(u*v)*coarse := by rw [Nat.mul_add]
    _ = v*(u*fine)+u*(v*coarse) := by ac_rfl
    _ ≤ v*E+u*(k*E) := Nat.add_le_add
      (Nat.mul_le_mul_left _ hf) (Nat.mul_le_mul_left _ hc)
    _ = (v+u*k)*E := by rw [Nat.add_mul, Nat.mul_assoc]

theorem boundary_budget (out inn energy K bound : Nat)
    (h : out+inn ≤ energy) (hk : K ≤ bound) (hb : 1 ≤ bound) :
    out+K*inn ≤ bound*energy := by
  calc
    out+K*inn ≤ bound*out+bound*inn := Nat.add_le_add
      (by simpa using Nat.mul_le_mul_right out hb)
      (Nat.mul_le_mul_right _ hk)
    _ = bound*(out+inn) := by rw [Nat.mul_add]
    _ ≤ bound*energy := Nat.mul_le_mul_left _ h

theorem positive_overlap_loss (phase overlap : Nat)
    (hp : 0 < phase) (ho : 0 < overlap) : 0 < phase*overlap :=
  Nat.mul_pos hp ho

theorem anchor_energy (norm fluct anchor D B d E : Nat)
    (hn : D*norm ≤ D*fluct+anchor)
    (hf : B*fluct ≤ E) (ha : d*anchor ≤ E) :
    (B*d)*(D*norm) ≤ (d*D+B)*E := by
  calc
    (B*d)*(D*norm) ≤ (B*d)*(D*fluct+anchor) := Nat.mul_le_mul_left _ hn
    _ = (d*D)*(B*fluct)+B*(d*anchor) := by rw [Nat.mul_add]; ac_rfl
    _ ≤ (d*D)*E+B*E := Nat.add_le_add
      (Nat.mul_le_mul_left _ hf) (Nat.mul_le_mul_left _ ha)
    _ = (d*D+B)*E := by rw [Nat.add_mul]

theorem two_sign_budget (good plus minus : Nat)
    (h : good ≤ plus+minus) : good ≤ 2*max plus minus := by
  calc
    good ≤ plus+minus := h
    _ ≤ max plus minus + max plus minus :=
      Nat.add_le_add (Nat.le_max_left _ _) (Nat.le_max_right _ _)
    _ = 2*max plus minus := by omega

theorem path_edge_budget (weight load loss congestion : Nat)
    (hl : load ≤ congestion*weight) :
    load*loss ≤ congestion*(weight*loss) := by
  calc
    load*loss ≤ (congestion*weight)*loss := Nat.mul_le_mul_right _ hl
    _ = congestion*(weight*loss) := Nat.mul_assoc _ _ _

def flowLoad (edges : List (Nat × Nat × Nat)) : Nat :=
  (edges.map (fun e => e.1*e.2.2)).sum

def flowWeight (edges : List (Nat × Nat × Nat)) : Nat :=
  (edges.map (fun e => e.2.1*e.2.2)).sum

theorem finite_flow_sum (edges : List (Nat × Nat × Nat)) (C : Nat)
    (h : ∀ e ∈ edges, e.1 ≤ C*e.2.1) :
    flowLoad edges ≤ C * flowWeight edges := by
  induction edges with
  | nil => simp [flowLoad, flowWeight]
  | cons e rest ih =>
    have he := h e (by simp)
    have hr : ∀ x ∈ rest, x.1 ≤ C*x.2.1 :=
      fun x hx => h x (by simp [hx])
    change e.1*e.2.2 + flowLoad rest ≤ C*(e.2.1*e.2.2 + flowWeight rest)
    rw [Nat.mul_add]
    exact Nat.add_le_add (path_edge_budget _ _ _ _ he) (ih hr)

theorem microscopic_from_duration (gb g b : Nat)
    (h : gb ≤ b*g) (hl : 0 < gb) : 0 < g := by
  cases g with
  | zero =>
    simp at h
    omega
  | succ k => exact Nat.zero_lt_succ k

#print axioms fine_coarse_scaled
#print axioms boundary_budget
#print axioms positive_overlap_loss
#print axioms anchor_energy
#print axioms two_sign_budget
#print axioms path_edge_budget
#print axioms finite_flow_sum
#print axioms microscopic_from_duration

end LemmaPilot.MicroscopicCollective
