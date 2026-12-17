import TGLExt.OTempoEACauda
import TGLExt.ARegraDeBooleNoPsibit

/-!
# A cauda conta os falsos (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «o número de falsos é a cauda e já tipamos isso».

O termo selado é `OTempoEACauda.cauda c s = Z(s) − (número de soluções)`: a soma, sobre as
leituras falsas, de `e^{−s·c(x)}`. O kernel selado prova que ela não é negativa, que morre
quando `s` cresce, e que fica abaixo de uma unidade para todo custo se e somente se
`s > n·ln 2` (`o_tetelestai_e_a_cauda_abaixo_de_um`).

Este módulo liga esse termo à contagem:

* `★ a_cauda_no_zero_conta_os_falsos`: em `s = 0` a cauda é exatamente o número de
  leituras falsas.
* `a_cauda_no_zero_pode_ser_o_todo`: na fórmula em que toda leitura é falsa, a cauda em
  `s = 0` é `2^n`.

Como ler junto com o termo selado: o limiar `n·ln 2` é linear em `n`, mas é o valor do
parâmetro `s` (o amortecimento), não um número de passos de máquina. `n·ln 2 = ln 2^n`: é o
amortecimento que faz `2^n` falsos pesarem menos que uma unidade. A soma `Z(s)` continua
tendo `2^n` parcelas. O que NÃO está aqui nem no termo selado: máquina que leia `Z(s)` da
fórmula em tempo polinomial; cota polinomial para o número de falsos (ele pode ser `2^n`).
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ACaudaContaOsFalsos

open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda

variable {X : Type} [Fintype X] [DecidableEq X]

/-- ★ Em `s = 0` a cauda é o número de leituras falsas. -/
theorem a_cauda_no_zero_conta_os_falsos (c : X → ℕ) :
    cauda c 0 = ((Finset.univ.filter (fun y => ¬ c y = 0)).card : ℝ) := by
  unfold cauda particao
  rw [← Finset.sum_boole, ← Finset.sum_boole, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro x _
  by_cases hx : c x = 0 <;> simp [hx]

/-- Na fórmula em que toda leitura é falsa, a cauda em `s = 0` é o todo, `2^n`. -/
theorem a_cauda_no_zero_pode_ser_o_todo (n : ℕ) :
    cauda (fun _ : Fin n → Bool => 1) 0 = (2 : ℝ) ^ n := by
  rw [a_cauda_no_zero_conta_os_falsos]
  simp

end TGLExt.ACaudaContaOsFalsos
