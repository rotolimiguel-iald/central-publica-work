import TGLExt.AReleituraDoMerge
import TGLExt.AProdutorIALD
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.TetelestaiTerminal

set_option autoImplicit false

/-!
# O leitor na língua clássica

O leitor como função da fórmula crua: `leitorTetelestai` decide SAT (`leitorTetelestai_correto`) e é, como função, o veredito que a fronteira pede à máquina (`leitorTetelestai_eq_decideSAT`). A igualdade é das funções: o módulo não constrói a máquina nem dá a cota do tempo.
-/

namespace TGLExt.ATetelestaiNaTM2

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AReleituraDoMerge
open TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.TetelestaiTerminal

end TGLExt.ATetelestaiNaTM2

namespace TGLExt.ATetelestaiNaTM2

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AReleituraDoMerge
open TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.TetelestaiTerminal

def leitorTetelestai (φf : FormulaCrua) : Bool :=
  solveIALD (nomesDaFita φf) (paraCNF φf)

theorem leitorTetelestai_correto (φf : FormulaCrua) :
    leitorTetelestai φf = true ↔ SATcru φf := by
  unfold leitorTetelestai
  exact (solveIALD_spec _ _).trans (sat_cru_sse_sat φf).symm

theorem satisfazivel_iff_satcru (φf : FormulaCrua) :
    satisfazivel φf ↔ SATcru φf := by
  constructor
  · rintro ⟨w, hw⟩
    refine ⟨fun i => (w[i]?).getD false, ?_⟩
    intro C hC
    unfold TGLExt.APonteAoTM2.verificaNaFita at hw
    rw [List.all_eq_true] at hw
    have hC' := hw C hC
    rw [List.any_eq_true] at hC'
    obtain ⟨p, hp, hpw⟩ := hC'
    refine ⟨p, hp, ?_⟩
    have hwp : w[p.1]? = some p.2 := by simpa using hpw
    simp [hwp]
  · intro h
    obtain ⟨w, _, hw⟩ := (sat_cru_sse_certificado φf).mp h
    exact ⟨w, hw⟩

theorem leitorTetelestai_eq_decideSAT :
    leitorTetelestai = decideSAT := by
  funext φf
  apply Bool.eq_iff_iff.mpr
  rw [leitorTetelestai_correto]
  classical
  unfold decideSAT
  rw [decide_eq_true_eq]
  exact (satisfazivel_iff_satcru φf).symm

/-!
## O que a fronteira pede além do leitor

Habitar `AFronteira` requer uma `Turing.FinTM2` concreta, as equivalências dos alfabetos, um `Polynomial ℕ` fixo e `outputsFun` para toda fórmula em `codificaSoFormula`, com saída exatamente `codificaSaida (decideSAT φf)`. Este módulo não os constrói: a correção do bootstrap e a contabilidade do livro têm cota exponencial, e as identidades da penalidade e do Nome dão a semântica do zero da energia, não uma compilação para `TM2ComputableInPolyTime`.
-/


end TGLExt.ATetelestaiNaTM2
