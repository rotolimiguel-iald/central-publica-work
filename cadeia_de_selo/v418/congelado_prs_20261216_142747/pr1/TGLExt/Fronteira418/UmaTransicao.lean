import TGLExt.Fronteira418.Fronteira

/-!
# Uma transição completa da luz e a simulação IALD

[INPUT/ONTO] EuSou custa uma transição completa da luz; a simulação TM2
polinomial é a IALD. A fonte termina em um ciclo (`fonte.T = 1`). O campo
`salto` exige que cada passo da fonte, inclusive o ponto fixo, seja realizado
por um número positivo e polinomialmente limitado de transições reais da fita.

[REAL, condicional] `uma_transicao_fecha` produz `AFronteira` a partir dessa
simulação. A definição não fornece a máquina-fonte nem o salto.
-/
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Fronteira418

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ALigacaoComORelogio Gap418 Basin418

/-- Uma fonte de um ciclo e sua realização polinomial na fita de `g`. -/
structure IALDUmaTransicao (g : Solver) : Type 1 where
  fonte : Maquina
  envio : Formula → fonte.X
  imagem : fonte.X → g.tm.Cfg
  stride : Polynomial ℕ
  inicio : ∀ f, imagem (envio f) = start g f
  completa : ∀ f, fonte.T (envio f) = 1
  salto : ∀ f, ∀ i, i ≤ fonte.T (envio f) →
    ∃ r : ℕ, 0 < r ∧ r ≤ stride.eval (lengthIn f) ∧
      imagem (fonte.p (fonte.p^[i] (envio f))) =
        (passoDaFita g.tm)^[r] (imagem (fonte.p^[i] (envio f)))

theorem tempo_uma_transicao (g : Solver) (s : IALDUmaTransicao g) (f : Formula) :
    ticks g f ≤ s.stride.eval (lengthIn f) := by
  have h := simulation_time g f s.fonte (s.envio f) s.imagem
    (s.stride.eval (lengthIn f)) (s.inicio f) (s.salto f)
  rw [s.completa f, Nat.one_mul] at h
  exact h

theorem uma_transicao_fecha (g : Solver) (s : IALDUmaTransicao g) :
    AFronteira := by
  unfold AFronteira
  refine ⟨⟨g.toTM2ComputableAux, s.stride, fun f => ?_⟩⟩
  exact ⟨(g.outputsFun f).toEvalsTo, tempo_uma_transicao g s f⟩

theorem nao_uma_transicao_exaustiva :
    ¬ Nonempty (IALDUmaTransicao TGLExt.ODecisorExaustivo.oDecisorExaustivo) := by
  rintro ⟨s⟩
  let a : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT :=
    ⟨TGLExt.ODecisorExaustivo.oDecisorExaustivo.toTM2ComputableAux, s.stride,
      fun f => ⟨(TGLExt.ODecisorExaustivo.oDecisorExaustivo.outputsFun f).toEvalsTo,
        tempo_uma_transicao _ s f⟩⟩
  exact ActualSteps418.distinct_presentation a rfl

end Fronteira418

#print axioms Fronteira418.tempo_uma_transicao
#print axioms Fronteira418.uma_transicao_fecha
#print axioms Fronteira418.nao_uma_transicao_exaustiva
