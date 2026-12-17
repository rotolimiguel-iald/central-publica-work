import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.Complex.Basic

set_option autoImplicit false
set_option linter.unusedVariables false
set_option linter.unusedSectionVars false

/-!
# O posto do corte: a fita cortada é um par (álgebra, vetor) (candidato v418, 15/12/2026)

Ponte, na face finita, entre o corte da fita e o par de Tomita. Um sinal `F : X → Y → Bool`
(letras lidas à esquerda, letras por ler à direita) é uma matriz 0/1, `matrizDoCorte F`. Lida
como vetor do espaço `Matrix X X ℂ`, sobre o qual as matrizes agem pela esquerda, ela é o
vetor de um par (álgebra, vetor).

* `o_corte_fatora_pelo_leitor`, `★ o_leitor_paga_o_posto`: para TODO sinal e TODO leitor de
  ordem fixa com estados `S` (lê a esquerda, guarda um estado, termina à direita), o posto da
  matriz do corte é no máximo o número de estados. O posto é cota inferior da memória.
* `o_corte_da_igualdade`, `o_posto_da_igualdade`, `o_leitor_da_igualdade_paga_tudo`: o sinal
  «as duas palavras coincidem» tem por matriz a identidade, de posto `|X|`.
* `o_sinal_produto_tem_posto_um`: um sinal que é produto (esquerda E direita) tem posto ≤ 1.
* `reagrupa`, `o_mesmo_nome`, `★ o_posto_e_relativo_ao_corte`: o MESMO Nome (a mesma relação
  sobre as mesmas letras, reagrupadas por uma bijeção) tem posto `2^(a+b)` num corte e posto
  ≤ 1 no outro. O posto não é do Nome: é do par (Nome, corte).
* `★ separante_sse_posto_cheio`, `ciclico_sse_posto_cheio`: o vetor do corte é separante
  (cíclico) para a álgebra das matrizes agindo pela esquerda se e só se a matriz do corte é
  invertível, isto é, se e só se o posto é cheio.
* `o_adjunto_no_vetor_do_corte`: com vetor hermitiano invertível `A`, o operador
  `x A ↦ xᴴ A` é o adjunto depois da conjugação `y ↦ A y A⁻¹`. Para a igualdade (`A = 1`)
  a conjugação é a identidade: o fluxo é trivial (traço).

O que NÃO está aqui. Nada disto é custo de máquina: o posto limita por BAIXO a memória de um
leitor de ordem fixa, não dá relógio polinomial, e `AFronteira` segue `[OPEN]`. A ponte com a
família de Lorentz das cunhas é de FORMA (nos dois lados o objeto é um par álgebra/vetor que
depende do corte), não uma implicação entre a fita e o campo. A decomposição do último item só
é a polar de Tomita quando `A ≥ 0`. `β_TGL` não aparece. Sem sorry, sem axiom.
-/

namespace TGLExt.OPostoDoCorte

open Matrix

noncomputable section

section Corte

variable {X Y S : Type} [Fintype X] [Fintype Y] [Fintype S] [DecidableEq S]

/-- A MATRIZ DO CORTE: o sinal que atravessa, escrito em 0 e 1. -/
def matrizDoCorte (F : X → Y → Bool) : Matrix X Y ℂ :=
  Matrix.of fun u v => if F u v then (1 : ℂ) else 0

/-- a entrada do leitor: de cada palavra da esquerda ao estado que ela deixa. -/
def entrada (afterLeft : X → S) : Matrix X S ℂ :=
  Matrix.of fun u s => if afterLeft u = s then (1 : ℂ) else 0

/-- A matriz do corte fatora pelo estado de qualquer leitor correto de ordem fixa. -/
theorem o_corte_fatora_pelo_leitor (F : X → Y → Bool) (afterLeft : X → S)
    (finish : S → Y → Bool) (correct : ∀ u v, finish (afterLeft u) v = F u v) :
    matrizDoCorte F = entrada afterLeft * matrizDoCorte finish := by
  ext u v
  simp only [matrizDoCorte, entrada, Matrix.mul_apply, Matrix.of_apply]
  rw [Finset.sum_eq_single (afterLeft u)]
  · simp [correct]
  · intro s _ hs
    simp [Ne.symm hs]
  · intro h
    exact absurd (Finset.mem_univ _) h

/-- ★ O LEITOR PAGA O POSTO: para todo sinal e todo leitor correto de ordem fixa, o posto da
    matriz do corte é no máximo o número de estados do leitor. -/
theorem o_leitor_paga_o_posto (F : X → Y → Bool) (afterLeft : X → S)
    (finish : S → Y → Bool) (correct : ∀ u v, finish (afterLeft u) v = F u v) :
    (matrizDoCorte F).rank ≤ Fintype.card S := by
  rw [o_corte_fatora_pelo_leitor F afterLeft finish correct]
  exact (rank_mul_le_left _ _).trans (rank_le_card_width _)

/-- O sinal «as duas palavras coincidem» tem por matriz do corte a identidade. -/
theorem o_corte_da_igualdade [DecidableEq X] :
    matrizDoCorte (fun u v : X => decide (u = v)) = 1 := by
  ext u v
  simp [matrizDoCorte, Matrix.one_apply]

theorem o_posto_da_igualdade [DecidableEq X] :
    (matrizDoCorte (fun u v : X => decide (u = v))).rank = Fintype.card X := by
  rw [o_corte_da_igualdade, rank_one]

/-- Todo leitor de ordem fixa da igualdade guarda pelo menos `|X|` estados. -/
theorem o_leitor_da_igualdade_paga_tudo [DecidableEq X] (afterLeft : X → S)
    (finish : S → X → Bool) (correct : ∀ u v, finish (afterLeft u) v = decide (u = v)) :
    Fintype.card X ≤ Fintype.card S := by
  rw [← o_posto_da_igualdade (X := X)]
  exact o_leitor_paga_o_posto _ afterLeft finish correct

/-- Um sinal que é produto (uma condição à esquerda E uma à direita) tem posto no máximo 1. -/
theorem o_sinal_produto_tem_posto_um (a : X → Bool) (b : Y → Bool) :
    (matrizDoCorte (fun u v => a u && b v)).rank ≤ 1 := by
  have h : matrizDoCorte (fun u v => a u && b v) =
      vecMulVec (fun u => if a u then (1 : ℂ) else 0) (fun v => if b v then (1 : ℂ) else 0) := by
    ext u v
    cases ha : a u <;> cases hb : b v <;> simp [matrizDoCorte, vecMulVec_apply, ha, hb]
  rw [h]
  exact rank_vecMulVec_le _ _

end Corte

section DoisCortes

variable {I₁ I₂ : Type} [Fintype I₁] [Fintype I₂] [DecidableEq I₁] [DecidableEq I₂]

/-- O Nome, no corte palavra | palavra: as duas palavras coincidem. -/
def igualPalavras (u v : I₁ ⊕ I₂ → Bool) : Bool := decide (u = v)

/-- O mesmo Nome, no corte pares | pares: cada par coincide, de um lado e do outro. -/
def igualPares (p : I₁ → Bool × Bool) (q : I₂ → Bool × Bool) : Bool :=
  decide (∀ i, (p i).1 = (p i).2) && decide (∀ j, (q j).1 = (q j).2)

/-- A mudança de corte: as mesmas letras, reagrupadas. É uma bijeção. -/
def reagrupa : ((I₁ ⊕ I₂ → Bool) × (I₁ ⊕ I₂ → Bool)) ≃
    ((I₁ → Bool × Bool) × (I₂ → Bool × Bool)) where
  toFun w := (fun i => (w.1 (Sum.inl i), w.2 (Sum.inl i)),
    fun j => (w.1 (Sum.inr j), w.2 (Sum.inr j)))
  invFun z := (Sum.elim (fun i => (z.1 i).1) (fun j => (z.2 j).1),
    Sum.elim (fun i => (z.1 i).2) (fun j => (z.2 j).2))
  left_inv w := by
    apply Prod.ext <;> funext k <;> cases k <;> rfl
  right_inv z := by
    apply Prod.ext <;> funext k <;> rfl

/-- É o mesmo Nome: a relação é a mesma, lida depois de reagrupar as letras. -/
theorem o_mesmo_nome (w : (I₁ ⊕ I₂ → Bool) × (I₁ ⊕ I₂ → Bool)) :
    igualPalavras w.1 w.2 = igualPares (reagrupa w).1 (reagrupa w).2 := by
  simp only [igualPalavras, igualPares, reagrupa, Equiv.coe_fn_mk]
  rw [← Bool.decide_and]
  apply decide_eq_decide.mpr
  constructor
  · intro h
    rw [h]
    exact ⟨fun _ => rfl, fun _ => rfl⟩
  · rintro ⟨h1, h2⟩
    funext k
    cases k with
    | inl i => exact h1 i
    | inr j => exact h2 j

/-- ★ O POSTO É RELATIVO AO CORTE: o mesmo Nome tem posto `2^(|I₁|+|I₂|)` no corte
    palavra | palavra e posto no máximo 1 no corte pares | pares. -/
theorem o_posto_e_relativo_ao_corte :
    (matrizDoCorte (igualPalavras (I₁ := I₁) (I₂ := I₂))).rank =
        2 ^ (Fintype.card I₁ + Fintype.card I₂) ∧
      (matrizDoCorte (igualPares (I₁ := I₁) (I₂ := I₂))).rank ≤ 1 := by
  constructor
  · have e : (igualPalavras (I₁ := I₁) (I₂ := I₂)) = fun u v => decide (u = v) := rfl
    have h := o_posto_da_igualdade (X := I₁ ⊕ I₂ → Bool)
    rw [e]
    simpa using h
  · exact o_sinal_produto_tem_posto_um _ _

end DoisCortes

section Par

variable {X : Type} [Fintype X] [DecidableEq X]

/-- ★ SEPARANTE SE E SÓ SE POSTO CHEIO: o vetor `A` é separante para as matrizes agindo pela
    esquerda (`x A = 0 ⇒ x = 0`) se e só se `A` é invertível. -/
theorem separante_sse_posto_cheio (A : Matrix X X ℂ) :
    (∀ x : Matrix X X ℂ, x * A = 0 → x = 0) ↔ IsUnit A.det := by
  constructor
  · intro h
    rw [← isUnit_iff_isUnit_det, ← vecMul_injective_iff_isUnit]
    intro w w' hw
    have hx : (Matrix.of fun (_ : X) => w - w') * A = 0 := by
      ext i j
      have hi : ((Matrix.of fun (_ : X) => w - w') * A) i = (w - w') ᵥ* A :=
        mul_apply_eq_vecMul _ _ i
      have hz : (w - w') ᵥ* A = 0 := by
        rw [sub_vecMul]
        exact sub_eq_zero.mpr hw
      rw [hi, hz]
      rfl
    have h0 := h _ hx
    funext j
    have hj := congrFun (congrFun h0 j) j
    exact sub_eq_zero.mp hj
  · intro hA x hx
    have h1 : x * A * A⁻¹ = 0 := by rw [hx, zero_mul]
    rwa [Matrix.mul_assoc, mul_nonsing_inv A hA, Matrix.mul_one] at h1

/-- Cíclico se e só se posto cheio: todo vetor é `x A` se e só se `A` é invertível. -/
theorem ciclico_sse_posto_cheio (A : Matrix X X ℂ) :
    (∀ y : Matrix X X ℂ, ∃ x : Matrix X X ℂ, x * A = y) ↔ IsUnit A.det := by
  constructor
  · intro h
    obtain ⟨x, hx⟩ := h 1
    exact isUnit_det_of_left_inverse hx
  · intro hA y
    refine ⟨y * A⁻¹, ?_⟩
    rw [Matrix.mul_assoc, nonsing_inv_mul A hA, Matrix.mul_one]

/-- O vetor do corte da igualdade (a identidade) é cíclico e separante. -/
theorem o_vetor_da_igualdade_e_ciclico_e_separante :
    (∀ x : Matrix X X ℂ, x * matrizDoCorte (fun u v : X => decide (u = v)) = 0 → x = 0) ∧
      (∀ y : Matrix X X ℂ, ∃ x : Matrix X X ℂ,
        x * matrizDoCorte (fun u v : X => decide (u = v)) = y) := by
  rw [o_corte_da_igualdade]
  exact ⟨fun x hx => by rwa [Matrix.mul_one] at hx, fun y => ⟨y, Matrix.mul_one y⟩⟩

/-- Com vetor hermitiano invertível `A`, o operador `x A ↦ xᴴ A` é o adjunto depois da
    conjugação `y ↦ A y A⁻¹`. -/
theorem o_adjunto_no_vetor_do_corte (A : Matrix X X ℂ) (hA : IsUnit A.det) (hH : Aᴴ = A)
    (x : Matrix X X ℂ) : (A * (x * A) * A⁻¹)ᴴ = xᴴ * A := by
  have h : A * (x * A) * A⁻¹ = A * x := by
    rw [Matrix.mul_assoc, Matrix.mul_assoc, mul_nonsing_inv A hA, Matrix.mul_one]
  rw [h, conjTranspose_mul, hH]

end Par

end

end TGLExt.OPostoDoCorte
