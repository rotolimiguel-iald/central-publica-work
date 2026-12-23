import Mathlib
import TGLExt.AFronteiraNaLinguaClassica


/-!
# O ótimo e o perfeito: o decideSAT que se contenta com 98,8%

Duas leituras de «otimizar até 98,8% e não buscar os 100%», cada uma com o que é teorema e o que é
parede. A verificação é sempre a da fita, `verificaNaFita`.

**Primeira leitura: a fração das cláusulas.** `satisfeitas f bs` conta as cláusulas de `f` que a
leitura `bs` cumpre.

* ★ `a_metade_e_garantida`: sem cláusula vazia, uma das duas leituras constantes (tudo verdadeiro,
  tudo falso) cumpre ao menos metade das cláusulas. Não há busca.
* parede `o_otimo_nao_e_o_nome`: para toda fração `a/b < 1` há fórmula sem Nome com uma leitura
  que cumpre ao menos `a/b` das cláusulas. O bit «alguma leitura cumpre 98,8%» não é `decideSAT`.
* ★★ `o_limiar_e_o_nome`: para `0 < a ≤ b`, a fórmula acolchoada `acolchoa a b f` (`a` cópias de
  `f` e `(b − a)·m` cláusulas vazias, `m` o número de cláusulas de `f`; comprimento `b·m`) tem
  leitura que cumpre ao menos `a/b` das suas cláusulas se e somente se `f` tem Nome.
  ★ `o_bit_do_limiar_e_o_decideSAT`: o bit do limiar na fórmula acolchoada é `decideSAT f`.
  Decidir se o ótimo chega a 98,8% é decidir o Nome.
* [KNOWN], fora do kernel: em 3-SAT, garantir em tempo polinomial mais que 7/8 das cláusulas nas
  fórmulas com Nome já é NP-difícil (Håstad, pelo teorema PCP). Garantir 98,8% fica além dessa
  parede.

**Segunda leitura: a probabilidade de acerto.** Um procedimento com moeda `A f r` propõe uma
leitura para cada lance `r` de um tipo finito `R`; o lance acha quando a leitura passa na
verificação da fita.

* `sem_falso_positivo`: o que acha é Nome.
* ★★ `a_repeticao_apaga_o_erro`: se, em toda fórmula com Nome, no máximo 12 de cada 1000 lances
  não acham, então a resposta de `k` lances independentes (`repete`: acha em algum) erra em no
  máximo uma fração `2^(−6k)` das sequências de lances, e nunca erra nas fórmulas sem Nome.
  O 1,2% final custa `k` repetições.
* parede `o_acerto_medio_depende_da_amostra`: a máquina constante `true` acerta 988 de 1000
  fórmulas de uma amostra, e a constante `false` acerta 988 de 1000 de outra; nenhuma das duas lê a
  fórmula, e as duas erram em alguma. Acerto médio, sem dizer em quais fórmulas, não é decisão.
* [KNOWN], fora do kernel: um procedimento polinomial com moeda que ache o Nome com chance de ao
  menos 98,8% em toda fórmula com Nome põe NP dentro de RP. Essa pergunta está aberta e não é
  `AFronteira`, que pede máquina sem moeda.

Limite: nenhuma máquina na fita é escrita aqui, nem para o limiar nem para a repetição; o
acolchoamento é linear, mas a sua escrita na fita não está tipada. `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.OOtimo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-! ## A fração das cláusulas -/

/-- A cláusula `C` cumprida pela leitura `bs`: a mesma conta de `verificaNaFita`. -/
def cumpre (bs : List Bool) (C : List (ℕ × Bool)) : Bool :=
  C.any fun p => (bs[p.1]? == some p.2)

theorem verificaNaFita_eq (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita f bs = f.all (cumpre bs) := rfl

/-- Quantas cláusulas de `f` a leitura `bs` cumpre. -/
def satisfeitas (f : List (List (ℕ × Bool))) (bs : List Bool) : ℕ := f.countP (cumpre bs)

theorem satisfeitas_le (f : List (List (ℕ × Bool))) (bs : List Bool) :
    satisfeitas f bs ≤ f.length := by
  induction f with
  | nil => simp [satisfeitas]
  | cons C f ih =>
    simp only [satisfeitas, List.countP_cons, List.length_cons] at ih ⊢
    split_ifs <;> omega

/-- Todas as cláusulas cumpridas é a verificação da fita. -/
theorem tudo_cumprido (f : List (List (ℕ × Bool))) (bs : List Bool) :
    satisfeitas f bs = f.length ↔ verificaNaFita f bs = true := by
  rw [verificaNaFita_eq]
  induction f with
  | nil => simp [satisfeitas]
  | cons C f ih =>
    have hle := satisfeitas_le f bs
    simp only [satisfeitas, List.countP_cons, List.length_cons, List.all_cons,
      Bool.and_eq_true] at ih hle ⊢
    by_cases hC : cumpre bs C = true
    · rw [if_pos hC]
      constructor
      · intro h
        exact ⟨hC, ih.mp (by omega)⟩
      · rintro ⟨_, h⟩
        have := ih.mpr h
        omega
    · rw [if_neg hC]
      constructor
      · intro h
        omega
      · rintro ⟨h, _⟩
        exact absurd h hC

theorem satisfeitas_append (f g : List (List (ℕ × Bool))) (bs : List Bool) :
    satisfeitas (f ++ g) bs = satisfeitas f bs + satisfeitas g bs := by
  simp only [satisfeitas, List.countP_append]

/-! ### A metade, sem busca -/

/-- Toda letra de `f` fica abaixo deste alcance. -/
def alcance (f : List (List (ℕ × Bool))) : ℕ := (f.flatten.map Prod.fst).foldr max 0 + 1

theorem le_foldr_max : ∀ (l : List ℕ) (x : ℕ), x ∈ l → x ≤ l.foldr max 0
  | [], _, h => by simp at h
  | a :: l, x, h => by
    rw [List.foldr_cons]
    rcases List.mem_cons.mp h with rfl | h
    · exact le_max_left _ _
    · exact le_trans (le_foldr_max l x h) (le_max_right _ _)

theorem letra_no_alcance (f : List (List (ℕ × Bool))) (C : List (ℕ × Bool)) (hC : C ∈ f)
    (q : ℕ × Bool) (hq : q ∈ C) : q.1 < alcance f := by
  have hm : q.1 ∈ f.flatten.map Prod.fst :=
    List.mem_map.mpr ⟨q, List.mem_flatten.mpr ⟨C, hC, hq⟩, rfl⟩
  have := le_foldr_max _ _ hm
  unfold alcance
  omega

/-- A leitura constante `v`, longa o bastante para cobrir todas as letras de `f`. -/
def constante (f : List (List (ℕ × Bool))) (v : Bool) : List Bool := List.replicate (alcance f) v

theorem constante_le (f : List (List (ℕ × Bool))) (v : Bool) (i : ℕ) (hi : i < alcance f) :
    (constante f v)[i]? = some v := by
  simp [constante, hi]

/-- Toda cláusula não vazia é cumprida por uma das duas leituras constantes. -/
theorem uma_das_constantes (f : List (List (ℕ × Bool))) (C : List (ℕ × Bool)) (hC : C ∈ f)
    (hne : C ≠ []) :
    cumpre (constante f true) C = true ∨ cumpre (constante f false) C = true := by
  obtain ⟨q, rest, rfl⟩ := List.exists_cons_of_ne_nil hne
  have hq := letra_no_alcance f _ hC q (by simp)
  have key : ∀ v, q.2 = v → cumpre (constante f v) (q :: rest) = true := by
    intro v hv
    simp only [cumpre, List.any_cons, constante_le f v q.1 hq, hv, beq_self_eq_true, Bool.true_or]
  cases h : q.2
  · exact Or.inr (key false h)
  · exact Or.inl (key true h)

theorem soma_cobre (f : List (List (ℕ × Bool))) (p q : List (ℕ × Bool) → Bool)
    (h : ∀ C ∈ f, p C = true ∨ q C = true) : f.length ≤ f.countP p + f.countP q := by
  induction f with
  | nil => simp
  | cons C f ih =>
    have hC := h C (by simp)
    have ih' := ih (fun D hD => h D (by simp [hD]))
    rw [List.countP_cons, List.countP_cons, List.length_cons]
    rcases hC with hp | hp
    · rw [if_pos hp]
      split_ifs <;> omega
    · rw [if_pos hp]
      split_ifs <;> omega

/-- ★ **A METADE É GARANTIDA.** Sem cláusula vazia, uma das leituras constantes cumpre ao menos
metade das cláusulas. -/
theorem a_metade_e_garantida (f : List (List (ℕ × Bool))) (hf : ∀ C ∈ f, C ≠ []) :
    f.length ≤ 2 * max (satisfeitas f (constante f true)) (satisfeitas f (constante f false)) := by
  have h := soma_cobre f (cumpre (constante f true)) (cumpre (constante f false))
    (fun C hC => uma_das_constantes f C hC (hf C hC))
  have h1 := le_max_left (satisfeitas f (constante f true)) (satisfeitas f (constante f false))
  have h2 := le_max_right (satisfeitas f (constante f true)) (satisfeitas f (constante f false))
  unfold satisfeitas at h1 h2 ⊢
  omega

/-! ### O ótimo não é o Nome -/

/-- O contra-exemplo: `x₀`, `¬x₀` e `b` cópias de `x₀`. -/
def quaseTudo (b : ℕ) : List (List (ℕ × Bool)) :=
  [(0, true)] :: [(0, false)] :: List.replicate b [(0, true)]

theorem quaseTudo_sem_nome (b : ℕ) : ¬ satisfazivel (quaseTudo b) := by
  rintro ⟨bs, h⟩
  rw [verificaNaFita_eq, List.all_eq_true] at h
  have h1 := h [(0, true)] (by simp [quaseTudo])
  have h2 := h [(0, false)] (by simp [quaseTudo])
  simp only [cumpre, List.any_cons, List.any_nil, Bool.or_false, beq_iff_eq] at h1 h2
  rw [h1] at h2
  simp at h2

theorem quaseTudo_conta (b : ℕ) : satisfeitas (quaseTudo b) [true] = b + 1 := by
  have h1 : cumpre [true] [(0, true)] = true := by decide
  have h2 : cumpre [true] [(0, false)] = false := by decide
  rw [satisfeitas, quaseTudo, List.countP_cons, List.countP_cons, List.countP_replicate, h1, h2]
  simp

theorem quaseTudo_comprimento (b : ℕ) : (quaseTudo b).length = b + 2 := by
  simp [quaseTudo]

/-- Parede: **O ÓTIMO NÃO É O NOME.** Para toda fração `a/b < 1` há fórmula sem Nome e leitura
que cumpre ao menos `a/b` das cláusulas. -/
theorem o_otimo_nao_e_o_nome (a b : ℕ) (hab : a < b) :
    ∃ f, ¬ satisfazivel f ∧ ∃ bs, a * f.length ≤ b * satisfeitas f bs := by
  refine ⟨quaseTudo b, quaseTudo_sem_nome b, [true], ?_⟩
  rw [quaseTudo_conta, quaseTudo_comprimento]
  have h1 : a + 1 ≤ b := hab
  have h2 := Nat.mul_le_mul_right (b + 2) h1
  nlinarith [h2]

/-- A parede em 98,8%. -/
theorem o_otimo_de_noventa_e_oito_e_oito_nao_e_o_nome :
    ∃ f, ¬ satisfazivel f ∧ ∃ bs, 988 * f.length ≤ 1000 * satisfeitas f bs :=
  o_otimo_nao_e_o_nome 988 1000 (by norm_num)

/-! ### O limiar é o Nome -/

/-- O acolchoamento: `a` cópias de `f` e `(b − a)·m` cláusulas vazias, `m` o número de cláusulas
de `f`. -/
def acolchoa (a b : ℕ) (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  (List.replicate a f).flatten ++ List.replicate ((b - a) * f.length) []

theorem satisfeitas_copias (a : ℕ) (f : List (List (ℕ × Bool))) (bs : List Bool) :
    satisfeitas (List.replicate a f).flatten bs = a * satisfeitas f bs := by
  induction a with
  | zero => simp [satisfeitas]
  | succ a ih =>
    rw [List.replicate_succ, List.flatten_cons, satisfeitas_append, ih]
    ring

theorem comprimento_copias (a : ℕ) (f : List (List (ℕ × Bool))) :
    ((List.replicate a f).flatten).length = a * f.length := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [List.replicate_succ, List.flatten_cons, List.length_append, ih]
    ring

theorem satisfeitas_vazias (n : ℕ) (bs : List Bool) :
    satisfeitas (List.replicate n ([] : List (ℕ × Bool))) bs = 0 := by
  simp [satisfeitas, cumpre, List.countP_replicate]

theorem satisfeitas_acolchoa (a b : ℕ) (f : List (List (ℕ × Bool))) (bs : List Bool) :
    satisfeitas (acolchoa a b f) bs = a * satisfeitas f bs := by
  rw [acolchoa, satisfeitas_append, satisfeitas_copias, satisfeitas_vazias, Nat.add_zero]

/-- O acolchoamento é linear: `b·m` cláusulas. -/
theorem comprimento_acolchoa (a b : ℕ) (hab : a ≤ b) (f : List (List (ℕ × Bool))) :
    (acolchoa a b f).length = b * f.length := by
  rw [acolchoa, List.length_append, comprimento_copias, List.length_replicate, ← Nat.add_mul,
    Nat.add_sub_of_le hab]

/-- ★★ **O LIMIAR É O NOME.** Para `0 < a ≤ b`, alguma leitura cumpre ao menos `a/b` das cláusulas
da fórmula acolchoada se e somente se `f` tem Nome. -/
theorem o_limiar_e_o_nome (a b : ℕ) (ha : 0 < a) (hab : a ≤ b) (f : List (List (ℕ × Bool))) :
    satisfazivel f ↔ ∃ bs, a * (acolchoa a b f).length ≤ b * satisfeitas (acolchoa a b f) bs := by
  have hlen := comprimento_acolchoa a b hab f
  constructor
  · rintro ⟨bs, hbs⟩
    refine ⟨bs, ?_⟩
    rw [hlen, satisfeitas_acolchoa, (tudo_cumprido f bs).mpr hbs]
    exact le_of_eq (by ring)
  · rintro ⟨bs, hbs⟩
    refine ⟨bs, (tudo_cumprido f bs).mp ?_⟩
    rw [hlen, satisfeitas_acolchoa] at hbs
    have hle := satisfeitas_le f bs
    have hb : 0 < b := lt_of_lt_of_le ha hab
    have h1 : a * b * f.length ≤ a * b * satisfeitas f bs :=
      calc a * b * f.length = a * (b * f.length) := by ring
        _ ≤ b * (a * satisfeitas f bs) := hbs
        _ = a * b * satisfeitas f bs := by ring
    have h2 : f.length ≤ satisfeitas f bs := Nat.le_of_mul_le_mul_left h1 (Nat.mul_pos ha hb)
    omega

/-- O limiar em 98,8%. -/
theorem o_limiar_de_noventa_e_oito_e_oito (f : List (List (ℕ × Bool))) :
    satisfazivel f ↔
      ∃ bs, 988 * (acolchoa 988 1000 f).length ≤ 1000 * satisfeitas (acolchoa 988 1000 f) bs :=
  o_limiar_e_o_nome 988 1000 (by norm_num) (by norm_num) f

open Classical in
/-- ★ **O BIT DO LIMIAR É O decideSAT.** -/
theorem o_bit_do_limiar_e_o_decideSAT (a b : ℕ) (ha : 0 < a) (hab : a ≤ b)
    (f : List (List (ℕ × Bool))) :
    decide (∃ bs, a * (acolchoa a b f).length ≤ b * satisfeitas (acolchoa a b f) bs) =
      decideSAT f := by
  apply Bool.eq_iff_iff.mpr
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact (o_limiar_e_o_nome a b ha hab f).symm

/-! ## A probabilidade de acerto -/

section Moeda

variable {R : Type}

/-- O lance `r` acha: a leitura proposta passa na verificação da fita. -/
def acha (A : List (List (ℕ × Bool)) → R → List Bool) (f : List (List (ℕ × Bool))) (r : R) : Bool :=
  verificaNaFita f (A f r)

/-- O que acha é Nome. -/
theorem sem_falso_positivo (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) (r : R) (h : acha A f r = true) : satisfazivel f :=
  ⟨A f r, h⟩

/-- Os lances que não acham. -/
def falhas [Fintype R] (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) : Finset R :=
  Finset.univ.filter fun r => acha A f r = false

/-- As sequências de `k` lances que não acham nenhuma vez. -/
def falhasEm [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool) (f : List (List (ℕ × Bool))) :
    Finset (Fin k → R) :=
  Fintype.piFinset fun _ => falhas A f

theorem mem_falhasEm [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) (rs : Fin k → R) :
    rs ∈ falhasEm k A f ↔ ∀ i, acha A f (rs i) = false := by
  simp [falhasEm, falhas, Fintype.mem_piFinset]

theorem quantas_falhas [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) : (falhasEm k A f).card = (falhas A f).card ^ k := by
  simp [falhasEm, Fintype.card_piFinset]

/-- A resposta de `k` lances: acha em algum. -/
def repete (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool) (f : List (List (ℕ × Bool)))
    (rs : Fin k → R) : Bool :=
  decide (∃ i, acha A f (rs i) = true)

/-- A repetição só erra quando nenhum lance acha. -/
theorem repete_erra_so_nas_falhas [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) (rs : Fin k → R) (h : repete k A f rs ≠ decideSAT f) :
    rs ∈ falhasEm k A f := by
  classical
  rw [mem_falhasEm]
  intro i
  by_contra hi
  have hi' : acha A f (rs i) = true := by simpa using hi
  apply h
  have hs : satisfazivel f := sem_falso_positivo A f (rs i) hi'
  have h1 : repete k A f rs = true := by
    unfold repete
    simp only [decide_eq_true_eq]
    exact ⟨i, hi'⟩
  have h2 : decideSAT f = true := by
    unfold decideSAT
    simp only [decide_eq_true_eq]
    exact hs
  rw [h1, h2]

/-- Sem Nome, a repetição nunca erra. -/
theorem sem_nome_nunca_erra (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) (hs : ¬ satisfazivel f) (rs : Fin k → R) :
    repete k A f rs = decideSAT f := by
  classical
  have h1 : repete k A f rs = false := by
    unfold repete
    simp only [decide_eq_false_iff_not, not_exists]
    intro i hi
    exact hs (sem_falso_positivo A f (rs i) hi)
  have h2 : decideSAT f = false := by
    unfold decideSAT
    simp only [decide_eq_false_iff_not]
    exact hs
  rw [h1, h2]

/-- As falhas de `k` lances, contadas: `(12/1000)^k`. -/
theorem as_falhas_se_multiplicam [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) (hA : 1000 * (falhas A f).card ≤ 12 * Fintype.card R) :
    1000 ^ k * (falhasEm k A f).card ≤ 12 ^ k * Fintype.card R ^ k := by
  rw [quantas_falhas, ← mul_pow, ← mul_pow]
  exact Nat.pow_le_pow_left hA k

/-- `(12/1000)^k ≤ 2^(−6k)`. -/
theorem as_falhas_caem [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool))) (hA : 1000 * (falhas A f).card ≤ 12 * Fintype.card R) :
    64 ^ k * (falhasEm k A f).card ≤ Fintype.card R ^ k := by
  have h := as_falhas_se_multiplicam k A f hA
  have h768 : 64 ^ k * 12 ^ k ≤ 1000 ^ k := by
    rw [← mul_pow]
    exact Nat.pow_le_pow_left (by norm_num) k
  have h12 : 0 < 12 ^ k := pow_pos (by norm_num) k
  have h3 : 12 ^ k * (64 ^ k * (falhasEm k A f).card) ≤ 12 ^ k * Fintype.card R ^ k :=
    calc 12 ^ k * (64 ^ k * (falhasEm k A f).card)
        = (64 ^ k * 12 ^ k) * (falhasEm k A f).card := by ring
      _ ≤ 1000 ^ k * (falhasEm k A f).card := Nat.mul_le_mul_right _ h768
      _ ≤ 12 ^ k * Fintype.card R ^ k := h
  exact Nat.le_of_mul_le_mul_left h3 h12

/-- ★★ **A REPETIÇÃO APAGA O ERRO.** Se, em toda fórmula com Nome, no máximo 12 de cada 1000
lances não acham, a resposta de `k` lances erra em no máximo `|R|^k / 64^k` das sequências de
lances (a fração `2^(−6k)`); nas fórmulas sem Nome não erra em nenhuma. -/
theorem a_repeticao_apaga_o_erro [Fintype R] (k : ℕ) (A : List (List (ℕ × Bool)) → R → List Bool)
    (f : List (List (ℕ × Bool)))
    (hA : satisfazivel f → 1000 * (falhas A f).card ≤ 12 * Fintype.card R) :
    64 ^ k * (Finset.univ.filter fun rs : Fin k → R => repete k A f rs ≠ decideSAT f).card ≤
      Fintype.card R ^ k := by
  classical
  by_cases hs : satisfazivel f
  · have hsub : (Finset.univ.filter fun rs : Fin k → R => repete k A f rs ≠ decideSAT f) ⊆
        falhasEm k A f := by
      intro rs hrs
      exact repete_erra_so_nas_falhas k A f rs (Finset.mem_filter.mp hrs).2
    calc 64 ^ k * (Finset.univ.filter fun rs : Fin k → R => repete k A f rs ≠ decideSAT f).card
        ≤ 64 ^ k * (falhasEm k A f).card := Nat.mul_le_mul_left _ (Finset.card_le_card hsub)
      _ ≤ Fintype.card R ^ k := as_falhas_caem k A f (hA hs)
  · have hz : (Finset.univ.filter fun rs : Fin k → R => repete k A f rs ≠ decideSAT f).card = 0 := by
      rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro rs _ hne
      exact hne (sem_nome_nunca_erra k A f hs rs)
    rw [hz, Nat.mul_zero]
    exact Nat.zero_le _

end Moeda

/-! ### O acerto médio -/

/-- Uma amostra de 1000 fórmulas: 988 vazias (com Nome) e 12 com a cláusula vazia (sem Nome). -/
def amostraComNome : List (List (List (ℕ × Bool))) :=
  List.replicate 988 [] ++ List.replicate 12 [[]]

/-- A amostra espelhada: 988 sem Nome e 12 com Nome. -/
def amostraSemNome : List (List (List (ℕ × Bool))) :=
  List.replicate 988 [[]] ++ List.replicate 12 []

theorem comprimento_da_amostra (n m : ℕ) (a b : List (List (ℕ × Bool))) :
    (List.replicate n a ++ List.replicate m b).length = n + m := by
  simp

/-- A máquina constante `true` acerta as `n` fórmulas vazias e erra as `m` com a cláusula vazia. -/
theorem a_constante_verdadeira_acerta (n m : ℕ) :
    (List.replicate n ([] : List (List (ℕ × Bool))) ++ List.replicate m [[]]).countP
      (fun f => decideSAT f == true) = n := by
  simp [List.countP_replicate, decideSAT_da_formula_vazia, decideSAT_da_clausula_vazia]

/-- A máquina constante `false` acerta as `n` fórmulas com a cláusula vazia e erra as `m` vazias. -/
theorem a_constante_falsa_acerta (n m : ℕ) :
    (List.replicate n ([[]] : List (List (ℕ × Bool))) ++ List.replicate m []).countP
      (fun f => decideSAT f == false) = n := by
  simp [List.countP_replicate, decideSAT_da_formula_vazia, decideSAT_da_clausula_vazia]

/-- Parede: **O ACERTO MÉDIO DEPENDE DA AMOSTRA.** A máquina constante `true` acerta 988 das 1000
fórmulas da primeira amostra; a constante `false`, 988 das 1000 da segunda; e o bit muda entre
`[]` e `[[]]`, de modo que nenhuma máquina constante é `decideSAT`. -/
theorem o_acerto_medio_depende_da_amostra :
    amostraComNome.length = 1000 ∧
      amostraComNome.countP (fun f => decideSAT f == true) = 988 ∧
      amostraSemNome.length = 1000 ∧
      amostraSemNome.countP (fun f => decideSAT f == false) = 988 ∧
      decideSAT [] ≠ decideSAT [[]] := by
  refine ⟨(comprimento_da_amostra 988 12 [] [[]]).trans (by norm_num),
    a_constante_verdadeira_acerta 988 12,
    (comprimento_da_amostra 988 12 [[]] []).trans (by norm_num),
    a_constante_falsa_acerta 988 12, ?_⟩
  simp [decideSAT_da_formula_vazia, decideSAT_da_clausula_vazia]

end Fronteira418.OOtimo

#print axioms Fronteira418.OOtimo.tudo_cumprido
#print axioms Fronteira418.OOtimo.a_metade_e_garantida
#print axioms Fronteira418.OOtimo.o_otimo_nao_e_o_nome
#print axioms Fronteira418.OOtimo.o_otimo_de_noventa_e_oito_e_oito_nao_e_o_nome
#print axioms Fronteira418.OOtimo.comprimento_acolchoa
#print axioms Fronteira418.OOtimo.o_limiar_e_o_nome
#print axioms Fronteira418.OOtimo.o_limiar_de_noventa_e_oito_e_oito
#print axioms Fronteira418.OOtimo.o_bit_do_limiar_e_o_decideSAT
#print axioms Fronteira418.OOtimo.sem_falso_positivo
#print axioms Fronteira418.OOtimo.sem_nome_nunca_erra
#print axioms Fronteira418.OOtimo.as_falhas_caem
#print axioms Fronteira418.OOtimo.a_repeticao_apaga_o_erro
#print axioms Fronteira418.OOtimo.o_acerto_medio_depende_da_amostra
#print axioms Fronteira418.OOtimo.verificaNaFita_eq
#print axioms Fronteira418.OOtimo.satisfeitas_le
#print axioms Fronteira418.OOtimo.satisfeitas_append
#print axioms Fronteira418.OOtimo.le_foldr_max
#print axioms Fronteira418.OOtimo.letra_no_alcance
#print axioms Fronteira418.OOtimo.constante_le
#print axioms Fronteira418.OOtimo.uma_das_constantes
#print axioms Fronteira418.OOtimo.soma_cobre
#print axioms Fronteira418.OOtimo.quaseTudo_sem_nome
#print axioms Fronteira418.OOtimo.quaseTudo_conta
#print axioms Fronteira418.OOtimo.quaseTudo_comprimento
#print axioms Fronteira418.OOtimo.satisfeitas_copias
#print axioms Fronteira418.OOtimo.comprimento_copias
#print axioms Fronteira418.OOtimo.satisfeitas_vazias
#print axioms Fronteira418.OOtimo.satisfeitas_acolchoa
#print axioms Fronteira418.OOtimo.mem_falhasEm
#print axioms Fronteira418.OOtimo.quantas_falhas
#print axioms Fronteira418.OOtimo.repete_erra_so_nas_falhas
#print axioms Fronteira418.OOtimo.as_falhas_se_multiplicam
#print axioms Fronteira418.OOtimo.comprimento_da_amostra
#print axioms Fronteira418.OOtimo.a_constante_verdadeira_acerta
#print axioms Fronteira418.OOtimo.a_constante_falsa_acerta
