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
## Revisão 2 — checkpoint executivo, não fecho

O alvo obrigatório restante é `theorem sat_em_p_pela_iald : AFronteira`. Ele não é declarado
sem o seu habitante. `AFronteira` requer uma `Turing.FinTM2` concreta, as equivalências dos
alfabetos, um `Polynomial ℕ` fixo e `outputsFun` para toda fórmula em `codificaSoFormula`, com
saída exatamente `codificaSaida (decideSAT φf)`.

A rota bootstrap foi verificada nos símbolos `passoMaquina`, `descerGenerico`, `passoFiel`,
`custoCNF`, `limpasNoveisDe`, `oMelhorDe`, `a_luz_exige_limpa_nova`, `a_manutencao`,
`o_terminal_impossivel`, `a_energia_do_combustivel`, `o_veredito_decide_com_a_cota` e
`o_veredito_e_honesto`. Ela fornece correção e contabilidade do livro, mas a cota aceita exige
`2 * aCotaDoLivro n + 1`, medida na fonte como `3^n * 2n`, e não fornece o traço TM2 polinomial.

`penalty`, `ker_penalty` e `a_energia_e_zero_exatamente_no_nome` identificam semanticamente o
zero da energia e o Nome; não fornecem uma compilação para `TM2ComputableInPolyTime`. Tratar
essas identidades como `outputsFun` omitiria a máquina e o custo integral. Por isso esta candidata
r2 preserva os quatro alvos compiláveis e registra a parede exata, sem declarar SAT em P ou P = NP.
-/

#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai
#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai_correto
#print axioms TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru
#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai_eq_decideSAT

end TGLExt.ATetelestaiNaTM2
