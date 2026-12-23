import TGLExt.Pareamento418.Pruning
import TGLExt.Pareamento418.AllCuts
import TGLExt.Pareamento418.Tetelestai
import TGLExt.TM2WordBudget
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418
open TGLExt.OAlvoDaCota TGLExt.OTracoDaAOrdem TGLExt.OPontoDeContradicao
open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.TetelestaiStop

theorem live_read (f : Fm) (k : ℕ) :
    readLive (runLive f k) = if hit f ≤ k then some (decideSAT f) else none := by
  rw [live_trace,read_pack,rerun]

theorem live_clock (f : Fm) (jump n : ℕ) (limit : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    IsLeast {r : ℕ | pruneStep (runLive f (jump+r)) = runLive f (jump+r)}
      (hit f - jump) ∧ hit f ≤ n ∧
    readLive (runLive f (jump+(hit f - jump))) = some (decideSAT f) := by
  refine ⟨⟨(live_fixed _ _).mpr (by omega),?_⟩,hit_le f n limit,?_⟩
  · intro r e
    have a := (live_fixed f (jump+r)).mp e
    omega
  · rw [live_read,if_pos (by omega)]

theorem live_paired (f : Fm) (k : ℕ) {β δ : ℝ}
    (h0 : 0 < β) (hh : β ≤ 1/2) (hd : 0 < δ) :
    let z := particao (custoCNF (paraCNF f)) (stopTime (nomesDaFita f) β δ)
    let b := readLive (runLive f (hit f))
    (b = some true ↔ signal f k ≠ 0) ∧
    (b = some false ↔ signal f k = 0) ∧
    (b = some true ↔ 1 ≤ z) ∧ (b = some false ↔ z < 1) := by
  dsimp only
  rw [live_trace,read_pack]
  exact paired_reading f k h0 hh hd

theorem crossing_live {α : Type} [Fintype α] (f : Fm) (k : ℕ) (early : k < hit f)
    (left right : α → List Bool) (len : ∀ i, (left i).length = k)
    (matchOnly : ∀ i j, verificaNaFita f (left i ++ right j) = true ↔ i = j) :
    Fintype.card α ≤ (runLive f k).length := by
  classical
  have a : ([] : Fm) ∉ camada f k := by
    intro e
    have v := before f k early
    simp [verdict,e] at v
  rw [live_trace,walk,min_eq_left early.le,pack,if_neg a]
  let states := (keepLive (camada f k)).toFinset
  let code : α → ↥states := fun i => ⟨norm (res f (left i)), by
    apply List.mem_toFinset.mpr
    apply (keep_mem _ _).mpr
    have mem := camada_mem f (left i)
    rw [len i] at mem
    refine ⟨mem,fun dead => ?_⟩
    have bad := a_contradicao_e_definitiva f (left i) (right i) dead
    unfold morta at bad
    rw [(accepts_iff _ _).mp ((matchOnly i i).mpr rfl)] at bad
    contradiction⟩
  have inj : Function.Injective code := by
    intro i j h
    have e : norm (res f (left i)) = norm (res f (left j)) := congrArg Subtype.val h
    apply (matchOnly i j).mp
    have t := (matchOnly j j).mpr rfl
    rw [accepts_iff,res_append] at t ⊢
    rw [← PaidCut418.stable (res f (left i)), e,PaidCut418.stable]
    exact t
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_coe] at h
  exact h.trans (List.toFinset_card_le _)

theorem pruned_cut (t : ℕ) (ht : 0 < t) (e : ℕ ≃ ℕ) :
    let f := renameAll e (protectedNet (2*t))
    satisfazivel f ∧ ∃ k, k < hit f ∧ 2^t ≤ (runLive f k).length := by
  intro f
  obtain ⟨k,a,b,ha,hb,hl,hr⟩ := split_order t ht e
  let l := leftPart (2*t) k e a b
  let r := rightPart (2*t) k e a b
  have len : ∀ x, (l x).length = k := fun _ => chunk_len _ _ _
  have h : ∀ x y, verificaNaFita f (l x ++ r y) = true ↔ x = y :=
    exact_pair _ _ _ _ _ ha hb hl hr
  have sat : satisfazivel f := ⟨l (fun _ => true) ++ r (fun _ => true),(h _ _).mpr rfl⟩
  have ac : decideSAT f = true := by
    simp only [decideSAT,decide_eq_true_eq]
    exact sat
  have hv := at_hit f
  rw [ac] at hv
  obtain ⟨w,hw,ok⟩ := (yes_iff _ _).mp hv
  obtain ⟨bi,be⟩ := hr ⟨0,ht⟩
  have hs := cannot_finish _ _ _ ok _ bi
  rw [hw] at hs
  have kt : k < hit f := lt_of_le_of_lt be hs
  have big := crossing_live f k kt l r len h
  have card : Fintype.card (Fin t → Bool) = 2^t := by simp
  rw [card] at big
  exact ⟨sat,k,kt,big⟩

open Turing GoalPNP.WordBudget Polynomial
attribute [local instance] FinTM2.kFin

def cells (M : FinTM2) (c : M.Cfg) := ∑ j : M.K, (c.stk j).length

def outer (M : FinTM2) (c : Option M.Cfg) := c.bind M.step

def rate (M : FinTM2) := Fintype.card M.K * maxPushes M

theorem tape_growth (M : FinTM2) (i : ℕ) (c d : M.Cfg)
    (h : (outer M)^[i] (some c) = some d) :
    cells M d ≤ cells M c + i * rate M := by
  have e : ∀ j : M.K, (d.stk j).length ≤ (c.stk j).length + i * maxPushes M :=
    fun j => run_growth M i c d h j
  unfold cells rate
  refine (Finset.sum_le_sum (s := Finset.univ) (fun j _ => e j)).trans ?_
  rw [Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,smul_eq_mul]
  exact le_of_eq (by ring)

-- A fixed TM2 storing every live record at once, at least one cell per record
-- across ALL stacks. The initial budget refers to the original input.
theorem tape_wall (M : FinTM2) (p : Polynomial ℕ) :
    ∃ g : Fm, ∀ e : ℕ ≃ ℕ, let f := renameAll e g
      satisfazivel f ∧ ∃ k, k < hit f ∧
      ∀ (i : ℕ) (c d : M.Cfg), cells M c ≤ size g →
        (outer M)^[i] (some c) = some d →
        (runLive f k).length ≤ cells M d → p.eval (size g) < i := by
  obtain ⟨t,ht,bound⟩ := exceeds (X + p * C (rate M))
  rw [eval_add,eval_X,eval_mul,eval_C] at bound
  refine ⟨protectedNet (2*t),?_⟩
  intro e f
  obtain ⟨sat,k,early,wide⟩ := pruned_cut t ht e
  refine ⟨sat,k,early,?_⟩
  intro i c d init steps stores
  have growing := tape_growth M i c d steps
  by_contra! low
  have impossible := wide.trans (stores.trans (growing.trans
    (Nat.add_le_add init (Nat.mul_le_mul_right (rate M) low))))
  exact (Nat.not_le.mpr bound) impossible

#eval ((List.range 7).map fun k => (runLive (protectedNet 2) k).length)
#eval readLive (runLive (protectedNet 2) 6)
#eval readLive (runLive [[(0,true)],[(0,false)]] 1)
#eval readLive (runLive [] 0)
#eval readLive (runLive [[]] 0)

end Pair418
#print axioms Pair418.live_read
#print axioms Pair418.live_clock
#print axioms Pair418.live_paired
#print axioms Pair418.crossing_live
#print axioms Pair418.pruned_cut
#print axioms Pair418.tape_growth
#print axioms Pair418.tape_wall
