import TGLExt.Fronteira418.ChainMortesSCanonico

set_option autoImplicit false

/-!
# A cota da cadeia na representação crua da máquina

Este módulo identifica a CNF canônica com a conversão de uma fórmula crua e
preenche as letras excedentes da representação na fita.  A cota obtida é um
residual intermediário para as primeiras `n+1` rodadas, não uma afirmação
`P ≠ NP` nem uma cota inferior universal de tempo.
-/

namespace Chain418.MortesS.NaMaquina

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide
open TGLExt.AMaquinaDasMortesNaFita (inicial rodada)
open Chain418.MortesS.Canonico

/-- Uma cláusula crua depois da reversão canônica das letras. -/
def canonRawClause (n : ℕ) (C : Chain418.Row) : Chain418.Row :=
  C.map (fun p =>
    ((mirror n (lit (Chain418.dim n) (by simp [Chain418.dim]) p).var).val, p.2))

/-- A cadeia crua com os índices invertidos. -/
def canonRaw (n : ℕ) : List (List (ℕ × Bool)) :=
  (Chain418.chain n).map (canonRawClause n)

/-- A cláusula canônica é a conversão da cláusula crua invertida. -/
theorem canonClause_comoC (n : ℕ) (C : Chain418.Row) :
    canonClause n (comoC (Chain418.dim n) (by simp [Chain418.dim]) C) =
      comoC (Chain418.dim n) (by simp [Chain418.dim]) (canonRawClause n C) := by
  unfold canonClause canonRawClause comoC
  rw [List.map_map, List.map_map]
  apply List.map_congr_left
  intro p _
  simp only [Function.comp_apply]
  let m : Fin (Chain418.dim n) :=
    mirror n (lit (Chain418.dim n) (by simp [Chain418.dim]) p).var
  change ({ var := m, pos := p.2 } : Literal (Chain418.dim n)) =
    { var := ⟨m.val % Chain418.dim n, Nat.mod_lt _ (by simp [Chain418.dim])⟩, pos := p.2 }
  cases m with
  | mk m hm =>
    simp [Nat.mod_eq_of_lt hm]

/-- A CNF canônica é exatamente `comoCNF` da cadeia crua invertida. -/
theorem canonCNF_eq_comoCNF (n : ℕ) :
    canonCNF n = comoCNF (Chain418.dim n) (by simp [Chain418.dim]) (canonRaw n) := by
  unfold canonCNF Chain418.MortesS.chainCNF comoCNF canonRaw
  rw [List.map_map, List.map_map]
  apply List.map_congr_left
  intro C _
  exact canonClause_comoC n C

/-- Todos os índices da fórmula crua canônica são menores que `dim n`. -/
theorem canonRaw_bounded (n : ℕ) :
    ∀ C ∈ canonRaw n, ∀ q ∈ C, q.1 < Chain418.dim n := by
  intro C hC q hq
  obtain ⟨D, _, rfl⟩ := List.mem_map.mp hC
  obtain ⟨p, _, rfl⟩ := List.mem_map.mp hq
  exact (mirror n (lit (Chain418.dim n) (by simp [Chain418.dim]) p).var).isLt

/-- A cadeia original contém uma face crua de índice zero. -/
theorem chain_has_zero (n : ℕ) : ∃ C ∈ Chain418.chain n, (0, true) ∈ C := by
  cases n with
  | zero =>
    refine ⟨[(Chain418.x 0 0, true)], by simp [Chain418.chain], ?_⟩
    simp [Chain418.x]
  | succ n =>
    refine ⟨Chain418.edge (n + 1) n true,
      (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨n, Nat.lt_succ_self n, true, rfl⟩)), ?_⟩
    have hs : Chain418.side (n + 1) n true = 0 := by
      unfold Chain418.side
      simp only [Bool.toNat_true]
      omega
    simp [Chain418.edge, hs]

/-- A fórmula crua canônica contém a última letra de `Fin (dim n)`. -/
theorem canonRaw_has_last (n : ℕ) :
    ∃ C ∈ canonRaw n, (Chain418.dim n - 1, true) ∈ C := by
  obtain ⟨C, hC, hzero⟩ := chain_has_zero n
  refine ⟨canonRawClause n C, List.mem_map.mpr ⟨C, hC, rfl⟩, ?_⟩
  apply List.mem_map.mpr
  refine ⟨(0, true), hzero, ?_⟩
  simp [mirror, rev, lit]

/-- O comprimento da representação na fita acomoda todas as letras canônicas. -/
theorem dim_le_tapeL (n : ℕ) :
    Chain418.dim n ≤ (codificaSoFormula (canonRaw n)).length := by
  obtain ⟨C, hC, hq⟩ := canonRaw_has_last n
  have hi := (AMaquinaDasMortesNaFita.indices (canonRaw n)).1 C hC
    (Chain418.dim n - 1, true) hq
  have hd : 0 < Chain418.dim n := by simp [Chain418.dim]
  omega

/-- Inclusão das primeiras `d` letras em `Fin L`. -/
def pad {d L : ℕ} (h : d ≤ L) (i : Fin d) : Fin L := Fin.castLE h i

theorem pad_injective {d L : ℕ} (h : d ≤ L) : Function.Injective (pad h) := by
  intro i j he
  apply Fin.ext
  exact congrArg (fun k : Fin L => k.val) he

/-- Inclusão correspondente nas faces. -/
def padFace {d L : ℕ} (h : d ≤ L) : (Fin d × Bool) ↪ (Fin L × Bool) where
  toFun p := (pad h p.1, p.2)
  inj' := by
    intro p q he
    apply Prod.ext
    · exact pad_injective h (congrArg (fun r : Fin L × Bool => r.1) he)
    · exact congrArg (fun r : Fin L × Bool => r.2) he

/-- Inclusão de uma cláusula pequena nas faces grandes. -/
def padRow {d L : ℕ} (h : d ≤ L) (c : Finset (Fin d × Bool)) : Finset (Fin L × Bool) :=
  c.map (padFace h)

@[simp] theorem mem_padRow {d L : ℕ} {h : d ≤ L} {c : Finset (Fin d × Bool)} {q : Fin L × Bool} :
    q ∈ padRow h c ↔ ∃ p ∈ c, padFace h p = q := by
  unfold padRow
  exact Finset.mem_map

/-- A inclusão de cláusulas é injetiva. -/
theorem padRow_injective {d L : ℕ} (h : d ≤ L) : Function.Injective (padRow h) := by
  intro c d' hcd
  ext q
  have hq := congrArg (fun e : Finset (Fin L × Bool) => padFace h q ∈ e) hcd
  have hm (e : Finset (Fin d × Bool)) : padFace h q ∈ padRow h e ↔ q ∈ e := by
    rw [mem_padRow]
    constructor
    · rintro ⟨p, hp, he⟩
      have he' : p = q := (padFace h).injective he
      rwa [he'] at hp
    · intro he
      exact ⟨q, he, rfl⟩
  rw [← hm c, ← hm d']
  exact eq_iff_iff.mp hq

/-- A inclusão de cláusulas como embedding. -/
def padRowEmbedding {d L : ℕ} (h : d ≤ L) : Finset (Fin d × Bool) ↪ Finset (Fin L × Bool) where
  toFun := padRow h
  inj' := padRow_injective h

/-- Inclusão de uma sombra pequena na sombra grande. -/
def padShadow {d L : ℕ} (h : d ≤ L) (S : Finset (Finset (Fin d × Bool))) :
    Finset (Finset (Fin L × Bool)) := S.map (padRowEmbedding h)

@[simp] theorem mem_padShadow {d L : ℕ} {h : d ≤ L} {S : Finset (Finset (Fin d × Bool))}
    {c : Finset (Fin L × Bool)} :
    c ∈ padShadow h S ↔ ∃ d' ∈ S, padRow h d' = c := by
  simp [padShadow, padRowEmbedding]

/-- O padding preserva a cardinalidade da sombra. -/
@[simp] theorem card_padShadow {d L : ℕ} (h : d ≤ L) (S : Finset (Finset (Fin d × Bool))) :
    (padShadow h S).card = S.card := by
  simp [padShadow]

@[simp] theorem pad_mem_padRow {d L : ℕ} (h : d ≤ L) (p : Fin d × Bool) (c : Finset (Fin d × Bool)) :
    padFace h p ∈ padRow h c ↔ p ∈ c := by
  rw [mem_padRow]
  constructor
  · rintro ⟨q, hq, he⟩
    have hqp : q = p := (padFace h).injective he
    simpa [hqp] using hq
  · intro hp
    exact ⟨p, hp, rfl⟩

@[simp] theorem mem_padFace {d L : ℕ} (h : d ≤ L) (i : Fin d) (b : Bool) (c : Finset (Fin d × Bool)) :
    (pad h i, b) ∈ padRow h c ↔ (i, b) ∈ c := by
  change padFace h (i, b) ∈ padRow h c ↔ (i, b) ∈ c
  exact pad_mem_padRow h (i, b) c

/-- Os predicados da morte são invariantes pelo padding. -/
theorem semLetra_padRow {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    semLetra (pad h i) (padRow h c) = semLetra i c := by
  simp only [semLetra, mem_padFace]

theorem soAfirma_padRow {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    soAfirma (pad h i) (padRow h c) = soAfirma i c := by
  simp only [soAfirma, mem_padFace]

theorem soNega_padRow {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    soNega (pad h i) (padRow h c) = soNega i c := by
  simp only [soNega, mem_padFace]

/-- O padding preserva uniões. -/
theorem padRow_union {d L : ℕ} (h : d ≤ L) (c d' : Finset (Fin d × Bool)) :
    padRow h (c ∪ d') = padRow h c ∪ padRow h d' := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_padRow.mp hq
    rcases Finset.mem_union.mp hp with hp | hp
    · exact Finset.mem_union.mpr (Or.inl (mem_padRow.mpr ⟨p, hp, rfl⟩))
    · exact Finset.mem_union.mpr (Or.inr (mem_padRow.mpr ⟨p, hp, rfl⟩))
  · intro hq
    rcases Finset.mem_union.mp hq with hq | hq
    · obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq
      exact mem_padRow.mpr ⟨p, Finset.mem_union.mpr (Or.inl hp), hface⟩
    · obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq
      exact mem_padRow.mpr ⟨p, Finset.mem_union.mpr (Or.inr hp), hface⟩

/-- O padding comuta com a retirada do pivô. -/
theorem padRow_filter_ne {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    padRow h (c.filter (fun p => p.1 ≠ i)) =
      (padRow h c).filter (fun p => p.1 ≠ pad h i) := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_padRow.mp hq
    have hp' := Finset.mem_filter.mp hp
    apply Finset.mem_filter.mpr
    refine ⟨(pad_mem_padRow h p c).mpr hp'.1, ?_⟩
    change pad h p.1 ≠ pad h i
    exact fun he => hp'.2 (pad_injective h he)
  · intro hq
    have hq' := Finset.mem_filter.mp hq
    obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq'.1
    subst q
    apply (pad_mem_padRow h p _).mpr
    apply Finset.mem_filter.mpr
    refine ⟨hp, ?_⟩
    intro he
    apply hq'.2
    change pad h p.1 = pad h i
    exact congrArg (pad h) he

/-- O padding do resolvente usado por `morteS`. -/
theorem padRow_resolvent {d L : ℕ} (h : d ≤ L) (i : Fin d) (c d' : Finset (Fin d × Bool)) :
    padRow h ((c ∪ d').filter (fun p => p.1 ≠ i)) =
      ((padRow h c ∪ padRow h d').filter (fun p => p.1 ≠ pad h i)) := by
  rw [padRow_filter_ne, padRow_union]

/-- Uma morte pequena comuta com o padding da sombra. -/
theorem morteS_padShadow {d L : ℕ} (h : d ≤ L) (i : Fin d)
    (S : Finset (Finset (Fin d × Bool))) :
    padShadow h (morteS i S) = morteS (pad h i) (padShadow h S) := by
  ext c
  constructor
  · intro hc
    obtain ⟨e, he, rfl⟩ := mem_padShadow.mp hc
    unfold morteS at he
    rcases Finset.mem_union.mp he with he | he
    · have he' := Finset.mem_filter.mp he
      unfold morteS
      apply Finset.mem_union.mpr (Or.inl ?_)
      apply Finset.mem_filter.mpr
      refine ⟨mem_padShadow.mpr ⟨e, he'.1, rfl⟩, ?_⟩
      rw [semLetra_padRow]
      exact he'.2
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp he
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(padRow h a, padRow h b), ?_, (padRow_resolvent h i a b).symm⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨mem_padShadow.mpr ⟨a, ha.1, rfl⟩, ?_⟩
        rw [soAfirma_padRow]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨mem_padShadow.mpr ⟨b, hb.1, rfl⟩, ?_⟩
        rw [soNega_padRow]
        exact hb.2
  · intro hc
    unfold morteS at hc
    rcases Finset.mem_union.mp hc with hc | hc
    · have hc' := Finset.mem_filter.mp hc
      obtain ⟨e, he, rfl⟩ := mem_padShadow.mp hc'.1
      have hsem : semLetra i e = true := by
        rw [← semLetra_padRow h i e]
        exact hc'.2
      apply mem_padShadow.mpr
      refine ⟨e, ?_, rfl⟩
      unfold morteS
      exact Finset.mem_union.mpr (Or.inl (Finset.mem_filter.mpr ⟨he, hsem⟩))
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp hc
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      obtain ⟨a₀, ha₀, rfl⟩ := mem_padShadow.mp ha.1
      obtain ⟨b₀, hb₀, rfl⟩ := mem_padShadow.mp hb.1
      apply mem_padShadow.mpr
      refine ⟨(a₀ ∪ b₀).filter (fun p => p.1 ≠ i), ?_, padRow_resolvent h i a₀ b₀⟩
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(a₀, b₀), ?_, rfl⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨ha₀, ?_⟩
        rw [← soAfirma_padRow h i a₀]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨hb₀, ?_⟩
        rw [← soNega_padRow h i b₀]
        exact hb.2

/-- Toda sucessão de mortes pequenas comuta com o padding. -/
theorem mortesS_padShadow {d L : ℕ} (h : d ≤ L) : ∀ (l : List (Fin d))
    (S : Finset (Finset (Fin d × Bool))),
    padShadow h (mortesS l S) = mortesS (l.map (pad h)) (padShadow h S) := by
  intro l
  induction l with
  | nil =>
    intro S
    rfl
  | cons i l ih =>
    intro S
    change padShadow h (mortesS l (morteS i S)) =
      mortesS (l.map (pad h)) (morteS (pad h i) (padShadow h S))
    rw [ih, morteS_padShadow]

/-- O padding preserva prefixos da ordem canônica. -/
theorem pad_take_finRange {d L : ℕ} (h : d ≤ L) : ∀ k, k ≤ d →
    ((List.finRange d).take k).map (pad h) = (List.finRange L).take k := by
  intro k
  induction k with
  | zero =>
    intro _
    rfl
  | succ k ih =>
    intro hk
    have hkd : k < d := by omega
    have hkL : k < L := by omega
    rw [take_finRange k hkd, List.map_append, List.map_cons, List.map_nil, ih (by omega),
      take_finRange k hkL]
    simp [pad]

/-- Padding de um literal finito. -/
def padLiteral {d L : ℕ} (h : d ≤ L) (l : Literal d) : Literal L :=
  ⟨pad h l.var, l.pos⟩

/-- Padding de uma cláusula finita. -/
def padClause {d L : ℕ} (h : d ≤ L) (C : Clausula d) : Clausula L :=
  C.map (padLiteral h)

/-- `marca` comuta com o padding de cláusulas. -/
theorem marca_padClause {d L : ℕ} (h : d ≤ L) (C : Clausula d) :
    marca (padClause h C) = padRow h (marca C) := by
  ext q
  have hm : q ∈ marca (padClause h C) ↔ ∃ l ∈ C, (pad h l.var, l.pos) = q := by
    simp only [marca, padClause, List.mem_toFinset, List.map_map, List.mem_map,
      Function.comp_apply, padLiteral]
  rw [hm]
  constructor
  · rintro ⟨l, hl, he⟩
    refine mem_padRow.mpr ⟨(l.var, l.pos), ?_, he⟩
    exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, rfl⟩)
  · intro hq
    obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq
    obtain ⟨l, hl, hpEq⟩ := List.mem_map.mp (List.mem_toFinset.mp hp)
    subst p
    exact ⟨l, hl, hface⟩

/-- `comoC` comuta com o padding quando todos os índices crus cabem em `d`. -/
theorem comoC_pad {d L : ℕ} (hd : 0 < d) (hL : 0 < L) (h : d ≤ L)
    (C : List (ℕ × Bool)) (hC : ∀ q ∈ C, q.1 < d) :
    padClause h (comoC d hd C) = comoC L hL C := by
  unfold padClause comoC
  rw [List.map_map]
  apply List.map_congr_left
  intro q hq
  have hqd : q.1 < d := hC q hq
  have hqL : q.1 < L := lt_of_lt_of_le hqd h
  simp [padLiteral, pad, lit, Nat.mod_eq_of_lt hqd, Nat.mod_eq_of_lt hqL]

/-- A sombra da conversão crua comuta com o padding. -/
theorem sombra_comoCNF_pad {d L : ℕ} (hd : 0 < d) (hL : 0 < L) (h : d ≤ L)
    (f : List (List (ℕ × Bool))) (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < d) :
    padShadow h (sombra (comoCNF d hd f)) = sombra (comoCNF L hL f) := by
  ext q
  constructor
  · intro hq
    obtain ⟨e, he, rfl⟩ := mem_padShadow.mp hq
    obtain ⟨E, hE, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp he)
    obtain ⟨C, hC, rfl⟩ := List.mem_map.mp hE
    apply List.mem_toFinset.mpr
    apply List.mem_map.mpr
    refine ⟨comoC L hL C, List.mem_map.mpr ⟨C, hC, rfl⟩, ?_⟩
    rw [← comoC_pad hd hL h C (hf C hC), marca_padClause]
  · intro hq
    obtain ⟨E, hE, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp hq)
    obtain ⟨C, hC, rfl⟩ := List.mem_map.mp hE
    apply mem_padShadow.mpr
    refine ⟨marca (comoC d hd C), ?_, ?_⟩
    · exact List.mem_toFinset.mpr
        (List.mem_map.mpr ⟨comoC d hd C, List.mem_map.mpr ⟨C, hC, rfl⟩, rfl⟩)
    · rw [← marca_padClause, comoC_pad hd hL h C (hf C hC)]

/-- A sombra inicial da CNF da fita é o padding da sombra canônica. -/
theorem sombra_cnf_canonRaw (n : ℕ) :
    padShadow (dim_le_tapeL n) (sombra (canonCNF n)) =
      sombra (cnf (canonRaw n)) := by
  rw [canonCNF_eq_comoCNF]
  exact sombra_comoCNF_pad (by simp [Chain418.dim]) (L_pos (canonRaw n)) (dim_le_tapeL n)
    (canonRaw n) (canonRaw_bounded n)

/-- O prefixo canônico pequeno é enviado ao prefixo da fita. -/
theorem pad_prefix_canonRaw (n : ℕ) :
    ((List.finRange (Chain418.dim n)).take (n + 1)).map (pad (dim_le_tapeL n)) =
      (List.finRange (codificaSoFormula (canonRaw n)).length).take (n + 1) := by
  exact pad_take_finRange (dim_le_tapeL n) (n + 1) (by simp [Chain418.dim]; omega)

/-- O residual canônico acolchoado é o residual da CNF da fita. -/
theorem padShadow_mortesS_canonical (n : ℕ) :
    padShadow (dim_le_tapeL n)
      (mortesS ((List.finRange (Chain418.dim n)).take (n + 1)) (sombra (canonCNF n))) =
    mortesS ((List.finRange (codificaSoFormula (canonRaw n)).length).take (n + 1))
      (sombra (cnf (canonRaw n))) := by
  rw [mortesS_padShadow, pad_prefix_canonRaw, sombra_cnf_canonRaw]

/-- Cota exponencial para as primeiras `n+1` mortes da CNF crua na fita. -/
theorem chain_mortesS_naMaquina_lower (n : ℕ) :
    2 ^ n ≤ (mortesS ((List.finRange (codificaSoFormula (canonRaw n)).length).take (n + 1))
      (sombra (cnf (canonRaw n)))).card := by
  rw [← padShadow_mortesS_canonical, card_padShadow]
  exact Chain418.MortesS.Canonico.chain_mortesS_canonico_lower n

/-- A mesma cota conta os vetores presentes depois de `n+1` rodadas. -/
theorem chain_rodada_length_lower (n : ℕ) :
    2 ^ n ≤ (rodada^[n + 1]
      (inicial (codificaSoFormula (canonRaw n)).length (canonRaw n))).length := by
  have hdim := dim_le_tapeL n
  have hk : n + 1 ≤ (codificaSoFormula (canonRaw n)).length := by
    simp [Chain418.dim] at hdim
    omega
  rw [o_tamanho_e_a_sombra (L_pos (canonRaw n)) (canonRaw n)
    (AMaquinaDasMortesNaFita.indices (canonRaw n)).1 (n + 1) hk]
  exact chain_mortesS_naMaquina_lower n

end Chain418.MortesS.NaMaquina

#print axioms Chain418.MortesS.NaMaquina.canonCNF_eq_comoCNF
#print axioms Chain418.MortesS.NaMaquina.dim_le_tapeL
#print axioms Chain418.MortesS.NaMaquina.morteS_padShadow
#print axioms Chain418.MortesS.NaMaquina.mortesS_padShadow
#print axioms Chain418.MortesS.NaMaquina.sombra_cnf_canonRaw
#print axioms Chain418.MortesS.NaMaquina.chain_mortesS_naMaquina_lower
#print axioms Chain418.MortesS.NaMaquina.chain_rodada_length_lower
