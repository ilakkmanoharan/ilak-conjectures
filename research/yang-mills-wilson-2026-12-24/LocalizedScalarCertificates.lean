import Lean

/-! Core, division-free certificate arithmetic for the connected Wilson localization
packet. Every variable is a natural numerator; the caller supplies the scaled
inequalities. These are scalar implications, NOT formalizations of Wilson
kernels, conditional expectation, or of the continuum mass gap. -/
namespace LemmaPilot.YMLocalized

/-- Multiply the two row comparisons before cancellation of positive denominators. -/
theorem ratio_product (m n a b c d : Nat)
    (h₁ : m*a ≤ n*b) (h₂ : m*c ≤ n*d) :
    m*m*a*c ≤ n*n*b*d := by
  have h := Nat.mul_le_mul h₁ h₂
  simpa only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using h

/-- Cross-multiplied conditional energy composition:
p/q is post/base, r/s is base/variance, and post <= total loss. -/
theorem compose_block_channel (p q r s base post variance loss : Nat)
    (hL : p*base ≤ q*post) (hG : r*variance ≤ s*base)
    (hE : post ≤ loss) :
    p*r*variance ≤ q*s*loss := by
  calc
    p*r*variance = p*(r*variance) := by ac_rfl
    _ ≤ p*(s*base) := Nat.mul_le_mul_left _ hG
    _ = s*(p*base) := by ac_rfl
    _ ≤ s*(q*post) := Nat.mul_le_mul_left _ hL
    _ ≤ s*(q*loss) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hE)
    _ = q*s*loss := by ac_rfl

/-- Cross-multiplied density ratio comparison of infimal energies:
actual post >= l * refPost, actual base <= h * refBase,
refPost >= (k/d)*refBase. -/
theorem density_transfer (l h k d refBase refPost base post : Nat)
    (h₁ : l*refPost ≤ post) (h₂ : base ≤ h*refBase)
    (h₃ : k*refBase ≤ d*refPost) :
    l*k*base ≤ h*d*post := by
  calc
    l*k*base ≤ (l*k)*(h*refBase) := Nat.mul_le_mul_left _ h₂
    _ = (l*h)*(k*refBase) := by ac_rfl
    _ ≤ (l*h)*(d*refPost) := Nat.mul_le_mul_left _ h₃
    _ = (h*d)*(l*refPost) := by ac_rfl
    _ ≤ (h*d)*post := Nat.mul_le_mul_left _ h₁

/-- Removing a bounded exceptional-pair energy leaves a relative good part. -/
theorem relative_good_part (d e good bad total : Nat)
    (he : e ≤ d) (hs : good+bad = total) (hb : d*bad ≤ e*total) :
    (d-e)*total ≤ d*good := by
  have h₁ : (d-e)*total+e*total = d*total := by
    rw [← Nat.add_mul, Nat.sub_add_cancel he]
  have h₂ : d*good+d*bad = d*total := by
    rw [← Nat.mul_add, hs]
  omega

/-- The same scalar error budget applied to an oscillation certificate:
delta * oscillation <= err * maximum. -/
theorem oscillation_lower (delta err minimum oscillation maximum : Nat)
    (he : err ≤ delta) (hs : minimum+oscillation = maximum)
    (h : delta*oscillation ≤ err*maximum) :
    (delta-err)*maximum ≤ delta*minimum :=
  relative_good_part delta err minimum oscillation maximum he hs h

/-- Scalar eigenvalue quotient comparison after min-max:
m/d <= lambda_top/lambda_top_ref; lambda_second<=lambda_second_ref.
No division needed in the audit. -/
theorem eigenvalue_ratio (m d top topRef second secondRef : Nat)
    (h₁ : m*topRef ≤ d*top) (h₂ : second ≤ secondRef) :
    m*topRef*second ≤ d*top*secondRef :=
  Nat.mul_le_mul h₁ h₂

#print axioms ratio_product
#print axioms compose_block_channel
#print axioms density_transfer
#print axioms relative_good_part
#print axioms oscillation_lower
#print axioms eigenvalue_ratio

end LemmaPilot.YMLocalized
