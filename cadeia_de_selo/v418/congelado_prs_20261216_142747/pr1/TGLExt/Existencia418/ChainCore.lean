import Std
/-! Standalone counterpart of the PR rule, with last-occurrence deduplication.
    No imports from mathlib; the indexing set is the Boolean n-cube. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace ChainCore418
abbrev Row := List (Nat × Bool)
abbrev Formula := List Row
local notation "Cl" => Row
local notation "Fm" => Formula
def trim : Row → Row
 | [] => []
 | p :: t => if p ∈ t then trim t else p :: trim t

theorem trim_len (c : Row) : (trim c).length ≤ c.length := by
  induction c with
  | nil => simp [trim]
  | cons p t ih =>
    rw [trim]
    split <;> simp only [List.length_cons] <;> omega

theorem trim_mem {p : Nat × Bool} {c : Row} : p ∈ trim c ↔ p ∈ c := by
  induction c with
  | nil => simp [trim]
  | cons a t ih =>
    rw [trim]
    split
    · next h =>
      rw [ih,List.mem_cons]
      exact ⟨Or.inr,fun e => e.elim (fun e => e.symm ▸ h) id⟩
    · simp only [List.mem_cons,ih]

def cumpre (w : List Bool) (c : Row) : Bool :=
  c.any fun p => (w[p.1]? == some p.2)
def verificaNaFita (f : Formula) (w : List Bool) : Bool := f.all (cumpre w)
def satisfazivel (f : Formula) : Prop := ∃ w, verificaNaFita f w = true

def tira (i : Nat) (b : Bool) (C : Cl) : Cl := C.filter fun p => !(p.1 == i && p.2 == b)

/-- O resolvente de `C` e `D` na letra `i`, sem letra repetida. -/
def resolvente (i : Nat) (C D : Cl) : Cl := trim (tira i true C ++ tira i false D)

/-- ★ O resolvente é consequência. -/
theorem o_resolvente_e_consequencia (w : List Bool) (i : Nat) (C D : Cl)
    (hC : cumpre w C = true) (hD : cumpre w D = true) :
    cumpre w (resolvente i C D) = true := by
  obtain ⟨p, hp, hpw⟩ := List.any_eq_true.mp hC
  obtain ⟨q, hq, hqw⟩ := List.any_eq_true.mp hD
  have hpw' : w[p.1]? = some p.2 := beq_iff_eq.mp hpw
  have hqw' : w[q.1]? = some q.2 := beq_iff_eq.mp hqw
  by_cases h1 : (p.1 == i && p.2 == true) = true
  · by_cases h2 : (q.1 == i && q.2 == false) = true
    · exfalso
      have a1 := Bool.and_eq_true_iff.mp h1
      have a2 := Bool.and_eq_true_iff.mp h2
      have e1 : p.1 = i := beq_iff_eq.mp a1.1
      have e2 : p.2 = true := beq_iff_eq.mp a1.2
      have e3 : q.1 = i := beq_iff_eq.mp a2.1
      have e4 : q.2 = false := beq_iff_eq.mp a2.2
      rw [e1, e2] at hpw'
      rw [e3, e4, hpw'] at hqw'
      simp at hqw'
    · have hm : q ∈ tira i false D := by
        apply List.mem_filter.mpr
        refine ⟨hq, ?_⟩
        show (!(q.1 == i && q.2 == false)) = true
        rw [eq_false_of_ne_true h2]
        rfl
      have hr : q ∈ resolvente i C D :=
        trim_mem.mpr (List.mem_append_right _ hm)
      exact List.any_eq_true.mpr ⟨q, hr, hqw⟩
  · have hm : p ∈ tira i true C := by
      apply List.mem_filter.mpr
      refine ⟨hp, ?_⟩
      show (!(p.1 == i && p.2 == true)) = true
      rw [eq_false_of_ne_true h1]
      rfl
    have hr : p ∈ resolvente i C D :=
      trim_mem.mpr (List.mem_append_left _ hm)
    exact List.any_eq_true.mpr ⟨p, hr, hpw⟩

theorem a_largura_do_resolvente (i : Nat) (C D : Cl) :
    (resolvente i C D).length ≤ C.length + D.length := by
  have h1 : (tira i true C).length ≤ C.length := List.length_filter_le _ C
  have h2 : (tira i false D).length ≤ D.length := List.length_filter_le _ D
  have h3 : (resolvente i C D).length ≤ (tira i true C ++ tira i false D).length :=
    trim_len _
  rw [List.length_append] at h3
  omega

/-- Todos os resolventes, nas letras de `0` a `n − 1`: a seta só se faz entre uma cláusula
que traz a letra `i` afirmada e outra que a traz negada, e só quando `i` é o último posto
das duas (a sucessão segue a ordem dos postos). -/
def resolventes (n : Nat) (f : Fm) : Fm :=
  (List.range n).flatMap fun i =>
    (f.filter fun C => decide ((i, true) ∈ C ∧ ∀ p ∈ C, p.1 ≤ i)).flatMap fun C =>
      (f.filter fun D => decide ((i, false) ∈ D ∧ ∀ p ∈ D, p.1 ≤ i)).map fun D =>
        resolvente i C D

/-- Uma sucessão do fecho truncado em largura `k`. -/
def passoK (k n : Nat) (f : Fm) : Fm :=
  f ++ (resolventes n f).filter fun C => decide (C.length ≤ k)

theorem ver_sse (f : Fm) (w : List Bool) :
    verificaNaFita f w = true ↔ ∀ C ∈ f, cumpre w C = true :=
  ⟨fun h C hC => List.all_eq_true.mp h C hC, fun h => List.all_eq_true.mpr h⟩

theorem mem_resolventes (n : Nat) (f : Fm) (E : Cl) (h : E ∈ resolventes n f) :
    ∃ i C D, C ∈ f ∧ D ∈ f ∧ E = resolvente i C D := by
  obtain ⟨i, _, hi⟩ := List.mem_flatMap.mp h
  obtain ⟨C, hC, hC2⟩ := List.mem_flatMap.mp hi
  obtain ⟨D, hD, hE⟩ := List.mem_map.mp hC2
  exact ⟨i, C, D, (List.mem_filter.mp hC).1, (List.mem_filter.mp hD).1, hE.symm⟩

/-- Uma sucessão não ganha nem perde leitura. -/
theorem o_passo_guarda_as_leituras (k n : Nat) (f : Fm) (w : List Bool) :
    verificaNaFita (passoK k n f) w = true ↔ verificaNaFita f w = true := by
  rw [ver_sse, ver_sse]
  constructor
  · intro h C hC
    have hm : C ∈ passoK k n f := List.mem_append_left _ hC
    exact h C hm
  · intro h E hE
    have hE' : E ∈ f ++ (resolventes n f).filter fun C => decide (C.length ≤ k) := hE
    rcases List.mem_append.mp hE' with h1 | h1
    · exact h E h1
    · obtain ⟨i, C, D, hC, hD, e⟩ := mem_resolventes n f E (List.mem_filter.mp h1).1
      rw [e]
      exact o_resolvente_e_consequencia w i C D (h C hC) (h D hD)

def sucK (k n : Nat) : Nat → Fm → Fm
  | 0, f => f
  | t + 1, f => passoK k n (sucK k n t f)

theorem cumpre_de_letra (w : List Bool) (C : Cl) (p : Nat × Bool) (hp : p ∈ C)
    (h : w[p.1]? = some p.2) : cumpre w C = true :=
  List.any_eq_true.mpr ⟨p, hp, beq_iff_eq.mpr h⟩

theorem sucK_cresce (k n : Nat) (f : Fm) (C : Cl) :
    ∀ (t d : Nat), C ∈ sucK k n t f → C ∈ sucK k n (t + d) f
  | _, 0, h => h
  | t, d + 1, h => by
      have ih := sucK_cresce k n f C t d h
      show C ∈ passoK k n (sucK k n (t + d) f)
      exact List.mem_append_left _ ih

theorem mem_resolventes_intro (n : Nat) (g : Fm) (i : Nat) (hi : i < n) (C D : Cl)
    (hC : C ∈ g) (hD : D ∈ g) (hCi : (i, true) ∈ C) (hDi : (i, false) ∈ D)
    (hCl : ∀ p ∈ C, p.1 ≤ i) (hDl : ∀ p ∈ D, p.1 ≤ i) :
    resolvente i C D ∈ resolventes n g :=
  List.mem_flatMap.mpr ⟨i, List.mem_range.mpr hi,
    List.mem_flatMap.mpr ⟨C, List.mem_filter.mpr ⟨hC, decide_eq_true ⟨hCi, hCl⟩⟩,
      List.mem_map.mpr ⟨D, List.mem_filter.mpr ⟨hD, decide_eq_true ⟨hDi, hDl⟩⟩, rfl⟩⟩⟩

def dim (n : Nat) := 3*n+1
def x (n i : Nat) := 3*n-i
def side (n i : Nat) (s : Bool) := 3*n-(n+1+2*i+s.toNat)
def edge (n i : Nat) (s : Bool) : Row := [(x n i,false),(side n i s,true),(x n (i+1),true)]
def chain (n : Nat) : Formula :=
  [(x n 0,true)] :: [(x n n,false)] ::
    (List.range n).flatMap (fun i => [edge n i false,edge n i true])

def stage (n t : Nat) := sucK (2*dim n) (dim n) t (chain n)

theorem inside {n i : Nat} (_h : i < n) (s : Bool) : side n i s < dim n := by
  unfold side dim
  omega

theorem x_inside (n j : Nat) : x n j < dim n := by
  unfold x dim
  omega

theorem disjoint {n i t : Nat} (hi : i < n) (ht : t ≤ n) (s : Bool) :
    side n i s < x n t := by
  unfold side x
  omega

theorem side_eq {n i j : Nat} {s t : Bool} (hi : i < n) (hj : j < n) :
    side n i s = side n j t ↔ i = j ∧ s = t := by
  cases s <;> cases t <;> simp [side] <;> omega

theorem rows (n : Nat) (c : Row) :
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

theorem bounded (n : Nat) : ∀ c ∈ chain n, ∀ p ∈ c, p.1 < dim n := by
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

theorem original {n t : Nat} {c : Row} (hc : c ∈ chain n) : c ∈ stage n t := by
  have hh := sucK_cresce (2*dim n) (dim n) (chain n) c 0 t hc
  rwa [Nat.zero_add] at hh

theorem resolve_at {n t i : Nat} {c d : Row} (hi : i < dim n)
    (hc : c ∈ stage n t) (hd : d ∈ chain n)
    (hp : (i,true) ∈ c) (hm : (i,false) ∈ d) (hw0 : c.length + d.length ≤ 2*dim n)
    (hcl : ∀ p ∈ c, p.1 ≤ i) (hdl : ∀ p ∈ d, p.1 ≤ i) :
    resolvente i c d ∈ stage n (t+1) := by
  have hr := mem_resolventes_intro _ _ i hi c d hc (original hd) hp hm hcl hdl
  have hw := Nat.le_trans (a_largura_do_resolvente i c d) hw0
  exact List.mem_append_right _ (List.mem_filter.mpr ⟨hr,decide_eq_true hw⟩)

theorem remove_iff (i : Nat) (b : Bool) (c : Row) (p : Nat × Bool) :
    p ∈ tira i b c ↔ p ∈ c ∧ p ≠ (i,b) := by
  rcases p with ⟨j,s⟩
  cases s <;> cases b <;> simp [tira]

def picks (n t : Nat) (choice : Nat → Bool) (p : Nat × Bool) : Prop :=
  ∃ j < t, p = (side n j (choice j),true)

theorem different {n t : Nat} {choice : Nat → Bool} {p : Nat × Bool}
    (ht : t ≤ n) (h : picks n t choice p) : p ≠ (x n t,true) := by
  obtain ⟨j,hj,rfl⟩ := h
  have he := disjoint (by omega : j < n) ht (choice j)
  intro eq
  have hx : side n j (choice j) = x n t := congrArg Prod.fst eq
  omega

theorem path_max {n t : Nat} {choice : Nat → Bool} {c : Row} (ht : t ≤ n)
    (h : ∀ p, p ∈ c ↔ p = (x n t,true) ∨ picks n t choice p) :
    ∀ p ∈ c, p.1 ≤ x n t := by
  intro p hp
  rcases (h p).mp hp with rfl|⟨j,hj,rfl⟩
  · exact Nat.le_refl _
  · exact Nat.le_of_lt (disjoint (by omega : j < n) ht (choice j))

theorem edge_max {n t : Nat} (ht : t < n) (s : Bool) :
    ∀ p ∈ edge n t s, p.1 ≤ x n t := by
  intro p hp
  rw [edge,List.mem_cons,List.mem_cons,List.mem_singleton] at hp
  rcases hp with rfl|rfl|rfl
  · exact Nat.le_refl _
  · exact Nat.le_of_lt (disjoint ht (Nat.le_of_lt ht) s)
  · change x n (t+1) ≤ x n t
    unfold x
    omega

theorem path (n : Nat) (choice : Nat → Bool) (t : Nat) (ht : t ≤ n) :
    ∃ c ∈ stage n t, c.length ≤ 1 + 3*t ∧ ∀ p, p ∈ c ↔ p = (x n t,true) ∨ picks n t choice p := by
  induction t with
  | zero =>
    exact ⟨[(x n 0,true)], by simp [stage,sucK,chain], by simp, by simp [picks]⟩
  | succ t ih =>
    obtain ⟨c,hc,hl,eq⟩ := ih (by omega)
    have edgeIn : edge n t (choice t) ∈ chain n :=
      (rows _ _).mpr (Or.inr (Or.inr ⟨t,ht,choice t,rfl⟩))
    have hp := (eq (x n t,true)).mpr (Or.inl rfl)
    have hi := x_inside n t
    have hlen : (edge n t (choice t)).length = 3 := rfl
    refine ⟨_,resolve_at hi hc edgeIn hp List.mem_cons_self (by unfold dim; omega)
      (path_max (n:=n) (t:=t) (by omega) eq) (edge_max ht _),?_,?_⟩
    · exact Nat.le_trans (a_largura_do_resolvente (x n t) c (edge n t (choice t))) (by omega)
    intro p
    rw [resolvente,trim_mem,List.mem_append,remove_iff,eq]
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

def selects (n : Nat) (choice : Nat → Bool) (c : Row) : Prop :=
  ∀ p, p ∈ c ↔ picks n n choice p

theorem final_row (n : Nat) (choice : Nat → Bool) :
    ∃ c ∈ stage n (n+1), selects n choice c := by
  obtain ⟨c,hc,hl,eq⟩ := path n choice n (Nat.le_refl _)
  have hi := x_inside n n
  have hneg : [(x n n,false)] ∈ chain n := by simp [chain]
  refine ⟨_,resolve_at hi hc hneg ((eq _).mpr (Or.inl rfl)) List.mem_cons_self (by simp only [dim,List.length_cons,List.length_nil]; omega)
    (path_max (n:=n) (t:=n) (Nat.le_refl _) eq) (by intro p hp; rw [List.mem_singleton] at hp; subst p; exact Nat.le_refl _),?_⟩
  intro p
  rw [resolvente,trim_mem,List.mem_append,remove_iff,eq]
  have clean : tira (x n n) false [(x n n,false)] = [] := by simp [tira]
  rw [clean]
  constructor
  · rintro (⟨h|h,hn⟩|hf)
    · contradiction
    · exact h
    · contradiction
  · intro h
    exact Or.inl ⟨Or.inr h,different (Nat.le_refl _) h⟩

def implicate (n : Nat) (c : Row) : Prop :=
  ∀ w, verificaNaFita (chain n) w = true → cumpre w c = true

theorem valid {n t : Nat} {c : Row} (hc : c ∈ stage n t) : implicate n c := by
  intro w hw
  have he : verificaNaFita (stage n t) w = true := by
    clear hc
    induction t with
    | zero => exact hw
    | succ j ih => exact (o_passo_guarda_as_leituras _ _ _ _).mpr ih
  exact (ver_sse _ _).mp he c hc

def bit (n k i : Nat) : Bool :=
  decide (x n k ≤ i ∨ i = side n k false ∨ i = side n k true)

def witness (n k : Nat) : List Bool := List.ofFn fun i : Fin (dim n) => bit n k i.val

theorem read_at {n k i : Nat} (hi : i < dim n) :
    (witness n k)[i]? = some (bit n k i) := by
  unfold witness
  rw [List.getElem?_eq_getElem (by simpa using hi)]
  simp

theorem cut_model {n k : Nat} (hk : k < n) :
    verificaNaFita (chain n) (witness n k) = true := by
  have low (i : Nat) (hi : i ≤ k) : bit n k (x n i) = true := by
    unfold bit
    apply decide_eq_true
    left
    unfold x
    omega
  have high (i : Nat) (hi : k < i) (hu : i ≤ n) : bit n k (x n i) = false := by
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
    rw [read_at (x_inside n n),high _ hk (Nat.le_refl _)]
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

theorem prime_minimal {n : Nat} {choice : Nat → Bool} {c d : Row}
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

theorem input_sat {n : Nat} (hn : 0 < n) : satisfazivel (chain n) :=
  ⟨witness n 0,cut_model hn⟩

theorem all_positive {n : Nat} {choice : Nat → Bool} {c : Row}
    (h : selects n choice c) (p : Nat × Bool) (hp : p ∈ c) : p.2 = true := by
  obtain ⟨j,_,rfl⟩ := (h p).mp hp
  rfl

theorem distinguish {n : Nat} {choice y : Nat → Bool} {c : Row}
    (hx : selects n choice c) (hy : selects n y c) {j : Nat} (hj : j < n) :
    choice j = y j := by
  have hp := (hx _).mpr (show picks n n choice (side n j (choice j),true) from ⟨j,hj,rfl⟩)
  obtain ⟨i,hi,e⟩ := (hy _).mp hp
  obtain ⟨rfl,he⟩ := (side_eq hj (show i < n by assumption)).mp (congrArg Prod.fst e)
  exact he

def extend {n : Nat} (u : Fin n → Bool) (j : Nat) :=
  if h : j < n then u ⟨j,h⟩ else false

def prime (n : Nat) (c : Row) : Prop :=
  implicate n c ∧ (∀ p ∈ c, p.2 = true) ∧
    (∀ d : Row, d ⊆ c → implicate n d → c ⊆ d)


theorem injective_prime_family {n : Nat} {book : Formula}
    (h : ∀ c ∈ stage n (n+1), ∃ d ∈ book, d ⊆ c ∧ implicate n d) :
    ∃ key : (Fin n → Bool) → Row,
      (∀ u v, key u = key v → u = v) ∧ (∀ u, key u ∈ book ∧ prime n (key u)) := by
  classical
  have ex : ∀ u : Fin n → Bool, ∃ d ∈ book,
      selects n (extend u) d ∧ implicate n d := by
    intro u
    obtain ⟨c,hc,eq⟩ := final_row n (extend u)
    obtain ⟨d,hd,hs,hi⟩ := h c hc
    have hr := prime_minimal eq hs hi
    refine ⟨d,hd,?_,hi⟩
    intro p
    exact ⟨fun hm => (eq p).mp (hs hm),fun hq => hr ((eq p).mpr hq)⟩
  let key := fun u => Classical.choose (ex u)
  have hk (u : Fin n → Bool) :
     key u ∈ book ∧ selects n (extend u) (key u) ∧ implicate n (key u) :=
    Classical.choose_spec (ex u)
  refine ⟨key,?_,?_⟩
  · intro u v e
    funext j
    have h1 := (hk u).2.1
    rw [e] at h1
    have hv := distinguish h1 (hk v).2.1 j.isLt
    simpa [extend,j.isLt] using hv
  · intro u
    exact ⟨(hk u).1,(hk u).2.2,all_positive (hk u).2.1,fun _ hs hi => prime_minimal (hk u).2.1 hs hi⟩

theorem actual_family (n : Nat) :
    ∃ key : (Fin n → Bool) → Row,
      (∀ u v, key u = key v → u = v) ∧
      (∀ u, key u ∈ stage n (n+1) ∧ prime n (key u)) :=
  injective_prime_family (fun c hc => ⟨c,hc,fun _ e => e,valid hc⟩)

end ChainCore418

#print axioms ChainCore418.trim_len
#print axioms ChainCore418.trim_mem
#print axioms ChainCore418.o_resolvente_e_consequencia
#print axioms ChainCore418.a_largura_do_resolvente
#print axioms ChainCore418.ver_sse
#print axioms ChainCore418.mem_resolventes
#print axioms ChainCore418.o_passo_guarda_as_leituras
#print axioms ChainCore418.cumpre_de_letra
#print axioms ChainCore418.sucK_cresce
#print axioms ChainCore418.mem_resolventes_intro
#print axioms ChainCore418.inside
#print axioms ChainCore418.x_inside
#print axioms ChainCore418.disjoint
#print axioms ChainCore418.side_eq
#print axioms ChainCore418.rows
#print axioms ChainCore418.bounded
#print axioms ChainCore418.original
#print axioms ChainCore418.resolve_at
#print axioms ChainCore418.remove_iff
#print axioms ChainCore418.different
#print axioms ChainCore418.path_max
#print axioms ChainCore418.edge_max
#print axioms ChainCore418.path
#print axioms ChainCore418.final_row
#print axioms ChainCore418.valid
#print axioms ChainCore418.read_at
#print axioms ChainCore418.cut_model
#print axioms ChainCore418.prime_minimal
#print axioms ChainCore418.input_sat
#print axioms ChainCore418.all_positive
#print axioms ChainCore418.distinguish
#print axioms ChainCore418.injective_prime_family
#print axioms ChainCore418.actual_family
