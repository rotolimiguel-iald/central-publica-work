import Std
notation "ℕ" => Nat
inductive Simbolo where
  | litT | litF | tick | fimC | fimF | sep | um | zero
namespace Tail418
set_option autoImplicit false
def fixaC : List (ℕ × Bool) → List (ℕ × Bool)
  | [] => []
  | (0, _) :: C => fixaC C
  | (k + 1, s) :: C => (k, s) :: fixaC C

def fixa (b : Bool) : List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | [] => []
  | C :: f =>
      if (C.any fun p => p.1 == 0 && p.2 == b) = true then fixa b f
      else fixaC C :: fixa b f

def verificaNaFita (φf : List (List (ℕ × Bool))) (bits : List Bool) : Bool :=
  φf.all fun C => C.any fun p => (bits[p.1]? == some p.2)

def codificaLiteral (p : ℕ × Bool) : List Simbolo :=
  (if p.2 then Simbolo.litT else Simbolo.litF) :: List.replicate p.1 Simbolo.tick

def codificaClausula (C : List (ℕ × Bool)) : List Simbolo :=
  C.flatMap codificaLiteral ++ [Simbolo.fimC]

def codificaFormula (φf : List (List (ℕ × Bool))) : List Simbolo :=
  φf.flatMap codificaClausula ++ [Simbolo.fimF]

def codificaBits (bits : List Bool) : List Simbolo :=
  bits.map fun b => if b then Simbolo.um else Simbolo.zero

def codificaEntrada (p : List (List (ℕ × Bool)) × List Bool) : List Simbolo :=
  codificaFormula p.1 ++ [Simbolo.sep] ++ codificaBits p.2

def codificaSoFormula (f : List (List (ℕ × Bool))) : List Simbolo := codificaEntrada (f, [])

def temVazia (f : List (List (ℕ × Bool))) : Bool := decide (([] : List (ℕ × Bool)) ∈ f)

def podada : ℕ → List (List (ℕ × Bool)) → Bool × ℕ × ℕ
  | 0, f => bif verificaNaFita f [] then (true, 1, 0) else (false, 1, 1)
  | n + 1, f =>
      bif temVazia f then (false, 1, 1)
      else bif (podada n (fixa true f)).1 then
        (true, (podada n (fixa true f)).2.1 + 1, (podada n (fixa true f)).2.2)
      else
        ((podada n (fixa false f)).1,
          (podada n (fixa true f)).2.1 + (podada n (fixa false f)).2.1 + 1,
          (podada n (fixa true f)).2.2 + (podada n (fixa false f)).2.2)

abbrev Formula := List (List (ℕ × Bool))
def taut (i : ℕ) : List (ℕ × Bool) := [(i,true), (i,false)]
def opposite (i : ℕ) (t : Formula) : Formula := [(i,true)] :: [(i,false)] :: t

def cover : ℕ → Formula
  | 0 => []
  | n+1 => taut n :: cover n

def immediate (n : ℕ) : Formula := [] :: taut 0 :: taut n :: cover (n+1)
def early (n : ℕ) : Formula := opposite 0 (taut n :: cover (n+1))
def late (n : ℕ) : Formula := opposite n (taut 0 :: cover (n+1))

def Padding (t : Formula) : Prop := ∀ C ∈ t, ∃ i, C = taut i

theorem add_pad (i : ℕ) (t : Formula) (h : Padding t) : Padding (taut i :: t) := by
  intro C hc
  rcases List.mem_cons.mp hc with hC | hC
  · exact ⟨i,hC⟩
  · exact h C hC

theorem cover_pad (n : ℕ) : Padding (cover n) := by
  induction n with
  | zero => simp [Padding, cover]
  | succ n ih => exact add_pad _ _ ih

theorem stable (b : Bool) (t : Formula) (h : Padding t) : Padding (fixa b t) := by
  induction t with
  | nil => simpa [fixa] using h
  | cons C t ih =>
    have rest := ih (fun C hc => h C (List.mem_cons_of_mem _ hc))
    obtain ⟨i,rfl⟩ := h C (by simp)
    cases i with
    | zero => cases b <;> simpa [fixa, taut] using rest
    | succ i => simpa [fixa, fixaC, taut] using add_pad i _ rest

theorem not_stopped (i : ℕ) (t : Formula) (h : Padding t) :
    temVazia (opposite i t) = false := by
  have no : [] ∉ t := by
    intro hm
    obtain ⟨j,hj⟩ := h [] hm
    simp [taut] at hj
  simp [temVazia, opposite, no]

theorem stopped (n : ℕ) (t : Formula) : podada n ([] :: t) = (false,1,1) := by
  cases n <;> simp [podada, verificaNaFita, temVazia]

theorem step_zero (b : Bool) (t : Formula) :
    fixa b (opposite 0 t) = [] :: fixa b t := by
  cases b <;> simp [opposite, fixa, fixaC]

theorem step_next (b : Bool) (i : ℕ) (t : Formula) :
    fixa b (opposite (i+1) t) = opposite i (fixa b t) := by
  simp [opposite, fixa, fixaC]

def nodes : ℕ → ℕ
  | 0 => 3
  | d+1 => nodes d + nodes d + 1

theorem nodes_size (d : ℕ) : nodes d + 1 = 2^(d+2) := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [nodes, Nat.pow_succ]
    omega

theorem run_depth (d k : ℕ) (t : Formula) (h : Padding t) :
    podada (k+d+1) (opposite d t) = (false,nodes d,2^(d+1)) := by
  induction d generalizing t with
  | zero =>
    rw [podada, not_stopped _ _ h, step_zero, step_zero, stopped, stopped]
    rfl
  | succ d ih =>
    rw [podada, not_stopped _ _ h, step_next, step_next, ← Nat.add_assoc k d 1,
      ih _ (stable true t h), ih _ (stable false t h)]
    have e : 2^(d+1) + 2^(d+1) = (2:ℕ)^(d+1+1) := by
      rw [Nat.pow_succ _ (d+1)]
      omega
    simp [nodes, e]

theorem clocks (n : ℕ) :
    podada (n+1) (immediate n) = (false,1,1) ∧
    podada (n+1) (early n) = (false,3,2) ∧
    podada (n+1) (late n) = (false,2^(n+2)-1,2^(n+1)) := by
  refine ⟨stopped _ _, run_depth 0 n _ (add_pad n _ (cover_pad (n+1))), ?_⟩
  have h := run_depth n 0 _ (add_pad 0 _ (cover_pad (n+1)))
  rw [Nat.zero_add] at h
  rw [← nodes_size n, Nat.add_sub_cancel]
  exact h

def misses (w : List Bool) : Formula → ℕ
  | [] => 0
  | C :: t => (if C.any (fun p => w[p.1]? == some p.2) then 0 else 1) + misses w t

theorem taut_cost (i : ℕ) (w : List Bool) (hi : i < w.length) (t : Formula) :
    misses w (taut i :: t) = misses w t := by
  cases hw : w[i] <;> simp [taut, misses, List.getElem?_eq_getElem hi, hw]

theorem cover_cost (n : ℕ) (w : List Bool) (hn : n ≤ w.length) :
    misses w (cover n) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [cover, taut_cost _ _ (by omega), ih (by omega)]

theorem opposite_cost (i : ℕ) (w : List Bool) (hi : i < w.length) (t : Formula) :
    misses w (opposite i t) = 1 + misses w t := by
  cases hw : w[i] <;> simp [opposite, misses, List.getElem?_eq_getElem hi, hw]

theorem costs (n : ℕ) (w : List Bool) (hw : w.length = n+1) :
    misses w (immediate n) = 1 ∧ misses w (early n) = 1 ∧ misses w (late n) = 1 := by
  have hz : 0 < w.length := by omega
  have hn : n < w.length := by omega
  have hc := cover_cost (n+1) w (by omega)
  refine ⟨?_, ?_, ?_⟩
  · rw [immediate, misses, taut_cost _ _ hz, taut_cost _ _ hn, hc]
    rfl
  · rw [early, opposite_cost _ _ hz, taut_cost _ _ hn, hc]
  · rw [late, opposite_cost _ _ hn, taut_cost _ _ hz, hc]

def size (f : Formula) : ℕ := (codificaSoFormula f).length

theorem taut_size (i : ℕ) (f : Formula) :
    size (taut i :: f) = 2*i+3+size f := by
  simp [size, codificaSoFormula, codificaEntrada, codificaFormula, codificaBits,
    codificaClausula, codificaLiteral, taut]
  omega

theorem opposite_size (i : ℕ) (f : Formula) :
    size (opposite i f) = 2*i+4+size f := by
  simp [size, codificaSoFormula, codificaEntrada, codificaFormula, codificaBits,
    codificaClausula, codificaLiteral, opposite]
  omega

theorem empty_size (f : Formula) :
    size ([] :: f) = 1+size f := by
  simp [size, codificaSoFormula, codificaEntrada, codificaFormula, codificaBits,
    codificaClausula]
  omega

theorem cover_size (n : ℕ) : size (cover n) = n*n+2*n+2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [cover, taut_size, ih]
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega

theorem sizes (n : ℕ) :
    size (immediate n) = n*n+6*n+12 ∧ size (early n) = n*n+6*n+12 ∧
    size (late n) = n*n+6*n+12 := by
  simp only [immediate, early, late, empty_size, opposite_size, taut_size, cover_size,
    Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

def cost (m : ℕ) (f : Formula) (a : Fin m → Bool) : ℕ := misses (List.ofFn a) f

theorem identical_cost (n : ℕ) :
    cost (n+1) (immediate n) = (fun _ => 1) ∧
    cost (n+1) (early n) = (fun _ => 1) ∧
    cost (n+1) (late n) = (fun _ => 1) := by
  refine ⟨?_, ?_, ?_⟩
  · funext a
    exact (costs n (List.ofFn a) (by simp)).1
  · funext a
    exact (costs n (List.ofFn a) (by simp)).2.1
  · funext a
    exact (costs n (List.ofFn a) (by simp)).2.2


end Tail418
