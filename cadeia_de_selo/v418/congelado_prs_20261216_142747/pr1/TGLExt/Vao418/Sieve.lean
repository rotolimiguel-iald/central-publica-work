import TGLExt.Vao418.Response
set_option autoImplicit false
set_option maxHeartbeats 3000000
noncomputable section
namespace Gap418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset
variable {n : ℕ}

def tri : ℕ → ℕ
  | 0 => 0
  | d+1 => tri d + d

theorem tri_formula (d : ℕ) : 2*tri d + d = d*d := by
  induction d with
  | zero => rfl
  | succ d ih => rw [tri]; nlinarith

def kernel (a : ℝ) (c : ℕ) : ℕ → ℝ
  | 0 => 1
  | d+1 => (a^c-a^(d+1))/(1-a^(d+1)) * kernel a c d

def sieve (a : ℝ) (f : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, i => f i
  | d+1, i => (sieve a f d (i+1) - a^(d+1)*sieve a f d i)/(1-a^(d+1))

def sampleAt (φ : CNF n) (a : ℝ) (i : ℕ) := mass φ (a^i)
def count (φ : CNF n) : ℝ :=
  ∑ x : Fin n → Bool, if custoCNF φ x = 0 then (1:ℝ) else 0

theorem diagonal (φ : CNF n) (a : ℝ) (d i : ℕ) :
    sieve a (sampleAt φ a) d i =
    ∑ x : Fin n → Bool, kernel a (custoCNF φ x) d * (a^i)^custoCNF φ x := by
  induction d generalizing i with
  | zero => simp [sieve,sampleAt,mass,kernel]
  | succ d ih =>
    rw [sieve,ih,ih,Finset.mul_sum,← Finset.sum_sub_distrib,Finset.sum_div]
    apply Finset.sum_congr rfl
    intro x _
    rw [kernel,pow_succ a i,mul_pow,div_eq_mul_inv,div_eq_mul_inv]
    ring

theorem upper_power {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (d : ℕ) :
    a^(d+1) ≤ 1/2 := by
  have hh := pow_le_pow_of_le_one ha (show a ≤ 1 by linarith)
      (show 1 ≤ d+1 by omega)
  rw [pow_one] at hh
  exact hh.trans ha2

theorem keep_zero {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (d : ℕ) :
    kernel a 0 d = 1 := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [kernel,pow_zero,ih,mul_one,div_self]
    linarith [upper_power ha ha2 d]

theorem discard (a : ℝ) (c d : ℕ) (hc : 0 < c) (hd : c ≤ d) :
    kernel a c d = 0 := by
  induction d with
  | zero => omega
  | succ d ih =>
    rw [kernel]
    by_cases he : c = d+1
    · rw [he,sub_self,zero_div,zero_mul]
    · rw [ih (by omega),mul_zero]

theorem factor_bound {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (d c : ℕ)
    (h : d+1 ≤ c) :
    (2:ℝ)^d * |(a^c-a^(d+1))/(1-a^(d+1))| ≤ 1 := by
  have p : 0 < 1-a^(d+1) := by linarith [upper_power ha ha2 d]
  have le := pow_le_pow_of_le_one ha (show a ≤ 1 by linarith) h
  rw [abs_div,abs_of_pos p,abs_of_nonpos (sub_nonpos.mpr le),← mul_div_assoc,div_le_iff₀ p,one_mul]
  have hh : (2:ℝ)^d*a^(d+1) ≤ 1/2 := by
    rw [pow_succ,← mul_assoc,← mul_pow]
    exact (mul_le_of_le_one_left ha (pow_le_one₀ (by positivity) (by linarith))).trans ha2
  linarith [upper_power ha ha2 d,show (0:ℝ) ≤ 2^d*a^c by positivity]

theorem residual {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (d c : ℕ) (hc : 0 < c) :
    (2:ℝ)^tri d * |kernel a c d| ≤ 1 := by
  induction d with
  | zero => simp [tri,kernel]
  | succ d ih =>
    by_cases eq : c ≤ d+1
    · simp [discard a c _ hc eq]
    rw [kernel,tri,pow_add,abs_mul]
    calc
      _ = ((2:ℝ)^tri d * |kernel a c d|) *
          (2^d * |(a^c-a^(d+1))/(1-a^(d+1))|) := by ring
      _ ≤ 1 := mul_le_one₀ ih (by positivity) (factor_bound ha ha2 d c (by omega))

theorem count_error (φ : CNF n) {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (d : ℕ)
    (budget : n+3 ≤ tri d) :
    |sieve a (sampleAt φ a) d 0 - count φ| ≤ 1/8 := by
  have p : (0:ℝ) < 2^tri d := by positivity
  rw [diagonal,count,← Finset.sum_sub_distrib]
  simp only [pow_zero,one_pow,mul_one]
  apply (mul_le_mul_iff_right₀ p).mp
  calc
    _ ≤ (2:ℝ)^tri d * ∑ x : Fin n → Bool,
        |kernel a (custoCNF φ x) d - (if custoCNF φ x = 0 then 1 else 0)| :=
        mul_le_mul_of_nonneg_left (Finset.abs_sum_le_sum_abs _ _) p.le
    _ ≤ ∑ _x : Fin n → Bool, (1:ℝ) := by
      rw [Finset.mul_sum]
      apply Finset.sum_le_sum
      intro x _
      by_cases h : custoCNF φ x = 0
      · simp [h,keep_zero ha ha2]
      · rw [if_neg h,sub_zero]
        exact residual ha ha2 d _ (Nat.pos_of_ne_zero h)
    _ ≤ _ := by
      rw [Finset.sum_const,Finset.card_univ,Fintype.card_fun,Fintype.card_bool,
        Fintype.card_fin,nsmul_eq_mul]
      push_cast
      have h := pow_le_pow_right₀ (show (1:ℝ) ≤ 2 by norm_num) budget
      rw [pow_add] at h
      linarith

end Gap418

#print axioms Gap418.tri_formula
#print axioms Gap418.diagonal
#print axioms Gap418.upper_power
#print axioms Gap418.keep_zero
#print axioms Gap418.discard
#print axioms Gap418.factor_bound
#print axioms Gap418.residual
#print axioms Gap418.count_error
