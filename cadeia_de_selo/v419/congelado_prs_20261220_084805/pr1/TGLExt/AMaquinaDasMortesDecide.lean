import TGLExt.AMaquinaDasMortesNaFita
import TGLExt.AMaquinaDasMortes
import TGLExt.ODecisorExaustivo

/-!
# A máquina das mortes decide (passo 2, terceira etapa: a ponte)

A ponte entre a máquina de `TGLExt.AMaquinaDasMortesNaFita` (vetores de bits na fita) e as mortes sobre a
sombra de `TGLExt.AMaquinaDasMortes` (conjuntos de faces).

* `dec L k v`: o vetor `v`, que começa na letra `k`, lido como conjunto de faces (`2(L−k)` bits, a letra `j`
  nas posições `2(j−k)` (afirma) e `2(j−k)+1` (nega)).
* `cnf f`: a fórmula da fita como CNF sobre `L` letras, `L` = comprimento da entrada.

**Derivado.**

1. ★ `rodada_dec`: uma rodada da máquina é a morte da letra do topo, lida na sombra:
   `dec (k+1) (rodada S) = morteS k (dec k S)`. ★ `invariante`: depois de `k` rodadas a máquina guarda,
   sem repetição, a sombra depois das `k` primeiras mortes; ★ `o_tamanho_e_a_sombra`: o número de vetores
   é o tamanho dessa sombra.
2. ★ `a_ponte`: para TODA fórmula, `algo f = decideSAT f`. O bit que a máquina escreve é o SAT.
3. ★ `a_sombra_da_maquina_pela_largura`: com largura induzida `w`, toda rodada tem no máximo
   `L·4^(w+1) + 1` vetores; ★ `com_largura_na_fita`: a máquina escreve `decideSAT f` em
   `tempo L (L·4^(w+1) + 1)` passos.
4. ★★ `a_largura_logaritmica_esta_em_P`: nas fórmulas com `2^(w+1) ≤ L^c`,
   `Turing.TM2ComputableInPolyTime` para `decideSAT`, com relógio `400·(L+1)³·(L·L^(2c) + 2)³`.

**Onde para.** A maior sombra não é polinomial em toda fórmula: na casa dos pombos ela cresce
exponencialmente (Haken [KNOWN], fora do kernel), e então o relógio da máquina também. `AFronteira`
segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaDasMortesDecide

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OLimiteComoSombra TGLExt.AMaquinaDasMortes TGLExt.AMorteNoPocoComoSinal
open TGLExt.AMaquinaDasMortesNaFita (liga passoLit vetor ins inicial parte ou comTodos rodada algo)

variable (L : ℕ)

/-- A posição da face `p` no vetor que começa na letra `k`. -/
def idx (k : ℕ) (p : Fin L × Bool) : ℕ := 2 * (p.1.val - k) + (if p.2 then 0 else 1)

/-- A leitura do vetor como conjunto de faces (as letras de `k` em diante). -/
def dec (k : ℕ) (v : List Bool) : Finset (Fin L × Bool) :=
  Finset.univ.filter fun p => k ≤ p.1.val ∧ v[idx L k p]? = some true

variable {L}

theorem mem_dec (k : ℕ) (v : List Bool) (p : Fin L × Bool) :
    p ∈ dec L k v ↔ k ≤ p.1.val ∧ v[idx L k p]? = some true := by
  simp [dec]

theorem dec_cons (k : ℕ) (b1 b2 : Bool) (t : List Bool) (p : Fin L × Bool) :
    p ∈ dec L (k + 1) t ↔ p ∈ dec L k (b1 :: b2 :: t) ∧ p.1.val ≠ k := by
  rw [mem_dec, mem_dec]
  rcases p with ⟨⟨a, ha⟩, b⟩
  simp only
  by_cases hak : k + 1 ≤ a
  · have e : idx L k (⟨a, ha⟩, b) = idx L (k + 1) (⟨a, ha⟩, b) + 2 := by
      unfold idx; cases b <;> simp <;> omega
    rw [e, List.getElem?_cons_succ, List.getElem?_cons_succ]
    constructor
    · rintro ⟨_, h⟩; exact ⟨⟨by omega, h⟩, by omega⟩
    · rintro ⟨⟨_, h⟩, _⟩; exact ⟨hak, h⟩
  · constructor
    · rintro ⟨h, _⟩; exact absurd h hak
    · rintro ⟨⟨h1, _⟩, h2⟩; omega

theorem dec_topo_t (k : ℕ) (hk : k < L) (b1 b2 : Bool) (t : List Bool) :
    ((⟨k, hk⟩, true) ∈ dec L k (b1 :: b2 :: t)) ↔ b1 = true := by
  rw [mem_dec]; simp [idx]

theorem dec_topo_f (k : ℕ) (hk : k < L) (b1 b2 : Bool) (t : List Bool) :
    ((⟨k, hk⟩, false) ∈ dec L k (b1 :: b2 :: t)) ↔ b2 = true := by
  rw [mem_dec]; simp [idx]

theorem ou_get (a b : List Bool) (h : a.length = b.length) (i : ℕ) :
    (ou a b)[i]? = some true ↔ a[i]? = some true ∨ b[i]? = some true := by
  unfold ou
  rw [List.getElem?_zipWith]
  by_cases hi : i < a.length
  · rw [List.getElem?_eq_getElem hi, List.getElem?_eq_getElem (h ▸ hi)]
    simp
  · rw [List.getElem?_eq_none (by omega), List.getElem?_eq_none (by omega)]
    simp

theorem dec_ou (k : ℕ) (a b : List Bool) (h : a.length = b.length) :
    dec L k (ou a b) = dec L k a ∪ dec L k b := by
  ext p
  rw [Finset.mem_union, mem_dec, mem_dec, mem_dec, ou_get a b h]
  tauto

theorem dec_inj (k : ℕ) (a b : List Bool) (ha : a.length = 2 * (L - k)) (hb : b.length = 2 * (L - k))
    (h : dec L k a = dec L k b) : a = b := by
  apply List.ext_getElem? ; intro i
  by_cases hi : i < 2 * (L - k)
  · have hp : k + i / 2 < L := by omega
    have hm := congrArg (fun s => (⟨⟨k + i / 2, hp⟩, decide (i % 2 = 0)⟩ : Fin L × Bool) ∈ s) h
    simp only [mem_dec, eq_iff_iff] at hm
    have e : idx L k (⟨k + i / 2, hp⟩, decide (i % 2 = 0)) = i := by
      unfold idx
      by_cases h2 : i % 2 = 0 <;> simp [h2] <;> omega
    rw [e] at hm
    rw [List.getElem?_eq_getElem (by omega), List.getElem?_eq_getElem (by omega)] at hm ⊢
    simp at hm
    cases ha' : a[i] <;> cases hb' : b[i] <;> simp_all
  · rw [List.getElem?_eq_none (by omega), List.getElem?_eq_none (by omega)]


/-! ## A sombra inicial -/

variable (L)

/-- A letra de índice `q.1`, lida módulo `L`. -/
def lit (hL : 0 < L) (q : ℕ × Bool) : Literal L := ⟨⟨q.1 % L, Nat.mod_lt _ hL⟩, q.2⟩

def comoC (hL : 0 < L) (C : List (ℕ × Bool)) : Clausula L := C.map (lit L hL)

/-- A fórmula da fita como CNF sobre `L` letras. -/
def comoCNF (hL : 0 < L) (f : List (List (ℕ × Bool))) : CNF L := f.map (comoC L hL)

variable {L}

theorem bit_inj (a c : ℕ) (b d : Bool) :
    2 * a + (if b then 0 else 1) = 2 * c + (if d then 0 else 1) ↔ a = c ∧ b = d := by
  cases b <;> cases d <;> simp <;> omega

theorem foldl_passoLit_get : ∀ (C : List (ℕ × Bool)) (v : List Bool), v.length = 2 * L →
    (∀ q ∈ C, q.1 < L) → ∀ i, (C.foldl passoLit v)[i]? = some true ↔
      v[i]? = some true ∨ ∃ q ∈ C, i = 2 * q.1 + (if q.2 then 0 else 1)
  | [], v, _, _, i => by simp
  | q :: C, v, hv, hC, i => by
    rw [List.foldl_cons]
    have hq := hC q List.mem_cons_self
    have hl : (passoLit v q).length = 2 * L := by
      unfold passoLit liga; rw [List.length_set, hv]
    rw [foldl_passoLit_get C (passoLit v q) hl (fun q' h => hC q' (List.mem_cons_of_mem _ h)) i]
    unfold passoLit liga
    rw [List.getElem?_set]
    by_cases hi : 2 * q.1 + (if q.2 then 0 else 1) = i
    · subst hi
      rw [if_pos rfl, if_pos (by rw [hv]; cases q.2 <;> simp <;> omega)]
      simp
    · rw [if_neg hi]
      constructor
      · rintro (h | ⟨q', hq', e⟩)
        · exact Or.inl h
        · exact Or.inr ⟨q', List.mem_cons_of_mem _ hq', e⟩
      · rintro (h | ⟨q', hq', e⟩)
        · exact Or.inl h
        · rcases List.mem_cons.mp hq' with rfl | hq''
          · exact absurd e.symm hi
          · exact Or.inr ⟨q', hq'', e⟩

theorem vetor_get (C : List (ℕ × Bool)) (hC : ∀ q ∈ C, q.1 < L) (i : ℕ) :
    (vetor L C)[i]? = some true ↔ ∃ q ∈ C, i = 2 * q.1 + (if q.2 then 0 else 1) := by
  unfold vetor
  rw [foldl_passoLit_get C _ (by simp) hC i]
  simp [List.getElem?_replicate]

theorem dec_vetor (hL : 0 < L) (C : List (ℕ × Bool)) (hC : ∀ q ∈ C, q.1 < L) :
    dec L 0 (vetor L C) = marca (comoC L hL C) := by
  ext p
  rw [mem_dec, vetor_get C hC]
  unfold marca comoC lit
  rw [List.mem_toFinset, List.map_map, List.mem_map]
  rcases p with ⟨⟨a, ha⟩, b⟩
  simp only [idx, Nat.sub_zero, zero_le, true_and, Function.comp, Prod.mk.injEq, Fin.mk.injEq]
  constructor
  · rintro ⟨q, hq, e⟩
    rw [bit_inj] at e
    exact ⟨q, hq, by rw [Nat.mod_eq_of_lt (hC q hq)]; exact e.1.symm, e.2.symm⟩
  · rintro ⟨q, hq, e1, e2⟩
    rw [Nat.mod_eq_of_lt (hC q hq)] at e1
    exact ⟨q, hq, by rw [bit_inj]; exact ⟨e1.symm, e2.symm⟩⟩


/-! ## O que a rodada contém -/

theorem mem_ins (S : List (List Bool)) (r x : List Bool) : x ∈ ins S r ↔ x ∈ S ∨ x = r := by
  unfold ins
  split_ifs with h
  · constructor
    · exact Or.inl
    · rintro (h' | rfl); exact h'; exact h
  · rw [List.mem_cons]; tauto

theorem nodup_ins (S : List (List Bool)) (r : List Bool) (h : S.Nodup) : (ins S r).Nodup := by
  unfold ins
  split_ifs with hr
  · exact h
  · exact List.nodup_cons.mpr ⟨hr, h⟩

theorem mem_foldl_insG {α : Type} (g : α → List Bool) : ∀ (l : List α) (S : List (List Bool)) (x : List Bool),
    x ∈ l.foldl (fun S a => ins S (g a)) S ↔ x ∈ S ∨ ∃ a ∈ l, x = g a
  | [], S, x => by simp
  | a :: l, S, x => by
    rw [List.foldl_cons, mem_foldl_insG g l, mem_ins]
    simp only [List.mem_cons, exists_eq_or_imp]
    tauto

theorem nodup_foldl_insG {α : Type} (g : α → List Bool) : ∀ (l : List α) (S : List (List Bool)),
    S.Nodup → (l.foldl (fun S a => ins S (g a)) S).Nodup
  | [], _, h => h
  | a :: l, S, h => by
    rw [List.foldl_cons]; exact nodup_foldl_insG g l _ (nodup_ins _ _ h)

theorem mem_foldl_ins (l S : List (List Bool)) (x : List Bool) :
    x ∈ l.foldl ins S ↔ x ∈ S ∨ x ∈ l := by
  have := mem_foldl_insG (fun v => v) l S x
  simp only [exists_eq_right'] at this
  simpa using this

theorem nodup_foldl_ins (l S : List (List Bool)) (h : S.Nodup) : (l.foldl ins S).Nodup :=
  nodup_foldl_insG (fun v => v) l S h

theorem mem_comTodos (B S : List (List Bool)) (a x : List Bool) :
    x ∈ comTodos B S a ↔ x ∈ S ∨ ∃ b ∈ B, x = ou a b := by
  unfold comTodos; exact mem_foldl_insG (fun b => ou a b) B S x

theorem nodup_comTodos (B S : List (List Bool)) (a : List Bool) (h : S.Nodup) :
    (comTodos B S a).Nodup := by
  unfold comTodos; exact nodup_foldl_insG (fun b => ou a b) B S h

theorem mem_foldl_comTodos (B : List (List Bool)) : ∀ (A S : List (List Bool)) (x : List Bool),
    x ∈ A.foldl (comTodos B) S ↔ x ∈ S ∨ ∃ a ∈ A, ∃ b ∈ B, x = ou a b
  | [], S, x => by simp
  | a :: A, S, x => by
    rw [List.foldl_cons, mem_foldl_comTodos B A, mem_comTodos]
    simp only [List.mem_cons, exists_eq_or_imp]
    rw [or_assoc]

theorem nodup_foldl_comTodos (B : List (List Bool)) : ∀ (A S : List (List Bool)),
    S.Nodup → (A.foldl (comTodos B) S).Nodup
  | [], _, h => h
  | a :: A, S, h => by
    rw [List.foldl_cons]; exact nodup_foldl_comTodos B A _ (nodup_comTodos _ _ _ h)

theorem mem_parte : ∀ (S : List (List Bool)) (abc : List (List Bool) × List (List Bool) × List (List Bool))
    (x : List Bool),
    (x ∈ (S.foldl parte abc).1 ↔ x ∈ abc.1 ∨ (true :: false :: x) ∈ S) ∧
    (x ∈ (S.foldl parte abc).2.1 ↔ x ∈ abc.2.1 ∨ (false :: true :: x) ∈ S) ∧
    (x ∈ (S.foldl parte abc).2.2 ↔ x ∈ abc.2.2 ∨ (false :: false :: x) ∈ S)
  | [], abc, x => by simp
  | v :: S, abc, x => by
    rw [List.foldl_cons]
    obtain ⟨h1, h2, h3⟩ := mem_parte S (parte abc v) x
    rw [h1, h2, h3]
    simp only [List.mem_cons]
    match v with
    | true :: false :: t => simp [parte]; tauto
    | false :: true :: t => simp [parte]; tauto
    | false :: false :: t => simp [parte]; tauto
    | [] => simp [parte]
    | [b] => simp [parte]
    | true :: true :: t => simp [parte]

theorem mem_rodada (S : List (List Bool)) (x : List Bool) :
    x ∈ rodada S ↔ (false :: false :: x) ∈ S ∨
      ∃ a b, (true :: false :: a) ∈ S ∧ (false :: true :: b) ∈ S ∧ x = ou a b := by
  unfold rodada
  simp only
  rw [mem_foldl_comTodos, mem_foldl_ins]
  have hp := fun y => mem_parte S ([], [], []) y
  simp only [List.not_mem_nil, false_or] at hp
  constructor
  · rintro ((h | h) | ⟨a, ha, b, hb, rfl⟩)
    · simp at h
    · exact Or.inl ((hp x).2.2.mp h)
    · exact Or.inr ⟨a, b, (hp a).1.mp ha, (hp b).2.1.mp hb, rfl⟩
  · rintro (h | ⟨a, b, ha, hb, rfl⟩)
    · exact Or.inl (Or.inr ((hp x).2.2.mpr h))
    · exact Or.inr ⟨a, (hp a).1.mpr ha, b, (hp b).2.1.mpr hb, rfl⟩

theorem nodup_rodada (S : List (List Bool)) : (rodada S).Nodup := by
  unfold rodada
  exact nodup_foldl_comTodos _ _ _ (nodup_foldl_ins _ _ List.nodup_nil)

theorem nodup_inicial (f : List (List (ℕ × Bool))) : (inicial L f).Nodup := by
  unfold inicial; exact nodup_foldl_insG (vetor L) f [] List.nodup_nil

theorem mem_inicial (f : List (List (ℕ × Bool))) (x : List Bool) :
    x ∈ inicial L f ↔ ∃ C ∈ f, x = vetor L C := by
  unfold inicial; rw [mem_foldl_insG]; simp


/-! ## A rodada é a morte da letra, lida na sombra -/

theorem cabeca (k : ℕ) (hk : k < L) (v : List Bool) (hv : v.length = 2 * (L - k)) :
    ∃ b1 b2 t, v = b1 :: b2 :: t ∧ t.length = 2 * (L - (k + 1)) := by
  match v, hv with
  | b1 :: b2 :: t, hv => exact ⟨b1, b2, t, rfl, by simp at hv; omega⟩
  | [], hv => simp at hv; omega
  | [_], hv => simp at hv; omega

theorem dec_tira (k : ℕ) (hk : k < L) (b1 b2 : Bool) (t : List Bool) :
    dec L (k + 1) t = (dec L k (b1 :: b2 :: t)).filter (fun p => p.1 ≠ ⟨k, hk⟩) := by
  ext p
  rw [Finset.mem_filter, dec_cons k b1 b2 t p, ne_eq, ne_eq, Fin.ext_iff]

theorem dec_sem_letra (k : ℕ) (hk : k < L) (t : List Bool) :
    dec L (k + 1) t = dec L k (false :: false :: t) := by
  rw [dec_tira k hk false false t]
  apply Finset.filter_true_of_mem
  rintro ⟨i, b⟩ hp e
  simp only at e
  subst e
  cases b
  · exact absurd ((dec_topo_f k hk false false t).mp hp) (by simp)
  · exact absurd ((dec_topo_t k hk false false t).mp hp) (by simp)

theorem mem_toFinset_map (g : List Bool → Finset (Fin L × Bool)) (S : List (List Bool))
    (c : Finset (Fin L × Bool)) : c ∈ (S.map g).toFinset ↔ ∃ v ∈ S, g v = c := by
  rw [List.mem_toFinset, List.mem_map]

theorem rodada_dec (k : ℕ) (hk : k < L) (S : List (List Bool)) (hS : ∀ v ∈ S, v.length = 2 * (L - k)) :
    ((rodada S).map (dec L (k + 1))).toFinset = morteS ⟨k, hk⟩ ((S.map (dec L k)).toFinset) := by
  ext c
  rw [mem_toFinset_map]
  unfold morteS
  rw [Finset.mem_union, Finset.mem_filter, Finset.mem_image]
  constructor
  · rintro ⟨x, hx, rfl⟩
    rcases (mem_rodada S x).mp hx with h | ⟨a, b, ha, hb, rfl⟩
    · left
      rw [dec_sem_letra k hk x]
      refine ⟨(mem_toFinset_map _ _ _).mpr ⟨_, h, rfl⟩, ?_⟩
      simp [semLetra, dec_topo_t, dec_topo_f]
    · right
      have la := hS _ ha
      have lb := hS _ hb
      simp only [List.length_cons] at la lb
      refine ⟨(dec L k (true :: false :: a), dec L k (false :: true :: b)), ?_, ?_⟩
      · rw [Finset.mem_product, Finset.mem_filter, Finset.mem_filter]
        refine ⟨⟨(mem_toFinset_map _ _ _).mpr ⟨_, ha, rfl⟩, ?_⟩,
          ⟨(mem_toFinset_map _ _ _).mpr ⟨_, hb, rfl⟩, ?_⟩⟩
        · simp [soAfirma, dec_topo_t, dec_topo_f]
        · simp [soNega, dec_topo_t, dec_topo_f]
      · simp only
        rw [dec_ou (k + 1) a b (by omega), dec_tira k hk true false a, dec_tira k hk false true b,
          Finset.filter_union]
  · rintro (⟨hc, hsem⟩ | ⟨⟨c1, c2⟩, hcd, rfl⟩)
    · obtain ⟨v, hv, rfl⟩ := (mem_toFinset_map _ _ _).mp hc
      obtain ⟨b1, b2, t, rfl, ht⟩ := cabeca k hk v (hS v hv)
      simp only [semLetra, dec_topo_t, dec_topo_f, Bool.and_eq_true, Bool.not_eq_eq_eq_not,
        Bool.not_true, decide_eq_false_iff_not] at hsem
      have e1 : b1 = false := by simpa using hsem.1
      have e2 : b2 = false := by simpa using hsem.2
      subst e1; subst e2
      exact ⟨t, (mem_rodada S t).mpr (Or.inl hv), dec_sem_letra k hk t⟩
    · rw [Finset.mem_product, Finset.mem_filter, Finset.mem_filter] at hcd
      obtain ⟨⟨h1, s1⟩, ⟨h2, s2⟩⟩ := hcd
      obtain ⟨v1, hv1, rfl⟩ := (mem_toFinset_map _ _ _).mp h1
      obtain ⟨v2, hv2, rfl⟩ := (mem_toFinset_map _ _ _).mp h2
      obtain ⟨a1, a2, a, rfl, la⟩ := cabeca k hk v1 (hS v1 hv1)
      obtain ⟨d1, d2, b, rfl, lb⟩ := cabeca k hk v2 (hS v2 hv2)
      simp only at s1 s2
      simp only [soAfirma, dec_topo_t, dec_topo_f, Bool.and_eq_true, decide_eq_true_eq,
        Bool.not_eq_true', decide_eq_false_iff_not] at s1
      simp only [soNega, dec_topo_t, dec_topo_f, Bool.and_eq_true, decide_eq_true_eq,
        Bool.not_eq_true', decide_eq_false_iff_not] at s2
      have e1 : a1 = true := s1.1
      have e2 : a2 = false := by simpa using s1.2
      have e3 : d2 = true := s2.1
      have e4 : d1 = false := by simpa using s2.2
      subst e1; subst e2; subst e3; subst e4
      refine ⟨ou a b, (mem_rodada S _).mpr (Or.inr ⟨a, b, hv1, hv2, rfl⟩), ?_⟩
      simp only
      rw [dec_ou (k + 1) a b (by omega), dec_tira k hk true false a, dec_tira k hk false true b,
        Finset.filter_union]


/-! ## As `L` rodadas são as `L` mortes -/

theorem mortesS_append : ∀ (l : List (Fin L)) (i : Fin L) (S : Finset (Finset (Fin L × Bool))),
    mortesS (l ++ [i]) S = morteS i (mortesS l S)
  | [], _, _ => rfl
  | j :: l, i, S => by
    show mortesS (l ++ [i]) (morteS j S) = morteS i (mortesS l (morteS j S))
    exact mortesS_append l i _

theorem take_finRange (k : ℕ) (hk : k < L) :
    (List.finRange L).take (k + 1) = (List.finRange L).take k ++ [⟨k, hk⟩] := by
  rw [List.take_add_one, List.getElem?_eq_getElem (by simpa using hk)]
  simp

/-- O invariante: depois de `k` rodadas, os vetores têm `2(L − k)` bits e são, sem repetição, a sombra
depois das `k` primeiras mortes. -/
theorem invariante (hL : 0 < L) (f : List (List (ℕ × Bool))) (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < L) :
    ∀ k ≤ L, (∀ v ∈ rodada^[k] (inicial L f), v.length = 2 * (L - k)) ∧
      ((rodada^[k] (inicial L f)).map (dec L k)).toFinset =
        mortesS ((List.finRange L).take k) (sombra (comoCNF L hL f))
  | 0, _ => by
    refine ⟨fun v hv => ?_, ?_⟩
    · obtain ⟨C, _, rfl⟩ := (mem_inicial f v).mp hv
      simp [AMaquinaDasMortesNaFita.vetor_len]
    · ext c
      rw [Function.iterate_zero_apply, mem_toFinset_map, List.take_zero]
      show _ ↔ c ∈ (((f.map (comoC L hL)).map marca).toFinset)
      rw [List.mem_toFinset, List.map_map, List.mem_map]
      constructor
      · rintro ⟨v, hv, rfl⟩
        obtain ⟨C, hC, rfl⟩ := (mem_inicial f v).mp hv
        exact ⟨C, hC, (dec_vetor hL C (hf C hC)).symm⟩
      · rintro ⟨C, hC, rfl⟩
        exact ⟨vetor L C, (mem_inicial f _).mpr ⟨C, hC, rfl⟩, dec_vetor hL C (hf C hC)⟩
  | k + 1, hk => by
    obtain ⟨hl, hF⟩ := invariante hL f hf k (by omega)
    rw [Function.iterate_succ_apply']
    refine ⟨AMaquinaDasMortesNaFita.rodada_len (2 * (L - (k + 1))) _
      (fun v hv => by rw [hl v hv]; omega), ?_⟩
    rw [rodada_dec k (by omega) _ hl, hF, take_finRange k (by omega), mortesS_append]

theorem o_tamanho_e_a_sombra (hL : 0 < L) (f : List (List (ℕ × Bool)))
    (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < L) (k : ℕ) (hk : k ≤ L) :
    (rodada^[k] (inicial L f)).length =
      (mortesS ((List.finRange L).take k) (sombra (comoCNF L hL f))).card := by
  obtain ⟨hl, hF⟩ := invariante hL f hf k hk
  rw [← hF, List.toFinset_card_of_nodup, List.length_map]
  apply List.Nodup.map_on _ (by
    cases k with
    | zero => exact nodup_inicial f
    | succ k => rw [Function.iterate_succ_apply']; exact nodup_rodada _)
  intro a ha b hb e
  exact dec_inj k a b (hl a ha) (hl b hb) e


/-! ## O bit da máquina é o SAT -/

theorem a_formula_volta (hL : 0 < L) (f : List (List (ℕ × Bool))) (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < L) :
    aFormulaNaFita (comoCNF L hL f) = f := by
  unfold aFormulaNaFita comoCNF comoC lit
  rw [List.map_map]
  conv => rhs; rw [← List.map_id f]
  apply List.map_congr_left
  intro C hC
  simp only [Function.comp, List.map_map, id]
  conv => rhs; rw [← List.map_id C]
  apply List.map_congr_left
  intro q hq
  simp [Nat.mod_eq_of_lt (hf C hC q hq)]

theorem sat_sse (hL : 0 < L) (f : List (List (ℕ × Bool))) (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < L) :
    satisfazivel f ↔ SAT (comoCNF L hL f) := by
  have hv := fun y : Fin L → Bool => a_verificacao_na_fita_e_a_da_casa (comoCNF L hL f) y
  simp only [a_formula_volta hL f hf] at hv
  constructor
  · intro h
    obtain ⟨x, hx, hxv⟩ := ODecisorExaustivo.completa f L hf h
    let y : Fin L → Bool := fun i => x[i.val]'(by omega)
    have hy : aAtribuicaoNaFita y = x := by
      unfold aAtribuicaoNaFita
      apply List.ext_getElem (by simp [hx])
      intro i h1 h2
      simp [y]
    have e := hv y
    rw [hy, hxv] at e
    exact ⟨y, (custo_zero_sse_toda_satisfeita _ y).mp (of_decide_eq_true e.symm)⟩
  · rintro ⟨y, hy⟩
    refine ⟨aAtribuicaoNaFita y, ?_⟩
    rw [hv y]
    exact decide_eq_true ((custo_zero_sse_toda_satisfeita _ y).mpr hy)

theorem L_pos (f : List (List (ℕ × Bool))) : 0 < (codificaSoFormula f).length := by
  rw [AMaquinaDasMortesNaFita.sem_formula]; simp

/-- A fórmula da fita como CNF sobre `L` letras, `L` = comprimento da entrada. -/
def cnf (f : List (List (ℕ × Bool))) : CNF (codificaSoFormula f).length :=
  comoCNF (codificaSoFormula f).length (L_pos f) f

/-- ★ **O BIT DA MÁQUINA É O SAT.** Para toda fórmula, o que a máquina das mortes escreve é `decideSAT`. -/
theorem a_ponte (f : List (List (ℕ × Bool))) : algo f = decideSAT f := by
  have hf := (AMaquinaDasMortesNaFita.indices f).1
  obtain ⟨_, hF⟩ := invariante (L_pos f) f hf _ le_rfl
  rw [List.take_of_length_le (by simp)] at hF
  have hd : decideSAT f = true ↔ satisfazivel f := by simp [decideSAT]
  apply Bool.eq_iff_iff.mpr
  rw [hd, sat_sse (L_pos f) f hf, o_algoritmo_decide, ← hF]
  show (rodada^[(codificaSoFormula f).length] (inicial (codificaSoFormula f).length f)).isEmpty = true ↔ _
  rw [List.isEmpty_iff, List.toFinset_eq_empty_iff, List.map_eq_nil_iff]

/-! ## A maior sombra, pela largura induzida -/

theorem a_ultima_cabe (S : List (List Bool)) (hS : S.Nodup) (h : ∀ v ∈ S, v.length = 0) :
    S.length ≤ 1 :=
  match S, hS, h with
  | [], _, _ => by simp
  | [_], _, _ => by simp
  | a :: b :: t, hS, h => by
    have ha := List.eq_nil_of_length_eq_zero (h a (by simp))
    have hb := List.eq_nil_of_length_eq_zero (h b (by simp))
    subst ha; subst hb
    simp at hS

/-- ★ **A MAIOR SOMBRA PELA LARGURA.** Com largura induzida `w` (na ordem das letras), toda rodada da
máquina tem no máximo `L·4^(w+1) + 1` vetores. -/
theorem a_sombra_da_maquina_pela_largura (f : List (List (ℕ × Bool))) (w : ℕ)
    (h : ALarguraInduzida.LarguraInduzida (cnf f) w) :
    ∀ k ≤ (codificaSoFormula f).length,
      (rodada^[k] (inicial (codificaSoFormula f).length f)).length ≤
        (codificaSoFormula f).length * 4 ^ (w + 1) + 1 := by
  intro k hk
  have hf := (AMaquinaDasMortesNaFita.indices f).1
  rcases Nat.lt_or_ge k (codificaSoFormula f).length with hlt | hge
  · rw [o_tamanho_e_a_sombra (L_pos f) f hf k hk, ← as_sombras_comutam]
    have hm := ALarguraEAResolucao.o_limite_pela_largura (ALarguraInduzida.baldes (cnf f)) w
      (ALarguraInduzida.a_largura_dos_baldes (cnf f) w h) _
      (ALarguraInduzida.os_baldes_contem (cnf f) k hlt)
    have hb : (ALarguraInduzida.baldes (cnf f)).length = (codificaSoFormula f).length := by
      simp [ALarguraInduzida.baldes]
    rw [hb] at hm
    exact hm.trans (Nat.le_succ _)
  · have hkL : k = (codificaSoFormula f).length := le_antisymm hk hge
    obtain ⟨hl, _⟩ := invariante (L_pos f) f hf k hk
    have hn : (rodada^[k] (inicial (codificaSoFormula f).length f)).Nodup := by
      cases k with
      | zero => exact nodup_inicial f
      | succ k => rw [Function.iterate_succ_apply']; exact nodup_rodada _
    have := a_ultima_cabe _ hn (fun v hv => by rw [hl v hv, hkL]; simp)
    omega


/-! ## A largura induzida logarítmica está em P, na fita -/

open AMaquinaDasMortesNaFita (mortesTM tempo a_saida_com tempo_mono tempo_poli) in
/-- ★ **COM LARGURA `w`, NA FITA.** A máquina das mortes escreve `decideSAT f` dentro de
`tempo L (L·4^(w+1) + 1)` passos. -/
theorem com_largura_na_fita (f : List (List (ℕ × Bool))) (w : ℕ)
    (h : ALarguraInduzida.LarguraInduzida (cnf f) w) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) (some (codificaSaida (decideSAT f)))
      (tempo (codificaSoFormula f).length ((codificaSoFormula f).length * 4 ^ (w + 1) + 1))) := by
  rw [← a_ponte]
  exact a_saida_com f _ (a_sombra_da_maquina_pela_largura f w h)

def saida_mono {tm : Turing.FinTM2} {l : List (tm.Γ tm.k₀)} {o : Option (List (tm.Γ tm.k₁))}
    {m m' : ℕ} (h : Turing.TM2OutputsInTime tm l o m) (hm : m ≤ m') : Turing.TM2OutputsInTime tm l o m' :=
  { toEvalsTo := h.toEvalsTo, steps_le_m := h.steps_le_m.trans hm }

/-- O relógio com largura logarítmica: `400·(X+1)³·(X·X^(2c) + 2)³`. -/
noncomputable def relogio (c : ℕ) : Polynomial ℕ :=
  400 * (Polynomial.X + 1) ^ 3 * (Polynomial.X * Polynomial.X ^ (2 * c) + 2) ^ 3

theorem relogio_eval (c L : ℕ) : (relogio c).eval L = 400 * (L + 1) ^ 3 * (L * L ^ (2 * c) + 2) ^ 3 := by
  simp [relogio]

open AMaquinaDasMortesNaFita (mortesTM tempo tempo_mono tempo_poli) in
theorem o_relogio_logaritmico (f : List (List (ℕ × Bool))) (w c : ℕ)
    (hlog : 2 ^ (w + 1) ≤ (codificaSoFormula f).length ^ c) :
    tempo (codificaSoFormula f).length ((codificaSoFormula f).length * 4 ^ (w + 1) + 1) ≤
      (relogio c).eval (codificaSoFormula f).length := by
  rw [relogio_eval]
  set L := (codificaSoFormula f).length
  have h4 : 4 ^ (w + 1) ≤ L ^ (2 * c) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, mul_comm 2 (w + 1), pow_mul, mul_comm 2 c,
      pow_mul]
    exact Nat.pow_le_pow_left hlog 2
  have hM : L * 4 ^ (w + 1) + 1 ≤ L * L ^ (2 * c) + 1 := by
    have := Nat.mul_le_mul_left L h4; omega
  calc tempo L (L * 4 ^ (w + 1) + 1) ≤ tempo L (L * L ^ (2 * c) + 1) := tempo_mono hM
    _ ≤ 400 * (L + 1) ^ 3 * (L * L ^ (2 * c) + 1 + 1) ^ 3 := tempo_poli _ _

/-- As fórmulas de largura induzida logarítmica no comprimento da entrada: `2^(w+1) ≤ L^c`. -/
def LarguraLogaritmica (c : ℕ) : Type :=
  { f : List (List (ℕ × Bool)) //
    ∃ w, ALarguraInduzida.LarguraInduzida (cnf f) w ∧ 2 ^ (w + 1) ≤ (codificaSoFormula f).length ^ c }

open AMaquinaDasMortesNaFita (mortesTM) in
/-- ★★ **A LARGURA INDUZIDA LOGARÍTMICA ESTÁ EM P, NA FITA.** Para cada `c`, a máquina das mortes
decide `decideSAT` nas fórmulas de largura induzida `w` com `2^(w+1) ≤ L^c`, no contrato
`Turing.TM2ComputableInPolyTime` do Mathlib, com o relógio polinomial `relogio c`. -/
noncomputable def aLarguraLogaritmicaNaFita (c : ℕ) :
    Turing.TM2ComputableInPolyTime (fun F : LarguraLogaritmica c => codificaSoFormula F.1) codificaSaida
      (fun F : LarguraLogaritmica c => decideSAT F.1) where
  tm := mortesTM
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl Bool
  time := relogio c
  outputsFun := fun F => by
    show Turing.TM2OutputsInTime mortesTM (List.map id (codificaSoFormula F.1))
      (some (List.map id (codificaSaida (decideSAT F.1))))
      ((relogio c).eval (codificaSoFormula F.1).length)
    rw [List.map_id, List.map_id]
    exact saida_mono (Classical.choice (com_largura_na_fita F.1 F.2.choose F.2.choose_spec.1))
      (o_relogio_logaritmico F.1 F.2.choose c F.2.choose_spec.2)

/-- ★★ **ESTÁ EM P.** -/
theorem a_largura_logaritmica_esta_em_P (c : ℕ) :
    Nonempty (Turing.TM2ComputableInPolyTime (fun F : LarguraLogaritmica c => codificaSoFormula F.1)
      codificaSaida (fun F : LarguraLogaritmica c => decideSAT F.1)) :=
  ⟨aLarguraLogaritmicaNaFita c⟩

end TGLExt.AMaquinaDasMortesDecide

#print axioms TGLExt.AMaquinaDasMortesDecide.a_ponte
#print axioms TGLExt.AMaquinaDasMortesDecide.a_sombra_da_maquina_pela_largura
#print axioms TGLExt.AMaquinaDasMortesDecide.a_largura_logaritmica_esta_em_P
