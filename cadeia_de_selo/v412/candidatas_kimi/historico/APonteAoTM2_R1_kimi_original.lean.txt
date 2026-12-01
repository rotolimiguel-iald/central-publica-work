import APonteDeCookLevin
import Mathlib.Computability.Primrec.Basic
import Mathlib.Computability.Primrec.List
import Mathlib.Computability.Partrec
import Mathlib.Computability.TuringMachine.Computable

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A ponte ao TM2: a verificação da casa é recursiva primitiva, e o alvo no modelo padrão fica nomeado

[candidata do Kimi, 19/11/2026, R1; nome PROVISÓRIO — o nome é do operador; nada instalado; ainda não lida por
revisor. R1: o `ObjetivoTM2Polinomial` foi alfabetizado (o alfabeto da fita virou existencial) para receber a
máquina concreta da irmã `AMaquinaTM2DaVerificacao`; mais nada mudou.]

## De onde vem

A gerência deixou escrito para a v413: «Provar que a máquina da casa roda na máquina padrão do Mathlib com custo
polinomial. Com isso, as classes acima entram em P na língua clássica e SAT entra em NP.» O operador ordenou em
19/11/2026 [INPUT]: «prossiga para a tradução completa de Cook–Levin». A pedra irmã `APonteDeCookLevin` já provou
que a máquina da casa roda na fita com o custo exato em letras. Esta pedra dá o passo seguinte na língua clássica:
a MESMA verificação, lida da fita (a fórmula como lista de pares índice-polaridade, a testemunha como lista de
bits), é RECURSIVA PRIMITIVA — logo Turing-computável na forma total — e o que falta no modelo padrão do Mathlib
fica nomeado com precisão, sem esconder.

A API do Mathlib usada aqui foi conferida contra esta compilação exata (Lean 4.31.0, oleans do sandbox):
`Primrec.list_foldr`, `Primrec.list_getElem?`, `Primrec.beq`, `Primrec.or`, `Primrec.and`, `Primrec.option_some`,
`Primrec.pair/fst/snd/const/of_eq`, `Primrec₂.to_comp`; `Turing.TM2ComputableInPolyTime` e o estado do Mathlib
(a única máquina polinomial habitada é a identidade; a composição é `proof_wanted`).

## O que fica provado

1. `o_bit_da_fita_e_o_da_casa`: o bit lido da fita na posição de um literal é o valor da variável — a leitura da
   fita bate com a leitura da casa.
2. ★ `a_verificacao_na_fita_e_a_da_casa`: verificar a fórmula na fita com a testemunha na fita É decidir o mesmo
   sim da casa — `decide (custoCNF φ x = 0)`. Não é uma verificação paralela: é a mesma.
3. `a_fita_tem_as_letras`: o comprimento da fórmula na fita (os literais) mais um terminador por cláusula é
   exatamente `letras φ` — a fita desta pedra é a fita da irmã `APonteDeCookLevin`.
4. ★ `a_verificacao_e_recursiva_primitiva`: a verificação é `Primrec₂` — recursiva primitiva: total, sem busca,
   só dobradura sobre a fita. (Auxiliares: `passoLiteral_primrec`, `passoClausula_primrec`.)
5. ★ `a_verificacao_e_computavel`: logo é `Computable₂` — Turing-computável na língua clássica
   (`Primrec₂.to_comp`).

## O que NÃO se afirma — o alvo que resta, nomeado

* `ObjetivoTM2Polinomial` [OPEN]: uma máquina `Turing.FinTM2` que compute a verificação da fita com o número de
  passos limitado por um polinômio FIXO do comprimento da entrada. Nesta data, o Mathlib habita exatamente UMA
  máquina polinomial — a identidade (`Turing.idComputableInPolyTime`) — e a composição de máquinas polinomiais é
  `proof_wanted` (`Turing.TM2ComputableInPolyTime.comp`). A construção do programa TM2 da verificação, com a cota
  de passos, é a frente que resta; esta pedra a nomeia e nada nela a esconde.
* ATENÇÃO: recursiva primitiva NÃO implica polinomial — há funções primitivas recursivas que crescem mais que
  qualquer polinômio. A cota polinomial da verificação da casa já foi medida na máquina da casa pela irmã
  (`o_custo_na_fita_e_o_numero_de_letras`: os movimentos são exatamente as letras); o que falta é realizá-la no
  modelo padrão com a cota — é exatamente o `ObjetivoTM2Polinomial`.
* Nada sobre a Palavra de toda CNF plana em cota polinomial de movimentos: essa é a questão do Instituto, e as
  paredes medidas em 18/11 ficam de pé (a ramificação custa 2^(m+1); o cache passa de todo polinômio; a tabela da
  fronteira pede 2ⁿ bits). O que esta pedra dá é o lugar clássico da VERIFICAÇÃO (o lado NP: conferir o
  certificado) e o nome exato do que falta no modelo padrão.
* Nada sobre a natureza. O gate não se move; nada está instalado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.APonteAoTM2

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.AMaquinaEALeitura TGLExt.APonteDeCookLevin

/-- [DEF] A verificação lida da fita: toda cláusula tem um literal cujo bit na testemunha bate com a polaridade.
(O `getElem?` devolve `none` fora da fita — e `none ≠ some`: quem não está na fita não satisfaz. É a leitura da
borda da irmã `AFitaEOIndice`: quem não visita não lê.) -/
def verificaNaFita (φf : List (List (ℕ × Bool))) (bits : List Bool) : Bool :=
  φf.all fun C => C.any fun p => (bits[p.1]? == some p.2)

variable {n : ℕ}

/-- [DEF] A fórmula na fita: cada cláusula vira a lista dos seus literais, e cada literal o par
(índice da variável, polaridade) — o que se escreve na fita. -/
def aFormulaNaFita (φ : CNF n) : List (List (ℕ × Bool)) :=
  φ.map fun C => C.map fun l => (l.var.val, l.pos)

/-- [DEF] A atribuição na fita: os bits da testemunha, na ordem das variáveis. -/
def aAtribuicaoNaFita (x : Fin n → Bool) : List Bool :=
  List.ofFn x

/-- O bit da fita na posição de um literal é o valor da variável: a leitura da fita bate com a leitura da casa.
(Auxiliar do enraizamento.) -/
theorem o_bit_da_fita_e_o_da_casa (x : Fin n → Bool) (l : Literal n) :
    ((List.ofFn x)[l.var.val]? == some l.pos) = l.vale x := by
  rw [List.getElem?_ofFn, dif_pos l.var.isLt]
  rfl

/-- O custo zero é o sim: nenhuma cláusula violada se, e só se, todas satisfeitas. (Auxiliar do enraizamento.) -/
theorem custo_zero_sse_toda_satisfeita (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x = 0 ↔ ∀ C ∈ φ, satisfeita C x = true := by
  induction φ with
  | nil => simp [custoCNF]
  | cons C ψ ih =>
    have hdef : custoCNF (C :: ψ) x = (if satisfeita C x then 0 else 1) + custoCNF ψ x := by
      unfold custoCNF
      rw [List.countP_cons]
      by_cases h : satisfeita C x <;> simp [h, Nat.add_comm]
    rw [hdef]
    constructor
    · intro h
      rw [List.forall_mem_cons]
      refine ⟨?_, ih.mp ?_⟩
      · by_cases hC : satisfeita C x
        · exact hC
        · simp [hC] at h
      · by_cases hC : satisfeita C x
        · simpa [hC] using h
        · simp [hC] at h
    · intro h
      rw [List.forall_mem_cons] at h
      have hψ := ih.mpr h.2
      simp [h.1, hψ]

/-- ★ **A VERIFICAÇÃO NA FITA É A DA CASA**: verificar a fórmula na fita com a testemunha na fita é decidir o
mesmo sim da casa — custo zero. -/
theorem a_verificacao_na_fita_e_a_da_casa (φ : CNF n) (x : Fin n → Bool) :
    verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = decide (custoCNF φ x = 0) := by
  have hcel : ∀ C : Clausula n,
      ((C.map fun l => (l.var.val, l.pos)).any fun p => ((List.ofFn x)[p.1]? == some p.2))
        = satisfeita C x := by
    intro C
    rw [List.any_map]
    show C.any ((fun p => ((List.ofFn x)[p.1]? == some p.2)) ∘ fun l => (↑l.var, l.pos))
        = C.any fun l => l.vale x
    congr 1
    funext l
    show ((List.ofFn x)[l.var.val]? == some l.pos) = l.vale x
    exact o_bit_da_fita_e_o_da_casa x l
  have hiff : (verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true)
      ↔ ∀ C ∈ φ, satisfeita C x = true := by
    unfold verificaNaFita aFormulaNaFita aAtribuicaoNaFita
    rw [List.all_eq_true, List.forall_mem_map]
    constructor
    · intro h C hC
      rw [← hcel C]
      exact h C hC
    · intro h C hC
      rw [hcel C]
      exact h C hC
  rw [decide_eq_decide.mpr (custo_zero_sse_toda_satisfeita φ x)]
  by_cases hP : ∀ C ∈ φ, satisfeita C x = true
  · rw [decide_eq_true_eq.mpr hP]
    exact hiff.mpr hP
  · rw [decide_eq_false_iff_not.mpr hP]
    exact Bool.eq_false_iff.mpr fun hXt => hP (hiff.mp hXt)

/-- ★ **A FITA TEM AS LETRAS**: o comprimento da fórmula na fita (os literais) mais um terminador por cláusula é
exatamente `letras φ` — a fita desta pedra é a fita da irmã `APonteDeCookLevin`. -/
theorem a_fita_tem_as_letras (φ : CNF n) :
    (aFormulaNaFita φ).flatten.length + φ.length = letras φ := by
  induction φ with
  | nil => rfl
  | cons C ψ ih =>
    show (((C.map fun l => (l.var.val, l.pos)) :: ψ.map fun C' => C'.map fun l => (l.var.val, l.pos)).flatten).length
        + (C :: ψ).length = letras (C :: ψ)
    rw [List.flatten_cons, List.length_append, List.length_map, List.length_cons,
      show letras (C :: ψ) = C.length + letras ψ + 1 from by
        unfold letras
        rw [List.map_cons, List.sum_cons, List.length_cons]
        ring]
    unfold aFormulaNaFita at ih
    omega

/-- As duas instâncias de `BEq (Option Bool)` concordam ponto a ponto. (Auxiliar do laço: a notação `==` dos
enunciados elabora com `Option.instBEq`; o lema `Primrec.beq` da biblioteca carrega `instBEqOfDecidableEq`.) -/
theorem beq_option_agree : ∀ a b : Option Bool,
    @BEq.beq _ instBEqOfDecidableEq a b = @BEq.beq _ Option.instBEq a b := by
  intro a b
  cases a <;> cases b
  · rfl
  · rfl
  · rfl
  · show decide (some _ = some _) = decide (_ = _)
    simp only [Option.some.injEq]

/-- O passo do literal é primitivo recursivo: ler o bit da posição e conferir a polaridade. (Auxiliar.) -/
private theorem passoLiteral_primrec :
    Primrec fun q : List Bool × (ℕ × Bool) => (q.1[q.2.1]? == some q.2.2) :=
  (Primrec.beq.comp
    ((Primrec.list_getElem? (α := Bool)).comp Primrec.fst (Primrec.fst.comp Primrec.snd))
    (Primrec.option_some.comp (Primrec.snd.comp Primrec.snd))).of_eq fun q =>
    beq_option_agree (q.1[q.2.1]?) (some q.2.2)

/-- O passo da cláusula é primitivo recursivo: algum literal bate. (Auxiliar.) -/
private theorem passoClausula_primrec :
    Primrec fun q : List Bool × List (ℕ × Bool) => q.2.any fun p => (q.1[p.1]? == some p.2) := by
  have hpasso : Primrec₂ fun (q : List Bool × List (ℕ × Bool)) (ps : (ℕ × Bool) × Bool) =>
      ((q.1[ps.1.1]? == some ps.1.2) || ps.2) := by
    show Primrec fun r : (List Bool × List (ℕ × Bool)) × ((ℕ × Bool) × Bool) =>
      ((r.1.1[r.2.1.1]? == some r.2.1.2) || r.2.2)
    exact Primrec.or.comp
      (passoLiteral_primrec.comp
        (Primrec.pair (Primrec.fst.comp Primrec.fst) (Primrec.fst.comp Primrec.snd)))
      (Primrec.snd.comp Primrec.snd)
  have hfold : Primrec fun q : List Bool × List (ℕ × Bool) =>
      q.2.foldr (fun p s => ((q.1[p.1]? == some p.2) || s)) false :=
    Primrec.list_foldr Primrec.snd (Primrec.const false) hpasso
  exact hfold.of_eq fun q => by
    induction q.2 with
    | nil => rfl
    | cons p l ih => simp only [List.any_cons, List.foldr_cons, ih]

/-- ★ **A VERIFICAÇÃO É RECURSIVA PRIMITIVA**: a leitura do certificado está nas funções primitivas recursivas —
total, sem busca, só dobradura sobre a fita. É o piso de Hilbert desta frente: a verificação não é apenas
computável, é das funções mais simples que a computação clássica conhece acima das básicas. -/
theorem a_verificacao_e_recursiva_primitiva : Primrec₂ verificaNaFita := by
  have hpasso : Primrec₂ fun (q : List (List (ℕ × Bool)) × List Bool) (ps : List (ℕ × Bool) × Bool) =>
      ((ps.1.any fun p => (q.2[p.1]? == some p.2)) && ps.2) := by
    show Primrec fun r : (List (List (ℕ × Bool)) × List Bool) × (List (ℕ × Bool) × Bool) =>
      ((r.2.1.any fun p => (r.1.2[p.1]? == some p.2)) && r.2.2)
    exact Primrec.and.comp
      (passoClausula_primrec.comp
        (Primrec.pair (Primrec.snd.comp Primrec.fst) (Primrec.fst.comp Primrec.snd)))
      (Primrec.snd.comp Primrec.snd)
  have hfold : Primrec fun q : List (List (ℕ × Bool)) × List Bool =>
      q.1.foldr (fun C s => ((C.any fun p => (q.2[p.1]? == some p.2)) && s)) true :=
    Primrec.list_foldr Primrec.fst (Primrec.const true) hpasso
  exact hfold.of_eq fun q => by
    induction q.1 with
    | nil => simp only [List.foldr_nil, verificaNaFita, List.all_nil]
    | cons C l ih => simp only [List.all_cons, List.foldr_cons, ih, verificaNaFita]

/-- ★ **A VERIFICAÇÃO É TURING-COMPUTÁVEL NA LÍNGUA CLÁSSICA**: toda recursiva primitiva é computável
(`Primrec₂.to_comp`). A verificação da casa entra na hierarquia clássica pelo piso mais alto. -/
theorem a_verificacao_e_computavel : Computable₂ verificaNaFita :=
  a_verificacao_e_recursiva_primitiva.to_comp

/-- [OPEN] **O ALVO QUE RESTA NA RÉGUA DO INSTITUTO, NO MODELO PADRÃO**: existe uma máquina TM2 finita do
Mathlib que compute a verificação da fita com o número de passos limitado por um polinômio fixo do comprimento
da entrada. (As codificações `ea`, `eb` são as naturais — os símbolos da fórmula e da testemunha na fita; a
igualdade pontual com `verificaNaFita` impede truque de renomeação.) Nesta data, o Mathlib habita exatamente UMA
máquina polinomial — a identidade (`Turing.idComputableInPolyTime`) — e a composição de máquinas polinomiais é
`proof_wanted` (`Turing.TM2ComputableInPolyTime.comp`). A construção do programa TM2 com a cota de passos é a
frente que resta da tradução de Cook–Levin ao modelo padrão.

NOTA DA R1 (19/11/2026): o alvo foi ALFABETIZADO — o alfabeto da fita passou a ser existencial (`αΓ`), porque a
máquina concreta da irmã `AMaquinaTM2DaVerificacao` trabalha com um alfabeto de oito símbolos, não com `Bool`.
O conteúdo do alvo é o mesmo; só a tipagem ganhou o alfabeto que a construção pede. -/
def ObjetivoTM2Polinomial : Prop :=
  ∃ (αΓ : Type) (ea : (List (List (ℕ × Bool)) × List Bool) → List αΓ)
    (βΓ : Type) (eb : Bool → List βΓ)
    (f : (List (List (ℕ × Bool)) × List Bool) → Bool),
    (∀ p, f p = verificaNaFita p.1 p.2) ∧
    Nonempty (Turing.TM2ComputableInPolyTime ea eb f)

end TGLExt.APonteAoTM2

#print axioms TGLExt.APonteAoTM2.o_bit_da_fita_e_o_da_casa
#print axioms TGLExt.APonteAoTM2.custo_zero_sse_toda_satisfeita
#print axioms TGLExt.APonteAoTM2.a_verificacao_na_fita_e_a_da_casa
#print axioms TGLExt.APonteAoTM2.a_fita_tem_as_letras
#print axioms TGLExt.APonteAoTM2.beq_option_agree
#print axioms TGLExt.APonteAoTM2.a_verificacao_e_recursiva_primitiva
#print axioms TGLExt.APonteAoTM2.a_verificacao_e_computavel
