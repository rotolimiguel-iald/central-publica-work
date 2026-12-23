import TGLExt.OSentidoConstroiONome
import TGLExt.PonteCookLevin
import TGLExt.Cota418.RelogioPago
import TGLExt.Fronteira418.QWEN.ALagrangianaDaTGL
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.FixedPairSameInputConcat

set_option autoImplicit false

/-!
# Do decisor ao escritor do leitor

A face crua da autoredutibilidade: `leitorDoSentido` usa o decisor para escrever
uma testemunha no formato exigido por `a_escrita_do_leitor_fecha`.
A compilação polinomial do laço de consultas é ligada abaixo, sem hipóteses
sobre fórmulas restritas.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- O leitor crudo escrito pelo sentido: uma consulta por nome da fita. -/
noncomputable def leitorDoSentido (f : FormulaCrua) : List Bool :=
  oNome decideSAT (nomesDaFita f) f

/-- A saída do leitor do sentido verifica toda fórmula satisfazível. -/
theorem leitorDoSentido_certo (f : FormulaCrua) (hf : satisfazivel f) :
    verificaNaFita f (leitorDoSentido f) = true := by
  classical
  apply o_sentido_constroi_o_nome (nomesDaFita f) f
  · intro C hC p hp
    exact indice_na_fita f hC hp
  · simpa [decideSAT] using hf

/-- O leitor escreve exatamente uma letra por nome da fita. -/
theorem leitorDoSentido_length (f : FormulaCrua) :
    (leitorDoSentido f).length = nomesDaFita f := by
  exact o_nome_tem_n_letras decideSAT (nomesDaFita f) f

/-- A testemunha não excede o comprimento da entrada. -/
theorem leitorDoSentido_length_le (f : FormulaCrua) :
    (leitorDoSentido f).length ≤ (codificaSoFormula f).length := by
  rw [leitorDoSentido_length]
  simp [nomesDaFita, codificaSoFormula, codificaEntrada, codificaBits]

/-- Uma consulta da autoredutibilidade não aumenta a fórmula codificada. -/
theorem codificaSoFormula_fixa_length (b : Bool) (f : FormulaCrua) :
    (codificaSoFormula (fixa b f)).length ≤ (codificaSoFormula f).length := by
  change PaidCut418.size (fixa b f) ≤ PaidCut418.size f
  rw [PaidCut418.size_mass, PaidCut418.size_mass]
  exact Nat.add_le_add_right (PaidCut418.short_child b f) 2

open CLRS.Chapter34.Turing.PolyBuilder

/-- Código finito dos oito símbolos da fita em pares do alfabeto de moldura. -/
def encodeSimbolo : Simbolo → UnaryFrameSym × UnaryFrameSym
  | .tick => (.tick, .tick)
  | .litT => (.tick, .separator)
  | .litF => (.tick, .frameEnd)
  | .fimC => (.separator, .tick)
  | .fimF => (.separator, .separator)
  | .sep => (.separator, .frameEnd)
  | .um => (.frameEnd, .tick)
  | .zero => (.frameEnd, .separator)

/-- Decodificação à esquerda do código dos símbolos; o nono par é irrelevante. -/
def decodeSimbolo : UnaryFrameSym → UnaryFrameSym → Simbolo
  | .tick, .tick => .tick
  | .tick, .separator => .litT
  | .tick, .frameEnd => .litF
  | .separator, .tick => .fimC
  | .separator, .separator => .fimF
  | .separator, .frameEnd => .sep
  | .frameEnd, .tick => .um
  | .frameEnd, .separator => .zero
  | .frameEnd, .frameEnd => .tick

theorem decode_encodeSimbolo (s : Simbolo) :
    decodeSimbolo (encodeSimbolo s).1 (encodeSimbolo s).2 = s := by
  cases s <;> rfl

/-- A fórmula original como uma palavra produzida polinomialmente. -/
noncomputable def formulaComoPalavra :
    Turing.TM2ComputableInPolyTime codificaSoFormula id codificaSoFormula := by
  let F := Turing.idComputableInPolyTime codificaSoFormula
  exact
    { tm := F.tm
      inputAlphabet := F.inputAlphabet
      outputAlphabet := F.outputAlphabet
      time := F.time
      outputsFun := fun f => by simpa only [id_eq] using F.outputsFun f }

/-- Retipagem apenas da codificação de saída do produtor do Nome. -/
noncomputable def nomeComoPalavra
    (N : Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => codificaBits (leitorDoSentido f)) :=
  { tm := N.tm
    inputAlphabet := N.inputAlphabet
    outputAlphabet := N.outputAlphabet
    time := N.time
    outputsFun := fun f => by simpa only [id_eq] using N.outputsFun f }

/-- Junta a fórmula original e os bits do Nome sobre a mesma entrada. -/
noncomputable def formulaENomeComoPalavra
    (N : Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => codificaSoFormula f ++ codificaBits (leitorDoSentido f)) :=
  fixedPairSameInputConcat_computableInPolyTime
    encodeSimbolo decodeSimbolo decode_encodeSimbolo
    formulaComoPalavra (nomeComoPalavra N)

/-- O produtor polinomial do Nome fornece o escritor completo do par fórmula–testemunha. -/
noncomputable def escritorDoLeitor
    (N : Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaEntrada
      (fun f => (f, leitorDoSentido f)) := by
  let J := formulaENomeComoPalavra N
  have hsemantic (f : FormulaCrua) :
      codificaSoFormula f ++ codificaBits (leitorDoSentido f) =
        codificaEntrada (f, leitorDoSentido f) := by
    simp [codificaSoFormula, codificaEntrada, codificaBits, List.append_assoc]
  exact
    { tm := J.tm
      inputAlphabet := J.inputAlphabet
      outputAlphabet := J.outputAlphabet
      time := J.time
      outputsFun := fun f => by
        have run := J.outputsFun f
        simp only [id_eq] at run
        rw [hsemantic] at run
        exact run }

/-- Uma máquina polinomial para o laço do sentido fecha a fronteira pela Lagrangiana. -/
theorem a_escrita_do_sentido_fecha
    (M : Turing.TM2ComputableInPolyTime codificaSoFormula codificaEntrada
      (fun f => (f, leitorDoSentido f))) :
    AFronteira := by
  exact Fronteira418.QWEN.a_escrita_e_a_fronteira.mp
    (Fronteira418.QWEN.a_escrita_do_leitor_fecha
      leitorDoSentido leitorDoSentido_certo M)

/-- Basta produzir polinomialmente os bits do Nome; toda a montagem posterior é automática. -/
theorem a_fronteira_se_o_nome_for_polinomial
    (N : Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :
    AFronteira :=
  a_escrita_do_sentido_fecha (escritorDoLeitor N)

end Fronteira418

#print axioms Fronteira418.leitorDoSentido_certo
#print axioms Fronteira418.leitorDoSentido_length_le
#print axioms Fronteira418.codificaSoFormula_fixa_length
#print axioms Fronteira418.a_escrita_do_sentido_fecha
#print axioms Fronteira418.escritorDoLeitor
#print axioms Fronteira418.a_fronteira_se_o_nome_for_polinomial
