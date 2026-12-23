import TGLExt.Envio418.Robust
import TGLExt.Envio418.ClockBridge
set_option autoImplicit false
set_option maxHeartbeats 2400000
noncomputable section
namespace Send418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ALigacaoComORelogio Fronteira418 Gap418 Basin418

abbrev Block := Fin 3 → State
abbrev Bank := List Block
def collapse (xs : Bank) : Bank := xs.map fun x i => diagExpect (x i)

theorem collapse_twice (xs : Bank) : collapse (collapse xs) = collapse xs := by
  simp [collapse,List.map_map,Function.comp_def,diagExpect_idem]

def parallel : Maquina where
  X := Bank
  p := collapse
  T := fun _ => 1
  para := collapse_twice

def frame (f : Formula) (s : Bool) : Bank :=
  (codificaSoFormula f).map fun c i => transmit s (bits c i)

theorem frame_size (f : Formula) (s : Bool) :
    3*(frame f s).length = 3*lengthIn f := by simp [frame,lengthIn]

theorem collapse_frame (f : Formula) :
    collapse (frame f false) = frame f true := by
  simp [collapse,frame,List.map_map,Function.comp_def,transmit]

def readFrame (xs : Bank) : List Simbolo :=
  xs.map (fun x => decode (fun i => amount (x i)))

def readTag : Bank → Bool
  | [] => false
  | x::_ => decide ((x 0 0 1).re < (5/24:ℝ))

def Near (s : Bool) (c : Simbolo) (x : Block) : Prop :=
  (∀ i, |amount (x i)-amount (transmit s (bits c i))| ≤ 1/5) ∧
  |(x 0 0 1).re-(transmit s (bits c 0) 0 1).re| ≤ 1/5

def Valid (f : Formula) (s : Bool) (xs : Bank) :=
  List.Forall₂ (Near s) (codificaSoFormula f) xs

theorem exact_frame (f : Formula) (s : Bool) : Valid f s (frame f s) := by
  unfold Valid frame
  generalize codificaSoFormula f = w
  induction w with
  | nil => exact .nil
  | cons c w ih =>
    apply List.Forall₂.cons _ ih
    norm_num [Near]

theorem receive (s : Bool) (w : List Simbolo) (xs : Bank)
    (h : List.Forall₂ (Near s) w xs) : readFrame xs = w := by
  unfold readFrame
  induction h with
  | nil => rfl
  | cons step _ ih => rw [List.map_cons,robust_symbol _ s _ step.1,ih]

theorem read_valid (f : Formula) (s : Bool) (xs : Bank) (h : Valid f s xs) :
    readFrame xs = codificaSoFormula f ∧ readTag xs = s := by
  refine ⟨receive s _ _ h,?_⟩
  have hn : codificaSoFormula f ≠ [] := by
    simp [codificaSoFormula,codificaEntrada,codificaFormula]
  unfold Valid at h
  generalize codificaSoFormula f = w at hn h
  cases h with
  | nil => contradiction
  | cons step _ => exact read_stage s _ _ step.2

def bankImage (g : Solver) (q : Polynomial ℕ) (xs : Bank) : g.tm.Cfg :=
  let w := readFrame xs
  let x := Turing.initList g.tm (w.map g.inputAlphabet.invFun)
  if readTag xs then (passoDaFita g.tm)^[q.eval w.length] x else x

theorem bank_checkpoint (g : Solver) (q : Polynomial ℕ)
    (f : Formula) (s : Bool) (xs : Bank) (h : Valid f s xs) :
    bankImage g q xs = if s then path g f (q.eval (lengthIn f)) else start g f := by
  obtain ⟨a,b⟩ := read_valid f s xs h
  simp only [bankImage,a,b]
  rfl

theorem bank_start (g : Solver) (q : Polynomial ℕ) (f : Formula) :
    bankImage g q (frame f false) = start g f :=
  bank_checkpoint g q f false _ (exact_frame f false)

theorem bank_end (g : Solver) (q : Polynomial ℕ) (f : Formula) :
    bankImage g q (collapse (frame f false)) = path g f (q.eval (lengthIn f)) := by
  rw [collapse_frame]
  exact bank_checkpoint g q f true _ (exact_frame f true)

def realize_bank (g : Solver) (q : Polynomial ℕ) (hp : ∀ f, 0 < q.eval (lengthIn f))
    (fixed : Within g q) : IALDUmaTransicao g where
  fonte := parallel
  envio := fun f => frame f false
  imagem := bankImage g q
  stride := q
  inicio := bank_start g q
  completa := fun _ => rfl
  salto := by
    intro f i hi
    change i ≤ 1 at hi
    interval_cases i
    · refine ⟨_,hp f,le_rfl,?_⟩
      change bankImage g q (collapse (frame f false)) =
        (passoDaFita g.tm)^[q.eval (lengthIn f)] (bankImage g q (frame f false))
      rw [bank_end,bank_start]
      rfl
    · refine ⟨1,by decide,hp f,?_⟩
      change bankImage g q (collapse (collapse (frame f false))) =
        passoDaFita g.tm (bankImage g q (collapse (frame f false)))
      rw [collapse_twice,bank_end]
      exact ((stopped_iff _ _ _).mpr (fixed f)).symm

end Send418

#print axioms Send418.collapse_twice
#print axioms Send418.frame_size
#print axioms Send418.collapse_frame
#print axioms Send418.exact_frame
#print axioms Send418.receive
#print axioms Send418.read_valid
#print axioms Send418.bank_checkpoint
#print axioms Send418.bank_start
#print axioms Send418.bank_end
