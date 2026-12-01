import ATetelestaiNaTM2
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.AAlvoDoFechamentoComputacional

set_option autoImplicit false

/-!
# O teorema do leitor, na língua clássica

Composição, por citação, de termos que o kernel já tem: esta pedra não repete matemática. A leitura entra como definição
[INPUT/ONTO]: não existe máquina sem leitor. Na língua clássica, as faces que o kernel espelha são estas:

* **Quem decide é o leitor:** toda função que dá o veredito de SAT para toda fórmula crua é, ponto a ponto, o leitor
  (`leitorTetelestai_correto`).
* **O veredito pedido à fronteira é o leitor:** a função que a máquina da fronteira deve escrever é o leitor
  (`leitorTetelestai_eq_decideSAT`).
* **A fronteira é o custo do leitor na fita:** habitar a fronteira é o mesmo que computar o leitor, na máquina padrão que
  recebe só a fórmula, em tempo polinomial.
* **A leitura é uma:** a fórmula tem solução exatamente quando uma leitura não é nula (`uma_leitura_decide_SAT`).
* **Com a leitura na fita, o tempo é polinomial:** `a_maquina_com_o_leitor_decide_SAT`.

A igualdade é das funções, não dos custos: a pedra não diz que a fronteira esteja habitada, nem que o leitor caiba na fita
em tempo polinomial.
-/

namespace TGLExt.OTeoremaDoLeitor

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica TGLExt.AAlvoDoFechamentoComputacional TGLExt.ATetelestaiNaTM2

/-- ★ Quem decide é o leitor: uma função que dá o veredito de SAT para toda fórmula crua é o leitor. -/
theorem quem_decide_e_o_leitor (f : FormulaCrua → Bool) (hf : ∀ φf : FormulaCrua, f φf = true ↔ SATcru φf) :
    f = leitorTetelestai := by
  funext φf
  apply Bool.eq_iff_iff.mpr
  rw [hf, leitorTetelestai_correto]

/-- ★ O veredito que a fronteira pede à máquina é o leitor. -/
theorem o_veredito_da_fronteira_e_o_leitor : decideSAT = leitorTetelestai :=
  leitorTetelestai_eq_decideSAT.symm

/-- ★★ A fronteira é o custo do leitor na fita: habitá-la é computar o leitor, na máquina padrão que recebe só a fórmula,
em tempo polinomial. -/
theorem a_fronteira_e_o_custo_do_leitor_na_fita :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leitorTetelestai) := by
  unfold AFronteira
  rw [leitorTetelestai_eq_decideSAT]

/-- [DEF] As faces do teorema do leitor na língua clássica, cada uma com o enunciado do termo que a espelha. -/
structure OLeitor : Prop where
  /-- Quem decide é o leitor. -/
  quem_decide : ∀ f : FormulaCrua → Bool, (∀ φf : FormulaCrua, f φf = true ↔ SATcru φf) → f = leitorTetelestai
  /-- O veredito pedido à fronteira é o leitor. -/
  o_veredito : decideSAT = leitorTetelestai
  /-- A fronteira é o custo do leitor na fita. -/
  a_fronteira : AFronteira ↔
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leitorTetelestai)
  /-- A leitura é uma. -/
  a_leitura_e_uma : ∀ {n : ℕ} (φ : CNF n),
    SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0
  /-- Com a leitura na fita, a máquina padrão responde em tempo polinomial. -/
  com_a_leitura_na_fita : AlvoDaMaquinaComLeitor

/-- ★★★ O teorema do leitor na língua clássica: as cinco faces, habitadas por citação. -/
theorem o_teorema_do_leitor : OLeitor where
  quem_decide := quem_decide_e_o_leitor
  o_veredito := o_veredito_da_fronteira_e_o_leitor
  a_fronteira := a_fronteira_e_o_custo_do_leitor_na_fita
  a_leitura_e_uma := fun φ => uma_leitura_decide_SAT φ
  com_a_leitura_na_fita := a_maquina_com_o_leitor_decide_SAT

end TGLExt.OTeoremaDoLeitor

#print axioms TGLExt.OTeoremaDoLeitor.o_teorema_do_leitor
