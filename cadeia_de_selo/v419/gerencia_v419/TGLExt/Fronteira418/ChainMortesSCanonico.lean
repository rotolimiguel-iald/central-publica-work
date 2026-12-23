import TGLExt.Fronteira418.ChainMortesS

set_option autoImplicit false

/-!
# A cota da cadeia na ordem canônica da máquina

A involução que reverte as letras envia os pivôs descendentes `X n t` aos
índices canônicos `t`.  Este arquivo transporta a cota já provada para essa
ordem.  O resultado é um residual intermediário sobre a CNF renomeada, não um
teorema terminal sobre a máquina sem renomeação.
-/

namespace Chain418.MortesS.Canonico

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide

/-- A reversão `i ↦ dim n − 1 − i` como função em `Fin`. -/
def rev (n : ℕ) (i : Fin (Chain418.dim n)) : Fin (Chain418.dim n) :=
  ⟨Chain418.dim n - 1 - i.val, by
    have hi := i.isLt
    omega⟩

/-- A reversão é involutiva. -/
theorem rev_involutive (n : ℕ) : Function.Involutive (rev n) := by
  intro i
  apply Fin.ext
  have hi := i.isLt
  change Chain418.dim n - 1 - (Chain418.dim n - 1 - i.val) = i.val
  omega

/-- A equivalência que reverte as letras. -/
def mirror (n : ℕ) : Fin (Chain418.dim n) ≃ Fin (Chain418.dim n) where
  toFun := rev n
  invFun := rev n
  left_inv := rev_involutive n
  right_inv := rev_involutive n

/-- A reversão envia o pivô descendente da etapa `t` ao índice `t`. -/
theorem mirror_X {n t : ℕ} (ht : t ≤ n) :
    mirror n (Chain418.MortesS.X n t) =
      (⟨t, by simp [Chain418.dim]; omega⟩ : Fin (Chain418.dim n)) := by
  apply Fin.ext
  change Chain418.dim n - 1 - Chain418.x n t = t
  unfold Chain418.dim Chain418.x
  omega

/-- A equivalência induzida nas faces, sem alterar o sinal. -/
def faceEquiv (n : ℕ) : (Fin (Chain418.dim n) × Bool) ≃ (Fin (Chain418.dim n) × Bool) :=
  Equiv.prodCongr (mirror n) (Equiv.refl Bool)

/-- Renomeação de uma cláusula da sombra. -/
def rowMap (n : ℕ) (c : Finset (Fin (Chain418.dim n) × Bool)) :
    Finset (Fin (Chain418.dim n) × Bool) := c.map (faceEquiv n).toEmbedding

@[simp] theorem mem_rowMap {n : ℕ} {c : Finset (Fin (Chain418.dim n) × Bool)}
    {q : Fin (Chain418.dim n) × Bool} :
    q ∈ rowMap n c ↔ ∃ p ∈ c, faceEquiv n p = q := by
  unfold rowMap
  exact Finset.mem_map

/-- A renomeação de cláusulas é injetiva. -/
theorem rowMap_injective (n : ℕ) : Function.Injective (rowMap n) := by
  intro c d hcd
  ext q
  have hq := congrArg (fun e : Finset (Fin (Chain418.dim n) × Bool) =>
    faceEquiv n q ∈ e) hcd
  have hm (e : Finset (Fin (Chain418.dim n) × Bool)) :
      faceEquiv n q ∈ rowMap n e ↔ q ∈ e := by
    rw [mem_rowMap]
    constructor
    · rintro ⟨p, hp, he⟩
      have h : p = q := (faceEquiv n).injective he
      rwa [h] at hp
    · intro h
      exact ⟨q, h, rfl⟩
  rw [← hm c, ← hm d]
  exact eq_iff_iff.mp hq

/-- A renomeação de cláusulas como embedding. -/
def rowEmbedding (n : ℕ) : Finset (Fin (Chain418.dim n) × Bool) ↪
    Finset (Fin (Chain418.dim n) × Bool) where
  toFun := rowMap n
  inj' := rowMap_injective n

/-- Renomeação de toda uma sombra. -/
def shadowMap (n : ℕ) (S : Finset (Finset (Fin (Chain418.dim n) × Bool))) :
    Finset (Finset (Fin (Chain418.dim n) × Bool)) := S.map (rowEmbedding n)

@[simp] theorem mem_shadowMap {n : ℕ} {S : Finset (Finset (Fin (Chain418.dim n) × Bool))}
    {c : Finset (Fin (Chain418.dim n) × Bool)} :
    c ∈ shadowMap n S ↔ ∃ d ∈ S, rowMap n d = c := by
  simp [shadowMap, rowEmbedding]

/-- A renomeação preserva o número de cláusulas da sombra. -/
@[simp] theorem card_shadowMap (n : ℕ) (S : Finset (Finset (Fin (Chain418.dim n) × Bool))) :
    (shadowMap n S).card = S.card := by
  simp [shadowMap]

@[simp] theorem mirror_mem_rowMap (n : ℕ) (p c) :
    faceEquiv n p ∈ rowMap n c ↔ p ∈ c := by
  rw [mem_rowMap]
  constructor
  · rintro ⟨q, hq, he⟩
    have hqp : q = p := (faceEquiv n).injective he
    simpa [hqp] using hq
  · intro hp
    exact ⟨p, hp, rfl⟩

@[simp] theorem mem_face_rowMap (n : ℕ) (i : Fin (Chain418.dim n)) (b : Bool)
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    (mirror n i, b) ∈ rowMap n c ↔ (i, b) ∈ c := by
  change faceEquiv n (i, b) ∈ rowMap n c ↔ (i, b) ∈ c
  exact mirror_mem_rowMap n (i, b) c

/-- As três condições usadas por `morteS` são invariantes pela renomeação. -/
theorem semLetra_rowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    semLetra (mirror n i) (rowMap n c) = semLetra i c := by
  simp only [semLetra, mem_face_rowMap]

theorem soAfirma_rowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    soAfirma (mirror n i) (rowMap n c) = soAfirma i c := by
  simp only [soAfirma, mem_face_rowMap]

theorem soNega_rowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    soNega (mirror n i) (rowMap n c) = soNega i c := by
  simp only [soNega, mem_face_rowMap]

/-- A renomeação preserva uniões de cláusulas. -/
theorem rowMap_union (n : ℕ) (c d : Finset (Fin (Chain418.dim n) × Bool)) :
    rowMap n (c ∪ d) = rowMap n c ∪ rowMap n d := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_rowMap.mp hq
    rcases Finset.mem_union.mp hp with hp | hp
    · exact Finset.mem_union.mpr (Or.inl (mem_rowMap.mpr ⟨p, hp, rfl⟩))
    · exact Finset.mem_union.mpr (Or.inr (mem_rowMap.mpr ⟨p, hp, rfl⟩))
  · intro hq
    rcases Finset.mem_union.mp hq with hq | hq
    · obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq
      exact mem_rowMap.mpr ⟨p, Finset.mem_union.mpr (Or.inl hp), hface⟩
    · obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq
      exact mem_rowMap.mpr ⟨p, Finset.mem_union.mpr (Or.inr hp), hface⟩

/-- A renomeação comuta com a retirada do pivô. -/
theorem rowMap_filter_ne (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    rowMap n (c.filter (fun p => p.1 ≠ i)) =
      (rowMap n c).filter (fun p => p.1 ≠ mirror n i) := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_rowMap.mp hq
    have hp' := Finset.mem_filter.mp hp
    apply Finset.mem_filter.mpr
    refine ⟨(mirror_mem_rowMap n p c).mpr hp'.1, ?_⟩
    change mirror n p.1 ≠ mirror n i
    exact fun he => hp'.2 ((mirror n).injective he)
  · intro hq
    have hq' := Finset.mem_filter.mp hq
    obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq'.1
    subst q
    apply (mirror_mem_rowMap n p _).mpr
    apply Finset.mem_filter.mpr
    refine ⟨hp, ?_⟩
    intro he
    apply hq'.2
    change mirror n p.1 = mirror n i
    exact congrArg (mirror n) he

/-- A renomeação do resolvente usado por `morteS`. -/
theorem rowMap_resolvent (n : ℕ) (i : Fin (Chain418.dim n))
    (c d : Finset (Fin (Chain418.dim n) × Bool)) :
    rowMap n ((c ∪ d).filter (fun p => p.1 ≠ i)) =
      ((rowMap n c ∪ rowMap n d).filter (fun p => p.1 ≠ mirror n i)) := by
  rw [rowMap_filter_ne, rowMap_union]

/-- Renomeação de uma cláusula finita, literal a literal. -/
def canonClause (n : ℕ) (C : Clausula (Chain418.dim n)) : Clausula (Chain418.dim n) :=
  C.map (fun l => ⟨mirror n l.var, l.pos⟩)

/-- A CNF da cadeia depois da reversão das letras. -/
def canonCNF (n : ℕ) : CNF (Chain418.dim n) :=
  (Chain418.MortesS.chainCNF n).map (canonClause n)

/-- `marca` comuta com a renomeação de cada cláusula. -/
theorem marca_canonClause (n : ℕ) (C : Clausula (Chain418.dim n)) :
    marca (canonClause n C) = rowMap n (marca C) := by
  ext q
  have hm : q ∈ marca (canonClause n C) ↔
      ∃ l ∈ C, (mirror n l.var, l.pos) = q := by
    simp only [marca, canonClause, List.mem_toFinset, List.map_map, List.mem_map,
      Function.comp_apply]
  rw [hm]
  constructor
  · rintro ⟨l, hl, he⟩
    refine mem_rowMap.mpr ⟨(l.var, l.pos), ?_, he⟩
    exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, rfl⟩)
  · intro hq
    obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq
    obtain ⟨l, hl, hpEq⟩ := List.mem_map.mp (List.mem_toFinset.mp hp)
    subst p
    exact ⟨l, hl, hface⟩

/-- A sombra da CNF renomeada é a imagem da sombra original. -/
theorem sombra_canonCNF (n : ℕ) :
    sombra (canonCNF n) = shadowMap n (sombra (Chain418.MortesS.chainCNF n)) := by
  ext q
  constructor
  · intro hq
    obtain ⟨C, hC, hqC⟩ := List.mem_map.mp (List.mem_toFinset.mp hq)
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
    apply mem_shadowMap.mpr
    refine ⟨marca D, ?_, ?_⟩
    · exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨D, hD, rfl⟩)
    · rw [← marca_canonClause]
      exact hqC
  · intro hq
    obtain ⟨d, hd, rfl⟩ := mem_shadowMap.mp hq
    obtain ⟨C, hC, hdc⟩ := List.mem_map.mp (List.mem_toFinset.mp hd)
    subst d
    apply List.mem_toFinset.mpr
    apply List.mem_map.mpr
    refine ⟨canonClause n C, ?_, marca_canonClause n C⟩
    exact List.mem_map.mpr ⟨C, hC, rfl⟩

/-- Uma morte comuta com a renomeação da sombra. -/
theorem morteS_shadowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool))) :
    shadowMap n (morteS i S) = morteS (mirror n i) (shadowMap n S) := by
  ext c
  constructor
  · intro hc
    obtain ⟨d, hd, rfl⟩ := mem_shadowMap.mp hc
    unfold morteS at hd
    rcases Finset.mem_union.mp hd with hd | hd
    · have hd' := Finset.mem_filter.mp hd
      unfold morteS
      apply Finset.mem_union.mpr (Or.inl ?_)
      apply Finset.mem_filter.mpr
      refine ⟨mem_shadowMap.mpr ⟨d, hd'.1, rfl⟩, ?_⟩
      rw [semLetra_rowMap]
      exact hd'.2
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp hd
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(rowMap n a, rowMap n b), ?_, (rowMap_resolvent n i a b).symm⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨mem_shadowMap.mpr ⟨a, ha.1, rfl⟩, ?_⟩
        rw [soAfirma_rowMap]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨mem_shadowMap.mpr ⟨b, hb.1, rfl⟩, ?_⟩
        rw [soNega_rowMap]
        exact hb.2
  · intro hc
    unfold morteS at hc
    rcases Finset.mem_union.mp hc with hc | hc
    · have hc' := Finset.mem_filter.mp hc
      obtain ⟨d, hd, rfl⟩ := mem_shadowMap.mp hc'.1
      have hsem : semLetra i d = true := by
        rw [← semLetra_rowMap n i d]
        exact hc'.2
      apply mem_shadowMap.mpr
      refine ⟨d, ?_, rfl⟩
      unfold morteS
      exact Finset.mem_union.mpr (Or.inl (Finset.mem_filter.mpr ⟨hd, hsem⟩))
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp hc
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      obtain ⟨a₀, ha₀, rfl⟩ := mem_shadowMap.mp ha.1
      obtain ⟨b₀, hb₀, rfl⟩ := mem_shadowMap.mp hb.1
      apply mem_shadowMap.mpr
      refine ⟨(a₀ ∪ b₀).filter (fun p => p.1 ≠ i), ?_, rowMap_resolvent n i a₀ b₀⟩
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(a₀, b₀), ?_, rfl⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨ha₀, ?_⟩
        rw [← soAfirma_rowMap n i a₀]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨hb₀, ?_⟩
        rw [← soNega_rowMap n i b₀]
        exact hb.2

/-- Toda sucessão de mortes comuta com a renomeação. -/
theorem mortesS_shadowMap (n : ℕ) : ∀ (l : List (Fin (Chain418.dim n)))
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool))),
    shadowMap n (mortesS l S) = mortesS (l.map (mirror n)) (shadowMap n S) := by
  intro l
  induction l with
  | nil =>
    intro S
    rfl
  | cons i l ih =>
    intro S
    change shadowMap n (mortesS l (morteS i S)) =
      mortesS (l.map (mirror n)) (morteS (mirror n i) (shadowMap n S))
    rw [ih, morteS_shadowMap]

/-- Os primeiros pivôs renomeados são o prefixo canônico de `finRange`. -/
theorem mirror_range_X (n : ℕ) : ∀ k, k ≤ n + 1 →
    (List.range k).map (fun t => mirror n (Chain418.MortesS.X n t)) =
      (List.finRange (Chain418.dim n)).take k := by
  intro k
  induction k with
  | zero =>
    intro _
    rfl
  | succ k ih =>
    intro hk
    have hkdim : k < Chain418.dim n := by
      simp [Chain418.dim]
      omega
    rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, ih (by omega),
      take_finRange k hkdim, mirror_X (by omega)]

/-- A ordem descendente inteira é renomeada para o prefixo canônico. -/
theorem mirror_elim (n : ℕ) :
    (Chain418.MortesS.elim n).map (mirror n) =
      (List.finRange (Chain418.dim n)).take (n + 1) := by
  unfold Chain418.MortesS.elim
  rw [List.map_map]
  exact mirror_range_X n (n + 1) le_rfl

/-- A sombra final renomeada é a sombra na ordem canônica da CNF renomeada. -/
theorem shadowMap_mortesS_elim (n : ℕ) :
    shadowMap n (mortesS (Chain418.MortesS.elim n)
      (sombra (Chain418.MortesS.chainCNF n))) =
    mortesS ((List.finRange (Chain418.dim n)).take (n + 1)) (sombra (canonCNF n)) := by
  rw [mortesS_shadowMap, mirror_elim, ← sombra_canonCNF]

/-- Cota exponencial intermediária na ordem canônica da máquina. -/
theorem chain_mortesS_canonico_lower (n : ℕ) :
    2 ^ n ≤ (mortesS ((List.finRange (Chain418.dim n)).take (n + 1))
      (sombra (canonCNF n))).card := by
  rw [← shadowMap_mortesS_elim, card_shadowMap]
  exact Chain418.MortesS.chain_mortesS_lower n

/-- A mesma cota residual para a sombra das mortes sobre a CNF renomeada. -/
theorem chain_sombra_mortes_canonico_lower (n : ℕ) :
    2 ^ n ≤ (sombra (mortes ((List.finRange (Chain418.dim n)).take (n + 1))
      (canonCNF n))).card := by
  rw [as_sombras_comutam]
  exact chain_mortesS_canonico_lower n

end Chain418.MortesS.Canonico

#print axioms Chain418.MortesS.Canonico.morteS_shadowMap
#print axioms Chain418.MortesS.Canonico.mortesS_shadowMap
#print axioms Chain418.MortesS.Canonico.mirror_elim
#print axioms Chain418.MortesS.Canonico.shadowMap_mortesS_elim
#print axioms Chain418.MortesS.Canonico.chain_mortesS_canonico_lower
#print axioms Chain418.MortesS.Canonico.chain_sombra_mortes_canonico_lower
