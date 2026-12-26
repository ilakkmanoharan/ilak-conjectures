import Lean

/-!
Core Lean candidate: exact mixed-block words and finite-state weighted-walk
potential certificates. No assumption about a physical Yang-Mills model.
All multipliers are natural numerators with a common denominator d; bounds
are cross-multiplied, never computed with floats. The potential certificate
is sufficient for negative drift, not a proof that physical states admit it.
-/
namespace LemmaPilot.YMMixed

def countGood (good : Nat → Bool) : Nat → Nat
  | 0 => 0
  | n+1 => countGood good n + if good n then 1 else 0

def wordProd (good : Nat → Bool) (a b : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => wordProd good a b n * if good n then a else b

theorem countGood_le (good : Nat → Bool) : ∀ n, countGood good n ≤ n := by
  intro n
  induction n with
  | zero => simp [countGood]
  | succ n ih =>
    cases h : good n <;> simp [countGood, h] <;> omega

/-- Exact factorization by the numbers of good and bad blocks. -/
theorem word_factorization (good : Nat → Bool) (a b : Nat) :
    ∀ n, wordProd good a b n =
      a^(countGood good n) * b^(n-countGood good n) := by
  intro n
  induction n with
  | zero => simp [wordProd, countGood]
  | succ n ih =>
    have hc := countGood_le good n
    cases h : good n with
    | false =>
      have hsub : n+1-countGood good n = (n-countGood good n)+1 := by omega
      simp [wordProd, countGood, h, ih, hsub, Nat.pow_succ, Nat.mul_assoc]
    | true =>
      have hsub : n+1-(countGood good n+1) = n-countGood good n := by omega
      simp [wordProd, countGood, h, ih, hsub, Nat.pow_succ,
        Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

/-- An exact per-pair certificate: (a/d)(b/d) ≤ p/q,
encoded without division. Positivity of d and q is needed for the
ratio interpretation, not for the algebraic implication. -/
theorem paired_powers (a b d p q : Nat) (hp : q*a*b ≤ p*d*d) :
    ∀ n, q^n*a^n*b^n ≤ p^n*d^n*d^n := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      q^(n+1)*a^(n+1)*b^(n+1) =
          (q^n*a^n*b^n)*(q*a*b) := by simp only [Nat.pow_succ]; ac_rfl
      _ ≤ (p^n*d^n*d^n)*(p*d*d) := Nat.mul_le_mul ih hp
      _ = p^(n+1)*d^(n+1)*d^(n+1) := by simp only [Nat.pow_succ]; ac_rfl

/-- Any surplus good blocks preserve the paired bound when a ≤ d. -/
theorem paired_surplus (a b d p q n : Nat)
    (hp : q*a*b ≤ p*d*d) (ha : a ≤ d) :
    ∀ e, q^n*a^(n+e)*b^n ≤ p^n*d^(n+e)*d^n := by
  intro e
  induction e with
  | zero => simpa using paired_powers a b d p q hp n
  | succ e ih =>
    calc
      q^n*a^(n+(e+1))*b^n = (q^n*a^(n+e)*b^n)*a := by
        rw [← Nat.add_assoc, Nat.pow_succ]; ac_rfl
      _ ≤ (p^n*d^(n+e)*d^n)*d := Nat.mul_le_mul ih ha
      _ = p^n*d^(n+(e+1))*d^n := by
        rw [← Nat.add_assoc, Nat.pow_succ]; ac_rfl

/-- At least half good: pair each bad block with one good block. -/
theorem mixed_word_certificate (good : Nat → Bool) (a b d p q n : Nat)
    (hp : q*a*b ≤ p*d*d) (ha : a ≤ d)
    (density : n-countGood good n ≤ countGood good n) :
    q^(n-countGood good n) * wordProd good a b n ≤
      p^(n-countGood good n) * d^n := by
  let g := countGood good n
  let h := n-g
  let e := g-h
  have hc : g ≤ n := countGood_le good n
  have hd : h ≤ g := density
  have hg : h+e = g := by dsimp [e]; omega
  have hs : g+h = n := by dsimp [h]; omega
  have hpowers := paired_surplus a b d p q h hp ha e
  rw [hg] at hpowers
  have hprod : d^g*d^h = d^n := by
    rw [← Nat.pow_add, hs]
  rw [word_factorization]
  change q^h*(a^g*b^h) ≤ p^h*d^n
  calc
    q^h*(a^g*b^h) = q^h*a^g*b^h := by ac_rfl
    _ ≤ p^h*d^g*d^h := hpowers
    _ = p^h*d^n := by rw [Nat.mul_assoc, hprod]

def intPrefix (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => intPrefix f n + f n

/-- A checked local inequality along each edge gives a telescoping
negative-drift certificate for every admissible path. -/
theorem weighted_walk_potential {S : Type} (path : Nat → S)
    (w : S → S → Int) (potential : S → Int) (margin : Int)
    (edge : ∀ n, w (path n) (path (n+1)) + margin +
      potential (path (n+1)) ≤ potential (path n)) :
    ∀ n, intPrefix (fun i => w (path i) (path (i+1)) + margin) n +
      potential (path n) ≤ potential (path 0) := by
  intro n
  induction n with
  | zero => simp [intPrefix]
  | succ n ih =>
    have he := edge n
    simp only [intPrefix]
    omega

theorem intPrefix_add_constant (f : Nat → Int) (m : Int) :
    ∀ n, intPrefix (fun i => f i + m) n =
      intPrefix f n + (n : Int)*m := by
  intro n
  induction n with
  | zero => simp [intPrefix]
  | succ n ih =>
    simp only [intPrefix, ih]
    have hcast : ((n+1 : Nat) : Int) = (n : Int)+1 := by omega
    rw [hcast, Int.add_mul, Int.one_mul]
    omega

/-- A bounded potential turns negative adjusted drift into a uniform
linear weight bound, independently of path length. -/
theorem weighted_walk_uniform {S : Type} (path : Nat → S)
    (w : S → S → Int) (potential : S → Int)
    (margin lo hi : Int)
    (edge : ∀ n, w (path n) (path (n+1)) + margin +
      potential (path (n+1)) ≤ potential (path n))
    (lower : ∀ s, lo ≤ potential s) (upper : ∀ s, potential s ≤ hi) :
    ∀ n, intPrefix (fun i => w (path i) (path (i+1))) n ≤
      hi-lo-(n : Int)*margin := by
  intro n
  have h := weighted_walk_potential path w potential margin edge n
  rw [intPrefix_add_constant] at h
  have hlo := lower (path n)
  have hhi := upper (path 0)
  omega

/-- Positive row sums account for the total weight of all branches,
not just an individual path. List entries are (weight, value). -/
def rowSum : List (Nat × Nat) → Nat
  | [] => 0
  | z::zs => z.1 + rowSum zs

def rowDot : List (Nat × Nat) → Nat
  | [] => 0
  | z::zs => z.1*z.2 + rowDot zs

theorem row_dot_bound (xs : List (Nat × Nat)) (B : Nat)
    (hb : ∀ z ∈ xs, z.2 ≤ B) : rowDot xs ≤ rowSum xs * B := by
  induction xs with
  | nil => simp [rowDot, rowSum]
  | cons z zs ih =>
    have hz : z.2 ≤ B := hb z (by simp)
    have ht : ∀ y ∈ zs, y.2 ≤ B := by
      intro y hy
      exact hb y (by simp [hy])
    calc
      rowDot (z::zs) = z.1*z.2 + rowDot zs := rfl
      _ ≤ z.1*B + rowSum zs*B :=
        Nat.add_le_add (Nat.mul_le_mul_left _ hz) (ih ht)
      _ = rowSum (z::zs)*B := by simp [rowSum, Nat.add_mul]

/-- Cross-multiplied branching contraction at one layer. -/
theorem row_contraction (xs : List (Nat × Nat)) (B p q : Nat)
    (hb : ∀ z ∈ xs, z.2 ≤ B) (hrow : q*rowSum xs ≤ p) :
    q*rowDot xs ≤ p*B := by
  calc
    q*rowDot xs ≤ q*(rowSum xs*B) :=
      Nat.mul_le_mul_left _ (row_dot_bound xs B hb)
    _ = (q*rowSum xs)*B := by rw [Nat.mul_assoc]
    _ ≤ p*B := Nat.mul_le_mul_right _ hrow

/-- Stronger per-step uniform certificate. The previous pairing theorem
bounded the contraction per bad block and intentionally discarded surplus
good contraction. Here preserve a uniform rate in total word length:
a/d ≤ c/s and (a/d)(b/d) ≤ (c/s)^2. -/
theorem uniform_pair_surplus (a b d c s h : Nat)
    (pair : s^2*a*b ≤ c^2*d^2) (single : s*a ≤ c*d) :
    ∀ e, s^(h+h+e)*a^(h+e)*b^h ≤ c^(h+h+e)*d^(h+h+e) := by
  have hb : ∀ m : Nat, s^(m+m)*a^m*b^m ≤ c^(m+m)*d^(m+m) := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      have hm : (m+1)+(m+1) = m+m+2 := by omega
      rw [hm]
      calc
        s^(m+m+2)*a^(m+1)*b^(m+1) =
            (s^(m+m)*a^m*b^m)*(s^2*a*b) := by
              simp only [Nat.pow_add, Nat.pow_succ]; ac_rfl
        _ ≤ (c^(m+m)*d^(m+m))*(c^2*d^2) := Nat.mul_le_mul ih pair
        _ = c^(m+m+2)*d^(m+m+2) := by
              simp only [Nat.pow_add]; ac_rfl
  intro e
  induction e with
  | zero => simpa using hb h
  | succ e ih =>
    calc
      s^(h+h+(e+1))*a^(h+(e+1))*b^h =
          (s^(h+h+e)*a^(h+e)*b^h)*(s*a) := by
            simp only [← Nat.add_assoc, Nat.pow_succ]; ac_rfl
      _ ≤ (c^(h+h+e)*d^(h+h+e))*(c*d) := Nat.mul_le_mul ih single
      _ = c^(h+h+(e+1))*d^(h+h+(e+1)) := by
            simp only [← Nat.add_assoc, Nat.pow_succ]; ac_rfl

/-- Every mixed word with at least half good blocks has a uniform
per-block multiplier c/s, not merely a multiplier per bad block. -/
theorem uniform_word_certificate (good : Nat → Bool) (a b d c s n : Nat)
    (pair : s^2*a*b ≤ c^2*d^2) (single : s*a ≤ c*d)
    (density : n-countGood good n ≤ countGood good n) :
    s^n*wordProd good a b n ≤ c^n*d^n := by
  let g := countGood good n
  let h := n-g
  let e := g-h
  have hc : g ≤ n := countGood_le good n
  have hd : h ≤ g := density
  have hg : h+e = g := by dsimp [e]; omega
  have hn : h+h+e = n := by dsimp [h]; omega
  have hb := uniform_pair_surplus a b d c s h pair single e
  rw [hn, hg] at hb
  rw [word_factorization]
  change s^n*(a^g*b^h) ≤ c^n*d^n
  calc
    s^n*(a^g*b^h) = s^n*a^g*b^h := by ac_rfl
    _ ≤ c^n*d^n := hb

/-- Concrete exact certificate: good=1/2, bad=3/2, at least half good;
each whole word contracts no slower than (7/8)^n.
No floating-point arithmetic and no native_decide. -/
theorem mixed_half_threehalves (good : Nat → Bool) (n : Nat)
    (density : n-countGood good n ≤ countGood good n) :
    8^n*wordProd good 1 3 n ≤ 7^n*2^n := by
  apply uniform_word_certificate good 1 3 2 7 8 n
  · decide
  · decide
  · exact density

#print axioms uniform_pair_surplus
#print axioms uniform_word_certificate
#print axioms mixed_half_threehalves

#print axioms row_dot_bound
#print axioms row_contraction

#print axioms countGood_le
#print axioms word_factorization
#print axioms paired_powers
#print axioms paired_surplus
#print axioms mixed_word_certificate
#print axioms weighted_walk_potential
#print axioms intPrefix_add_constant
#print axioms weighted_walk_uniform
end LemmaPilot.YMMixed
