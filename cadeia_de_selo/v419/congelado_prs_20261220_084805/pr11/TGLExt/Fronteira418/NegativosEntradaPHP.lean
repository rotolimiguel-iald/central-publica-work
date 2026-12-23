import TGLExt.Fronteira418.NegativosValida
import TGLExt.Fronteira418.NegativosPrefixo
import TGLExt.Fronteira418.PombosMontagem
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ListMap

/-!
# Entrada válida da máquina modular gerada por TM2 polinomiais
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open Turing StateTransition
open TGLExt TGLExt.APonteAoTM2
open CLRS.Chapter34.Turing.PolyBuilder

/-- Tradução dos símbolos do enumerador para o alfabeto da máquina modular. -/
def unaryParaNeg : UnaryFrameSym → NegSym
  | .tick => .tick
  | .separator => .sep
  | .frameEnd => .inicio

/-- A tradução preserva exatamente a forma serial de um par. -/
theorem unaryParaNeg_parUnario (u v : ℕ) :
    (parUnario u v).map unaryParaNeg = parNegFita u v := by
  simp [parUnario, encodeUnaryFrame, encodeUnaryFrameBlock, parNegFita, unaryParaNeg,
    List.map_append, List.append_assoc]

/-- A corrente de pares no alfabeto da máquina modular. -/
def paresNegSimbolos (input : List Bool) : List NegSym := (paresPHP input).map unaryParaNeg

/-- O mapa de símbolos é composto com o enumerador, sem computação gratuita. -/
noncomputable def paresNegSimbolos_TM2 :
    Turing.TM2ComputableInPolyTime id id paresNegSimbolos := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    paresPHP_TM2 (listMap_computableInPolyTime unaryParaNeg)
  change Turing.TM2ComputableInPolyTime id id
    (fun input => (paresPHP input).map unaryParaNeg)
  exact Classical.choice composed

/-- Produto cartesiano de índices associado a `(p,b)`. -/
def paresProduto (q : ℕ × ℕ) : List (ℕ × ℕ) :=
  (List.range (q.1 * q.2)) ×ˢ (List.range (q.1 * q.2))

/-- A saída do enumerador, reindexada pela entrada pública `(p,b)`. -/
noncomputable def paresNegPar_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id (fun q => paresNegFita (paresProduto q)) where
  tm := paresNegSimbolos_TM2.tm
  inputAlphabet := paresNegSimbolos_TM2.inputAlphabet
  outputAlphabet := paresNegSimbolos_TM2.outputAlphabet
  time := paresNegSimbolos_TM2.time
  outputsFun q := by
    have h := paresNegSimbolos_TM2.outputsFun (marcadosPHP q.1 q.2)
    rw [show paresNegSimbolos (marcadosPHP q.1 q.2) = paresNegFita (paresProduto q) by
      unfold paresNegSimbolos
      rw [paresPHP_marcadosPHP]
      simp [paresNegFita, paresProduto, List.map_flatMap, unaryParaNeg_parUnario]] at h
    simpa [entradaPHP] using h

/-- O prefixo reindexado pela mesma entrada `(p,b)`. -/
noncomputable def prefixoNegPar_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id
      (fun q => List.replicate q.2 NegSym.setup ++ [.inicio]) where
  tm := prefixoNeg_computableInPolyTime.tm
  inputAlphabet := prefixoNeg_computableInPolyTime.inputAlphabet
  outputAlphabet := prefixoNeg_computableInPolyTime.outputAlphabet
  time := prefixoNeg_computableInPolyTime.time
  outputsFun q := by
    simpa [entradaPHP, prefixoNegSpec_marcadosPHP] using
      prefixoNeg_computableInPolyTime.outputsFun (marcadosPHP q.1 q.2)

/-- Código de dois símbolos para o alfabeto intermediário finito. -/
def negSymPar : NegSym → UnaryFrameSym × UnaryFrameSym
  | .setup => (.tick, .tick)
  | .inicio => (.tick, .separator)
  | .tick => (.tick, .frameEnd)
  | .sep => (.separator, .tick)

/-- Decodificador com fallback fora das quatro imagens. -/
def negSymDePar : UnaryFrameSym → UnaryFrameSym → NegSym
  | .tick, .tick => .setup
  | .tick, .separator => .inicio
  | .tick, .frameEnd => .tick
  | .separator, .tick => .sep
  | _, _ => .setup

theorem negSymDePar_negSymPar (s : NegSym) :
    negSymDePar (negSymPar s).1 (negSymPar s).2 = s := by
  cases s <;> rfl

/-- Concatenação das duas computações sobre a mesma entrada pública. -/
noncomputable def entradaNegPHPRaw_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP id
      (fun q => (List.replicate q.2 NegSym.setup ++ [.inicio]) ++ paresNegFita (paresProduto q)) :=
  fixedPairSameInputConcat_computableInPolyTime
    negSymPar negSymDePar negSymDePar_negSymPar prefixoNegPar_TM2 paresNegPar_TM2

/-- A entrada intermediária carrega a prova de validade exigida pela máquina modular. -/
def entradaValidPHP (q : ℕ × ℕ) : ValidNegInput :=
  ⟨(q.2, paresProduto q), by
    by_cases hb : 0 < q.2
    · exact Or.inl hb
    · have hz : q.2 = 0 := by omega
      exact Or.inr (by simp [paresProduto, hz])⟩

/-- A codificação do subtipo coincide com a concatenação efetivamente computada. -/
theorem validNegEncoding_entradaValidPHP (q : ℕ × ℕ) :
    validNegEncoding (entradaValidPHP q) =
      (List.replicate q.2 NegSym.setup ++ [.inicio]) ++ paresNegFita (paresProduto q) := by
  simp [validNegEncoding, entradaValidPHP, entradaNeg, List.append_assoc]

/-- Transporte da TM2 crua para a função cujo resultado contém a prova de validade. -/
noncomputable def entradaValidPHP_TM2 :
    Turing.TM2ComputableInPolyTime entradaPHP validNegEncoding entradaValidPHP where
  tm := entradaNegPHPRaw_TM2.tm
  inputAlphabet := entradaNegPHPRaw_TM2.inputAlphabet
  outputAlphabet := entradaNegPHPRaw_TM2.outputAlphabet
  time := entradaNegPHPRaw_TM2.time
  outputsFun q := by
    rw [validNegEncoding_entradaValidPHP]
    exact entradaNegPHPRaw_TM2.outputsFun q

end Fronteira418

#print axioms Fronteira418.paresNegSimbolos_TM2
#print axioms Fronteira418.paresNegPar_TM2
#print axioms Fronteira418.prefixoNegPar_TM2
#print axioms Fronteira418.entradaNegPHPRaw_TM2
#print axioms Fronteira418.entradaValidPHP_TM2
