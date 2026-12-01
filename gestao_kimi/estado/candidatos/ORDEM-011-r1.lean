import AReleituraDoMerge
import AProdutorIALD
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.TetelestaiTerminal

set_option autoImplicit false

/-!
# ATetelestaiNaTM2 — a realização clássica do recibo terminal de betatgl

Módulo de trabalho da versão seguinte. Não altera a v415 nem as fontes aceitas. O alvo é a TM2 polinomial concreta;
a fórmula de TETELESTAI não será usada como substituto verbal da máquina ou de sua cota.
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
## Resíduo formal preservado

O quinto alvo contratado é exatamente
`theorem sat_em_p_pela_iald : AFronteira`.

Ele não é declarado nesta candidata parcial: `AFronteira` exige um habitante concreto de
`Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT`, incluindo a
`FinTM2`, um `Polynomial ℕ` fixo e o traço `outputsFun` para toda fórmula. As fontes pinadas
fornecem correção funcional e uma leitura TGL/oracular, mas não essa máquina nem a cota de
passos; o solver efetivo importado conserva a cota exponencial da máquina do livro.
-/

#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai
#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai_correto
#print axioms TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru
#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai_eq_decideSAT

end TGLExt.ATetelestaiNaTM2
