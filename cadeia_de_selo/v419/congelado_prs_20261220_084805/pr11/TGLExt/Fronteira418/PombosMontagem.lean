import TGLExt.Fronteira418.PombosNegativosSerial
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.FixedPairSameInputConcat

/-!
# Montagem do candidato PHP completo

Os positivos não carregam mais `fimF`. Dada uma TM2 para os negativos seguidos
de `[fimF, sep]`, o combinador de mesma entrada produz a codificação pública do
candidato, sem duplicação informal da fita.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica
open CLRS.Chapter34.Turing.PolyBuilder

/-- Entrada unária marcada de um par `(p,b)`. -/
def entradaPHP (q : ℕ × ℕ) : List Bool := marcadosPHP q.1 q.2

/-- Saída positiva de um par `(p,b)`. -/
def positivosPar (q : ℕ × ℕ) : List Simbolo := blocosPositivosCodificados q.1 q.2

/-- A máquina dos positivos com a entrada reindexada por `(p,b)`. -/
noncomputable def positivosPar_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id positivosPar where
  tm := positivos_computableInPolyTime.tm
  inputAlphabet := positivos_computableInPolyTime.inputAlphabet
  outputAlphabet := positivos_computableInPolyTime.outputAlphabet
  time := positivos_computableInPolyTime.time
  outputsFun q := by
    simpa [entradaPHP, positivosPar, positivosProgram_marcadosPHP] using
      positivos_computableInPolyTime.outputsFun (marcadosPHP q.1 q.2)

/-- Os negativos e os dois terminadores da entrada pública. -/
def negativosComFinal (q : ℕ × ℕ) : List Simbolo :=
  (negativosPHPSerial q.1 q.2).flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep]

/-- Código de dois símbolos para o alfabeto finito da fita. -/
def simboloPar : Simbolo → UnaryFrameSym × UnaryFrameSym
  | .tick => (.tick, .tick)
  | .litT => (.tick, .separator)
  | .litF => (.tick, .frameEnd)
  | .fimC => (.separator, .tick)
  | .fimF => (.separator, .separator)
  | .sep => (.separator, .frameEnd)
  | .um => (.frameEnd, .tick)
  | .zero => (.frameEnd, .separator)

/-- Decodificador com um fallback fora das oito imagens. -/
def simboloDePar : UnaryFrameSym → UnaryFrameSym → Simbolo
  | .tick, .tick => .tick
  | .tick, .separator => .litT
  | .tick, .frameEnd => .litF
  | .separator, .tick => .fimC
  | .separator, .separator => .fimF
  | .separator, .frameEnd => .sep
  | .frameEnd, .tick => .um
  | .frameEnd, .separator => .zero
  | _, _ => .tick

theorem simboloDePar_simboloPar (s : Simbolo) :
    simboloDePar (simboloPar s).1 (simboloPar s).2 = s := by
  cases s <;> rfl

/-- A montagem, parametrizada apenas pela máquina ainda ausente dos negativos. -/
noncomputable def montaCandidatoPHP
    (M₂ : Turing.TM2ComputableInPolyTime entradaPHP id negativosComFinal) :
    Turing.TM2ComputableInPolyTime entradaPHP id
      (fun q => positivosPar q ++ negativosComFinal q) :=
  fixedPairSameInputConcat_computableInPolyTime
    simboloPar simboloDePar simboloDePar_simboloPar positivosPar_TM2 M₂

/-- A concatenação é a codificação pública exata do candidato PHP. -/
theorem montagem_serial (q : ℕ × ℕ) :
    positivosPar q ++ negativosComFinal q =
      codificaSoFormula (aFormulaNaFita (phpCNF q.1 q.2)) := by
  rw [codificaSoFormula, codificaEntrada, codificaFormula_php_serial]
  simp [positivosPar, negativosComFinal, blocosPositivosCodificados,
    codificaBits, List.append_assoc]

end Fronteira418

#print axioms Fronteira418.positivosPar_TM2
#print axioms Fronteira418.simboloDePar_simboloPar
#print axioms Fronteira418.montaCandidatoPHP
#print axioms Fronteira418.montagem_serial
