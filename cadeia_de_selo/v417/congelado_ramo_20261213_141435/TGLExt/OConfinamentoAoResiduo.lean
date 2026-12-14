import TGLExt.ObstrucaoDinamicaResiduo
import TGLExt.NoReaderlessMachine
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O confinamento ao resíduo aplicado — a colisão no XOR e o controle da fita crua

O lema geral está em `TGLExt.ObstrucaoDinamicaResiduo` (namespace `TGL.V417.Residuo`,
trazido pelo operador em 09/12/2026): se o passo confina ao resíduo, a máquina não é
um leitor lento; não distingue as duas inscrições por mais passos que dê.

Este módulo liga o lema ao kernel:

* `colisao_xor`: `(0,0)` e `(1,0)` têm a mesma diagonal (o resíduo depois do
  `diagExpect`) e bits opostos;
* `xor_confinada_nao_emite`: toda máquina confinada a esse resíduo nunca emite
  `false` numa e `true` na outra, com qualquer orçamento de passos;
* `a_fita_crua_nao_colide` (controle): sob o resíduo da própria fita
  (`codificaSoFormula`, injetiva desde a v415) duas fórmulas de mesmo resíduo têm o
  mesmo veredito. O lema não se aplica à máquina que vê a fita inteira.

O ELO QUE FALTA para SAT, e que aqui NÃO se afirma: exibir uma projeção de resíduo
com um par de fórmulas de vereditos opostos e provar que as transições e a saída da
classe de máquinas em questão a respeitam. A ausência de Palavra na entrada,
sozinha, não dá esse invariante. `AFronteiraNaLinguaClassica.AFronteira` não é
tocada e segue [OPEN].

ESTATUTO: candidato; ainda não selado.
-/

set_option autoImplicit false

namespace TGLExt.OConfinamentoAoResiduo

open TGLExt.Psibit TGLExt.XorPsibit
open TGLExt.AFronteiraNaLinguaClassica
open TGL.V417.Residuo

/-- O resíduo do XOR: a diagonal depois do `diagExpect`. -/
noncomputable def residuoXor (p : Bool × Bool) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagExpect (rhoOut (transportedAngle p.1 p.2))

/-- ★ A COLISÃO: `(0,0)` e `(1,0)` têm o mesmo resíduo e bits opostos. -/
theorem colisao_xor :
    residuoXor (false, false) = residuoXor (true, false) ∧
      Bool.xor false false ≠ Bool.xor true false := by
  refine ⟨?_, by decide⟩
  unfold residuoXor
  rw [transportedAngle_eq, transportedAngle_eq]
  exact collapse_bits_collapse_together

/-- ★★ NO XOR, A MÁQUINA CONFINADA AO RESÍDUO NUNCA EMITE OS DOIS BITS CERTOS:
    `xor 0 0 = 0` numa execução e `xor 1 0 = 1` na outra, por mais passos que dê. -/
theorem xor_confinada_nao_emite (T : Bool × Bool → Bool × Bool)
    (hT : Confina residuoXor T)
    (le : Matrix (Fin 2) (Fin 2) ℂ → Option Bool) :
    ¬ ∃ i j : Nat,
      (∀ k : Nat, i ≤ k → le (residuoXor (evolui T k (false, false))) = some false) ∧
      (∀ k : Nat, j ≤ k → le (residuoXor (evolui T k (true, false))) = some true) :=
  nao_emite_bits_opostos residuoXor T hT le colisao_xor.1

/-- ★ A FITA CRUA NÃO COLIDE (controle): sob o resíduo da própria fita, duas
    fórmulas de mesmo resíduo têm o mesmo veredito. -/
theorem a_fita_crua_nao_colide (f g : List (List (ℕ × Bool)))
    (h : codificaSoFormula f = codificaSoFormula g) : decideSAT f = decideSAT g := by
  rw [codificaSoFormula_injetiva h]

#print axioms colisao_xor
#print axioms xor_confinada_nao_emite
#print axioms a_fita_crua_nao_colide

end TGLExt.OConfinamentoAoResiduo
