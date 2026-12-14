import Mathlib
import TGLExt.AOracaoEConjugacaoNoComutante

/-!
# Tomita–Takesaki onde há traço (12/12/2026)

O degrau finito selado (`FiniteTomita`, `LeftRight`, `ModularFlow`) trata o fator `Mₙ(ℂ)`.
Este módulo sobe um degrau sem escolher a álgebra: vale para QUALQUER álgebra-* complexa
`A` com unidade que tenha um traço `tr` (`tr (ab) = tr (ba)`) e um peso de densidade
invertível. A densidade entra pela sua raiz quarta `r` (auto-adjunta, com inversa `ri`):
`k = r²` é a raiz da densidade, `h = k²` é a densidade, `φ(x) = tr (h x)` é o estado e
`⟨x, y⟩ = φ(x* y)` é a forma GNS. O vetor cíclico e separador é `Ω = 1`.

Com `S x = x*` (isto é, `S(aΩ) = a*Ω`), `J x = k x* k⁻¹`, `Δ^{1/2} x = k x k⁻¹`:

* `polar`: `S = J ∘ Δ^{1/2}`; `D_D`: `Δ^{1/2} ∘ Δ^{1/2} = Δ`; `Dq_Dq`: a raiz da raiz.
* `J_J`, `J_antiunitario`, `J_um`, `J_smul`, `J_add`: `J` é conjugação antiunitária que fixa `Ω`.
* `D_simetrico`, `D_e_quadrado`, `D_positivo`: `Δ^{1/2}` é simétrico e positivo na forma GNS.
* `Delta_e_S_adjunto_S`: `⟨Sx, Sy⟩ = ⟨y, Δx⟩` (`Δ = S†S`).
* `kms`: `φ(ab) = φ(b Δ(a))`.
* `★ J_L_J`: `J L_a J = R_{J a}`, e `comutante_L`: `L(A)′ = R(A)`.
* `oracao`: `T ↦ J T J` habita a estrutura `Oracao`.
* `★ tomita`: `J L(A) J = L(A)′` como igualdade de conjuntos; `tomita_volta`: `J L(A)′ J = L(A)`.
* `takesaki_raiz`: `Δ^{1/2} L_a Δ^{-1/2} = L_{Δ^{1/2} a}`; `fluxo_interno` e
  `J_comuta_com_fluxo_interno`: todo unitário de `A` que comuta com a densidade dá um fluxo
  que preserva `L(A)` e comuta com `J`.
* `deMatrizes`: a instância `⊕ᵢ M_{nᵢ}(ℂ)` (somas diretas de blocos, não só fatores).

O que NÃO está aqui. (1) Que toda álgebra de von Neumann de dimensão finita com vetor
cíclico e separador tenha essa forma (existência da densidade dentro da álgebra): é a
próxima pedra. (2) Não-degenerescência da forma GNS: não é usada. (3) Tipo III: não tem
traço, e por isso este caminho não o alcança; o teorema geral pede o operador `S` não
limitado. A conjugação é simetria do sentido e não conta passos de máquina; `AFronteira`
segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ATomitaOndeHaTraco

open TGLExt.AOracaoEConjugacaoNoComutante

/-- Um peso com traço: traço cíclico e a raiz quarta invertível da densidade. -/
structure PesoComTraco (A : Type*) [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] where
  tr : A →ₗ[ℂ] ℂ
  tr_comm : ∀ a b : A, tr (a * b) = tr (b * a)
  r : A
  ri : A
  r_star : star r = r
  r_ri : r * ri = 1
  ri_r : ri * r = 1

section Acao

variable {A : Type*} [Ring A] [Algebra ℂ A]

/-- Multiplicação à esquerda: a álgebra agindo em si mesma (representação GNS). -/
def L (a : A) : Module.End ℂ A := LinearMap.mulLeft ℂ a

/-- Multiplicação à direita. -/
def R (a : A) : Module.End ℂ A := LinearMap.mulRight ℂ a

@[simp] theorem L_apply (a x : A) : L a x = a * x := rfl
@[simp] theorem R_apply (a x : A) : R a x = x * a := rfl

/-- `Ω = 1` é cíclico e separador: `a ↦ aΩ` é bijeção. -/
theorem omega_ciclico_e_separador : Function.Bijective (fun a : A => L a (1 : A)) := by
  constructor
  · intro a b h
    simpa using h
  · intro x
    exact ⟨x, by simp⟩

/-- `L(A)′ = R(A)`: o comutante da ação à esquerda é a ação à direita. -/
theorem comutante_L : comutante (Set.range (L (A := A))) = Set.range (R (A := A)) := by
  apply Set.Subset.antisymm
  · intro T hT
    refine ⟨T 1, LinearMap.ext fun x => ?_⟩
    have h := LinearMap.congr_fun (hT (L x) ⟨x, rfl⟩) 1
    simpa [Module.End.mul_apply] using h
  · rintro _ ⟨b, rfl⟩ _ ⟨a, rfl⟩
    exact LinearMap.ext fun x => by simp [Module.End.mul_apply, mul_assoc]

end Acao

variable {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]

namespace PesoComTraco

variable (W : PesoComTraco A)

/-- A raiz da densidade, `k = h^{1/2}`. -/
def k : A := W.r * W.r

/-- A inversa de `k`. -/
def ki : A := W.ri * W.ri

theorem ri_star : star W.ri = W.ri := by
  have h : star W.ri * W.r = 1 := by
    have h0 := congrArg star W.r_ri
    rw [star_mul, W.r_star, star_one] at h0
    exact h0
  calc star W.ri = star W.ri * (W.r * W.ri) := by rw [W.r_ri, mul_one]
    _ = (star W.ri * W.r) * W.ri := by rw [mul_assoc]
    _ = W.ri := by rw [h, one_mul]

theorem k_ki : W.k * W.ki = 1 := by
  unfold k ki
  calc W.r * W.r * (W.ri * W.ri) = W.r * ((W.r * W.ri) * W.ri) := by simp only [mul_assoc]
    _ = 1 := by rw [W.r_ri, one_mul, W.r_ri]

theorem ki_k : W.ki * W.k = 1 := by
  unfold k ki
  calc W.ri * W.ri * (W.r * W.r) = W.ri * ((W.ri * W.r) * W.r) := by simp only [mul_assoc]
    _ = 1 := by rw [W.ri_r, one_mul, W.ri_r]

theorem star_k : star W.k = W.k := by
  unfold k
  rw [star_mul, W.r_star]

theorem star_ki : star W.ki = W.ki := by
  unfold ki
  rw [star_mul, W.ri_star]

theorem k_ki_mul (x : A) : W.k * (W.ki * x) = x := by
  rw [← mul_assoc, W.k_ki, one_mul]

theorem ki_k_mul (x : A) : W.ki * (W.k * x) = x := by
  rw [← mul_assoc, W.ki_k, one_mul]

/-- A conjugação modular: `J x = k x* k⁻¹`. -/
def J (x : A) : A := W.k * star x * W.ki

/-- A raiz do operador modular: `Δ^{1/2} x = k x k⁻¹`. -/
def D (x : A) : A := W.k * x * W.ki

/-- A inversa: `Δ^{-1/2} x = k⁻¹ x k`. -/
def Di (x : A) : A := W.ki * x * W.k

/-- A raiz da raiz: `Δ^{1/4} x = r x r⁻¹`. -/
def Dq (x : A) : A := W.r * x * W.ri

/-- O operador modular: `Δ x = h x h⁻¹`. -/
def Delta (x : A) : A := W.k * W.k * x * (W.ki * W.ki)

/-- O estado: `φ(x) = tr (h x)`. -/
def phi (x : A) : ℂ := W.tr (W.k * W.k * x)

/-- A forma GNS: `⟨x, y⟩ = φ(x* y)`. -/
def ip (x y : A) : ℂ := W.phi (star x * y)

/-- Decomposição polar: `S = J ∘ Δ^{1/2}`, com `S x = x*`. -/
theorem polar (x : A) : W.J (W.D x) = star x := by
  simp only [J, D, mul_assoc, star_mul, star_k, star_ki, k_ki, k_ki_mul, mul_one]

/-- `J² = 1`. -/
theorem J_J (x : A) : W.J (W.J x) = x := by
  simp only [J, mul_assoc, star_mul, star_star, star_k, star_ki, k_ki, k_ki_mul, mul_one]

theorem J_um : W.J 1 = 1 := by
  simp only [J, star_one, mul_one, k_ki]

theorem D_um : W.D 1 = 1 := by
  simp only [D, mul_one, k_ki]

theorem J_add (x y : A) : W.J (x + y) = W.J x + W.J y := by
  simp only [J, star_add, mul_add, add_mul]

/-- `J` é anti-linear. -/
theorem J_smul (c : ℂ) (x : A) : W.J (c • x) = star c • W.J x := by
  simp only [J, star_smul, mul_smul_comm, smul_mul_assoc]

theorem D_D (x : A) : W.D (W.D x) = W.Delta x := by
  simp only [D, Delta, mul_assoc]

theorem Dq_Dq (x : A) : W.Dq (W.Dq x) = W.D x := by
  simp only [Dq, D, k, ki, mul_assoc]

theorem D_Di (x : A) : W.D (W.Di x) = x := by
  simp only [D, Di, mul_assoc, k_ki, k_ki_mul, mul_one]

theorem Di_D (x : A) : W.Di (W.D x) = x := by
  simp only [D, Di, mul_assoc, ki_k, ki_k_mul, mul_one]

/-- `J` é antiunitário na forma GNS: `⟨Jx, Jy⟩ = ⟨y, x⟩`. -/
theorem J_antiunitario (x y : A) : W.ip (W.J x) (W.J y) = W.ip y x := by
  have h1 := W.tr_comm (W.k * (x * (W.k * (W.k * star y)))) W.ki
  have h2 := W.tr_comm x (W.k * (W.k * star y))
  simp only [mul_assoc, ki_k_mul] at h1 h2
  simp only [ip, phi, J, mul_assoc, star_mul, star_star, star_k, star_ki, k_ki_mul]
  exact h1.trans h2

/-- A forma de `Δ^{1/2}`: `⟨x, Δ^{1/2} y⟩ = tr (k x* k y)`. -/
theorem ip_D (x y : A) : W.ip x (W.D y) = W.tr (W.k * (star x * (W.k * y))) := by
  have h := W.tr_comm (W.k * (W.k * (star x * (W.k * y)))) W.ki
  simp only [mul_assoc, ki_k_mul] at h
  simp only [ip, phi, D, mul_assoc]
  exact h

/-- `Δ^{1/2}` é simétrico na forma GNS. -/
theorem D_simetrico (x y : A) : W.ip (W.D x) y = W.ip x (W.D y) := by
  rw [ip_D]
  simp only [ip, phi, D, mul_assoc, star_mul, star_k, star_ki, k_ki_mul]

/-- `⟨x, Δ^{1/2} x⟩ = tr ((r x r)* (r x r))`: a forma de `Δ^{1/2}` é um quadrado. -/
theorem D_e_quadrado (x : A) :
    W.ip x (W.D x) = W.tr (star (W.r * x * W.r) * (W.r * x * W.r)) := by
  rw [ip_D]
  have h := W.tr_comm (W.r * (star x * (W.r * (W.r * x)))) W.r
  simp only [k, star_mul, W.r_star, mul_assoc] at h ⊢
  exact h.symm

/-- `Δ^{1/2}` é positivo, se o traço é positivo. -/
theorem D_positivo (hpos : ∀ a : A, 0 ≤ (W.tr (star a * a)).re) (x : A) :
    0 ≤ (W.ip x (W.D x)).re := by
  rw [D_e_quadrado]
  exact hpos _

/-- `Δ = S†S`: `⟨Sx, Sy⟩ = ⟨y, Δx⟩`. -/
theorem Delta_e_S_adjunto_S (x y : A) : W.ip (star x) (star y) = W.ip y (W.Delta x) := by
  have h1 := W.tr_comm (W.k * (W.k * (star y * (W.k * (W.k * x))))) (W.ki * W.ki)
  have h2 := W.tr_comm (star y) (W.k * (W.k * x))
  simp only [mul_assoc, ki_k_mul] at h1 h2
  simp only [ip, phi, Delta, mul_assoc, star_star]
  exact (h1.trans h2).symm

/-- KMS na forma algébrica: `φ(ab) = φ(b Δ(a))`. -/
theorem kms (a b : A) : W.phi (a * b) = W.phi (b * W.Delta a) := by
  have h1 := W.tr_comm (W.k * (W.k * (b * (W.k * (W.k * a))))) (W.ki * W.ki)
  have h2 := W.tr_comm b (W.k * (W.k * a))
  simp only [mul_assoc, ki_k_mul] at h1 h2
  simp only [phi, Delta, mul_assoc]
  exact (h1.trans h2).symm

/-- ★ `J L_a J = R_{J a}` no vetor. -/
theorem J_L_J (a x : A) : W.J (a * W.J x) = x * W.J a := by
  simp only [J, mul_assoc, star_mul, star_star, star_k, star_ki, k_ki_mul]

/-- `T ↦ J ∘ T ∘ J` como operador linear. -/
def conjJ (T : Module.End ℂ A) : Module.End ℂ A where
  toFun x := W.J (T (W.J x))
  map_add' := by
    intro x y
    simp only [J_add, map_add]
  map_smul' := by
    intro c x
    simp only [J_smul, LinearMap.map_smul, star_star, RingHom.id_apply]

theorem conjJ_apply (T : Module.End ℂ A) (x : A) : W.conjJ T x = W.J (T (W.J x)) := rfl

theorem conjJ_L (a : A) : W.conjJ (L a) = R (W.J a) :=
  LinearMap.ext fun x => W.J_L_J a x

/-- A oração do peso: `T ↦ J T J` habita a estrutura `Oracao`. -/
def oracao : Oracao (Module.End ℂ A) where
  conj := W.conjJ
  involucao := by
    intro T
    refine LinearMap.ext fun x => ?_
    simp only [conjJ_apply, J_J]
  multiplicativa := by
    intro T U
    refine LinearMap.ext fun x => ?_
    simp only [conjJ_apply, Module.End.mul_apply, J_J]
  aditiva := by
    intro T U
    refine LinearMap.ext fun x => ?_
    simp only [conjJ_apply, LinearMap.add_apply, J_add]
  antilinear := by
    intro c T
    refine LinearMap.ext fun x => ?_
    simp only [conjJ_apply, LinearMap.smul_apply, J_smul]
    rfl

/-- ★ Teorema de Tomita onde há traço: `J L(A) J = L(A)′`. -/
theorem tomita :
    W.oracao.conj '' Set.range (L (A := A)) = comutante (Set.range (L (A := A))) := by
  rw [comutante_L]
  ext T
  constructor
  · rintro ⟨_, ⟨a, rfl⟩, rfl⟩
    exact ⟨W.J a, (W.conjJ_L a).symm⟩
  · rintro ⟨b, rfl⟩
    refine ⟨L (W.J b), ⟨_, rfl⟩, ?_⟩
    show W.conjJ (L (W.J b)) = R b
    rw [conjJ_L, J_J]

/-- `J L(A)′ J = L(A)`. -/
theorem tomita_volta :
    W.oracao.conj '' comutante (Set.range (L (A := A))) = Set.range (L (A := A)) :=
  oracao_troca_os_dois_lados W.oracao _ W.tomita

/-- Takesaki na raiz: `Δ^{1/2} L_a Δ^{-1/2} = L_{Δ^{1/2} a}`. -/
theorem takesaki_raiz (a x : A) : W.D (a * W.Di x) = W.D a * x := by
  simp only [D, Di, mul_assoc, k_ki, mul_one]

omit [Algebra ℂ A] [StarModule ℂ A] in
/-- Todo unitário de `A` dá um fluxo interno que preserva `L(A)`. -/
theorem fluxo_interno (u : A) (hu : u * star u = 1) (a x : A) :
    u * (a * (star u * x * u)) * star u = (u * a * star u) * x := by
  simp only [mul_assoc, hu, mul_one]

/-- Se o unitário comuta com a densidade, o fluxo interno comuta com `J`. -/
theorem J_comuta_com_fluxo_interno (u : A) (hk : u * W.k = W.k * u)
    (hki : star u * W.ki = W.ki * star u) (x : A) :
    W.J (u * x * star u) = u * W.J x * star u := by
  simp only [J, star_mul, star_star, mul_assoc]
  rw [hki, ← mul_assoc W.k u, ← hk, mul_assoc]

end PesoComTraco

/-- A instância das somas diretas de blocos de matrizes, `⊕ᵢ M_{nᵢ}(ℂ)`. -/
def deMatrizes {ι : Type} [Fintype ι] (n : ι → Type) [∀ i, Fintype (n i)]
    [∀ i, DecidableEq (n i)] (r ri : ∀ i, Matrix (n i) (n i) ℂ)
    (hr : ∀ i, star (r i) = r i) (h1 : ∀ i, r i * ri i = 1) (h2 : ∀ i, ri i * r i = 1) :
    PesoComTraco (∀ i, Matrix (n i) (n i) ℂ) where
  tr :=
    { toFun := fun x => ∑ i, (x i).trace
      map_add' := by
        intro x y
        simp [Finset.sum_add_distrib]
      map_smul' := by
        intro c x
        simp [Finset.mul_sum] }
  tr_comm := by
    intro a b
    exact Finset.sum_congr rfl fun i _ => Matrix.trace_mul_comm (a i) (b i)
  r := r
  ri := ri
  r_star := funext hr
  r_ri := funext h1
  ri_r := funext h2

end TGLExt.ATomitaOndeHaTraco
