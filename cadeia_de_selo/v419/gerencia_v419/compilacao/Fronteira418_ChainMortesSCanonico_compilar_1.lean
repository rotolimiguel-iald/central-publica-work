import TGLExt.Existencia418.Chain
import TGLExt.AMaquinaDasMortesDecide


set_option autoImplicit false

/-!
# As cláusulas finais de `Chain418` na sombra das mortes

Nesta primeira etapa fixamos a ordem de eliminação e provamos que escolhas
booleanas distintas produzem cláusulas finais distintas.
-/

namespace Chain418.MortesS

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide
open TGLExt.OFechoTruncado (resolvente)

/-- O pivô da etapa, já como letra finita. -/
def X (n t : ℕ) : Fin (Chain418.dim n) :=
  ⟨Chain418.x n t, Chain418.x_inside n t⟩

/-- A ordem explícita dos pivôs usada pelos caminhos de `Chain418`. -/
def elim (n : ℕ) : List (Fin (Chain418.dim n)) :=
  (List.range (n + 1)).map (X n)

/-- A entrada da cadeia como CNF sobre suas letras finitas. -/
def chainCNF (n : ℕ) : CNF (Chain418.dim n) :=
  comoCNF (Chain418.dim n) (by simp [Chain418.dim]) (Chain418.chain n)

/-- Uma cláusula crua como conjunto finito de faces, pela mesma codificação de `chainCNF`. -/
def rowS (n : ℕ) (C : Chain418.Row) : Finset (Fin (Chain418.dim n) × Bool) :=
  marca (comoC (Chain418.dim n) (by simp [Chain418.dim]) C)

/-- A sombra da cadeia é obtida aplicando `rowS` às suas cláusulas cruas. -/
theorem sombra_chainCNF (n : ℕ) :
    sombra (chainCNF n) = ((Chain418.chain n).map (rowS n)).toFinset := by
  simp only [sombra, chainCNF, comoCNF, List.map_map]
  rfl

/-- Toda cláusula crua da cadeia aparece na sombra de sua CNF finita. -/
theorem rowS_mem_sombra_chainCNF {n : ℕ} {C : Chain418.Row}
    (hC : C ∈ Chain418.chain n) : rowS n C ∈ sombra (chainCNF n) := by
  rw [sombra_chainCNF]
  exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨C, hC, rfl⟩)

/-- Numa cláusula limitada, pertencer a `rowS` é pertencer à cláusula crua. -/
theorem mem_rowS {n : ℕ} {C : Chain418.Row}
    (hC : ∀ p ∈ C, p.1 < Chain418.dim n) (q : Fin (Chain418.dim n) × Bool) :
    q ∈ rowS n C ↔ (q.1.val, q.2) ∈ C := by
  unfold rowS marca comoC lit
  rw [List.mem_toFinset, List.mem_map]
  constructor
  · rintro ⟨l, hl, rfl⟩
    obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hl
    simp only
    rw [Nat.mod_eq_of_lt (hC p hp)]
    exact hp
  · intro hq
    let p : ℕ × Bool := (q.1.val, q.2)
    have hp : p ∈ C := hq
    refine ⟨lit (Chain418.dim n) (by simp [Chain418.dim]) p,
      List.mem_map.mpr ⟨p, hp, rfl⟩, ?_⟩
    simp [p, lit, Nat.mod_eq_of_lt (hC p hp)]

/-- A sombra de um resolvente, quando cada entrada só tem um sinal do pivô. -/
theorem rowS_resolvente {n i : ℕ} {C D : Chain418.Row} (hi : i < Chain418.dim n)
    (hC : ∀ p ∈ C, p.1 < Chain418.dim n) (hD : ∀ p ∈ D, p.1 < Chain418.dim n)
    (hCf : (i, false) ∉ C) (hDt : (i, true) ∉ D) :
    rowS n (resolvente i C D) =
      (rowS n C ∪ rowS n D).filter (fun p => p.1 ≠ ⟨i, hi⟩) := by
  have hR : ∀ p ∈ resolvente i C D, p.1 < Chain418.dim n := by
    intro p hp
    rw [resolvente, List.mem_dedup, List.mem_append] at hp
    rcases hp with hp | hp
    · exact hC p ((Chain418.remove_iff i true C p).mp hp).1
    · exact hD p ((Chain418.remove_iff i false D p).mp hp).1
  ext q
  rw [mem_rowS hR, Finset.mem_filter, Finset.mem_union, mem_rowS hC, mem_rowS hD,
    resolvente, List.mem_dedup, List.mem_append, Chain418.remove_iff, Chain418.remove_iff]
  rcases q with ⟨⟨j, hj⟩, b⟩
  change
    (((j, b) ∈ C ∧ (j, b) ≠ (i, true)) ∨ ((j, b) ∈ D ∧ (j, b) ≠ (i, false))) ↔
      (((j, b) ∈ C ∨ (j, b) ∈ D) ∧
        (⟨j, hj⟩ : Fin (Chain418.dim n)) ≠ ⟨i, hi⟩)
  constructor
  · rintro (⟨hp, hne⟩ | ⟨hp, hne⟩)
    · refine ⟨Or.inl hp, ?_⟩
      intro he
      have hji : j = i := congrArg Fin.val he
      subst j
      cases b
      · exact hCf hp
      · exact hne rfl
    · refine ⟨Or.inr hp, ?_⟩
      intro he
      have hji : j = i := congrArg Fin.val he
      subst j
      cases b
      · exact hne rfl
      · exact hDt hp
  · rintro ⟨hp, hne⟩
    have hji : j ≠ i := by
      intro he
      apply hne
      exact Fin.ext he
    have ht : (j, b) ≠ (i, true) := fun he => hji (congrArg Prod.fst he)
    have hf : (j, b) ≠ (i, false) := fun he => hji (congrArg Prod.fst he)
    exact hp.elim (fun h => Or.inl ⟨h, ht⟩) (fun h => Or.inr ⟨h, hf⟩)

/-- O representante cru do caminho: o pivô atual e os lados já escolhidos. -/
def pathRow (n t : ℕ) (choice : ℕ → Bool) : Chain418.Row :=
  (Chain418.x n t, true) ::
    (List.range t).map (fun j => (Chain418.side n j (choice j), true))

/-- O caminho cru como cláusula da sombra. -/
def pathS (n t : ℕ) (choice : ℕ → Bool) : Finset (Fin (Chain418.dim n) × Bool) :=
  rowS n (pathRow n t choice)

/-- A descrição de `pathRow` coincide com a usada em `Chain418.path`. -/
theorem mem_pathRow (n t : ℕ) (choice : ℕ → Bool) (p : ℕ × Bool) :
    p ∈ pathRow n t choice ↔
      p = (Chain418.x n t, true) ∨ Chain418.picks n t choice p := by
  constructor
  · intro hp
    rcases List.mem_cons.mp hp with he | hp
    · exact Or.inl he
    · obtain ⟨j, hj, he⟩ := List.mem_map.mp hp
      exact Or.inr ⟨j, List.mem_range.mp hj, he.symm⟩
  · rintro (rfl | ⟨j, hj, rfl⟩)
    · exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (List.mem_map.mpr ⟨j, List.mem_range.mpr hj, rfl⟩)

/-- Todas as faces do caminho são positivas. -/
theorem pathRow_positive (n t : ℕ) (choice : ℕ → Bool) {p : ℕ × Bool}
    (hp : p ∈ pathRow n t choice) : p.2 = true := by
  rcases (mem_pathRow n t choice p).mp hp with rfl | ⟨j, _, rfl⟩ <;> rfl

/-- O caminho até `t ≤ n` usa somente letras da cadeia. -/
theorem pathRow_bounded {n t : ℕ} (ht : t ≤ n) (choice : ℕ → Bool) :
    ∀ p ∈ pathRow n t choice, p.1 < Chain418.dim n := by
  intro p hp
  rcases (mem_pathRow n t choice p).mp hp with rfl | ⟨j, hj, rfl⟩
  · exact Chain418.x_inside n t
  · exact Chain418.inside (by omega) (choice j)

/-- O caminho não contém a face negativa de seu pivô. -/
theorem pathRow_not_false (n t : ℕ) (choice : ℕ → Bool) :
    (Chain418.x n t, false) ∉ pathRow n t choice := by
  intro hp
  have h := pathRow_positive n t choice hp
  exact Bool.noConfusion h

/-- A aresta não contém a face positiva de seu primeiro pivô. -/
theorem edge_not_true {n t : ℕ} (ht : t < n) (s : Bool) :
    (Chain418.x n t, true) ∉ Chain418.edge n t s := by
  intro hp
  rw [Chain418.edge, List.mem_cons, List.mem_cons, List.mem_singleton] at hp
  rcases hp with he | he | he
  · have h := congrArg Prod.snd he
    exact Bool.noConfusion h
  · have hd := Chain418.disjoint ht (Nat.le_of_lt ht) s
    have he' := congrArg Prod.fst he
    change Chain418.x n t = Chain418.side n t s at he'
    omega
  · have he' := congrArg Prod.fst he
    change Chain418.x n t = Chain418.x n (t + 1) at he'
    unfold Chain418.x at he'
    omega

/-- O passo cru de resolução tem exatamente as faces do próximo caminho. -/
theorem mem_pathRow_resolvente {n t : ℕ} (ht : t < n) (choice : ℕ → Bool) (p : ℕ × Bool) :
    p ∈ resolvente (Chain418.x n t) (pathRow n t choice) (Chain418.edge n t (choice t)) ↔
      p ∈ pathRow n (t + 1) choice := by
  rw [mem_pathRow n (t + 1) choice]
  rw [resolvente, List.mem_dedup, List.mem_append, Chain418.remove_iff, mem_pathRow n t choice]
  have clean : TGLExt.OFechoTruncado.tira (Chain418.x n t) false
      (Chain418.edge n t (choice t)) =
      [(Chain418.side n t (choice t), true), (Chain418.x n (t + 1), true)] := by
    simp [TGLExt.OFechoTruncado.tira, Chain418.edge]
  rw [clean, List.mem_cons, List.mem_singleton]
  constructor
  · rintro (⟨rfl | h, hn⟩ | h | h)
    · contradiction
    · obtain ⟨j, hj, he⟩ := h
      exact Or.inr ⟨j, by omega, he⟩
    · exact Or.inr ⟨t, by omega, h⟩
    · exact Or.inl h
  · rintro (h | ⟨j, hj, h⟩)
    · exact Or.inr (Or.inr h)
    · by_cases he : j = t
      · subst j
        exact Or.inr (Or.inl h)
      · have ha : Chain418.picks n t choice p := ⟨j, by omega, h⟩
        exact Or.inl ⟨Or.inr ha, Chain418.different (by omega) ha⟩

/-- Um passo do caminho na sombra resolve com a aresta escolhida e apaga o pivô. -/
theorem pathS_succ {n t : ℕ} (ht : t < n) (choice : ℕ → Bool) :
    pathS n (t + 1) choice =
      (pathS n t choice ∪ rowS n (Chain418.edge n t (choice t))).filter
        (fun p => p.1 ≠ X n t) := by
  have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
    (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht, choice t, rfl⟩))
  have hC : ∀ p ∈ pathRow n t choice, p.1 < Chain418.dim n :=
    pathRow_bounded (Nat.le_of_lt ht) choice
  have hD : ∀ p ∈ Chain418.edge n t (choice t), p.1 < Chain418.dim n :=
    Chain418.bounded n _ edgeIn
  have hres := rowS_resolvente (C := pathRow n t choice) (D := Chain418.edge n t (choice t))
    (Chain418.x_inside n t) hC hD (pathRow_not_false n t choice) (edge_not_true ht (choice t))
  have hR : ∀ p ∈ resolvente (Chain418.x n t) (pathRow n t choice)
      (Chain418.edge n t (choice t)), p.1 < Chain418.dim n := by
    intro p hp
    rw [resolvente, List.mem_dedup, List.mem_append] at hp
    rcases hp with hp | hp
    · exact hC p ((Chain418.remove_iff _ _ _ _).mp hp).1
    · exact hD p ((Chain418.remove_iff _ _ _ _).mp hp).1
  unfold pathS X
  rw [← hres]
  ext q
  rw [mem_rowS (pathRow_bounded (show t + 1 ≤ n by omega) choice), mem_rowS hR]
  exact (mem_pathRow_resolvente ht choice _).symm

/-- Uma cláusula sem as letras eliminadas sobrevive a toda a sucessão de mortes. -/
theorem mem_mortesS_of_semLetra {n : ℕ} {c : Finset (Fin n × Bool)} :
    ∀ (l : List (Fin n)) (S : Finset (Finset (Fin n × Bool))),
      c ∈ S → (∀ i ∈ l, semLetra i c = true) → c ∈ mortesS l S := by
  intro l
  induction l with
  | nil =>
    intro S hc _
    exact hc
  | cons i l ih =>
    intro S hc hsem
    apply ih (morteS i S)
    · unfold morteS
      exact Finset.mem_union.mpr (Or.inl
        (Finset.mem_filter.mpr ⟨hc, hsem i (by simp)⟩))
    · intro j hj
      exact hsem j (by simp [hj])

/-- O passo do caminho é produzido pela morte do pivô na sombra. -/
theorem pathS_succ_mem_morteS {n t : ℕ} (ht : t < n) (choice : ℕ → Bool)
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool)))
    (hpath : pathS n t choice ∈ S) (hedge : rowS n (Chain418.edge n t (choice t)) ∈ S) :
    pathS n (t + 1) choice ∈ morteS (X n t) S := by
  have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
    (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht, choice t, rfl⟩))
  have hC : ∀ p ∈ pathRow n t choice, p.1 < Chain418.dim n :=
    pathRow_bounded (Nat.le_of_lt ht) choice
  have hD : ∀ p ∈ Chain418.edge n t (choice t), p.1 < Chain418.dim n :=
    Chain418.bounded n _ edgeIn
  have hpt : (X n t, true) ∈ pathS n t choice := by
    unfold pathS
    rw [mem_rowS hC]
    exact (mem_pathRow n t choice _).mpr (Or.inl rfl)
  have hpf : (X n t, false) ∉ pathS n t choice := by
    intro hm
    exact pathRow_not_false n t choice ((mem_rowS hC _).mp hm)
  have hef : (X n t, false) ∈ rowS n (Chain418.edge n t (choice t)) := by
    rw [mem_rowS hD]
    exact List.mem_cons_self
  have het : (X n t, true) ∉ rowS n (Chain418.edge n t (choice t)) := by
    intro hm
    exact edge_not_true ht (choice t) ((mem_rowS hD _).mp hm)
  have hpos : soAfirma (X n t) (pathS n t choice) = true := by
    simp [soAfirma, hpt, hpf]
  have hneg : soNega (X n t) (rowS n (Chain418.edge n t (choice t))) = true := by
    simp [soNega, hef, het]
  rw [pathS_succ ht choice]
  unfold morteS
  apply Finset.mem_union.mpr (Or.inr ?_)
  refine Finset.mem_image.mpr
    ⟨(pathS n t choice, rowS n (Chain418.edge n t (choice t))), ?_, rfl⟩
  rw [Finset.mem_product, Finset.mem_filter, Finset.mem_filter]
  exact ⟨⟨hpath, hpos⟩, ⟨hedge, hneg⟩⟩

/-- Uma aresta não contém nenhum pivô de uma etapa anterior. -/
theorem edge_semLetra_of_lt {n j t : ℕ} (hjt : j < t) (ht : t < n) (choice : ℕ → Bool) :
    semLetra (X n j) (rowS n (Chain418.edge n t (choice t))) = true := by
  have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
    (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht, choice t, rfl⟩))
  have hD : ∀ p ∈ Chain418.edge n t (choice t), p.1 < Chain418.dim n :=
    Chain418.bounded n _ edgeIn
  have hx (b : Bool) : (Chain418.x n j, b) ∉ Chain418.edge n t (choice t) := by
    intro hp
    rw [Chain418.edge, List.mem_cons, List.mem_cons, List.mem_singleton] at hp
    rcases hp with he | he | he
    · have he' := congrArg Prod.fst he
      change Chain418.x n j = Chain418.x n t at he'
      unfold Chain418.x at he'
      omega
    · have he' := congrArg Prod.fst he
      change Chain418.x n j = Chain418.side n t (choice t) at he'
      have hd := Chain418.disjoint (n := n) (i := t) (t := j) ht (by omega) (choice t)
      omega
    · have he' := congrArg Prod.fst he
      change Chain418.x n j = Chain418.x n (t + 1) at he'
      unfold Chain418.x at he'
      omega
  have hpos : (X n j, true) ∉ rowS n (Chain418.edge n t (choice t)) := by
    intro hm
    exact hx true ((mem_rowS hD _).mp hm)
  have hneg : (X n j, false) ∉ rowS n (Chain418.edge n t (choice t)) := by
    intro hm
    exact hx false ((mem_rowS hD _).mp hm)
  simp [semLetra, hpos, hneg]

/-- O caminho até `t` pertence à sombra depois das mortes dos `t` primeiros pivôs. -/
theorem pathS_mem_mortesS {n : ℕ} (choice : ℕ → Bool) : ∀ t, t ≤ n →
    pathS n t choice ∈ mortesS ((List.range t).map (X n)) (sombra (chainCNF n)) := by
  intro t
  induction t with
  | zero =>
    intro _
    change rowS n [(Chain418.x n 0, true)] ∈ sombra (chainCNF n)
    exact rowS_mem_sombra_chainCNF (by simp [Chain418.chain])
  | succ t ih =>
    intro ht
    have ht' : t < n := by omega
    have hpath : pathS n t choice ∈
        mortesS ((List.range t).map (X n)) (sombra (chainCNF n)) := ih (by omega)
    have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
      (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht', choice t, rfl⟩))
    have hedge : rowS n (Chain418.edge n t (choice t)) ∈
        mortesS ((List.range t).map (X n)) (sombra (chainCNF n)) := by
      apply mem_mortesS_of_semLetra ((List.range t).map (X n)) (sombra (chainCNF n))
        (rowS_mem_sombra_chainCNF edgeIn)
      intro i hi
      obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hi
      exact edge_semLetra_of_lt (List.mem_range.mp hj) ht' choice
    rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, mortesS_append]
    exact pathS_succ_mem_morteS ht' choice _ hpath hedge

/-- A cláusula final associada a uma escolha booleana. -/
def finalS (n : ℕ) (choice : Fin n → Bool) : Finset (Fin (Chain418.dim n) × Bool) :=
  Finset.univ.image fun j : Fin n =>
    (⟨Chain418.side n j (Chain418.extend choice j),
      Chain418.inside j.isLt _⟩, true)

/-- A imagem de uma escolha contém sua letra em cada posto. -/
theorem mem_finalS (n : ℕ) (choice : Fin n → Bool) (j : Fin n) :
    (⟨Chain418.side n j (Chain418.extend choice j),
      Chain418.inside j.isLt _⟩, true) ∈ finalS n choice := by
  exact Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩

/-- Escolhas diferentes não produzem a mesma cláusula final. -/
theorem finalS_injective (n : ℕ) : Function.Injective (finalS n) := by
  intro u v huv
  funext j
  have hu := mem_finalS n u j
  rw [huv] at hu
  obtain ⟨i, _, he⟩ := Finset.mem_image.mp hu
  have hs : Chain418.side n i (Chain418.extend v i) =
      Chain418.side n j (Chain418.extend u j) := congrArg (fun p => p.1.1) he
  have hij := (Chain418.side_eq i.isLt j.isLt).mp hs
  have hfin : i = j := Fin.ext hij.1
  subst i
  have hv := hij.2
  simpa [Chain418.extend, j.isLt] using hv.symm

/-- A unitária negativa do último pivô é limitada. -/
theorem lastUnit_bounded (n : ℕ) :
    ∀ p ∈ [(Chain418.x n n, false)], p.1 < Chain418.dim n := by
  intro p hp
  rw [List.mem_singleton] at hp
  subst p
  exact Chain418.x_inside n n

/-- A unitária final não contém nenhum pivô anterior. -/
theorem lastUnit_semLetra_of_lt {n j : ℕ} (hj : j < n) :
    semLetra (X n j) (rowS n [(Chain418.x n n, false)]) = true := by
  have hx (b : Bool) : (X n j, b) ∉ rowS n [(Chain418.x n n, false)] := by
    intro hm
    have hp := (mem_rowS (lastUnit_bounded n) _).mp hm
    rw [List.mem_singleton] at hp
    have he := congrArg Prod.fst hp
    change Chain418.x n j = Chain418.x n n at he
    unfold Chain418.x at he
    omega
  simp [semLetra, hx true, hx false]

/-- A última resolução crua retém exatamente os lados escolhidos. -/
theorem mem_pathRow_last_resolvent (n : ℕ) (choice : ℕ → Bool) (p : ℕ × Bool) :
    p ∈ resolvente (Chain418.x n n) (pathRow n n choice) [(Chain418.x n n, false)] ↔
      Chain418.picks n n choice p := by
  rw [resolvente, List.mem_dedup, List.mem_append, Chain418.remove_iff, mem_pathRow n n choice]
  have clean : TGLExt.OFechoTruncado.tira (Chain418.x n n) false
      [(Chain418.x n n, false)] = [] := by
    simp [TGLExt.OFechoTruncado.tira]
  rw [clean]
  constructor
  · rintro (⟨h | h, hn⟩ | hf)
    · contradiction
    · exact h
    · contradiction
  · intro h
    exact Or.inl ⟨Or.inr h, Chain418.different le_rfl h⟩

/-- As faces de `finalS` são exatamente os lados escolhidos até `n`. -/
theorem mem_finalS_iff_picks {n : ℕ} (u : Fin n → Bool)
    (q : Fin (Chain418.dim n) × Bool) :
    q ∈ finalS n u ↔ Chain418.picks n n (Chain418.extend u) (q.1.val, q.2) := by
  constructor
  · intro hq
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hq
    exact ⟨j.val, j.isLt, rfl⟩
  · intro hq
    obtain ⟨j, hj, he⟩ := hq
    refine Finset.mem_image.mpr ⟨⟨j, hj⟩, Finset.mem_univ _, ?_⟩
    apply Prod.ext
    · apply Fin.ext
      exact (congrArg Prod.fst he).symm
    · exact (congrArg Prod.snd he).symm

/-- A sombra da última resolução é a cláusula final indexada pela escolha. -/
theorem rowS_last_resolvent (n : ℕ) (u : Fin n → Bool) :
    rowS n (resolvente (Chain418.x n n) (pathRow n n (Chain418.extend u))
      [(Chain418.x n n, false)]) = finalS n u := by
  have hC : ∀ p ∈ pathRow n n (Chain418.extend u), p.1 < Chain418.dim n :=
    pathRow_bounded le_rfl (Chain418.extend u)
  have hD : ∀ p ∈ [(Chain418.x n n, false)], p.1 < Chain418.dim n := lastUnit_bounded n
  have hR : ∀ p ∈ resolvente (Chain418.x n n) (pathRow n n (Chain418.extend u))
      [(Chain418.x n n, false)], p.1 < Chain418.dim n := by
    intro p hp
    rw [resolvente, List.mem_dedup, List.mem_append] at hp
    rcases hp with hp | hp
    · exact hC p ((Chain418.remove_iff _ _ _ _).mp hp).1
    · exact hD p ((Chain418.remove_iff _ _ _ _).mp hp).1
  ext q
  rw [mem_rowS hR, mem_pathRow_last_resolvent, mem_finalS_iff_picks]

/-- A última morte produz `finalS` a partir do caminho e da unitária negativa. -/
theorem finalS_mem_morteS {n : ℕ} (u : Fin n → Bool)
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool)))
    (hpath : pathS n n (Chain418.extend u) ∈ S)
    (hunit : rowS n [(Chain418.x n n, false)] ∈ S) :
    finalS n u ∈ morteS (X n n) S := by
  have hC : ∀ p ∈ pathRow n n (Chain418.extend u), p.1 < Chain418.dim n :=
    pathRow_bounded le_rfl (Chain418.extend u)
  have hD : ∀ p ∈ [(Chain418.x n n, false)], p.1 < Chain418.dim n := lastUnit_bounded n
  have hpt : (X n n, true) ∈ pathS n n (Chain418.extend u) := by
    unfold pathS
    rw [mem_rowS hC]
    exact (mem_pathRow n n (Chain418.extend u) _).mpr (Or.inl rfl)
  have hpf : (X n n, false) ∉ pathS n n (Chain418.extend u) := by
    intro hm
    exact pathRow_not_false n n (Chain418.extend u) ((mem_rowS hC _).mp hm)
  have hef : (X n n, false) ∈ rowS n [(Chain418.x n n, false)] := by
    rw [mem_rowS hD]
    exact List.mem_cons_self
  have het : (X n n, true) ∉ rowS n [(Chain418.x n n, false)] := by
    rw [mem_rowS hD]
    simp
  have hpos : soAfirma (X n n) (pathS n n (Chain418.extend u)) = true := by
    simp [soAfirma, hpt, hpf]
  have hneg : soNega (X n n) (rowS n [(Chain418.x n n, false)]) = true := by
    simp [soNega, hef, het]
  have hres := rowS_resolvente (C := pathRow n n (Chain418.extend u))
    (D := [(Chain418.x n n, false)]) (Chain418.x_inside n n) hC hD
    (pathRow_not_false n n (Chain418.extend u)) (by simp)
  rw [← rowS_last_resolvent n u, hres]
  unfold morteS
  apply Finset.mem_union.mpr (Or.inr ?_)
  refine Finset.mem_image.mpr
    ⟨(pathS n n (Chain418.extend u), rowS n [(Chain418.x n n, false)]), ?_, rfl⟩
  rw [Finset.mem_product, Finset.mem_filter, Finset.mem_filter]
  exact ⟨⟨hpath, hpos⟩, ⟨hunit, hneg⟩⟩

/-- Toda cláusula final aparece depois de toda a ordem de eliminação. -/
theorem finalS_mem_mortesS_elim (n : ℕ) (u : Fin n → Bool) :
    finalS n u ∈ mortesS (elim n) (sombra (chainCNF n)) := by
  have hpath : pathS n n (Chain418.extend u) ∈
      mortesS ((List.range n).map (X n)) (sombra (chainCNF n)) :=
    pathS_mem_mortesS (Chain418.extend u) n le_rfl
  have unitIn : [(Chain418.x n n, false)] ∈ Chain418.chain n := by
    simp [Chain418.chain]
  have hunit : rowS n [(Chain418.x n n, false)] ∈
      mortesS ((List.range n).map (X n)) (sombra (chainCNF n)) := by
    apply mem_mortesS_of_semLetra ((List.range n).map (X n)) (sombra (chainCNF n))
      (rowS_mem_sombra_chainCNF unitIn)
    intro i hi
    obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hi
    exact lastUnit_semLetra_of_lt (List.mem_range.mp hj)
  have hfinal := finalS_mem_morteS u _ hpath hunit
  unfold elim
  rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, mortesS_append]
  exact hfinal

/-- Há pelo menos `2^n` cláusulas na sombra depois da eliminação. -/
theorem chain_mortesS_lower (n : ℕ) :
    2 ^ n ≤ (mortesS (elim n) (sombra (chainCNF n))).card := by
  let F := mortesS (elim n) (sombra (chainCNF n))
  let key : (Fin n → Bool) → ↥F := fun u =>
    ⟨finalS n u, finalS_mem_mortesS_elim n u⟩
  have inj : Function.Injective key := by
    intro u v huv
    apply finalS_injective n
    exact congrArg Subtype.val huv
  have hh := Fintype.card_le_of_injective key inj
  rw [Fintype.card_coe F, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at hh
  exact hh

/-- A mesma cota para a sombra obtida pelas mortes sobre a CNF finita. -/
theorem chain_sombra_mortes_lower (n : ℕ) :
    2 ^ n ≤ (sombra (mortes (elim n) (chainCNF n))).card := by
  rw [as_sombras_comutam]
  exact chain_mortesS_lower n

end Chain418.MortesS

#print axioms Chain418.MortesS.rowS_mem_sombra_chainCNF
#print axioms Chain418.MortesS.pathS_succ
#print axioms Chain418.MortesS.mem_mortesS_of_semLetra
#print axioms Chain418.MortesS.pathS_succ_mem_morteS
#print axioms Chain418.MortesS.pathS_mem_mortesS
#print axioms Chain418.MortesS.rowS_last_resolvent
#print axioms Chain418.MortesS.finalS_mem_mortesS_elim
#print axioms Chain418.MortesS.chain_mortesS_lower
#print axioms Chain418.MortesS.chain_sombra_mortes_lower
#print axioms Chain418.MortesS.finalS_injective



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
#print axioms Chain418.MortesS.Canonico.rev_involutive
#print axioms Chain418.MortesS.Canonico.mirror_X
#print axioms Chain418.MortesS.Canonico.mem_rowMap
#print axioms Chain418.MortesS.Canonico.rowMap_injective
#print axioms Chain418.MortesS.Canonico.mem_shadowMap
#print axioms Chain418.MortesS.Canonico.card_shadowMap
#print axioms Chain418.MortesS.Canonico.mirror_mem_rowMap
#print axioms Chain418.MortesS.Canonico.mem_face_rowMap
#print axioms Chain418.MortesS.Canonico.semLetra_rowMap
#print axioms Chain418.MortesS.Canonico.soAfirma_rowMap
#print axioms Chain418.MortesS.Canonico.soNega_rowMap
#print axioms Chain418.MortesS.Canonico.rowMap_union
#print axioms Chain418.MortesS.Canonico.rowMap_filter_ne
#print axioms Chain418.MortesS.Canonico.rowMap_resolvent
#print axioms Chain418.MortesS.Canonico.marca_canonClause
#print axioms Chain418.MortesS.Canonico.sombra_canonCNF
#print axioms Chain418.MortesS.Canonico.mirror_range_X
