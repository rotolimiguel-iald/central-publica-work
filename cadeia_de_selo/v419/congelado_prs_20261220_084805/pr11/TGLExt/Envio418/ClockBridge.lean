import TGLExt.Envio418.Packet
import TGLExt.Envio418.Pulse
set_option autoImplicit false
set_option maxHeartbeats 2600000
noncomputable section
namespace Send418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ALigacaoComORelogio Fronteira418 Gap418 Basin418

def imageAt (g : Solver) (q : Polynomial ℕ) (X : State) : g.tm.Cfg :=
  let w := tape X
  let x := Turing.initList g.tm (w.map g.inputAlphabet.invFun)
  if X 0 1 = 0 then (passoDaFita g.tm)^[q.eval w.length] x else x

theorem beginning (g : Solver) (q : Polynomial ℕ) (f : Formula) :
    imageAt g q (send f) = start g f := by
  simp only [imageAt,tape_send,before]
  rw [if_neg (by norm_num)]
  rfl

theorem checkpoint (g : Solver) (q : Polynomial ℕ) (f : Formula) :
    imageAt g q (diagExpect (send f)) = path g f (q.eval (lengthIn f)) := by
  simp only [imageAt,tape_stays,tape_send,after,if_pos]
  rfl

def Jump (g : Solver) (q : Polynomial ℕ) (f : Formula) (i : ℕ) : Prop :=
  ∃ r : ℕ, 0 < r ∧ r ≤ q.eval (lengthIn f) ∧
    imageAt g q (fontePsibit.p (fontePsibit.p^[i] (send f))) =
      (passoDaFita g.tm)^[r] (imageAt g q (fontePsibit.p^[i] (send f)))

theorem first_jump (g : Solver) (q : Polynomial ℕ) (f : Formula)
    (hp : 0 < q.eval (lengthIn f)) : Jump g q f 0 := by
  refine ⟨_,hp,le_rfl,?_⟩
  change imageAt g q (diagExpect (send f)) = (passoDaFita g.tm)^[q.eval (lengthIn f)]
    (imageAt g q (send f))
  rw [checkpoint, beginning]
  rfl

theorem second_jump (g : Solver) (q : Polynomial ℕ) (f : Formula)
    (hp : 0 < q.eval (lengthIn f)) :
    Jump g q f 1 ↔ ticks g f ≤ q.eval (lengthIn f) := by
  let k := q.eval (lengthIn f)
  change (∃ r : ℕ, 0 < r ∧ r ≤ k ∧
    imageAt g q (diagExpect (diagExpect (send f))) =
      (passoDaFita g.tm)^[r] (imageAt g q (diagExpect (send f)))) ↔ _
  simp only [diagExpect_idem,checkpoint]
  constructor
  · rintro ⟨r,hr,_,e⟩
    rw [← path_add] at e
    exact (first_repeat g f _ _ (Nat.lt_add_of_pos_right hr)).mp e
  · intro h
    exact ⟨1,by decide,hp,((stopped_iff g f k).mpr h).symm⟩

theorem one_tag_suffices (g : Solver) (q : Polynomial ℕ) (f : Formula)
    (hp : 0 < q.eval (lengthIn f)) :
    Jump g q f 1 ↔ g.tm.step (imageAt g q (diagExpect (send f))) = none := by
  rw [second_jump g q f hp,checkpoint,stop_tag]

def realize (g : Solver) (q : Polynomial ℕ) (hp : ∀ f, 0 < q.eval (lengthIn f))
    (fixed : ∀ f, Jump g q f 1) : IALDUmaTransicao g where
  fonte := fontePsibit
  envio := send
  imagem := imageAt g q
  stride := q
  inicio := beginning g q
  completa := fun _ => rfl
  salto := by
    intro f i hi
    change i ≤ 1 at hi
    change Jump g q f i
    interval_cases i
    · exact first_jump g q f (hp f)
    · exact fixed f

theorem same_machine (g : Solver) :
    Nonempty (IALDUmaTransicao g) ↔ Timed g := by
  constructor
  · rintro ⟨s⟩
    exact ⟨s.stride,tempo_uma_transicao g s⟩
  · rintro ⟨p,h⟩
    have pos : ∀ f, 0 < (p+1).eval (lengthIn f) := by
      intro f
      rw [Polynomial.eval_add,Polynomial.eval_one]
      omega
    refine ⟨realize g (p+1) pos (fun f => (second_jump g (p+1) f (pos f)).mpr ?_)⟩
    rw [Polynomial.eval_add,Polynomial.eval_one]
    exact (h f).trans (Nat.le_succ _)

theorem three_views (g : Solver) (c : TGLCoupling) :
    Nonempty (IALDUmaTransicao g) ↔ Nonempty (SimulacaoIALD g c) :=
  (same_machine g).trans (timed_iff_watch g c)

theorem frontier_exact :
    AFronteira ↔ ∃ g : Solver, ∃ q : Polynomial ℕ,
      ∀ f, 0 < q.eval (lengthIn f) ∧ Jump g q f 1 := by
  rw [frontier_iff_timed]
  constructor
  · rintro ⟨g,p,h⟩
    refine ⟨g,p+1,?_⟩
    intro f
    have hp : 0 < (p+1).eval (lengthIn f) := by
      rw [Polynomial.eval_add,Polynomial.eval_one]
      omega
    refine ⟨hp,(second_jump g (p+1) f hp).mpr ?_⟩
    rw [Polynomial.eval_add,Polynomial.eval_one]
    exact (h f).trans (Nat.le_succ _)
  · rintro ⟨g,q,h⟩
    exact ⟨g,q,fun f => (second_jump g q f (h f).1).mp (h f).2⟩

end Send418

#print axioms Send418.beginning
#print axioms Send418.checkpoint
#print axioms Send418.first_jump
#print axioms Send418.second_jump
#print axioms Send418.one_tag_suffices
#print axioms Send418.same_machine
#print axioms Send418.three_views
#print axioms Send418.frontier_exact
