import TGLExt.OFechoDaJanela
import TGLExt.OTerceiroLadoNaoFecha
import Mathlib.Data.Fintype.Pi
/-! Exponentially many prime implicates for the actual opposite-pivot operator.
    The input is satisfiable. The lower bound applies to explicit support
    enumeration, even when implications subsumed by smaller ones are dropped. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Chain418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoComoProjecao TGLExt.OFechoTruncado
open TGLExt.OFechoCompleto TGLExt.OFechoInteiro

abbrev Row := List (ℕ × Bool)
abbrev Formula := List Row
def dim (n : ℕ) := 3*n+1
def x (n i : ℕ) := 3*n-i
def side (n i : ℕ) (s : Bool) := 3*n-(n+1+2*i+s.toNat)
def edge (n i : ℕ) (s : Bool) : Row := [(x n i,false),(side n i s,true),(x n (i+1),true)]
def chain (n : ℕ) : Formula :=
  [(x n 0,true)] :: [(x n n,false)] ::
    (List.range n).flatMap (fun i => [edge n i false,edge n i true])

def stage (n t : ℕ) := sucK (2*dim n) (dim n) t (chain n)

theorem inside {n i : ℕ} (_h : i < n) (s : Bool) : side n i s < dim n := by
  unfold side dim
  omega

theorem x_inside (n j : ℕ) : x n j < dim n := by
  unfold x dim
  omega

theorem disjoint {n i t : ℕ} (hi : i < n) (ht : t ≤ n) (s : Bool) :
    side n i s < x n t := by
  unfold side x
  omega

theorem side_eq {n i j : ℕ} {s t : Bool} (hi : i < n) (hj : j < n) :
    side n i s = side n j t ↔ i = j ∧ s = t := by
  cases s <;> cases t <;> simp [side] <;> omega

theorem rows (n : ℕ) (c : Row) :
    c ∈ chain n ↔ c = [(x n 0,true)] ∨ c = [(x n n,false)] ∨
      ∃ i < n, ∃ s : Bool, c = edge n i s := by
  simp only [chain,List.mem_cons,List.mem_flatMap,List.mem_range,
    List.not_mem_nil,or_false]
  constructor
  · rintro (h|h|⟨i,hi,h|h⟩)
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr ⟨i,hi,false,h⟩)
    · exact Or.inr (Or.inr ⟨i,hi,true,h⟩)
  · rintro (h|h|⟨i,hi,(_|_),h⟩)
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr ⟨i,hi,Or.inl h⟩)
    · exact Or.inr (Or.inr ⟨i,hi,Or.inr h⟩)

theorem bounded (n : ℕ) : ∀ c ∈ chain n, ∀ p ∈ c, p.1 < dim n := by
  intro c hc p hp
  rcases (rows n c).mp hc with rfl|rfl|⟨i,hi,s,rfl⟩
  · rw [List.mem_singleton] at hp
    subst p
    exact x_inside _ _
  · rw [List.mem_singleton] at hp
    subst p
    exact x_inside _ _
  · rw [edge,List.mem_cons,List.mem_cons,List.mem_singleton] at hp
    rcases hp with rfl|rfl|rfl
    · exact x_inside _ _
    · exact inside hi s
    · exact x_inside _ _

theorem original {n t : ℕ} {c : Row} (hc : c ∈ chain n) : c ∈ stage n t := by
  have hh := sucK_cresce (2*dim n) (dim n) (chain n) c 0 t hc
  rwa [Nat.zero_add] at hh

theorem resolve_at {n t i : ℕ} {c d : Row} (hi : i < dim n)
    (hc : c ∈ stage n t) (hd : d ∈ chain n)
    (hp : (i,true) ∈ c) (hm : (i,false) ∈ d)
    (hcl : ∀ p ∈ c, p.1 ≤ i) (hdl : ∀ p ∈ d, p.1 ≤ i) :
    resolvente i c d ∈ stage n (t+1) := by
  have hr := mem_resolventes_intro _ _ i hi c d hc (original hd) hp hm hcl hdl
  have hw := a_largura_dois_n_nao_corta _ _ (bounded n) t _ hr
  exact List.mem_append_right _ (List.mem_filter.mpr ⟨hr,decide_eq_true hw⟩)

theorem remove_iff (i : ℕ) (b : Bool) (c : Row) (p : ℕ × Bool) :
    p ∈ tira i b c ↔ p ∈ c ∧ p ≠ (i,b) := by
  rcases p with ⟨j,s⟩
  cases s <;> cases b <;> simp [tira]

def picks (n t : ℕ) (choice : ℕ → Bool) (p : ℕ × Bool) : Prop :=
  ∃ j < t, p = (side n j (choice j),true)

theorem different {n t : ℕ} {choice : ℕ → Bool} {p : ℕ × Bool}
    (ht : t ≤ n) (h : picks n t choice p) : p ≠ (x n t,true) := by
  obtain ⟨j,hj,rfl⟩ := h
  have he := disjoint (by omega : j < n) ht (choice j)
  intro eq
  have hx : side n j (choice j) = x n t := congrArg Prod.fst eq
  omega

theorem path_max {n t : ℕ} {choice : ℕ → Bool} {c : Row} (ht : t ≤ n)
    (h : ∀ p, p ∈ c ↔ p = (x n t,true) ∨ picks n t choice p) :
    ∀ p ∈ c, p.1 ≤ x n t := by
  intro p hp
  rcases (h p).mp hp with rfl|⟨j,hj,rfl⟩
  · exact Nat.le_refl _
  · exact Nat.le_of_lt (disjoint (by omega : j < n) ht (choice j))

theorem edge_max {n t : ℕ} (ht : t < n) (s : Bool) :
    ∀ p ∈ edge n t s, p.1 ≤ x n t := by
  intro p hp
  rw [edge,List.mem_cons,List.mem_cons,List.mem_singleton] at hp
  rcases hp with rfl|rfl|rfl
  · exact Nat.le_refl _
  · exact Nat.le_of_lt (disjoint ht (Nat.le_of_lt ht) s)
  · change x n (t+1) ≤ x n t
    unfold x
    omega

theorem path (n : ℕ) (choice : ℕ → Bool) (t : ℕ) (ht : t ≤ n) :
    ∃ c ∈ stage n t, ∀ p, p ∈ c ↔ p = (x n t,true) ∨ picks n t choice p := by
  induction t with
  | zero =>
    exact ⟨[(x n 0,true)], by simp [stage,sucK,chain], by simp [picks]⟩
  | succ t ih =>
    obtain ⟨c,hc,eq⟩ := ih (by omega)
    have edgeIn : edge n t (choice t) ∈ chain n :=
      (rows _ _).mpr (Or.inr (Or.inr ⟨t,ht,choice t,rfl⟩))
    have hp := (eq (x n t,true)).mpr (Or.inl rfl)
    have hi := x_inside n t
    refine ⟨_,resolve_at hi hc edgeIn hp List.mem_cons_self
      (path_max (n:=n) (t:=t) (by omega) eq) (edge_max ht _),?_⟩
    intro p
    rw [resolvente,List.mem_dedup,List.mem_append,remove_iff,eq]
    have clean : tira (x n t) false (edge n t (choice t)) = [(side n t (choice t),true),(x n (t+1),true)] :=
      by simp [tira,edge]
    rw [clean,List.mem_cons,List.mem_singleton]
    constructor
    · rintro (⟨rfl|h,hn⟩|h|h)
      · contradiction
      · obtain ⟨j,hj,e⟩ := h
        exact Or.inr ⟨j,by omega,e⟩
      · exact Or.inr ⟨t,by omega,h⟩
      · exact Or.inl h
    · rintro (h|⟨j,hj,h⟩)
      · exact Or.inr (Or.inr h)
      · by_cases e : j = t
        · subst j; exact Or.inr (Or.inl h)
        · have a : picks n t choice p := ⟨j,by omega,h⟩
          exact Or.inl ⟨Or.inr a,different (by omega) a⟩

def selects (n : ℕ) (choice : ℕ → Bool) (c : Row) : Prop :=
  ∀ p, p ∈ c ↔ picks n n choice p

theorem final_row (n : ℕ) (choice : ℕ → Bool) :
    ∃ c ∈ stage n (n+1), selects n choice c := by
  obtain ⟨c,hc,eq⟩ := path n choice n le_rfl
  have hi := x_inside n n
  have hneg : [(x n n,false)] ∈ chain n := by simp [chain]
  refine ⟨_,resolve_at hi hc hneg ((eq _).mpr (Or.inl rfl)) List.mem_cons_self
    (path_max (n:=n) (t:=n) le_rfl eq) (by intro p hp; rw [List.mem_singleton] at hp; subst p; exact Nat.le_refl _),?_⟩
  intro p
  rw [resolvente,List.mem_dedup,List.mem_append,remove_iff,eq]
  have clean : tira (x n n) false [(x n n,false)] = [] := by simp [tira]
  rw [clean]
  constructor
  · rintro (⟨h|h,hn⟩|hf)
    · contradiction
    · exact h
    · contradiction
  · intro h
    exact Or.inl ⟨Or.inr h,different le_rfl h⟩

def implicate (n : ℕ) (c : Row) : Prop :=
  ∀ w, verificaNaFita (chain n) w = true → cumpre w c = true

theorem valid {n t : ℕ} {c : Row} (hc : c ∈ stage n t) : implicate n c := by
  intro w hw
  have he : verificaNaFita (stage n t) w = true := by
    clear hc
    induction t with
    | zero => exact hw
    | succ j ih => exact (o_passo_guarda_as_leituras _ _ _ _).mpr ih
  exact (ver_sse _ _).mp he c hc

def bit (n k i : ℕ) : Bool :=
  decide (x n k ≤ i ∨ i = side n k false ∨ i = side n k true)

def witness (n k : ℕ) : List Bool := List.ofFn fun i : Fin (dim n) => bit n k i.val

theorem read_at {n k i : ℕ} (hi : i < dim n) :
    (witness n k)[i]? = some (bit n k i) := by
  unfold witness
  rw [List.getElem?_eq_getElem (by simpa using hi)]
  simp

theorem cut_model {n k : ℕ} (hk : k < n) :
    verificaNaFita (chain n) (witness n k) = true := by
  have low (i : ℕ) (hi : i ≤ k) : bit n k (x n i) = true := by
    unfold bit
    apply decide_eq_true
    left
    unfold x
    omega
  have high (i : ℕ) (hi : k < i) (hu : i ≤ n) : bit n k (x n i) = false := by
    have h1 := disjoint hk hu false
    have h2 := disjoint hk hu true
    unfold bit
    apply decide_eq_false
    unfold x at *
    omega
  apply (ver_sse _ _).mpr
  intro c hc
  rcases (rows n c).mp hc with rfl|rfl|⟨i,hi,s,rfl⟩
  · apply cumpre_de_letra _ _ (x n 0,true) List.mem_cons_self
    rw [read_at (x_inside n 0),low _ (Nat.zero_le _)]
  · apply cumpre_de_letra _ _ (x n n,false) List.mem_cons_self
    rw [read_at (x_inside n n),high _ hk le_rfl]
  · by_cases he : i < k
    · apply cumpre_de_letra _ _ (x n (i+1),true) (by simp [edge])
      rw [read_at (x_inside n (i+1)),low _ he]
    · by_cases e : i = k
      · subst i
        apply cumpre_de_letra _ _ (side n k s,true) (by simp [edge])
        rw [read_at (inside hk s)]
        cases s <;> simp [bit]
      · apply cumpre_de_letra _ _ (x n i,false) List.mem_cons_self
        rw [read_at (x_inside n i),high _ (by omega) (by omega)]

theorem prime_minimal {n : ℕ} {choice : ℕ → Bool} {c d : Row}
    (hc : selects n choice c) (sub : d ⊆ c) (hd : implicate n d) : c ⊆ d := by
  intro p hp
  obtain ⟨k,hk,rfl⟩ := (hc p).mp hp
  have hh := hd _ (cut_model hk)
  obtain ⟨q,hq,hw⟩ := List.any_eq_true.mp hh
  obtain ⟨j,hj,rfl⟩ := (hc q).mp (sub hq)
  have e := beq_iff_eq.mp hw
  change (witness n k)[side n j (choice j)]? = some true at e
  rw [read_at (inside hj (choice j))] at e
  have hz := disjoint hj (Nat.le_of_lt hk) (choice j)
  simp only [Option.some.injEq,bit,decide_eq_true_eq,side_eq hj hk] at e
  have eq : j = k := by rcases e with a|a|a <;> omega
  subst j
  exact hq

theorem input_sat {n : ℕ} (hn : 0 < n) : satisfazivel (chain n) :=
  ⟨witness n 0,cut_model hn⟩

theorem all_positive {n : ℕ} {choice : ℕ → Bool} {c : Row}
    (h : selects n choice c) (p : ℕ × Bool) (hp : p ∈ c) : p.2 = true := by
  obtain ⟨j,_,rfl⟩ := (h p).mp hp
  rfl

theorem distinguish {n : ℕ} {choice y : ℕ → Bool} {c : Row}
    (hx : selects n choice c) (hy : selects n y c) {j : ℕ} (hj : j < n) :
    choice j = y j := by
  have hp := (hx _).mpr (show picks n n choice (side n j (choice j),true) from ⟨j,hj,rfl⟩)
  obtain ⟨i,hi,e⟩ := (hy _).mp hp
  obtain ⟨rfl,he⟩ := (side_eq hj (show i < n by assumption)).mp (congrArg Prod.fst e)
  exact he

def extend {n : ℕ} (u : Fin n → Bool) (j : ℕ) :=
  if h : j < n then u ⟨j,h⟩ else false

def prime (n : ℕ) (c : Row) : Prop :=
  implicate n c ∧ (∀ p ∈ c, p.2 = true) ∧
    (∀ d : Row, d ⊆ c → implicate n d → c ⊆ d)

theorem exponential {n : ℕ} {book : Formula}
    (h : ∀ c ∈ stage n (n+1), ∃ d ∈ book, d ⊆ c ∧ implicate n d) :
    ∃ key : (Fin n → Bool) → ↥book.toFinset,
      Function.Injective key ∧ (∀ u, prime n (key u).val) ∧
      2^n ≤ book.toFinset.card := by
  classical
  have ex : ∀ u : Fin n → Bool, ∃ d : ↥book.toFinset,
      selects n (extend u) d.val ∧ implicate n d.val := by
    intro u
    obtain ⟨c,hc,eq⟩ := final_row n (extend u)
    obtain ⟨d,hd,hs,hi⟩ := h c hc
    have hr := prime_minimal eq hs hi
    refine ⟨⟨d,List.mem_toFinset.mpr hd⟩,?_,hi⟩
    intro p
    exact ⟨fun hm => (eq p).mp (hs hm),fun hq => hr ((eq p).mpr hq)⟩
  let key := fun u => Classical.choose (ex u)
  have hk (u : Fin n → Bool) :
      selects n (extend u) (key u).val ∧ implicate n (key u).val :=
    Classical.choose_spec (ex u)
  have inj : Function.Injective key := by
    intro u v e
    funext j
    have h1 := (hk u).1
    rw [e] at h1
    have hv := distinguish h1 (hk v).1 j.isLt
    simpa [extend,j.isLt] using hv
  refine ⟨key,inj,?_,?_⟩
  · intro u
    exact ⟨(hk u).2,all_positive (hk u).1,fun _ hs hi => prime_minimal (hk u).1 hs hi⟩
  · have hh := Fintype.card_le_of_injective key inj
    rw [Fintype.card_coe book.toFinset,Fintype.card_fun,Fintype.card_bool,Fintype.card_fin] at hh
    exact hh

theorem actual_round (n : ℕ) : 2^n ≤ (stage n (n+1)).toFinset.card := by
  obtain ⟨_,_,_,h⟩ := exponential (n:=n) (book:=stage n (n+1))
    (fun c hc => ⟨c,hc,fun _ e => e,valid hc⟩)
  exact h

end Chain418

#print axioms Chain418.inside
#print axioms Chain418.x_inside
#print axioms Chain418.disjoint
#print axioms Chain418.side_eq
#print axioms Chain418.rows
#print axioms Chain418.bounded
#print axioms Chain418.original
#print axioms Chain418.resolve_at
#print axioms Chain418.remove_iff
#print axioms Chain418.different
#print axioms Chain418.path_max
#print axioms Chain418.edge_max
#print axioms Chain418.path
#print axioms Chain418.final_row
#print axioms Chain418.valid
#print axioms Chain418.read_at
#print axioms Chain418.cut_model
#print axioms Chain418.prime_minimal
#print axioms Chain418.input_sat
#print axioms Chain418.all_positive
#print axioms Chain418.distinguish
#print axioms Chain418.exponential
#print axioms Chain418.actual_round
