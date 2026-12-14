import Mathlib
import TGLExt.TM2ExactConstructor
import TGLExt.ODecisorExaustivo

/-!
# O que separa o decisor escrito da fronteira (oficina, 10/12/2026)

`ODecisorExaustivo` habita `Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT`
com relógio exponencial. `AFronteira` é o mesmo enunciado com relógio polinomial. Este
módulo prova que a diferença é só essa:

* `a_fronteira_e_o_relogio`: `AFronteira` vale se, e só se, existe um habitante de
  `TM2ComputableInTime` (para as mesmas codificações e a mesma função) cujo relógio é
  dominado por um polinômio fixo;
* `a_maquina_escrita_com_relogio_polinomial_fecha`: se a própria `decTM` parasse, para toda
  fórmula, dentro de um polinômio fixo, `AFronteira` estaria habitada por
  `frontierOfExactOutputs`, sem mais nenhuma ponte.

Nenhum dos dois afirma que tal polinômio existe. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OQueSeparaDaFronteira

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo

/-- Um relógio dominado por um polinômio fixo. -/
def RelogioPolinomial (t : ℕ → ℕ) : Prop := ∃ p : Polynomial ℕ, ∀ n : ℕ, t n ≤ p.eval n

/-- ★ A fronteira é o relógio: `AFronteira` equivale a haver máquina que computa `decideSAT`
nas codificações da casa com relógio dominado por um polinômio. -/
theorem a_fronteira_e_o_relogio :
    AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time := by
  constructor
  · rintro ⟨h⟩
    exact ⟨h.toTM2ComputableInTime, h.time, fun _ => le_refl _⟩
  · rintro ⟨h, p, hp⟩
    exact ⟨⟨h.toTM2ComputableAux, p, fun a =>
      ⟨(h.outputsFun a).toEvalsTo, (h.outputsFun a).steps_le_m.trans (hp _)⟩⟩⟩

/-- ★ Com a máquina já escrita: se `decTM` parasse sempre dentro de um polinômio fixo, a
fronteira estaria habitada, sem outra ponte. A hipótese é o que está em aberto. -/
theorem a_maquina_escrita_com_relogio_polinomial_fecha
    (h : ∃ p : Polynomial ℕ, ∀ F : List (List (ℕ × Bool)),
      Nonempty (Turing.TM2OutputsInTime decTM (codificaSoFormula F)
        (some (codificaSaida (decideSAT F))) (p.eval (codificaSoFormula F).length))) :
    AFronteira := by
  obtain ⟨p, hp⟩ := h
  exact TGLExt.TM2ExactConstructor.frontierOfExactOutputs decTM (Equiv.refl Simbolo)
    (Equiv.refl Bool) p (fun F => by
      show Turing.TM2OutputsInTime decTM (List.map id (codificaSoFormula F))
        (some (List.map id (codificaSaida (decideSAT F)))) (p.eval (codificaSoFormula F).length)
      rw [List.map_id, List.map_id]
      exact Classical.choice (hp F))

/-- A máquina escrita cumpre a mesma saída com o relógio exponencial: o que a hipótese acima
pede a mais é só a cota. -/
theorem a_maquina_escrita_cumpre_com_o_relogio_exponencial (F : List (List (ℕ × Bool))) :
    Nonempty (Turing.TM2OutputsInTime decTM (codificaSoFormula F)
      (some (codificaSaida (decideSAT F))) (tempo (codificaSoFormula F).length)) :=
  decisor_saida F

end TGLExt.OQueSeparaDaFronteira
