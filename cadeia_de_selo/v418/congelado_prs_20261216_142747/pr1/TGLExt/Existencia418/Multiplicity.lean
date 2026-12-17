import TGLExt.OFechoDaJanela
import TGLExt.OTerceiroLadoNaoFecha

/-! A support bound is not a bound on the length of the list.
    Here the two input clauses are distinct, binary and non-tautological. -/
set_option autoImplicit false
set_option maxHeartbeats 2500000
set_option maxRecDepth 4096
namespace Maximum418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OPrazoDoFecho TGLExt.ODoisLadosEmPrazo
abbrev Row := List (ℕ × Bool)
abbrev Formula := List Row

def pair : Formula := [[(1,true),(0,false)],[(1,false),(0,true)]]
def seed : Row := [(0,false),(0,true)]

theorem self_row : resolvente 0 seed seed = seed := by decide

def copies : Formula → ℕ
  | [] => 0
  | c::f => if c = seed then copies f + 1 else copies f

theorem copies_le (f : Formula) : copies f ≤ f.length := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [copies,List.length_cons]
    split <;> omega

theorem copies_add (a b : Formula) : copies (a++b) = copies a + copies b := by
  induction a with
  | nil => simp [copies]
  | cons c a ih =>
    rw [List.cons_append,copies,copies,ih]
    split <;> omega

theorem copies_keep (p : Row → Bool) (hp : p seed = true) (a : Formula) :
    copies (a.filter p) = copies a := by
  induction a with
  | nil => rfl
  | cons c a ih =>
    by_cases e : c = seed
    · subst c; simp [copies,hp,ih]
    · cases he : p c <;> simp [copies,he,e,ih]

theorem inner (b : Formula) : copies b ≤ copies (b.map (resolvente 0 seed)) := by
  induction b with
  | nil => exact Nat.le_refl _
  | cons c b ih =>
    by_cases e : c = seed
    · subst c
      simp only [List.map_cons,self_row,copies,if_true]
      omega
    · rw [List.map_cons,copies,copies,if_neg e]
      split <;> omega

theorem outer (a b : Formula) :
    copies a * copies b ≤ copies (a.flatMap (fun c => b.map (resolvente 0 c))) := by
  induction a with
  | nil => simp [copies]
  | cons c a ih =>
    rw [List.flatMap_cons,copies_add,copies]
    by_cases e : c = seed
    · subst c
      rw [if_pos rfl,Nat.add_mul,one_mul,add_comm]
      exact Nat.add_le_add (inner b) ih
    · rw [if_neg e]
      exact ih.trans (Nat.le_add_left _ _)

theorem axis (f : Formula) :
    copies f * copies f ≤ copies (resolventes 2 f) := by
  let a := f.filter fun c => decide ((0,true) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)
  let b := f.filter fun c => decide ((0,false) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)
  have h := outer a b
  have ha : copies a = copies f := copies_keep (fun c => decide ((0,true) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)) (by decide) f
  have hb : copies b = copies f := copies_keep (fun c => decide ((0,false) ∈ c ∧ ∀ p ∈ c, p.1 ≤ 0)) (by decide) f
  rw [ha,hb] at h
  unfold resolventes
  rw [show List.range 2 = [0,1] by rfl,List.flatMap_cons,copies_add]
  exact h.trans (Nat.le_add_right _ _)

theorem growth (f : Formula) :
    copies f + copies f * copies f ≤ copies (passoK 2 2 f) := by
  rw [passoK,copies_add,copies_keep (fun c => decide (c.length ≤ 2)) (by decide)]
  exact Nat.add_le_add (Nat.le_refl _) (axis f)

theorem positive_input : satisfazivel pair :=
  ⟨[false,false],by decide⟩

theorem raw_multiplicity (t : ℕ) :
    2^(2^t) ≤ copies (sucK 2 2 (t+2) pair) := by
  induction t with
  | zero => decide
  | succ t ih =>
    change 2^(2^(t+1)) ≤ copies (passoK 2 2 (sucK 2 2 (t+2) pair))
    rw [pow_succ,Nat.mul_two,pow_add]
    exact (Nat.mul_le_mul ih ih).trans ((Nat.le_add_left _ _).trans (growth _))

theorem raw_length (t : ℕ) :
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  (raw_multiplicity t).trans (copies_le _)

theorem two_indices : ∀ c ∈ pair, ∀ p ∈ c, p.1 < 2 := by
  simp [pair] <;> grind

theorem first_stable : est 2 2 pair 1 := by
  have h : (sucK 2 2 2 pair).all (fun c => (sucK 2 2 1 pair).contains c) = true := by decide
  intro c hc
  exact List.contains_iff_mem.mp (List.all_eq_true.mp h c hc)

theorem three_only (t : ℕ) :
    (sucK 2 2 (1+t) pair).toFinset.card ≤ 3 := by
  have h : (sucK 2 2 (1+t) pair).toFinset ⊆ (sucK 2 2 1 pair).toFinset := by
    intro c hc
    exact List.mem_toFinset.mpr (parado_fica _ _ _ _ first_stable c t (List.mem_toFinset.mp hc))
  exact (Finset.card_le_card h).trans
    ((List.toFinset_card_le _).trans (by decide))

theorem support_and_list (t : ℕ) :
    (sucK 2 2 (t+2) pair).toFinset.card ≤ 3 ∧
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  ⟨by rw [show t+2 = 1+(t+1) by omega]; exact three_only (t+1), raw_length t⟩

theorem at_deadline :
    (∃ j, j ≤ prazo 2 2 pair ∧ est 2 2 pair j) ∧
    2^(2^26) ≤ (sucK 2 2 (prazo 2 2 pair) pair).length :=
  ⟨a_sucessao_do_fecho_para 2 2 pair two_indices, raw_length 26⟩

/-- Deduplicate entire rows before issuing the next round. -/
def uniqueRun (k n : ℕ) (f : Formula) : ℕ → Formula
  | 0 => f.dedup
  | t+1 => (passoK k n (uniqueRun k n f t)).dedup

theorem same_rows (k n : ℕ) (f : Formula) (t : ℕ) (c : Row) :
    c ∈ uniqueRun k n f t ↔ c ∈ sucK k n t f := by
  induction t generalizing c with
  | zero => exact List.mem_dedup
  | succ t ih =>
    rw [uniqueRun,List.mem_dedup,sucK]
    exact ⟨passoK_sub _ _ _ _ (fun x => (ih x).mp) c,
      passoK_sub _ _ _ _ (fun x => (ih x).mpr) c⟩

theorem unique_bound (k n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (t : ℕ) :
    (uniqueRun k n f t).length ≤ f.length + (2*n+1)^k := by
  have nd : (uniqueRun k n f t).Nodup := by
    cases t <;> rw [uniqueRun] <;> exact List.nodup_dedup _
  have e : (uniqueRun k n f t).toFinset = (sucK k n t f).toFinset := by
    ext c
    simp only [List.mem_toFinset,same_rows]
  rw [← List.toFinset_card_of_nodup nd,e]
  exact o_tamanho_do_fecho k n f lim t

theorem unique_binary (n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n)
    (hw : ∀ c ∈ f, c.length ≤ 2) :
    [] ∈ uniqueRun 2 n f (prazo 2 n f) ↔ ¬ satisfazivel f :=
  (same_rows _ _ _ _ _).trans (o_triangulo_aberto_em_prazo_contado n f lim hw)

theorem flat_bound {α β : Type} (a : List α) (g : α → List β) (m : ℕ)
    (h : ∀ x, (g x).length ≤ m) : (a.flatMap g).length ≤ a.length * m := by
  induction a with
  | nil => simp
  | cons x a ih =>
    rw [List.flatMap_cons,List.length_append,List.length_cons,Nat.add_mul,one_mul,add_comm]
    exact Nat.add_le_add ih (h x)

theorem pairs_bound (n : ℕ) (f : Formula) :
    (resolventes n f).length ≤ n * (f.length * f.length) := by
  unfold resolventes
  apply le_trans (flat_bound _ _ (f.length*f.length) ?_)
  · rw [List.length_range]
  · intro i
    apply le_trans (flat_bound _ _ f.length ?_)
    · exact Nat.mul_le_mul_right _ (List.length_filter_le _ _)
    · intro c
      rw [List.length_map]
      exact List.length_filter_le _ _

theorem one_round_bound (k n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (t : ℕ) :
    let q := f.length + (2*n+1)^k
    (resolventes n (uniqueRun k n f t)).length ≤ n * (q*q) := by
  have h := unique_bound k n f lim t
  exact (pairs_bound n _).trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))

/-! The maximum pivot gives an alphabet of 2w letters at that pivot.
    This is a bound on generated clauses. Original clauses may have duplicates. -/
open TGLExt.OFechoDaJanela TGLExt.OFechoCompleto TGLExt.OFechoInteiro

def alphabet (w i : ℕ) : Row :=
  (lits w).map fun p => (i + 1 + p.1 - w, p.2)

theorem alphabet_length (w i : ℕ) : (alphabet w i).length = 2*w := by
  rw [alphabet,List.length_map,lits_length]

theorem alphabet_mem {i w : ℕ} {p : ℕ × Bool} (a : p.1 ≤ i) (b : i < p.1+w) :
    p ∈ alphabet w i := by
  refine List.mem_map.mpr ⟨(p.1+w-(i+1),p.2),mem_lits _ _ _ (by omega),?_⟩
  exact Prod.ext (show i+1+(p.1+w-(i+1))-w = p.1 by omega) rfl

theorem resolution_scope (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c)
    (t : ℕ) (e : Row) (he : e ∈ resolventes n (sucK k n t f)) :
    ∃ i < n, e ⊆ alphabet w i ∧ e.length ≤ 2*w := by
  obtain ⟨i,hi,c,hc,hci,hcl,d,hd,hdi,hdl,rfl⟩ :=
    mem_res_n n (sucK k n t f) e he
  have hw := janela_na_sucessao w k n f hj t
  have sub : resolvente i c d ⊆ alphabet w i := by
    intro p hp
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with h|h
    · have hpc := (mem_tira i true c p h).1
      exact alphabet_mem (hcl p hpc) (hw c hc p hpc (i,true) hci)
    · have hpd := (mem_tira i false d p h).1
      exact alphabet_mem (hdl p hpd) (hw d hd p hpd (i,false) hdi)
  refine ⟨i,hi,sub,?_⟩
  have nd : (resolvente i c d).Nodup := List.nodup_dedup _
  exact (nd.subperm sub).length_le.trans (alphabet_length w i).le

theorem tight_width (w n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) :
    ∀ t : ℕ, ∀ e ∈ resolventes n (sucK (2*w) n t f), e.length ≤ 2*w := by
  intro t e he
  obtain ⟨_,_,_,h⟩ := resolution_scope w (2*w) n f hj t e he
  exact h

def catalog (w n : ℕ) (f : Formula) : Formula :=
  f ++ (List.range n).flatMap (fun i => listas (alphabet w i) (2*w))

def cap (w n : ℕ) (f : Formula) := f.length + n*(2*w+1)^(2*w)

theorem catalog_length (w n : ℕ) (f : Formula) : (catalog w n f).length ≤ cap w n f := by
  rw [catalog,List.length_append,cap]
  apply Nat.add_le_add (Nat.le_refl _)
  apply le_trans (flat_bound _ _ ((2*w+1)^(2*w)) ?_)
  · simp
  · intro i
    simpa only [alphabet_length] using listas_length (alphabet w i) (2*w)

theorem in_catalog (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) (t : ℕ) :
    sucK k n t f ⊆ catalog w n f := by
  induction t with
  | zero => exact fun _ hc => List.mem_append_left _ hc
  | succ t ih =>
    intro e he
    rw [sucK,passoK,List.mem_append] at he
    rcases he with h|h
    · exact ih h
    obtain ⟨i,hi,sub,hl⟩ := resolution_scope w k n f hj t e (List.mem_filter.mp h).1
    exact List.mem_append_right _ (List.mem_flatMap.mpr ⟨i,List.mem_range.mpr hi,
      mem_listas _ _ _ hl (fun _ hm => sub hm)⟩)

theorem support_bound (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) (t : ℕ) :
    (sucK k n t f).toFinset.card ≤ cap w n f := by
  have hs : (sucK k n t f).toFinset ⊆ (catalog w n f).toFinset := by
    intro c hc
    exact List.mem_toFinset.mpr (in_catalog w k n f hj t (List.mem_toFinset.mp hc))
  exact (Finset.card_le_card hs).trans ((List.toFinset_card_le _).trans (catalog_length w n f))

theorem window_round (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) (t : ℕ) :
    (uniqueRun k n f t).length ≤ cap w n f ∧
    (resolventes n (uniqueRun k n f t)).length ≤ n*(cap w n f * cap w n f) := by
  have he : (uniqueRun k n f t).toFinset = (sucK k n t f).toFinset := by
    ext c
    simp only [List.mem_toFinset,same_rows]
  have nd : (uniqueRun k n f t).Nodup := by
    cases t <;> rw [uniqueRun] <;> exact List.nodup_dedup _
  have h : (uniqueRun k n f t).length ≤ cap w n f := by
    rw [← List.toFinset_card_of_nodup nd,he]
    exact support_bound w k n f hj t
  exact ⟨h,(pairs_bound _ _).trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))⟩

theorem early_stability (w k n : ℕ) (f : Formula) (hj : ∀ c ∈ f, janelaC w c) :
    ∃ j, j ≤ cap w n f + 1 ∧ est k n f j := by
  rcases TGLExt.OPrazoDoFecho.para_ou_cresce k n f (cap w n f+1) with h|h
  · exact h
  · have hb := support_bound w k n f hj (cap w n f+1)
    omega

theorem window_decision (w n : ℕ) (f : Formula)
    (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (hj : ∀ c ∈ f, janelaC w c) :
    [] ∈ uniqueRun (2*w) n f (cap w n f + 1) ↔ ¬ satisfazivel f := by
  rw [same_rows]
  constructor
  · exact o_fecho_truncado_e_correto _ _ _ _
  · intro hns
    obtain ⟨t,ht⟩ := o_fecho_e_completo_onde_nao_corta _ n f lim (tight_width w n f hj) hns
    obtain ⟨j,hj',he⟩ := early_stability w (2*w) n f hj
    have hs : ([] : Row) ∈ sucK (2*w) n j f := by
      by_cases htj : t ≤ j
      · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le htj
        rw [hd]
        exact sucK_cresce _ n f [] t d ht
      · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt (Nat.lt_of_not_le htj))
        rw [hd] at ht
        exact parado_fica _ n f j he [] d ht
    obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le hj'
    rw [hd]
    exact sucK_cresce _ n f [] j d hs

end Maximum418

#print axioms Maximum418.self_row
#print axioms Maximum418.copies_le
#print axioms Maximum418.copies_add
#print axioms Maximum418.copies_keep
#print axioms Maximum418.inner
#print axioms Maximum418.outer
#print axioms Maximum418.axis
#print axioms Maximum418.growth
#print axioms Maximum418.positive_input
#print axioms Maximum418.raw_multiplicity
#print axioms Maximum418.raw_length
#print axioms Maximum418.two_indices
#print axioms Maximum418.first_stable
#print axioms Maximum418.three_only
#print axioms Maximum418.support_and_list
#print axioms Maximum418.at_deadline
#print axioms Maximum418.same_rows
#print axioms Maximum418.unique_bound
#print axioms Maximum418.unique_binary
#print axioms Maximum418.flat_bound
#print axioms Maximum418.pairs_bound
#print axioms Maximum418.one_round_bound
#print axioms Maximum418.alphabet_length
#print axioms Maximum418.alphabet_mem
#print axioms Maximum418.resolution_scope
#print axioms Maximum418.tight_width
#print axioms Maximum418.catalog_length
#print axioms Maximum418.in_catalog
#print axioms Maximum418.support_bound
#print axioms Maximum418.window_round
#print axioms Maximum418.early_stability
#print axioms Maximum418.window_decision
