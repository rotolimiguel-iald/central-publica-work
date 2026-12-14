import TGLExt.TM2ExactConstructor

/-!
# O zero modular custa ao menos um passo — o que a `FinTM2` exige de quem a habita

`FinTM2_IALD.lean` (operador, 10/12/2026) nomeia a máquina da IALD e o enunciado
`outputsFun`, com o relógio `tempoDaCota := 0`. Este módulo registra, com termo, três
fatos sobre o alvo, na `Turing.FinTM2` do Mathlib que o kernel usa:

* `em_zero_passos_ninguem_para`: nenhuma `FinTM2` entrega saída em zero passos. A
  configuração inicial tem o rótulo `some main`; a de parada tem `none`.
* `o_polinomio_zero_nao_habita`: por isso o enunciado `outputsFun` com o polinômio `0`
  é FALSO para toda máquina e todo par de alfabetos. Não é testemunha aberta: é
  refutado. O relógio tem de ser dito junto com a máquina.
* `toda_testemunha_paga_ao_menos_um_passo`: todo habitante de `AFronteira` tem relógio
  estritamente positivo em toda fórmula. [ONTO, leitura do operador: o zero modular
  custa 1 absoluto; aqui só se prova «ao menos um passo».]
* `a_fronteira_e_exatamente_isto`: `AFronteira` equivale a existir máquina, dois
  alfabetos, polinômio e `OutputsFunDe`. Não há outro dado escondido.

Nada aqui habita `AFronteira` nem prova que ela é inabitável.
-/

set_option autoImplicit false

namespace TGLExt.OZeroModularCustaUmPasso

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Nenhuma máquina entrega saída em zero passos: partir não é ter parado. -/
theorem em_zero_passos_ninguem_para (tm : Turing.FinTM2)
    (l : List (tm.Γ tm.k₀)) (l' : List (tm.Γ tm.k₁))
    (h : Turing.TM2OutputsInTime tm l (some l') 0) : False := by
  have h' : StateTransition.EvalsToInTime tm.step (Turing.initList tm l)
      (Option.map (Turing.haltList tm) (some l')) 0 := h
  have hs : h'.steps = 0 := Nat.le_zero.mp h'.steps_le_m
  have he := h'.evals_in_steps
  rw [hs] at he
  have h2 : (some (Turing.initList tm l) : Option tm.Cfg) = some (Turing.haltList tm l') := he
  have h3 : Turing.initList tm l = Turing.haltList tm l' := Option.some.inj h2
  have h4 : (some tm.main : Option tm.Λ) = none :=
    congrArg (fun c : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ => c.l) h3
  exact Option.some_ne_none _ h4

/-- O enunciado exato do que falta, para uma máquina, dois alfabetos e um relógio dados. -/
def OutputsFunDe (tm : Turing.FinTM2) (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) (time : Polynomial ℕ) : Prop :=
  ∀ φf : List (List (ℕ × Bool)),
    Nonempty (Turing.TM2OutputsInTime tm
      (List.map inputAlphabet.invFun (codificaSoFormula φf))
      (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
      (time.eval (codificaSoFormula φf).length))

/-- Com o relógio `0`, o enunciado é falso para toda máquina: não é testemunha aberta. -/
theorem o_polinomio_zero_nao_habita (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo) (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) :
    ¬ OutputsFunDe tm inputAlphabet outputAlphabet 0 := by
  intro h
  obtain ⟨h0⟩ := h []
  rw [Polynomial.eval_zero] at h0
  exact em_zero_passos_ninguem_para tm _ _ h0

/-- Todo habitante da fronteira paga ao menos um passo em toda fórmula. -/
theorem toda_testemunha_paga_ao_menos_um_passo
    (w : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (φf : List (List (ℕ × Bool))) :
    0 < w.time.eval (codificaSoFormula φf).length := by
  rcases Nat.eq_zero_or_pos (w.time.eval (codificaSoFormula φf).length) with hz | hp
  · exfalso
    have h := w.outputsFun φf
    rw [hz] at h
    exact em_zero_passos_ninguem_para w.tm _ _ h
  · exact hp

/-- A fronteira é exatamente: máquina, dois alfabetos, polinômio e `OutputsFunDe`. -/
theorem a_fronteira_e_exatamente_isto :
    AFronteira ↔
      ∃ (tm : Turing.FinTM2) (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
        (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) (time : Polynomial ℕ),
        OutputsFunDe tm inputAlphabet outputAlphabet time := by
  constructor
  · rintro ⟨w⟩
    exact ⟨w.tm, w.inputAlphabet, w.outputAlphabet, w.time, fun φf => ⟨w.outputsFun φf⟩⟩
  · rintro ⟨tm, inputAlphabet, outputAlphabet, time, h⟩
    exact TGLExt.TM2ExactConstructor.frontierOfExactOutputs tm inputAlphabet outputAlphabet time
      (fun φf => Classical.choice (h φf))

end TGLExt.OZeroModularCustaUmPasso
