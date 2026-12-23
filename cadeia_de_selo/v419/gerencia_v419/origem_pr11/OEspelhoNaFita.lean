import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Macros
import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

/-!
# O espelho na fita: a mesma fronteira, do outro lado

O leitor do espelho e o espelho do código são os da pedra `OCodigoEAMaquinaDeLeitura`, repetidos
aqui com o mesmo texto porque a pedra ainda não está no kernel. O leitor do espelho lê a lista
como «alguma cláusula, toda letra»; o espelho troca, em cada letra, a afirmada pela negada.

O que este módulo prova:

1. O espelho é uma máquina polinomial da fita na fita: troca `litT` por `litF` símbolo a símbolo
   (`o_espelho_na_fita`, `espelhoNaFita`).
2. No código espelhado, o leitor do espelho lê o avesso do leitor (`o_espelho_le_o_avesso`), e a
   fórmula não tem Nome se e só se o leitor do espelho aceita toda palavra
   (`toda_palavra_sse_sem_nome`, `a_tautologia_do_espelho`).
3. ★★ `a_tautologia_do_espelho_e_a_fronteira`: decidir na fita, com relógio polinomial, se o
   leitor do espelho aceita toda palavra é o mesmo que `AFronteira`.
4. Parede: o critério da pedra para «alguma palavra é aceita pelo leitor do espelho» é escrito
   cláusula a cláusula, mas a resposta dele não decide a fronteira: há duas fórmulas com o
   critério verdadeiro no código espelhado e respostas opostas (`o_criterio_nao_decide`).

Estatuto: o espelho troca a pergunta «existe palavra aceita» pela pergunta «toda palavra é
aceita» sem pagar nada, e por isso também não a barateia. `AFronteira` segue [OPEN].
-/

namespace Fronteira418.OEspelho

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open CLRS.Chapter34.Turing.PolyBuilder

/-! ## 1. O leitor do espelho e o espelho do código -/

/-- O leitor do espelho: «alguma cláusula, toda letra». -/
def leitorDoEspelho (f : List (List (ℕ × Bool))) (bits : List Bool) : Bool :=
  f.any fun C => C.all fun p => (bits[p.1]? == some p.2)

/-- O espelho do código: cada letra afirmada vira a negada, e cada negada a afirmada. -/
def espelhoDoCodigo (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  f.map fun C => C.map fun p => (p.1, !p.2)

open Classical in
/-- A pergunta do outro lado: o leitor do espelho aceita toda palavra que tem as letras do
código. -/
noncomputable def aceitaTodaPalavra (g : List (List (ℕ × Bool))) : Bool :=
  decide (∀ bits : List Bool, (∀ C ∈ g, ∀ p ∈ C, p.1 < bits.length) →
    leitorDoEspelho g bits = true)

/-- Espelhar duas vezes devolve o código. -/
theorem o_espelho_volta_a_si (f : List (List (ℕ × Bool))) :
    espelhoDoCodigo (espelhoDoCodigo f) = f := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    have hC : (C.map fun p : ℕ × Bool => (p.1, !p.2)).map (fun p : ℕ × Bool => (p.1, !p.2)) = C := by
      induction C with
      | nil => rfl
      | cons p C ihC => simp only [List.map_cons, Bool.not_not, Prod.mk.eta, ihC]
    simp only [espelhoDoCodigo, List.map_cons] at ih ⊢
    rw [hC, ih]

/-- O espelho não muda os índices das letras. -/
theorem o_espelho_guarda_as_letras (f : List (List (ℕ × Bool))) (m : ℕ) :
    (∀ C ∈ espelhoDoCodigo f, ∀ p ∈ C, p.1 < m) ↔ (∀ C ∈ f, ∀ p ∈ C, p.1 < m) := by
  constructor
  · intro h C hC p hp
    exact h (C.map fun p : ℕ × Bool => (p.1, !p.2)) (List.mem_map.mpr ⟨C, hC, rfl⟩)
      (p.1, !p.2) (List.mem_map.mpr ⟨p, hp, rfl⟩)
  · intro h C hC p hp
    unfold espelhoDoCodigo at hC
    obtain ⟨C0, hC0, rfl⟩ := List.mem_map.mp hC
    obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hp
    exact h C0 hC0 q hq

/-! ## 2. No código espelhado, o leitor do espelho lê o avesso -/

/-- Numa letra que a palavra tem, trocar a afirmada pela negada nega a leitura. -/
theorem a_letra_no_espelho (bits : List Bool) (v : ℕ) (b : Bool) (h : v < bits.length) :
    (bits[v]? == some (!b)) = !(bits[v]? == some b) := by
  rw [List.getElem?_eq_getElem h]
  generalize bits[v] = c
  cases c <;> cases b <;> rfl

/-- Numa cláusula cujas letras a palavra tem, «toda letra do espelho» é a negação de «alguma
letra». -/
theorem a_clausula_espelhada (bits : List Bool) (C : List (ℕ × Bool))
    (h : ∀ p ∈ C, p.1 < bits.length) :
    ((C.map fun p : ℕ × Bool => (p.1, !p.2)).all fun p => (bits[p.1]? == some p.2))
      = !(C.any fun p => (bits[p.1]? == some p.2)) := by
  induction C with
  | nil => rfl
  | cons p C ih =>
    have hp := h p (List.mem_cons_self ..)
    have hC := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    simp only [List.map_cons, List.all_cons, List.any_cons, hC,
      a_letra_no_espelho bits p.1 p.2 hp, Bool.not_or]

/-- ★ **O ESPELHO LÊ O AVESSO.** Em toda palavra que tem as letras do código, o leitor do espelho
sobre o código espelhado é a negação do leitor sobre o código. -/
theorem o_espelho_le_o_avesso (f : List (List (ℕ × Bool))) (bits : List Bool)
    (h : ∀ C ∈ f, ∀ p ∈ C, p.1 < bits.length) :
    leitorDoEspelho (espelhoDoCodigo f) bits = !(verificaNaFita f bits) := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    have hC := a_clausula_espelhada bits C (h C (List.mem_cons_self ..))
    have hf := ih (fun D hD => h D (List.mem_cons_of_mem _ hD))
    unfold leitorDoEspelho espelhoDoCodigo verificaNaFita at hf ⊢
    simp only [List.map_cons, List.any_cons, List.all_cons, hC, hf, Bool.not_and]

/-- Todo código tem um teto para os índices das suas letras. -/
theorem ha_um_teto (f : List (List (ℕ × Bool))) : ∃ m : ℕ, ∀ C ∈ f, ∀ p ∈ C, p.1 < m := by
  induction f with
  | nil => exact ⟨0, by simp⟩
  | cons C f ih =>
    obtain ⟨m, hm⟩ := ih
    have hC : ∃ k : ℕ, ∀ p ∈ C, p.1 < k := by
      clear hm
      induction C with
      | nil => exact ⟨0, by simp⟩
      | cons q C ihC =>
        obtain ⟨k, hk⟩ := ihC
        refine ⟨max (q.1 + 1) k, fun p hp => ?_⟩
        rcases List.mem_cons.mp hp with hpq | hp'
        · rw [hpq]; exact lt_of_lt_of_le (Nat.lt_succ_self _) (le_max_left _ _)
        · exact lt_of_lt_of_le (hk p hp') (le_max_right _ _)
    obtain ⟨k, hk⟩ := hC
    refine ⟨max k m, fun D hD p hp => ?_⟩
    rcases List.mem_cons.mp hD with hDC | hD'
    · rw [hDC] at hp; exact lt_of_lt_of_le (hk p hp) (le_max_left _ _)
    · exact lt_of_lt_of_le (hm D hD' p hp) (le_max_right _ _)

/-- A palavra que o leitor aceita continua aceita quando ganha letras no fim. -/
theorem a_palavra_maior_le_o_mesmo (f : List (List (ℕ × Bool))) (bs ext : List Bool)
    (h : verificaNaFita f bs = true) :
    verificaNaFita f (bs ++ ext) = true := by
  unfold verificaNaFita at h ⊢
  rw [List.all_eq_true] at h ⊢
  intro C hC
  have hCany := h C hC
  rw [List.any_eq_true] at hCany ⊢
  obtain ⟨p, hp, hlit⟩ := hCany
  refine ⟨p, hp, ?_⟩
  have heq : bs[p.1]? = some p.2 := by simpa using hlit
  have hlt : p.1 < bs.length := by
    by_contra hge
    rw [List.getElem?_eq_none (Nat.le_of_not_lt hge)] at heq
    exact absurd heq (by simp)
  rw [List.getElem?_append_left hlt, heq]
  simp

/-- ★ A fórmula não tem Nome se e só se, no código espelhado, o leitor do espelho aceita toda
palavra que tem as letras. -/
theorem toda_palavra_sse_sem_nome (f : List (List (ℕ × Bool))) :
    (∀ bits : List Bool, (∀ C ∈ espelhoDoCodigo f, ∀ p ∈ C, p.1 < bits.length) →
        leitorDoEspelho (espelhoDoCodigo f) bits = true) ↔ ¬ satisfazivel f := by
  constructor
  · rintro hall ⟨bs, hbs⟩
    obtain ⟨m, hm⟩ := ha_um_teto f
    have hpad := a_palavra_maior_le_o_mesmo f bs (List.replicate m false) hbs
    have hc : ∀ C ∈ f, ∀ p ∈ C, p.1 < (bs ++ List.replicate m false).length := by
      intro C hC p hp
      rw [List.length_append, List.length_replicate]
      exact lt_of_lt_of_le (hm C hC p hp) (Nat.le_add_left _ _)
    have h1 := o_espelho_le_o_avesso f _ hc
    rw [hpad, hall _ ((o_espelho_guarda_as_letras f _).mpr hc)] at h1
    exact absurd h1 (by decide)
  · intro hns bits hc
    have hc' := (o_espelho_guarda_as_letras f _).mp hc
    have hv : verificaNaFita f bits = false := by
      cases hb : verificaNaFita f bits
      · rfl
      · exact absurd ⟨bits, hb⟩ hns
    rw [o_espelho_le_o_avesso f bits hc', hv, Bool.not_false]

/-- ★ **A TAUTOLOGIA DO ESPELHO.** No código espelhado, a pergunta do outro lado é o avesso da
fronteira. -/
theorem a_tautologia_do_espelho (f : List (List (ℕ × Bool))) :
    aceitaTodaPalavra (espelhoDoCodigo f) = !decideSAT f := by
  classical
  cases h : decideSAT f
  · unfold decideSAT at h
    have hns : ¬ satisfazivel f := decide_eq_false_iff_not.mp h
    rw [Bool.not_false]
    unfold aceitaTodaPalavra
    exact decide_eq_true_iff.mpr ((toda_palavra_sse_sem_nome f).mpr hns)
  · unfold decideSAT at h
    have hs : satisfazivel f := decide_eq_true_iff.mp h
    rw [Bool.not_true]
    unfold aceitaTodaPalavra
    exact decide_eq_false_iff_not.mpr (fun hall => (toda_palavra_sse_sem_nome f).mp hall hs)

/-- Em todo código, a pergunta do outro lado é o avesso da fronteira no código espelhado. -/
theorem o_outro_lado_e_o_avesso (g : List (List (ℕ × Bool))) :
    aceitaTodaPalavra g = !decideSAT (espelhoDoCodigo g) := by
  have h := a_tautologia_do_espelho (espelhoDoCodigo g)
  rw [o_espelho_volta_a_si] at h
  exact h

/-! ## 3. O espelho na fita é polinomial -/

/-- O espelho de um símbolo: troca a letra afirmada pela negada e deixa os outros. -/
def trocaSinal : Simbolo → Simbolo
  | .tick => .tick
  | .litT => .litF
  | .litF => .litT
  | .fimC => .fimC
  | .fimF => .fimF
  | .sep => .sep
  | .um => .um
  | .zero => .zero

theorem o_literal_no_espelho (p : ℕ × Bool) :
    codificaLiteral (p.1, !p.2) = (codificaLiteral p).map trocaSinal := by
  obtain ⟨i, b⟩ := p
  cases b <;> simp [codificaLiteral, trocaSinal, List.map_replicate]

theorem as_letras_no_espelho (C : List (ℕ × Bool)) :
    (C.map fun p : ℕ × Bool => (p.1, !p.2)).flatMap codificaLiteral =
      (C.flatMap codificaLiteral).map trocaSinal := by
  induction C with
  | nil => rfl
  | cons p C ih =>
    rw [List.map_cons, List.flatMap_cons, List.flatMap_cons, List.map_append, ih,
      o_literal_no_espelho p]

theorem a_clausula_na_fita_do_espelho (C : List (ℕ × Bool)) :
    codificaClausula (C.map fun p : ℕ × Bool => (p.1, !p.2)) =
      (codificaClausula C).map trocaSinal := by
  unfold codificaClausula
  rw [List.map_append, as_letras_no_espelho]
  rfl

theorem as_clausulas_no_espelho (f : List (List (ℕ × Bool))) :
    (espelhoDoCodigo f).flatMap codificaClausula = (f.flatMap codificaClausula).map trocaSinal := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    unfold espelhoDoCodigo at ih ⊢
    rw [List.map_cons, List.flatMap_cons, List.flatMap_cons, List.map_append, ih,
      a_clausula_na_fita_do_espelho C]

/-- ★ O espelho na fita é a troca do sinal, símbolo a símbolo. -/
theorem o_espelho_na_fita (f : List (List (ℕ × Bool))) :
    codificaSoFormula (espelhoDoCodigo f) = (codificaSoFormula f).map trocaSinal := by
  unfold codificaSoFormula codificaEntrada codificaFormula
  rw [List.map_append, List.map_append, List.map_append, as_clausulas_no_espelho]
  rfl

/-- O corpo do laço do espelho: um símbolo por símbolo. -/
def corpoEspelho : LoopBody Simbolo Simbolo where
  emit s := [trocaSinal s]
  cost _ := 1
  emit_length_le_cost := by
    intro s
    simp

theorem o_corpo_e_a_troca (l : List Simbolo) :
    l.flatMap corpoEspelho.emit = l.map trocaSinal := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    rw [List.flatMap_cons, List.map_cons, ih]
    rfl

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

/-- O laço do espelho, lido sobre a fórmula. -/
noncomputable def espelhoCru :
    Turing.TM2ComputableInPolyTime codificaSoFormula
      (fun f => (codificaSoFormula f).flatMap corpoEspelho.emit) id :=
  let B := boundedLoop_computableInPolyTime corpoEspelho
  { tm := B.tm
    inputAlphabet := B.inputAlphabet
    outputAlphabet := B.outputAlphabet
    time := B.time
    outputsFun := fun f => B.outputsFun (codificaSoFormula f) }

/-- ★ O espelho é uma máquina polinomial da fita na fita. -/
noncomputable def espelhoNaFita :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula espelhoDoCodigo :=
  trocaSaida espelhoCru (fun f => by
    show (codificaSoFormula f).flatMap corpoEspelho.emit = codificaSoFormula (espelhoDoCodigo f)
    rw [o_corpo_e_a_troca, o_espelho_na_fita])

/-! ## 4. A pergunta do outro lado é a fronteira -/

/-- ★ Do decisor polinomial sai a máquina polinomial da pergunta do outro lado. -/
theorem o_decisor_responde_o_outro_lado
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida aceitaTodaPalavra) := by
  let D' : Turing.TM2ComputableInPolyTime codificaSoFormula Turing.TM2Comp.boolEncoding decideSAT :=
    trocaSaida D (fun _ => rfl)
  obtain ⟨C₁⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch espelhoNaFita D'
  obtain ⟨C₂⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch C₁
    Turing.TM2Comp.notComputableInPolyTime
  exact ⟨trocaSaida C₂ (fun g => by
    show [!(decideSAT (espelhoDoCodigo g))] = [aceitaTodaPalavra g]
    rw [o_outro_lado_e_o_avesso])⟩

/-- ★ Da máquina polinomial da pergunta do outro lado sai o decisor polinomial. -/
theorem o_outro_lado_decide
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida aceitaTodaPalavra) :
    AFronteira := by
  let T' : Turing.TM2ComputableInPolyTime codificaSoFormula Turing.TM2Comp.boolEncoding
      aceitaTodaPalavra :=
    trocaSaida T (fun _ => rfl)
  obtain ⟨C₁⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch espelhoNaFita T'
  obtain ⟨C₂⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch C₁
    Turing.TM2Comp.notComputableInPolyTime
  exact ⟨trocaSaida C₂ (fun f => by
    show [!(aceitaTodaPalavra (espelhoDoCodigo f))] = [decideSAT f]
    rw [a_tautologia_do_espelho, Bool.not_not])⟩

/-- ★★ **A TAUTOLOGIA DO ESPELHO É A FRONTEIRA.** Decidir na fita, com relógio polinomial, se o
leitor do espelho aceita toda palavra é o mesmo que `AFronteira`. -/
theorem a_tautologia_do_espelho_e_a_fronteira :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida aceitaTodaPalavra) :=
  ⟨fun h => Nonempty.elim h o_decisor_responde_o_outro_lado,
    fun h => Nonempty.elim h o_outro_lado_decide⟩

/-! ## 5. Parede: o critério do espelho não decide -/

/-- O critério da pedra para «alguma palavra é aceita pelo leitor do espelho»: alguma cláusula
sem a mesma letra afirmada e negada. -/
def criterioDoEspelho (g : List (List (ℕ × Bool))) : Prop :=
  ∃ C ∈ g, ∀ p ∈ C, ∀ q ∈ C, p.1 = q.1 → p.2 = q.2

/-- A fórmula `x₀ ∧ ¬x₀` não tem Nome. -/
theorem a_contradicao_nao_tem_nome : decideSAT [[(0, true)], [(0, false)]] = false := by
  unfold decideSAT
  rw [decide_eq_false_iff_not]
  rintro ⟨bs, h⟩
  cases bs with
  | nil => simp [verificaNaFita] at h
  | cons b bs => cases b <;> simp [verificaNaFita] at h

/-- A fórmula `x₀` tem Nome. -/
theorem a_letra_tem_nome : decideSAT [[(0, true)]] = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨[true], rfl⟩

/-- ★ **PAREDE: O CRITÉRIO DO ESPELHO NÃO DECIDE.** O critério vale no código espelhado de `x₀`
e no de `x₀ ∧ ¬x₀`, que têm respostas opostas; nenhuma leitura do critério dá a fronteira. -/
theorem o_criterio_nao_decide :
    criterioDoEspelho (espelhoDoCodigo [[(0, true)], [(0, false)]]) ∧
      criterioDoEspelho (espelhoDoCodigo [[(0, true)]]) ∧
      decideSAT [[(0, true)], [(0, false)]] ≠ decideSAT [[(0, true)]] ∧
      ¬ ∃ r : Prop → Bool, ∀ f, decideSAT f = r (criterioDoEspelho (espelhoDoCodigo f)) := by
  have h1 : criterioDoEspelho (espelhoDoCodigo [[(0, true)], [(0, false)]]) :=
    ⟨[(0, false)], by simp [espelhoDoCodigo], by simp⟩
  have h2 : criterioDoEspelho (espelhoDoCodigo [[(0, true)]]) :=
    ⟨[(0, false)], by simp [espelhoDoCodigo], by simp⟩
  have hne : decideSAT [[(0, true)], [(0, false)]] ≠ decideSAT [[(0, true)]] := by
    rw [a_contradicao_nao_tem_nome, a_letra_tem_nome]
    decide
  refine ⟨h1, h2, hne, ?_⟩
  rintro ⟨r, hr⟩
  have he : criterioDoEspelho (espelhoDoCodigo [[(0, true)], [(0, false)]]) =
      criterioDoEspelho (espelhoDoCodigo [[(0, true)]]) :=
    propext (iff_of_true h1 h2)
  exact hne (by rw [hr, hr [[(0, true)]], he])

end Fronteira418.OEspelho

#print axioms Fronteira418.OEspelho.o_espelho_volta_a_si
#print axioms Fronteira418.OEspelho.o_espelho_guarda_as_letras
#print axioms Fronteira418.OEspelho.o_espelho_le_o_avesso
#print axioms Fronteira418.OEspelho.toda_palavra_sse_sem_nome
#print axioms Fronteira418.OEspelho.a_tautologia_do_espelho
#print axioms Fronteira418.OEspelho.o_outro_lado_e_o_avesso
#print axioms Fronteira418.OEspelho.o_espelho_na_fita
#print axioms Fronteira418.OEspelho.espelhoNaFita
#print axioms Fronteira418.OEspelho.o_decisor_responde_o_outro_lado
#print axioms Fronteira418.OEspelho.o_outro_lado_decide
#print axioms Fronteira418.OEspelho.a_tautologia_do_espelho_e_a_fronteira
#print axioms Fronteira418.OEspelho.a_contradicao_nao_tem_nome
#print axioms Fronteira418.OEspelho.a_letra_tem_nome
#print axioms Fronteira418.OEspelho.o_criterio_nao_decide
