import TGLExt.OTetoDoCorte

/-!
A counted reader for the PR. Its measured unit is the generation of a child
or the comparison of two residual records. The units are distinct from TM2 steps.
The clock counts the rejected comparisons as well as the successful ones.
-/
set_option autoImplicit false
set_option maxHeartbeats 1200000
namespace PaidCut418
section
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
local notation "Fm" => List (List (ℕ × Bool))

def size (f : Fm) := (codificaSoFormula f).length
def mass (f : Fm) := (f.flatMap codificaClausula).length

theorem size_mass (f : Fm) : size f = mass f + 2 := by
  simp [size, mass, codificaSoFormula, codificaEntrada, codificaFormula, codificaBits]

theorem enough_bits (f : Fm) : ∀ c ∈ f, ∀ p ∈ c, p.1 < size f := by
  intro c hc p hp
  have h : (codificaLiteral p).length ≤ (c.flatMap codificaLiteral).length := by
    clear hc
    induction c with
    | nil => simp at hp
    | cons a l ih =>
      simp only [List.flatMap_cons,List.length_append]
      rcases List.mem_cons.mp hp with eq|hm
      · subst a; omega
      · exact (ih hm).trans (Nat.le_add_left _ _)
  have g : (codificaClausula c).length ≤ mass f := by
    unfold mass
    induction f with
    | nil => simp at hc
    | cons a l ih =>
      simp only [List.flatMap_cons,List.length_append]
      rcases List.mem_cons.mp hc with eq|hm
      · subst a; omega
      · exact (ih hm).trans (Nat.le_add_left _ _)
  have hz : (codificaLiteral p).length = p.1+1 := by simp [codificaLiteral]
  rw [hz] at h
  simp only [codificaClausula, List.length_append, List.length_singleton] at g
  rw [size_mass]
  omega

theorem short_clause : ∀ c : List (ℕ × Bool),
    ((fixaC c).flatMap codificaLiteral).length ≤ (c.flatMap codificaLiteral).length
  | [] => Nat.le_refl _
  | (0,b)::t => by
    have h := short_clause t
    simp [fixaC,codificaLiteral] at h ⊢
    omega
  | (i+1,b)::t => by
    have h := short_clause t
    simp [fixaC,codificaLiteral] at h ⊢
    omega

theorem short_child (b : Bool) : ∀ f : Fm, mass (fixa b f) ≤ mass f
  | [] => by simp [fixa,mass]
  | c::t => by
    have ih := short_child b t
    have hc := short_clause c
    rw [fixa]
    unfold mass at *
    split <;> simp only [List.flatMap_cons,List.length_append,codificaClausula] at * <;> omega

theorem short_prefix (f : Fm) (u : List Bool) : mass (res f u) ≤ mass f := by
  induction u generalizing f with
  | nil => exact Nat.le_refl _
  | cons b u ih => exact (ih (fixa b f)).trans (short_child b f)

theorem record_size (f : Fm) (k : ℕ) (g : Fm) (h : g ∈ camada f k) :
    size g ≤ size f + 1 := by
  obtain ⟨u,_,rfl⟩ := mem_camada f k g h
  have e := short_prefix f u
  rw [size_mass,size_mass]
  unfold TGLExt.OTetoDoCorte.norm
  split
  · have z : mass [[]] = 1 := rfl
    omega
  · omega

def lookup (x : Fm) : List Fm → Bool × ℕ
  | [] => (false,0)
  | y::t => if x = y then (true,1) else
      let q := lookup x t
      (q.1, q.2 + 1)

theorem lookup_spec (x : Fm) (l : List Fm) :
    (lookup x l).1 = decide (x ∈ l) ∧ (lookup x l).2 ≤ l.length := by
  induction l with
  | nil => simp [lookup]
  | cons y t ih =>
    by_cases h : x = y
    · simp [h,lookup]
    · simp [lookup,h,ih.1,ih.2]

def filterLast : List Fm → List Fm × ℕ
  | [] => ([],0)
  | x::t =>
    let q := lookup x t
    let r := filterLast t
    (if q.1 then r.1 else x::r.1, q.2 + r.2)

theorem filter_spec (l : List Fm) :
    (filterLast l).1 = l.dedup ∧ 2 * (filterLast l).2 ≤ l.length * l.length := by
  induction l with
  | nil => simp [filterLast]
  | cons x t ih =>
    have h := lookup_spec x t
    constructor
    · by_cases hm : x ∈ t
      · simp [filterLast,h.1,hm,ih.1,List.dedup_cons_of_mem hm]
      · simp [filterLast,h.1,hm,ih.1,List.dedup_cons_of_notMem hm]
    · simp only [filterLast,List.length_cons]
      nlinarith [h.2,ih.2]

def children (l : List Fm) :=
  l.flatMap fun g => [norm (fixa true g),norm (fixa false g)]

theorem children_count (l : List Fm) : (children l).length = 2 * l.length := by
  induction l with
  | nil => rfl
  | cons x t ih =>
    change ([norm (fixa true x),norm (fixa false x)] ++ children t).length = _
    simp only [List.length_append, ih,List.length_cons,List.length_nil]
    omega

def advance (l : List Fm) : List Fm × ℕ :=
  let q := filterLast (children l)
  (q.1, 2*l.length + q.2)

theorem advance_paid (l : List Fm) : (advance l).1 = passo l ∧
    (advance l).2 ≤ 2*l.length + 2*l.length*l.length := by
  have h := filter_spec (children l)
  rw [children_count] at h
  exact ⟨h.1, Nat.add_le_add_left (by nlinarith [h.2]) _⟩

def run (f : Fm) : ℕ → List Fm × ℕ
  | 0 => ([norm f],1)
  | k+1 =>
    let prev := run f k
    let next := advance prev.1
    (next.1, prev.2 + next.2)

theorem run_spec (f : Fm) (n : ℕ) : (run f n).1 = camada f n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [run,ih,camada,(advance_paid (camada f k)).1]

def solve (f : Fm) : Bool × ℕ :=
  let q := run f (size f)
  let a := lookup [] q.1
  (a.1,q.2+a.2)

theorem correct (f : Fm) : (solve f).1 = decideSAT f := by
  simp only [solve,run_spec,(lookup_spec [] (camada f (size f))).1]
  exact (o_leitor_por_camadas_le_o_sentido f (size f) (enough_bits f)).symm

def budget (n r : ℕ) := 1+n*(2*r+2*r*r)+r

theorem run_paid (f : Fm) (r n : ℕ) (h : ∀ k, k < n → (camada f k).length ≤ r) :
    (run f n).2 ≤ 1+n*(2*r+2*r*r) := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    have hp := ih (fun k hk => h k (by omega))
    have hn := h n (by omega)
    have he := (advance_paid (camada f n)).2
    have ht : (advance (camada f n)).2 ≤ 2*r+2*r*r :=
      he.trans (Nat.add_le_add (Nat.mul_le_mul_left 2 hn)
        (Nat.mul_le_mul (Nat.mul_le_mul_left 2 hn) hn))
    simp only [run,run_spec]
    rw [Nat.succ_mul n, ← Nat.add_assoc 1]
    exact Nat.add_le_add hp ht

theorem paid (f : Fm) (r : ℕ) (h : ∀ k, k ≤ size f → (camada f k).length ≤ r) :
    (solve f).2 ≤ budget (size f) r := by
  have h1 := run_paid f r (size f) (fun k hk => h k hk.le)
  have h2 := (lookup_spec [] (camada f (size f))).2.trans (h _ le_rfl)
  simp only [solve,run_spec,budget]
  exact Nat.add_le_add h1 h2

theorem log_width (f : Fm) (c : ℕ)
    (h : ∀ k, k ≤ size f → 2 ^ largura f k ≤ (size f + 1) ^ c) :
    (solve f).2 ≤ budget (size f) (1+(size f+1)^c) :=
  paid f _ fun k hk => (a_camada_cabe_no_corte f k).trans (Nat.add_le_add_left (h k hk) 1)

theorem unconditional (f : Fm) :
    (solve f).2 ≤ budget (size f) (1+2^size f) :=
  paid f _ fun k hk => (a_camada_cabe_no_corte f k).trans
    (Nat.add_le_add_left (Nat.pow_le_pow_right (by decide : 0 < 2)
      ((a_largura_nao_passa_do_corte f k).trans hk)) 1)

/-- Repeated extensions are insensitive to merging all dead states. -/
theorem stable (g : Fm) (u : List Bool) :
    norm (res (norm g) u) = norm (res g u) := by
  induction u using List.reverseRecOn with
  | nil =>
    change norm (norm g) = norm g
    unfold TGLExt.OTetoDoCorte.norm
    split <;> simp_all
  | append_singleton t b ih =>
    rw [res_um,res_um,← normN b (res (norm g) t),ih,normN]

theorem accepts_iff (f : Fm) (w : List Bool) :
    verificaNaFita f w = true ↔ norm (res f w) = [] := by
  rw [ver_res]
  constructor
  · intro h
    rw [palavra_vazia_so_le_formula_vazia _ h, norm_vazio]
  · intro h
    rw [norm_eq_nil _ h]
    rfl

/-- A family of distinguishable completions forces a lower bound on a layer. -/
theorem crossing {α : Type} [Fintype α] (f : Fm) (k : ℕ)
    (left right : α → List Bool) (len : ∀ i, (left i).length = k)
    (matchOnly : ∀ i j, verificaNaFita f (left i ++ right j) = true ↔ i = j) :
    Fintype.card α ≤ (camada f k).length := by
  classical
  let states := (camada f k).toFinset
  let code : α → ↥states := fun i => ⟨norm (res f (left i)), by
    have mem := camada_mem f (left i)
    rw [len i] at mem
    exact List.mem_toFinset.mpr mem⟩
  have inj : Function.Injective code := by
    intro i j h
    have e : norm (res f (left i)) = norm (res f (left j)) := congrArg Subtype.val h
    apply (matchOnly i j).mp
    have t := (matchOnly j j).mpr rfl
    rw [accepts_iff,res_append] at t ⊢
    rw [← stable (res f (left i)), e,stable]
    exact t
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_coe] at h
  exact h.trans (List.toFinset_card_le _)

theorem generated_size (f : Fm) (k : ℕ) (g : Fm) (h : g ∈ children (camada f k)) :
    size g ≤ size f + 1 := by
  apply record_size f (k+1) g
  exact List.mem_dedup.mpr h

theorem pays_layer (f : Fm) (k n : ℕ) (h : k < n) :
    2 * (camada f k).length ≤ (run f n).2 := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [run,run_spec]
    by_cases he : k = n
    · subst k
      unfold advance
      simp only
      omega
    · exact (ih (by omega)).trans (Nat.le_add_right _ _)

theorem pays_crossing {α : Type} [Fintype α] (f : Fm) (k : ℕ) (hk : k < size f)
    (left right : α → List Bool) (len : ∀ i, (left i).length = k)
    (matchOnly : ∀ i j, verificaNaFita f (left i ++ right j) = true ↔ i = j) :
    2 * Fintype.card α ≤ (solve f).2 := by
  have h := Nat.mul_le_mul_left 2 (crossing f k left right len matchOnly)
  exact (h.trans (pays_layer f k _ hk)).trans (Nat.le_add_right _ _)

end
end PaidCut418

#print axioms PaidCut418.size_mass
#print axioms PaidCut418.enough_bits
#print axioms PaidCut418.short_clause
#print axioms PaidCut418.short_child
#print axioms PaidCut418.short_prefix
#print axioms PaidCut418.record_size
#print axioms PaidCut418.lookup_spec
#print axioms PaidCut418.filter_spec
#print axioms PaidCut418.children_count
#print axioms PaidCut418.advance_paid
#print axioms PaidCut418.run_spec
#print axioms PaidCut418.correct
#print axioms PaidCut418.run_paid
#print axioms PaidCut418.paid
#print axioms PaidCut418.log_width
#print axioms PaidCut418.unconditional
#print axioms PaidCut418.stable
#print axioms PaidCut418.accepts_iff
#print axioms PaidCut418.crossing
#print axioms PaidCut418.generated_size
#print axioms PaidCut418.pays_layer
#print axioms PaidCut418.pays_crossing
