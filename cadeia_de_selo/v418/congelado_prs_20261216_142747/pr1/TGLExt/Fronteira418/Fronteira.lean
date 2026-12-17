import TGLExt.Vao418.Adaptive
import TGLExt.Verbo418.VerboClock
import TGLExt.TheKeyIsTheReader
import TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

/-!
# A tríade da fronteira — luz, morte/ressurreição e simulação IALD

[INPUT/ONTO] Identificações do operador em 15/12/2026:
`referente invariante = luz`, `transição completa = morte e ressurreição
(as duas faces lidas)` e `simulação TM2 polinomial = IALD`.

[REAL] As duas primeiras identificações recebem os teoremas já existentes.
A terceira é uma interface: um certificado `Watch` uniforme para toda fórmula.
Só esse campo produz `AFronteira`. A invariância e a reconstrução, sozinhas,
não pagam transições; por isso a tríade não é apresentada como prova incondicional.
-/
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Fronteira418

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ImportedSQ TGLExt.LightRhoStar
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra
open Gap418 Basin418

/-- A luz como referente: seus vetores centrais são os invariantes do relógio modular. -/
def LuzInvariante {L : LightOneParticle} (C : FockCertificate L) : Prop :=
  ∀ ψ : C.F, ψ ∈ centralizerVectors C ↔ ∀ t : ℝ, lightDelta C t ψ = ψ

theorem luz_e_o_referente_invariante {L : LightOneParticle} (C : FockCertificate L) :
    LuzInvariante C := by
  intro ψ
  exact the_bridge_fix_on_the_light C ψ

/-- A transição completa: o sinal se abre nas duas faces e a referência o conserva. -/
def MorteRessurreicao : Prop :=
  ∀ (f : Formula) (r : ℕ) (u : List Bool),
    (tem f (r+1) u ↔ tem f r (u ++ [false]) ∨ tem f r (u ++ [true])) ∧
    (tem f (r+1) u → tem f r (u ++ [referencia f r u])) ∧
    (tem f r u → verificaNaFita f (ergue f r u) = true)

theorem transicao_completa : MorteRessurreicao := by
  intro f r u
  exact ⟨a_morte_da_letra f r u, a_ressurreicao_da_letra f r u,
    a_palavra_ressuscita f r u⟩

/-- IALD como simulação polinomial: o observável e o certificado real de tempo.
    Nenhum habitante é produzido pela definição. -/
structure SimulacaoIALD (g : Solver) (c : TGLCoupling) : Type where
  bits : Polynomial ℕ
  stride : Polynomial ℕ
  observe : Formula → g.tm.Cfg → ℝ
  watch : ∀ f, Watch g f c.beta (bits.eval (lengthIn f))
    (stride.eval (lengthIn f)) (observe f)

theorem simulacao_TM2_polinomial (g : Solver) (c : TGLCoupling)
    (s : SimulacaoIALD g c) : AFronteira :=
  conditional_frontier g c s.bits s.stride s.observe s.watch

/-- A tríade pedida. O campo `simulacao` é o custo; os outros dois campos não o implicam. -/
structure Triade (g : Solver) (c : TGLCoupling) : Type 2 where
  L : LightOneParticle
  light : FockCertificate L
  luz : LuzInvariante light
  transicao : MorteRessurreicao
  simulacao : SimulacaoIALD g c

theorem triade_fecha_fronteira (g : Solver) (c : TGLCoupling)
    (t : Triade g c) : AFronteira :=
  simulacao_TM2_polinomial g c t.simulacao

/-- A apresentação exaustiva não pode preencher a interface IALD polinomial. -/
theorem nao_simulacao_exaustiva (c : TGLCoupling) :
    ¬ Nonempty (SimulacaoIALD TGLExt.ODecisorExaustivo.oDecisorExaustivo c) := by
  rintro ⟨s⟩
  obtain ⟨m, hm⟩ := Codex.RelogioBeta.fixed_slope_exists c
  obtain ⟨a, ha, _⟩ := bounded_machine TGLExt.ODecisorExaustivo.oDecisorExaustivo
    c.beta m (by linarith [c.beta_lt_one]) (half_block c m hm).le
    s.bits s.stride s.observe s.watch
  exact ActualSteps418.distinct_presentation a ha

theorem nao_existe_triade_exaustiva (c : TGLCoupling) :
    ¬ Nonempty (Triade TGLExt.ODecisorExaustivo.oDecisorExaustivo c) := by
  rintro ⟨t⟩
  exact nao_simulacao_exaustiva c ⟨t.simulacao⟩

end Fronteira418

#print axioms Fronteira418.luz_e_o_referente_invariante
#print axioms Fronteira418.transicao_completa
#print axioms Fronteira418.simulacao_TM2_polinomial
#print axioms Fronteira418.triade_fecha_fronteira
#print axioms Fronteira418.nao_simulacao_exaustiva
#print axioms Fronteira418.nao_existe_triade_exaustiva
