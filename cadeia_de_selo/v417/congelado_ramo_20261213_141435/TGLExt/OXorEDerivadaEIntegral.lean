import Mathlib

/-!
# XOR é derivada e integral (oficina, 12/12/2026)

Pedido do operador: formalizar o teorema fundamental discreto sobre `𝔽₂` (XOR como
derivada e como integral) e a matriz 4×4 do XOR, com `M² = I` e a comutação com a
conjugação.

Sobre sequências `ℕ → Bool`, com `xor` como soma:
* `soma f n` (a integral): o XOR acumulado de `f 0, …, f (n-1)`.
* `derivada g n = xor (g (n+1)) (g n)`.
* `★ derivada_da_soma`: `derivada (soma f) = f`.
* `★ soma_da_derivada`: `soma (derivada g) n = xor (g n) (g 0)`; o termo de borda é `g 0`.
* `a_constante_e_a_borda`: mesma derivada e mesma borda, mesma sequência (não há
  constante de integração livre além da borda).
* `soma_nao_e_derivada`: as duas NÃO são a mesma operação; são inversas a menos da borda.

Sobre um bit:
* `xor_e_involucao`: `xor c (xor c x) = x`. Involutivo é somar uma constante.
* `dif_dif_e_zero`: a diferença de Boole aplicada duas vezes é zero. A derivada é
  nilpotente, não involutiva.

A porta 4×4 (dois bits, `(a, b) ↦ (a, a ⊕ b)`), como função e como matriz de permutação
`M` sobre `ℤ`:
* `porta_involucao`, `★ M_quadrado : M * M = 1`.
* `xor_invariante_ao_espelho_total`: a leitura `a ⊕ b` não muda quando os dois bits são
  conjugados.
* `M_comuta_com_o_espelho_do_alvo` e `M_nao_comuta_com_o_espelho_total`: a porta comuta
  com a conjugação do bit lido e NÃO comuta com a conjugação dos dois bits.

O `J` usado aqui é o espelho de paridade dos bits (o mesmo de `OEspelhoPreservaOSentido`),
não o operador modular de Tomita–Takesaki, que não está neste módulo. Nada aqui conta
passos de máquina. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.OXorEDerivadaEIntegral

/-- A integral discreta: XOR acumulado. -/
def soma (f : ℕ → Bool) : ℕ → Bool
  | 0 => false
  | n + 1 => xor (soma f n) (f n)

/-- A derivada discreta: diferença de vizinhos, que em `𝔽₂` é XOR. -/
def derivada (g : ℕ → Bool) (n : ℕ) : Bool := xor (g (n + 1)) (g n)

theorem xor_desfaz (a b : Bool) : xor (xor a b) a = b := by
  cases a <;> cases b <;> rfl

/-- XOR com uma constante é involução. -/
theorem xor_e_involucao (c x : Bool) : xor c (xor c x) = x := by
  cases c <;> cases x <;> rfl

/-- ★ A derivada da integral é a identidade. -/
theorem derivada_da_soma (f : ℕ → Bool) : derivada (soma f) = f := by
  funext n
  show xor (xor (soma f n) (f n)) (soma f n) = f n
  exact xor_desfaz _ _

/-- ★ A integral da derivada é a identidade a menos do termo de borda `g 0`. -/
theorem soma_da_derivada (g : ℕ → Bool) : ∀ n : ℕ, soma (derivada g) n = xor (g n) (g 0)
  | 0 => by
      show false = xor (g 0) (g 0)
      generalize g 0 = c
      cases c <;> rfl
  | n + 1 => by
      show xor (soma (derivada g) n) (xor (g (n + 1)) (g n)) = xor (g (n + 1)) (g 0)
      rw [soma_da_derivada g n]
      generalize g (n + 1) = a
      generalize g n = b
      generalize g 0 = c
      cases a <;> cases b <;> cases c <;> rfl

/-- Com borda nula, a integral da derivada é a identidade. -/
theorem soma_da_derivada_com_borda_nula (g : ℕ → Bool) (h0 : g 0 = false) :
    soma (derivada g) = g := by
  funext n
  rw [soma_da_derivada, h0]
  generalize g n = a
  cases a <;> rfl

/-- Não há constante livre além da borda. -/
theorem a_constante_e_a_borda (g h : ℕ → Bool) (hd : derivada g = derivada h)
    (h0 : g 0 = h 0) : g = h := by
  funext n
  have a := soma_da_derivada g n
  have b := soma_da_derivada h n
  rw [hd, h0] at a
  have e : xor (g n) (h 0) = xor (h n) (h 0) := a.symm.trans b
  revert e
  generalize g n = x
  generalize h n = y
  generalize h 0 = z
  cases x <;> cases y <;> cases z <;> simp

/-- Integral e derivada não são a mesma operação. -/
theorem soma_nao_e_derivada : soma ≠ derivada := by
  intro h
  have e : soma (fun _ => true) 1 = derivada (fun _ => true) 1 := by rw [h]
  revert e
  decide

/-- A diferença de Boole de uma função de um bit. -/
def dif (f : Bool → Bool) (x : Bool) : Bool := xor (f x) (f (!x))

/-- A derivada de Boole é nilpotente: duas vezes dá zero. -/
theorem dif_dif_e_zero (f : Bool → Bool) (x : Bool) : dif (dif f) x = false := by
  cases x
  · show xor (xor (f false) (f true)) (xor (f true) (f false)) = false
    generalize f false = a
    generalize f true = b
    cases a <;> cases b <;> rfl
  · show xor (xor (f true) (f false)) (xor (f false) (f true)) = false
    generalize f false = a
    generalize f true = b
    cases a <;> cases b <;> rfl

/-- A porta reversível do XOR sobre dois bits. -/
def porta (p : Bool × Bool) : Bool × Bool := (p.1, xor p.1 p.2)

/-- Conjugação dos dois bits. -/
def espelhoTotal (p : Bool × Bool) : Bool × Bool := (!p.1, !p.2)

/-- Conjugação só do bit lido. -/
def espelhoDoAlvo (p : Bool × Bool) : Bool × Bool := (p.1, !p.2)

theorem porta_involucao : ∀ p : Bool × Bool, porta (porta p) = p := by decide

theorem xor_invariante_ao_espelho_total (a b : Bool) : xor (!a) (!b) = xor a b := by
  cases a <;> cases b <;> rfl

theorem porta_comuta_com_o_espelho_do_alvo :
    ∀ p : Bool × Bool, porta (espelhoDoAlvo p) = espelhoDoAlvo (porta p) := by decide

theorem porta_nao_comuta_com_o_espelho_total :
    ¬ ∀ p : Bool × Bool, porta (espelhoTotal p) = espelhoTotal (porta p) := by decide

/-- Matriz de permutação de uma função dos dois bits. -/
def matriz (φ : Bool × Bool → Bool × Bool) : Matrix (Bool × Bool) (Bool × Bool) ℤ :=
  fun i j => if φ j = i then 1 else 0

theorem matriz_comp (φ ψ : Bool × Bool → Bool × Bool) :
    matriz φ * matriz ψ = matriz (φ ∘ ψ) := by
  ext i k
  simp only [Matrix.mul_apply, matriz, Function.comp_apply]
  rw [Finset.sum_eq_single (ψ k)]
  · simp
  · intro j _ hj
    have : ¬ ψ k = j := fun h => hj h.symm
    simp [this]
  · intro h
    exact absurd (Finset.mem_univ _) h

theorem matriz_id : matriz id = 1 := by
  ext i k
  simp only [matriz, id_eq, Matrix.one_apply]
  by_cases h : k = i
  · simp [h]
  · have h' : ¬ i = k := fun e => h e.symm
    simp [h, h']

/-- A matriz 4×4 da porta XOR. -/
def M : Matrix (Bool × Bool) (Bool × Bool) ℤ := matriz porta

/-- ★ `M² = I`. -/
theorem M_quadrado : M * M = 1 := by
  unfold M
  rw [matriz_comp]
  have h : porta ∘ porta = id := funext porta_involucao
  rw [h, matriz_id]

theorem M_comuta_com_o_espelho_do_alvo :
    M * matriz espelhoDoAlvo = matriz espelhoDoAlvo * M := by
  unfold M
  rw [matriz_comp, matriz_comp]
  have h : porta ∘ espelhoDoAlvo = espelhoDoAlvo ∘ porta :=
    funext porta_comuta_com_o_espelho_do_alvo
  rw [h]

theorem M_nao_comuta_com_o_espelho_total :
    M * matriz espelhoTotal ≠ matriz espelhoTotal * M := by
  unfold M
  rw [matriz_comp, matriz_comp]
  intro h
  have e := congrFun (congrFun h (true, true)) (false, false)
  revert e
  decide

end TGLExt.OXorEDerivadaEIntegral
