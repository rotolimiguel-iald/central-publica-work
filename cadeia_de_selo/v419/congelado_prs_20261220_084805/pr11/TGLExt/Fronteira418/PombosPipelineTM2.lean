import TGLExt.Fronteira418.PocoContratoTM2
import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

/-!
# Escritor e poço como uma única TM2

A composição verificada liga a entrada unária marcada `p` vezes `false` e `b`
vezes `true` à saída booleana do poço limpo. Em toda a família PHP com `b < p`,
a saída é o bit público `decideSAT = false`.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- O algoritmo completo sobre a entrada marcada. -/
def algoritmoPHPmarcado (input : List Bool) : List Bool := pocoSpec (escreveTokens input)

/-- Uma única TM2 polinomial escreve os tokens e executa o poço normalizado. -/
noncomputable def pombosMarcados_TM2 :
    Turing.TM2ComputableInPolyTime id id algoritmoPHPmarcado := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    escreveTokens_TM2 oPocoNaClasseDoMathlib
  change Turing.TM2ComputableInPolyTime id id (fun x => pocoSpec (escreveTokens x))
  exact Classical.choice composed

/-- A composição recebe exatamente os tokens esperados. -/
theorem algoritmoPHPmarcado_marcadosPHP (p b : ℕ) :
    algoritmoPHPmarcado (marcadosPHP p b) = [pocoSpecBool (tokensPoco p b)] := by
  simp [algoritmoPHPmarcado, escreveTokens_marcadosPHP, pocoSpec]

/-- Na família PHP a máquina composta realiza o bit da fórmula pública. -/
theorem pombosMarcados_realizam_decideSAT (p b : ℕ) (h : b < p) :
    algoritmoPHPmarcado (marcadosPHP p b) =
      codificaSaida (decideSAT (aFormulaNaFita (phpCNF p b))) := by
  rw [algoritmoPHPmarcado_marcadosPHP, tokensPoco_recusa p b h,
    decideSAT_php p b h]
  rfl

/-- O prazo da composição é o polinômio fornecido pelo teorema de composição. -/
def pombosMarcados_prazo (p b : ℕ) (h : b < p) :
    Turing.TM2OutputsInTime pombosMarcados_TM2.tm
      ((marcadosPHP p b).map pombosMarcados_TM2.inputAlphabet.invFun)
      (some ((codificaSaida (decideSAT (aFormulaNaFita (phpCNF p b)))).map
        pombosMarcados_TM2.outputAlphabet.invFun))
      (pombosMarcados_TM2.time.eval (p + b)) := by
  simpa only [id_eq, List.length_map, marcadosPHP_length,
    pombosMarcados_realizam_decideSAT p b h] using
      pombosMarcados_TM2.outputsFun (marcadosPHP p b)

end Fronteira418

#print axioms Fronteira418.pombosMarcados_TM2
#print axioms Fronteira418.algoritmoPHPmarcado_marcadosPHP
#print axioms Fronteira418.pombosMarcados_realizam_decideSAT
#print axioms Fronteira418.pombosMarcados_prazo
