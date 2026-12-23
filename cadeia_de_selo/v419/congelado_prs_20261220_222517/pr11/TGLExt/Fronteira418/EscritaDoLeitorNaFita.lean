import TGLExt.Fronteira418.PonteDecisorEscritor
import TGLExt.Fronteira418.ColetaOnTape
import TGLExt.Fronteira418.NomePorIteracao
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Reverse

set_option autoImplicit false

/-!
# Decidir ⇔ escrever o leitor (montagem do laço na fita)

Montagem sobre as rodadas do Kimi de 20–21/12 (`ColetaOnTape`, `LoopRun`, `LoopBound`,
`NomePorIteracao`). Dado um decisor polinomial `D` de `decideSAT`, a rodada concreta
`maquinaDaRodadaConcreta D` faz um passo `passoParcial decideSAT`. Aqui ela é posta no laço
com o combustível certo e a saída é lida:

1. `empacotador`: a fórmula vira o pacote do laço, com uma marca de combustível por símbolo
   de cláusula. São `nomesDaFita f − 1` marcas, e o laço faz `nomesDaFita f` rodadas.
2. `laco`: o controlador `machine` do Kimi como máquina polinomial (`preparedOutputs` e
   `loop_run`, relógio `loopClock_le_bound`).
3. `bitsDaEntrada` projeta os bits, e `reverse_computableInPolyTime` os põe na ordem.
4. `comp_scratch` compõe as quatro.

★★ `decidir_sse_escrever_o_leitor`: `AFronteira ↔` existe máquina polinomial que escreve
`leitorDoSentido`. A volta é `a_fronteira_se_o_nome_for_polinomial` (Kimi).

Parede: a equivalência é a autorredução de SAT (decisão ⇔ busca). Ela não constrói o decisor.
`AFronteira` continua [OPEN].
-/

namespace Fronteira418.EscritaDoLeitor

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open CLRS.Chapter34.Turing.PolyBuilder

/-- O alfabeto de saída da rodada é finito: está em bijeção com `Simbolo`. -/
instance fintypeSaidaDaRodada (M : DecisorCompleto) : Fintype (M.tm.Γ M.tm.k₁) :=
  Fintype.ofEquiv Simbolo M.outputAlphabet.symm

/-! ## 1. O pacote do laço -/

/-- Recebe marca de combustível todo símbolo de cláusula: nem o terminador da fórmula nem a
divisória. -/
def marcaDeRodada (s : Simbolo) : Bool := s != Simbolo.fimF && s != Simbolo.sep

/-- Uma célula de dado por símbolo, precedida de uma marca quando o símbolo é marcado. -/
def emitPack (M : DecisorCompleto) (s : Simbolo) :
    List (Option (Sum Simbolo (M.tm.Γ M.tm.k₁))) :=
  if marcaDeRodada s then [none, some (Sum.inl s)] else [some (Sum.inl s)]

/-- O pacote da fórmula. -/
def empacota (M : DecisorCompleto) (f : FormulaCrua) :
    List (Option (Sum Simbolo (M.tm.Γ M.tm.k₁))) :=
  (codificaSoFormula f).flatMap (emitPack M)

/-- O corpo local do empacotador. -/
def corpoEmpacota (M : DecisorCompleto) :
    LoopBody Simbolo (Option (Sum Simbolo (M.tm.Γ M.tm.k₁))) where
  emit := emitPack M
  cost _ := 2
  emit_length_le_cost := by
    intro s
    by_cases h : marcaDeRodada s = true <;> simp [emitPack, h]

/-- O empacotador é polinomial. -/
noncomputable def empacotador (M : DecisorCompleto) :
    Turing.TM2ComputableInPolyTime codificaSoFormula (empacota M) id :=
  let B := boundedLoop_computableInPolyTime (corpoEmpacota M)
  { tm := B.tm
    inputAlphabet := B.inputAlphabet
    outputAlphabet := B.outputAlphabet
    time := B.time
    outputsFun := fun f => B.outputsFun (codificaSoFormula f) }

/-- Todo símbolo de cláusula é marcado. -/
theorem marca_da_clausula (C : List (ℕ × Bool)) (s : Simbolo)
    (hs : s ∈ codificaClausula C) : marcaDeRodada s = true := by
  unfold codificaClausula at hs
  rcases List.mem_append.mp hs with h | h
  · obtain ⟨p, _, hp⟩ := List.mem_flatMap.mp h
    obtain ⟨i, b⟩ := p
    unfold codificaLiteral at hp
    rcases List.mem_cons.mp hp with h1 | h1
    · subst h1
      cases b <;> simp [marcaDeRodada]
    · rw [List.eq_of_mem_replicate h1]
      simp [marcaDeRodada]
  · rw [List.mem_singleton.mp h]
    simp [marcaDeRodada]

/-- As marcas da fórmula são uma a menos que os nomes da fita. -/
theorem marcas_da_formula (f : FormulaCrua) :
    ((codificaSoFormula f).filter marcaDeRodada).length + 1 = nomesDaFita f := by
  have hA : (f.flatMap codificaClausula).filter marcaDeRodada = f.flatMap codificaClausula := by
    rw [List.filter_eq_self]
    intro s hs
    obtain ⟨C, _, hC⟩ := List.mem_flatMap.mp hs
    exact marca_da_clausula C s hC
  have e : codificaSoFormula f =
      f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep] := by
    simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits]
  rw [e, List.filter_append, hA]
  simp [nomesDaFita, codificaFormula, marcaDeRodada]

/-- O número de marcas do pacote. -/
theorem marcas_empacotadas (M : DecisorCompleto) (l : List Simbolo) :
    ticks M.tm (l.flatMap (emitPack M)) = (l.filter marcaDeRodada).length := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    unfold ticks at ih ⊢
    rw [List.flatMap_cons, List.filter_append, List.length_append, ih]
    by_cases h : marcaDeRodada x = true
    · simp [emitPack, h]
      omega
    · simp [emitPack, h]

/-- Os dados do pacote, lidos pelo controlador, são a entrada da primeira rodada. -/
theorem dados_empacotados (M : DecisorCompleto) (l : List Simbolo) :
    ((l.flatMap (emitPack M)).filterMap id).map
        (readSymbol M.tm M.inputAlphabet.invFun (readOutM M)) =
      l.map M.inputAlphabet.invFun := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    rw [List.flatMap_cons, List.filterMap_append, List.map_append, ih]
    by_cases h : marcaDeRodada x = true <;> simp [emitPack, h, readSymbol]

/-- O pacote tem pelo menos uma célula por símbolo. -/
theorem comprimento_empacotado (M : DecisorCompleto) (l : List Simbolo) :
    l.length ≤ (l.flatMap (emitPack M)).length := by
  induction l with
  | nil => simp
  | cons x l ih =>
    rw [List.flatMap_cons, List.length_append, List.length_cons]
    have h1 : 1 ≤ (emitPack M x).length := by
      by_cases h : marcaDeRodada x = true <;> simp [emitPack, h]
    omega

theorem ticks_empacota (M : DecisorCompleto) (f : FormulaCrua) :
    ticks M.tm (empacota M f) = ((codificaSoFormula f).filter marcaDeRodada).length :=
  marcas_empacotadas M (codificaSoFormula f)

theorem dados_empacota (M : DecisorCompleto) (f : FormulaCrua) :
    ((empacota M f).filterMap id).map
        (readSymbol M.tm M.inputAlphabet.invFun (readOutM M)) =
      (codificaSoFormula f).map M.inputAlphabet.invFun :=
  dados_empacotados M (codificaSoFormula f)

/-! ## 2. O laço como máquina polinomial -/

/-- O controlador do Kimi sobre a rodada `M`. -/
noncomputable abbrev maquinaDoLaco (M : DecisorCompleto) : FinTM2 :=
  machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)

/-- O relógio do laço inteiro, carga incluída. -/
noncomputable def tempoDoLaco (M : DecisorCompleto) : Polynomial ℕ :=
  Polynomial.X + Polynomial.X + 1 + 1 + (loopBound M).comp (Polynomial.X + Polynomial.X)

/-- Carga, `nomesDaFita f` rodadas e parada, com o relógio. -/
noncomputable def corre (M : DecisorCompleto) (f : FormulaCrua) :
    StateTransition.EvalsToInTime (maquinaDoLaco M).step
      (initList (maquinaDoLaco M) (empacota M f))
      (some (haltList (maquinaDoLaco M)
        (List.map M.outputAlphabet.invFun
          (codificaEntrada ((passoParcial decideSAT)^[nomesDaFita f] (f, []))))))
      ((tempoDoLaco M).eval (empacota M f).length) := by
  have hp := preparedOutputs M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)
    (empacota M f)
  rw [ticks_empacota M f, dados_empacota M f] at hp
  have hl := loop_run M ((codificaSoFormula f).filter marcaDeRodada).length (f, [])
  rw [marcas_da_formula f] at hl
  have chain := StateTransition.EvalsToInTime.trans _ _ _ _ _ _ hp hl
  refine { chain with steps_le_m := le_trans chain.steps_le_m ?_ }
  have hn : ((codificaSoFormula f).filter marcaDeRodada).length ≤
      (codificaEntrada (f, [])).length :=
    List.length_filter_le _ _
  have hc := loopClock_le_bound M _ (f, []) hn
  have hlen : (codificaEntrada (f, [])).length ≤ (empacota M f).length :=
    comprimento_empacotado M (codificaSoFormula f)
  have hm : (loopBound M).eval (2 * (codificaEntrada (f, [])).length) ≤
      (loopBound M).eval ((empacota M f).length + (empacota M f).length) :=
    Turing.TM2Comp.Polynomial.eval_mono_nat (by omega)
  simp only [tempoDoLaco, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_one,
    Polynomial.eval_comp]
  omega

/-- O alfabeto de entrada do laço é o próprio pacote. -/
theorem mapa_identidade (M : DecisorCompleto)
    (l : List (Option (Sum Simbolo (M.tm.Γ M.tm.k₁)))) :
    List.map (Equiv.refl ((maquinaDoLaco M).Γ (maquinaDoLaco M).k₀)).invFun l = l := by
  exact List.map_id l

/-- ★ O laço de `nomesDaFita f` rodadas é uma máquina polinomial. -/
noncomputable def laco (M : DecisorCompleto) :
    Turing.TM2ComputableInPolyTime (empacota M) codificaEntrada
      (fun f => (passoParcial decideSAT)^[nomesDaFita f] (f, [])) where
  tm := maquinaDoLaco M
  inputAlphabet := Equiv.refl ((maquinaDoLaco M).Γ (maquinaDoLaco M).k₀)
  outputAlphabet := M.outputAlphabet
  time := tempoDoLaco M
  outputsFun f := by
    erw [mapa_identidade M (empacota M f)]
    exact corre M f

/-! ## 3. Os bits do laço são o leitor -/

/-- Troca a codificação da saída quando as palavras coincidem. -/
noncomputable def trocaSaida {α β β' Γ Δ : Type} {ea : α → List Γ} {eb : β → List Δ}
    {eb' : β' → List Δ} {f : α → β} {f' : α → β'}
    (C : Turing.TM2ComputableInPolyTime ea eb f) (h : ∀ a, eb (f a) = eb' (f' a)) :
    Turing.TM2ComputableInPolyTime ea eb' f' where
  tm := C.tm
  inputAlphabet := C.inputAlphabet
  outputAlphabet := C.outputAlphabet
  time := C.time
  outputsFun a := by
    rw [← h a]
    exact C.outputsFun a

/-- A pilha de bits depois de `nomesDaFita f` rodadas, invertida, é o leitor do sentido. -/
theorem os_bits_do_laco (f : FormulaCrua) :
    (codificaBits ((passoParcial decideSAT)^[nomesDaFita f] (f, [])).2).reverse =
      codificaBits (leitorDoSentido f) := by
  rw [bits_iterate_reverse, List.append_nil]
  simp [codificaBits, leitorDoSentido]

/-- ★ Da rodada polinomial sai o escritor polinomial do leitor. -/
theorem o_escritor_do_leitor (M : DecisorCompleto) :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) := by
  obtain ⟨C₁⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch (empacotador M) (laco M)
  obtain ⟨C₂⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch C₁ bitsDaEntrada
  obtain ⟨C₃⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch C₂
    (reverse_computableInPolyTime (Γ := Simbolo))
  exact ⟨trocaSaida C₃ (fun f => os_bits_do_laco f)⟩

/-- ★ O decisor polinomial escreve o leitor em prazo polinomial. -/
theorem o_decisor_escreve_o_leitor
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :=
  o_escritor_do_leitor (maquinaDaRodadaConcreta D)

/-! ## 4. A equivalência -/

/-- ★★ Decidir ⇔ escrever o leitor. -/
theorem decidir_sse_escrever_o_leitor :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :=
  ⟨fun h => Nonempty.elim h o_decisor_escreve_o_leitor,
    fun h => Nonempty.elim h a_fronteira_se_o_nome_for_polinomial⟩

/-- ★★ A escrita da Lagrangiana (`AEscrita`) ⇔ a máquina que escreve o leitor. -/
theorem a_escrita_sse_o_leitor_escrito :
    Nonempty QWEN.AEscrita ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido) :=
  QWEN.a_escrita_e_a_fronteira.trans decidir_sse_escrever_o_leitor

end Fronteira418.EscritaDoLeitor

#print axioms Fronteira418.EscritaDoLeitor.marca_da_clausula
#print axioms Fronteira418.EscritaDoLeitor.marcas_da_formula
#print axioms Fronteira418.EscritaDoLeitor.marcas_empacotadas
#print axioms Fronteira418.EscritaDoLeitor.dados_empacotados
#print axioms Fronteira418.EscritaDoLeitor.empacotador
#print axioms Fronteira418.EscritaDoLeitor.corre
#print axioms Fronteira418.EscritaDoLeitor.laco
#print axioms Fronteira418.EscritaDoLeitor.os_bits_do_laco
#print axioms Fronteira418.EscritaDoLeitor.o_escritor_do_leitor
#print axioms Fronteira418.EscritaDoLeitor.o_decisor_escreve_o_leitor
#print axioms Fronteira418.EscritaDoLeitor.decidir_sse_escrever_o_leitor
#print axioms Fronteira418.EscritaDoLeitor.a_escrita_sse_o_leitor_escrito
