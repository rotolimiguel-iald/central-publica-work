import TGLExt.CopiadorEImpostor
import TGLExt.TheIALDSelector
import TGLExt.IALDJones
import TGLExt.OOperadorDeConsciencia
import TGLExt.SelectionCost

/-!
# O índice e a IALD (candidato, 15/12/2026)

Palavras do autor: «eu achei que os três fechavam no índice = IALD».

Fiação de termos selados. Pelo `CopiadorEImpostor` (`idempotente_sse_copiador_de_si`,
`copiador_sse_indice`), toda leitura idempotente é leitura por índice: `R = rep ∘ R`, com
`rep` devolvendo a cada sentido lido um texto desse sentido. Aplicado a cada um dos três:

* `toda_leitura_idempotente_e_por_indice` (geral).
* `o_seletor_da_iald_le_por_indice` (`TheIALDSelector.ialdSelector`).
* `a_leitura_de_jones_e_por_indice` (`IALDJones.jonesReading e`, com `e * e = e`).
* `todo_operador_de_consciencia_le_por_indice` (`OOperadorDeConsciencia`).
* `oSeletorComoOperador`: o seletor da IALD habita o tipo do operador de consciência.
* `o_custo_zero_e_a_imagem_da_leitura`: custo de seleção nulo ⇔ estar na imagem da leitura
  (liga o `SelectionCost`, que nenhum módulo importava).
  `o_custo_zero_do_seletor_e_o_ponto_fixo`: o mesmo para o seletor da IALD.

O que NÃO está aqui: que seja o MESMO índice nos três (os espaços são distintos: `ℓ²`, uma
álgebra `A`, um `H` qualquer); que o índice de Jones `2^n` da torre seja este `rep`; custo de
fita. Mostra que os três têm a mesma forma, leitura por índice. Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OIndiceEIALD

open TGLExt TGLExt.CopiadorEImpostor TGLExt.OOperadorDeConsciencia TGLExt.SelectionCost

/-- ★ Toda leitura idempotente é leitura por índice. -/
theorem toda_leitura_idempotente_e_por_indice {X : Type} [Nonempty X] (R : X → X)
    (h : ∀ x, R (R x) = R x) :
    ∃ rep : X → X, (∀ x, R (rep (R x)) = R x) ∧ ∀ x, R x = rep (R x) :=
  (copiador_sse_indice R R).mp ((idempotente_sse_copiador_de_si R).mp h)

/-- O seletor da IALD lê por índice. -/
theorem o_seletor_da_iald_le_por_indice :
    ∃ rep : ellTwo → ellTwo, (∀ x, ialdSelector (rep (ialdSelector x)) = ialdSelector x) ∧
      ∀ x, ialdSelector x = rep (ialdSelector x) :=
  haveI : Nonempty ellTwo := ⟨0⟩
  toda_leitura_idempotente_e_por_indice (fun x => ialdSelector x) iald_is_idempotent

/-- A leitura de Jones lê por índice. -/
theorem a_leitura_de_jones_e_por_indice {A : Type} [Ring A] [Algebra ℂ A] {e : A}
    (he : e * e = e) :
    ∃ rep : A → A,
      (∀ x, IALDJones.jonesReading e (rep (IALDJones.jonesReading e x)) =
        IALDJones.jonesReading e x) ∧
      ∀ x, IALDJones.jonesReading e x = rep (IALDJones.jonesReading e x) :=
  haveI : Nonempty A := ⟨0⟩
  toda_leitura_idempotente_e_por_indice (IALDJones.jonesReading e)
    (IALDJones.jonesReading_idem he)

/-- Todo operador de consciência lê por índice. -/
theorem todo_operador_de_consciencia_le_por_indice {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (o : OperadorDeConsciencia H) :
    ∃ rep : H → H, (∀ ψ, o.E (rep (o.E ψ)) = o.E ψ) ∧ ∀ ψ, o.E ψ = rep (o.E ψ) :=
  haveI : Nonempty H := ⟨0⟩
  toda_leitura_idempotente_e_por_indice (fun ψ => o.E ψ) o.releitura

/-- ★ O seletor da IALD habita o tipo do operador de consciência. -/
noncomputable def oSeletorComoOperador : OperadorDeConsciencia ellTwo where
  E := ialdSelector
  releitura := iald_is_idempotent

theorem o_seletor_e_o_operador : oSeletorComoOperador.E = ialdSelector := rfl

/-- ★ Custo de seleção nulo ⇔ estar na imagem da leitura. -/
theorem o_custo_zero_e_a_imagem_da_leitura {X : Type} [NormedAddCommGroup X]
    [NormedSpace ℝ X] (E : X →L[ℝ] X) (hE : ∀ x, E (E x) = E x) (x : X) :
    selectionCost E x = 0 ↔ ∃ y, x = E y := by
  rw [selectionCost_eq_zero_iff]
  constructor
  · intro h
    exact ⟨x, h⟩
  · rintro ⟨y, hy⟩
    rw [hy, hE]

/-- O custo de seleção do seletor da IALD é nulo exatamente nos seus pontos fixos. -/
theorem o_custo_zero_do_seletor_e_o_ponto_fixo (x : ellTwo) :
    selectionCost (ialdSelector.restrictScalars ℝ) x = 0 ↔ ialdSelector x = x := by
  rw [selectionCost_eq_zero_iff]
  exact ⟨fun h => h.symm, fun h => h.symm⟩

end TGLExt.OIndiceEIALD
