import TGLExt.TM2Ativa418.Cells
/- Local adaptation of TGLExt.ODecisorExaustivo.lean.
   The extra control scans literal signs in reverse, then the counter
   only pays carries for free positions. The input and output are unchanged. -/
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot
inductive DK : Type
  | ent | sai | rev | esq | dir
  deriving DecidableEq, Fintype


@[reducible] def DΓ : DK → Type
  | .ent => Simbolo
  | .sai => Bool
  | .rev => Simbolo
  | .esq => Slot
  | .dir => Slot


inductive DΛ : Type
  | ini | survey | back | rst | lit | tiq | vol | dec | inc | vol2 | lim1 | lim2 | lim3 | lim4 | fim
  deriving DecidableEq, Fintype


structure Dσ : Type where
  sym : Option Simbolo
  bit : Option Slot
  sign : Bool
  cs : Bool
  ok : Bool

def dσEquiv : Dσ ≃ Option Simbolo × Option Slot × Bool × Bool × Bool where
  toFun s := (s.sym, s.bit, s.sign, s.cs, s.ok)
  invFun p := ⟨p.1, p.2.1, p.2.2.1, p.2.2.2.1, p.2.2.2.2⟩
  left_inv s := by cases s; rfl
  right_inv _ := rfl

instance : Fintype Dσ := Fintype.ofEquiv _ dσEquiv.symm

def dInit : Dσ := ⟨none, none, false, false, true⟩

def ehTick : Option Simbolo → Bool
  | some .tick => true
  | _ => false

def ehLitT : Option Simbolo → Bool
  | some .litT => true
  | _ => false

def ehLitF : Option Simbolo → Bool
  | some .litF => true
  | _ => false

def ehFimC : Option Simbolo → Bool
  | some .fimC => true
  | _ => false

def ehFimF : Option Simbolo → Bool
  | some .fimF => true
  | _ => false


def bate (x : Option Slot) (b : Bool) := x.map value == some b

def canFlip : Option Slot → Bool
  | some lo => true
  | _ => false

open Turing.TM2.Stmt in
def decM : DΛ → Turing.TM2.Stmt DΓ DΛ Dσ
  | .ini =>
      Turing.TM2.Stmt.pop DK.ent (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.push DK.rev (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.push DK.dir (fun _ => Slot.blank)
              (Turing.TM2.Stmt.goto fun _ => DΛ.ini)))
          (Turing.TM2.Stmt.goto fun _ => DΛ.survey))

  | .survey =>
    pop DK.rev (fun s x => {s with sym := x})
      (branch (fun s => s.sym.isSome)
        (push DK.ent (fun s => s.sym.getD Simbolo.tick)
          (branch (fun s => ehTick s.sym)
            (pop DK.dir (fun s x => {s with bit := x})
              (branch (fun s => s.bit.isSome)
                (push DK.esq (fun s => s.bit.getD blank) (goto fun _ => DΛ.survey))
                (goto fun _ => DΛ.survey)))
            (branch (fun s => ehLitT s.sym || ehLitF s.sym)
              (pop DK.dir (fun s x => {s with bit := x})
                (branch (fun s => s.bit.isSome)
                  (push DK.dir (fun s => mark (s.bit.getD blank) (ehLitT s.sym))
                    (load (fun _ => dInit) (goto fun _ => DΛ.back)))
                  (load (fun _ => dInit) (goto fun _ => DΛ.back))))
              (load (fun _ => dInit) (goto fun _ => DΛ.survey)))))
        (load (fun _ => dInit) (goto fun _ => DΛ.lit)))
  | .back =>
    pop DK.esq (fun s x => {s with bit := x})
      (branch (fun s => s.bit.isSome)
        (push DK.dir (fun s => s.bit.getD blank) (goto fun _ => DΛ.back))
        (goto fun _ => DΛ.survey))
  | .rst =>
      Turing.TM2.Stmt.pop DK.rev (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.push DK.ent (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.goto fun _ => DΛ.rst))
          (Turing.TM2.Stmt.load (fun s => ⟨none, none, s.sign, false, true⟩)
            (Turing.TM2.Stmt.goto fun _ => DΛ.lit)))
  | .lit =>
      Turing.TM2.Stmt.pop DK.ent (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => ehLitT s.sym)
          (Turing.TM2.Stmt.push DK.rev (fun _ => Simbolo.litT)
            (Turing.TM2.Stmt.load (fun s => ⟨none, none, true, s.cs, s.ok⟩)
              (Turing.TM2.Stmt.goto fun _ => DΛ.tiq)))
          (Turing.TM2.Stmt.branch (fun s => ehLitF s.sym)
            (Turing.TM2.Stmt.push DK.rev (fun _ => Simbolo.litF)
              (Turing.TM2.Stmt.load (fun s => ⟨none, none, false, s.cs, s.ok⟩)
                (Turing.TM2.Stmt.goto fun _ => DΛ.tiq)))
            (Turing.TM2.Stmt.branch (fun s => ehFimC s.sym)
              (Turing.TM2.Stmt.push DK.rev (fun _ => Simbolo.fimC)
                (Turing.TM2.Stmt.load (fun s => ⟨none, none, s.sign, false, s.cs && s.ok⟩)
                  (Turing.TM2.Stmt.goto fun _ => DΛ.lit)))
              (Turing.TM2.Stmt.branch (fun s => ehFimF s.sym)
                (Turing.TM2.Stmt.push DK.rev (fun _ => Simbolo.fimF)
                  (Turing.TM2.Stmt.load (fun s => ⟨none, none, s.sign, s.cs, s.ok⟩)
                    (Turing.TM2.Stmt.goto fun _ => DΛ.dec)))
                (Turing.TM2.Stmt.goto fun _ => DΛ.dec)))))
  | .tiq =>
      Turing.TM2.Stmt.pop DK.ent (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => ehTick s.sym)
          (Turing.TM2.Stmt.push DK.rev (fun _ => Simbolo.tick)
            (Turing.TM2.Stmt.pop DK.dir (fun s o => { s with bit := o })
              (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
                (Turing.TM2.Stmt.push DK.esq (fun s => s.bit.getD blank)
                  (Turing.TM2.Stmt.goto fun _ => DΛ.tiq))
                (Turing.TM2.Stmt.goto fun _ => DΛ.tiq))))
          (Turing.TM2.Stmt.push DK.ent (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.peek DK.dir (fun s o => ⟨none, none, s.sign, bate o s.sign || s.cs, s.ok⟩)
              (Turing.TM2.Stmt.goto fun _ => DΛ.vol))))
  | .vol =>
      Turing.TM2.Stmt.pop DK.esq (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
          (Turing.TM2.Stmt.push DK.dir (fun s => s.bit.getD blank)
            (Turing.TM2.Stmt.goto fun _ => DΛ.vol))
          (Turing.TM2.Stmt.goto fun _ => DΛ.lit))
  | .dec =>
      Turing.TM2.Stmt.branch (fun s => s.ok)
        (Turing.TM2.Stmt.goto fun _ => DΛ.lim1)
        (Turing.TM2.Stmt.goto fun _ => DΛ.inc)

  | .inc =>
    pop DK.dir (fun s x => {s with bit := x})
      (branch (fun s => canFlip s.bit)
        (push DK.dir (fun _ => hi) (goto fun _ => DΛ.vol2))
        (branch (fun s => s.bit.isSome)
          (push DK.esq (fun s => reset (s.bit.getD blank)) (goto fun _ => DΛ.inc))
          (goto fun _ => DΛ.lim1)))
  | .vol2 =>
      Turing.TM2.Stmt.pop DK.esq (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
          (Turing.TM2.Stmt.push DK.dir (fun s => s.bit.getD blank)
            (Turing.TM2.Stmt.goto fun _ => DΛ.vol2))
          (Turing.TM2.Stmt.goto fun _ => DΛ.rst))
  | .lim1 =>
      Turing.TM2.Stmt.pop DK.ent (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim1)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim2))
  | .lim2 =>
      Turing.TM2.Stmt.pop DK.rev (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim2)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim3))
  | .lim3 =>
      Turing.TM2.Stmt.pop DK.dir (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim3)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim4))
  | .lim4 =>
      Turing.TM2.Stmt.pop DK.esq (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
          (Turing.TM2.Stmt.goto fun _ => DΛ.lim4)
          (Turing.TM2.Stmt.goto fun _ => DΛ.fim))
  | .fim =>
      Turing.TM2.Stmt.push DK.sai (fun s => s.ok)
        (Turing.TM2.Stmt.load (fun _ => dInit) Turing.TM2.Stmt.halt)


@[reducible] def decTM : Turing.FinTM2 where
  K := DK
  k₀ := DK.ent
  k₁ := DK.sai
  Γ := DΓ
  Λ := DΛ
  main := DΛ.ini
  σ := Dσ
  initialState := dInit
  m := decM
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)



abbrev Cf := Turing.TM2.Cfg DΓ DΛ Dσ


def pil (e : List Simbolo) (s : List Bool) (r : List Simbolo) (l d : List Slot) :
    ∀ k : DK, List (DΓ k)
  | .ent => e
  | .sai => s
  | .rev => r
  | .esq => l
  | .dir => d


@[reducible] def cf (lb : DΛ) (sy : Option Simbolo) (bi : Option Slot) (sg c o : Bool)
    (e r : List Simbolo) (l d : List Slot) : Cf :=
  ⟨some lb, ⟨sy, bi, sg, c, o⟩, pil e [] r l d⟩


def Runs (n : ℕ) (a b : Cf) : Prop :=
  Nonempty (StateTransition.EvalsToInTime (Turing.TM2.step decM) a (some b) n)

namespace Runs
variable {a b c : Cf} {n m : ℕ}

theorem refl (a : Cf) : Runs 0 a a :=
  ⟨StateTransition.EvalsToInTime.refl _ _⟩

theorem one (h : Turing.TM2.step decM a = some b) : Runs 1 a b :=
  ⟨⟨⟨1, h⟩, le_rfl⟩⟩

theorem trans (h : Runs n a b) (g : Runs m b c) : Runs (n + m) a c := by
  obtain ⟨h⟩ := h
  obtain ⟨g⟩ := g
  rw [Nat.add_comm]
  exact ⟨StateTransition.EvalsToInTime.trans _ _ _ _ _ _ h g⟩

theorem mono (h : Runs n a b) (le : n ≤ m) : Runs m a b := by
  obtain ⟨h⟩ := h
  exact ⟨⟨h.toEvalsTo, h.steps_le_m.trans le⟩⟩

theorem conv {a' b' : Cf} (h : Runs n a b) (ha : a = a') (hb : b = b') (le : n ≤ m) :
    Runs m a' b' := by
  subst ha
  subst hb
  exact h.mono le

end Runs

theorem cfg_eq {c : Cf} {l' : Option DΛ} {s' : Dσ} {S' : ∀ k, List (DΓ k)}
    (hl : c.l = l') (hs : c.var = s') (hS : ∀ k, c.stk k = S' k) : c = ⟨l', s', S'⟩ := by
  cases c with
  | mk l v S =>
    have h3 : S = S' := funext hS
    subst hl
    subst hs
    subst h3
    rfl


theorem um {lb : DΛ} {s : Dσ} {S : ∀ k, List (DΓ k)} {l' : Option DΛ} {s' : Dσ}
    {S' : ∀ k, List (DΓ k)}
    (hl : (Turing.TM2.stepAux (decM lb) s S).l = l')
    (hs : (Turing.TM2.stepAux (decM lb) s S).var = s')
    (hS : ∀ k, (Turing.TM2.stepAux (decM lb) s S).stk k = S' k) :
    Runs 1 (⟨some lb, s, S⟩ : Cf) ⟨l', s', S'⟩ :=
  Runs.one (congrArg some (cfg_eq hl hs hS))

theorem cf_congr {lb : DΛ} {sy : Option Simbolo} {bi : Option Slot} {sg : Bool}
    {c c' o o' : Bool} {e e' r r' : List Simbolo} {l l' d d' : List Slot}
    (hc : c = c') (ho : o = o') (he : e = e') (hr : r = r') (hl : l = l') (hd : d = d') :
    cf lb sy bi sg c o e r l d = cf lb sy bi sg c' o' e' r' l' d' := by
  subst hc
  subst ho
  subst he
  subst hr
  subst hl
  subst hd
  rfl



theorem rep_passa {α : Type} (j : ℕ) (a : α) (r : List α) :
    List.replicate (j + 1) a ++ r = List.replicate j a ++ (a :: r) := by
  rw [List.replicate_succ', List.append_assoc]
  rfl

theorem rev_passa {α : Type} (b : α) (t l : List α) :
    (b :: t).reverse ++ l = t.reverse ++ (b :: l) := by
  rw [List.reverse_cons, List.append_assoc]
  rfl

theorem cabeca_drop : ∀ (d : List Slot) (i : ℕ), (d.drop i).head? = d[i]?
  | [], i => by simp
  | b :: r, 0 => by simp
  | b :: r, i + 1 => by simp

theorem ou3 (a b c : Bool) : (b || (a || c)) = ((a || b) || c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem e3 (a b c : Bool) : (b && (a && c)) = ((a && b) && c) := by
  cases a <;> cases b <;> cases c <;> rfl


theorem verifica_eq (F : Raw) (bs : List Slot) :
    verificaNaFita F (bs.map value) = F.all (fun C => C.any (fun p => bate bs[p.1]? p.2)) := by
  simp [verificaNaFita,bate,List.getElem?_map]
theorem ini_laco (w : List Simbolo) : ∀ (sy : Option Simbolo) (r : List Simbolo) (d : List Slot),
    Runs (w.length + 1) (cf .ini sy none false false true w r [] d)
      (cf .survey none none false false true [] (w.reverse ++ r) []
        (List.replicate w.length blank ++ d)) := by
  induction w with
  | nil =>
    intro sy r d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro sy r d
    have h1 : Runs 1 (cf .ini sy none false false true (t :: ts) r [] d)
        (cf .ini (some t) none false false true ts (t :: r) [] (blank :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) (t :: r) (blank :: d))).conv rfl
      (cf_congr rfl rfl rfl (rev_passa t ts r).symm rfl (rep_passa ts.length blank d).symm)
      (by rw [List.length_cons]; omega)

theorem rst_laco (r : List Simbolo) : ∀ (sy : Option Simbolo) (sg c o : Bool) (e : List Simbolo)
    (d : List Slot),
    Runs (r.length + 1) (cf .rst sy none sg c o e r [] d)
      (cf .lit none none sg false true (r.reverse ++ e) [] [] d) := by
  induction r with
  | nil =>
    intro sy sg c o e d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro sy sg c o e d
    have h1 : Runs 1 (cf .rst sy none sg c o e (t :: ts) [] d)
        (cf .rst (some t) none sg c o (t :: e) ts [] d) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) sg c o (t :: e) d)).conv rfl
      (cf_congr rfl rfl (rev_passa t ts e).symm rfl rfl rfl)
      (by rw [List.length_cons]; omega)

theorem lit_C (sg c o : Bool) (e r : List Simbolo) (d : List Slot) :
    Runs 1 (cf .lit none none sg c o (Simbolo.fimC :: e) r [] d)
      (cf .lit none none sg false (c && o) e (Simbolo.fimC :: r) [] d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem lit_Fim (sg c o : Bool) (e r : List Simbolo) (d : List Slot) :
    Runs 1 (cf .lit none none sg c o (Simbolo.fimF :: e) r [] d)
      (cf .dec none none sg c o e (Simbolo.fimF :: r) [] d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem tiq_laco (j : ℕ) : ∀ (sy : Option Simbolo) (bi : Option Slot) (x : Simbolo)
    (_ : ehTick (some x) = false) (e r : List Simbolo) (l d : List Slot) (sg c o : Bool),
    Runs (j + 1) (cf .tiq sy bi sg c o (List.replicate j Simbolo.tick ++ x :: e) r l d)
      (cf .vol none none sg (bate (d.drop j).head? sg || c) o (x :: e)
        (List.replicate j Simbolo.tick ++ r) ((d.take j).reverse ++ l) (d.drop j)) := by
  induction j with
  | zero =>
    intro sy bi x hx e r l d sg c o
    cases x <;> first
      | exact absurd hx (by decide)
      | exact um rfl rfl (fun q => by cases q <;> rfl)
  | succ j ih =>
    intro sy bi x hx e r l d sg c o
    cases d with
    | nil =>
      have h1 : Runs 1
          (cf .tiq sy bi sg c o (List.replicate (j + 1) Simbolo.tick ++ x :: e) r l [])
          (cf .tiq (some Simbolo.tick) none sg c o (List.replicate j Simbolo.tick ++ x :: e)
            (Simbolo.tick :: r) l []) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact (h1.trans (ih (some Simbolo.tick) none x hx e (Simbolo.tick :: r) l [] sg c o)).conv rfl
        (cf_congr (by simp) rfl rfl (rep_passa j Simbolo.tick r).symm (by simp) (by simp))
        (by omega)
    | cons b d' =>
      have h1 : Runs 1
          (cf .tiq sy bi sg c o (List.replicate (j + 1) Simbolo.tick ++ x :: e) r l (b :: d'))
          (cf .tiq (some Simbolo.tick) (some b) sg c o (List.replicate j Simbolo.tick ++ x :: e)
            (Simbolo.tick :: r) (b :: l) d') :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact (h1.trans (ih (some Simbolo.tick) (some b) x hx e (Simbolo.tick :: r) (b :: l) d'
          sg c o)).conv rfl
        (cf_congr rfl rfl rfl (rep_passa j Simbolo.tick r).symm
          (rev_passa b (d'.take j) l).symm rfl)
        (by omega)

theorem vol_laco (l : List Slot) : ∀ (bi : Option Slot) (d : List Slot) (sg c o : Bool)
    (e r : List Simbolo),
    Runs (l.length + 1) (cf .vol none bi sg c o e r l d)
      (cf .lit none none sg c o e r [] (l.reverse ++ d)) := by
  induction l with
  | nil =>
    intro bi d sg c o e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro bi d sg c o e r
    have h1 : Runs 1 (cf .vol none bi sg c o e r (b :: t) d)
        (cf .vol none (some b) sg c o e r t (b :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some b) (b :: d) sg c o e r)).conv rfl
      (cf_congr rfl rfl rfl rfl rfl (rev_passa b t d).symm)
      (by rw [List.length_cons]; omega)


theorem lit_bloco (i : ℕ) (s : Bool) (x : Simbolo) (hx : ehTick (some x) = false)
    (e r : List Simbolo) (d : List Slot) (sg c o : Bool) :
    Runs (3 * i + 3) (cf .lit none none sg c o (codificaLiteral (i, s) ++ x :: e) r [] d)
      (cf .lit none none s (bate d[i]? s || c) o (x :: e)
        ((codificaLiteral (i, s)).reverse ++ r) [] d) := by
  have h1 : Runs 1 (cf .lit none none sg c o (codificaLiteral (i, s) ++ x :: e) r [] d)
      (cf .tiq none none s c o (List.replicate i Simbolo.tick ++ x :: e)
        ((if s then Simbolo.litT else Simbolo.litF) :: r) [] d) := by
    cases s <;> exact um rfl rfl (fun q => by cases q <;> rfl)
  have h2 := tiq_laco i none none x hx e ((if s then Simbolo.litT else Simbolo.litF) :: r) [] d
    s c o
  have h3 := vol_laco ((d.take i).reverse ++ []) none (d.drop i) s
    (bate (d.drop i).head? s || c) o (x :: e)
    (List.replicate i Simbolo.tick ++ (if s then Simbolo.litT else Simbolo.litF) :: r)
  exact (h1.trans (h2.trans h3)).conv rfl
    (cf_congr (by rw [cabeca_drop]) rfl rfl (by cases s <;> simp [codificaLiteral]) rfl
      (by simp))
    (by
      have hlen : ((d.take i).reverse ++ ([] : List Slot)).length ≤ i := by
        rw [List.append_nil, List.length_reverse, List.length_take]
        omega
      omega)

theorem prox_nao_tick (C : List (ℕ × Bool)) (e : List Simbolo) :
    ∃ x e', C.flatMap codificaLiteral ++ Simbolo.fimC :: e = x :: e' ∧
      ehTick (some x) = false := by
  cases C with
  | nil => exact ⟨Simbolo.fimC, e, by simp, rfl⟩
  | cons q C' =>
    obtain ⟨i, s⟩ := q
    cases s
    · exact ⟨Simbolo.litF,
        List.replicate i Simbolo.tick ++ (C'.flatMap codificaLiteral ++ Simbolo.fimC :: e),
        by simp [List.flatMap_cons, codificaLiteral], rfl⟩
    · exact ⟨Simbolo.litT,
        List.replicate i Simbolo.tick ++ (C'.flatMap codificaLiteral ++ Simbolo.fimC :: e),
        by simp [List.flatMap_cons, codificaLiteral], rfl⟩

theorem comp_literal (q : ℕ × Bool) : (codificaLiteral q).length = q.1 + 1 := by
  simp [codificaLiteral]


theorem lits_bloco (C : List (ℕ × Bool)) : ∀ (e r : List Simbolo) (d : List Slot) (sg c o : Bool),
    ∃ sg' : Bool, Runs (3 * (C.flatMap codificaLiteral).length)
      (cf .lit none none sg c o (C.flatMap codificaLiteral ++ Simbolo.fimC :: e) r [] d)
      (cf .lit none none sg' (C.any (fun p => bate d[p.1]? p.2) || c) o (Simbolo.fimC :: e)
        ((C.flatMap codificaLiteral).reverse ++ r) [] d) := by
  induction C with
  | nil =>
    intro e r d sg c o
    exact ⟨sg, (Runs.refl _).conv rfl (cf_congr (by simp) rfl (by simp) (by simp) rfl rfl)
      (Nat.zero_le _)⟩
  | cons q C' ih =>
    intro e r d sg c o
    obtain ⟨i, s⟩ := q
    obtain ⟨x, e', hxe, hx⟩ := prox_nao_tick C' e
    have h1 := lit_bloco i s x hx e' r d sg c o
    rw [← hxe] at h1
    obtain ⟨sg', h2⟩ := ih e ((codificaLiteral (i, s)).reverse ++ r) d s (bate d[i]? s || c) o
    refine ⟨sg', (h1.trans h2).conv
      (cf_congr rfl rfl (by simp [List.flatMap_cons]) rfl rfl rfl)
      (cf_congr (ou3 _ _ _) rfl rfl (by simp [List.flatMap_cons]) rfl rfl) ?_⟩
    have hq := comp_literal (i, s)
    rw [List.flatMap_cons, List.length_append]
    omega

theorem comp_clausula (C : List (ℕ × Bool)) :
    (codificaClausula C).length = (C.flatMap codificaLiteral).length + 1 := by
  unfold codificaClausula
  rw [List.length_append]
  rfl


theorem clausula_bloco (C : List (ℕ × Bool)) (e r : List Simbolo) (d : List Slot) (sg o : Bool) :
    ∃ sg' : Bool, Runs (3 * (codificaClausula C).length)
      (cf .lit none none sg false o (codificaClausula C ++ e) r [] d)
      (cf .lit none none sg' false (C.any (fun p => bate d[p.1]? p.2) && o) e
        ((codificaClausula C).reverse ++ r) [] d) := by
  obtain ⟨sg', h1⟩ := lits_bloco C e r d sg false o
  have h2 := lit_C sg' (C.any (fun p => bate d[p.1]? p.2) || false) o e
    ((C.flatMap codificaLiteral).reverse ++ r) d
  refine ⟨sg', (h1.trans h2).conv
    (cf_congr rfl rfl (by simp [codificaClausula]) rfl rfl rfl)
    (cf_congr rfl (by rw [Bool.or_false]) rfl (by simp [codificaClausula]) rfl rfl) ?_⟩
  have hq := comp_clausula C
  omega


theorem clausulas_bloco (F : List (List (ℕ × Bool))) : ∀ (e r : List Simbolo) (d : List Slot)
    (sg o : Bool),
    ∃ sg' : Bool, Runs (3 * (F.flatMap codificaClausula).length)
      (cf .lit none none sg false o (F.flatMap codificaClausula ++ e) r [] d)
      (cf .lit none none sg' false
        (F.all (fun C => C.any (fun p => bate d[p.1]? p.2)) && o) e
        ((F.flatMap codificaClausula).reverse ++ r) [] d) := by
  induction F with
  | nil =>
    intro e r d sg o
    exact ⟨sg, (Runs.refl _).conv rfl (cf_congr rfl (by simp) (by simp) (by simp) rfl rfl)
      (Nat.zero_le _)⟩
  | cons C F' ih =>
    intro e r d sg o
    obtain ⟨sg1, h1⟩ := clausula_bloco C (F'.flatMap codificaClausula ++ e) r d sg o
    obtain ⟨sg2, h2⟩ := ih e ((codificaClausula C).reverse ++ r) d sg1
      (C.any (fun p => bate d[p.1]? p.2) && o)
    refine ⟨sg2, (h1.trans h2).conv
      (cf_congr rfl rfl (by simp [List.flatMap_cons]) rfl rfl rfl)
      (cf_congr rfl (e3 _ _ _) rfl (by simp [List.flatMap_cons]) rfl rfl) ?_⟩
    rw [List.flatMap_cons, List.length_append]
    omega

theorem comp_formula (F : List (List (ℕ × Bool))) :
    (codificaFormula F).length = (F.flatMap codificaClausula).length + 1 := by
  unfold codificaFormula
  rw [List.length_append]
  rfl


theorem varredura (F : List (List (ℕ × Bool))) (d : List Slot) (sg : Bool) :
    ∃ sg' : Bool, Runs (3 * (codificaFormula F).length)
      (cf .lit none none sg false true (codificaFormula F ++ [Simbolo.sep]) [] [] d)
      (cf .dec none none sg' false (verificaNaFita F (d.map value)) [Simbolo.sep]
        (codificaFormula F).reverse [] d) := by
  obtain ⟨sg', h1⟩ := clausulas_bloco F (Simbolo.fimF :: [Simbolo.sep]) [] d sg true
  have h2 := lit_Fim sg' false (F.all (fun C => C.any (fun p => bate d[p.1]? p.2)) && true)
    [Simbolo.sep] ((F.flatMap codificaClausula).reverse ++ []) d
  refine ⟨sg', (h1.trans h2).conv
    (cf_congr rfl rfl (by simp [codificaFormula]) rfl rfl rfl)
    (cf_congr rfl (by rw [Bool.and_true, verifica_eq]) rfl (by simp [codificaFormula]) rfl rfl)
    ?_⟩
  have hq := comp_formula F
  omega


theorem rodada (F : List (List (ℕ × Bool))) (d : List Slot) (sg c o : Bool)
    (e r : List Simbolo) (he : r.reverse ++ e = codificaFormula F ++ [Simbolo.sep]) :
    ∃ sg' : Bool, Runs (r.length + 1 + 3 * (codificaFormula F).length)
      (cf .rst none none sg c o e r [] d)
      (cf .dec none none sg' false (verificaNaFita F (d.map value)) [Simbolo.sep]
        (codificaFormula F).reverse [] d) := by
  have h1 := rst_laco r none sg c o e d
  rw [he] at h1
  obtain ⟨sg', h2⟩ := varredura F d sg
  exact ⟨sg', h1.trans h2⟩

theorem dec_sim (sg c : Bool) (e r : List Simbolo) (l d : List Slot) :
    Runs 1 (cf .dec none none sg c true e r l d) (cf .lim1 none none sg c true e r l d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem dec_nao (sg c : Bool) (e r : List Simbolo) (l d : List Slot) :
    Runs 1 (cf .dec none none sg c false e r l d) (cf .inc none none sg c false e r l d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem vol2_laco (l : List Slot) : ∀ (bi : Option Slot) (d : List Slot) (sg c o : Bool)
    (e r : List Simbolo),
    Runs (l.length + 1) (cf .vol2 none bi sg c o e r l d)
      (cf .rst none none sg c o e r [] (l.reverse ++ d)) := by
  induction l with
  | nil =>
    intro bi d sg c o e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro bi d sg c o e r
    have h1 : Runs 1 (cf .vol2 none bi sg c o e r (b :: t) d)
        (cf .vol2 none (some b) sg c o e r t (b :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some b) (b :: d) sg c o e r)).conv rfl
      (cf_congr rfl rfl rfl rfl rfl (rev_passa b t d).symm)
      (by rw [List.length_cons]; omega)



theorem lim1_laco (e : List Simbolo) : ∀ (sy : Option Simbolo) (r : List Simbolo)
    (l d : List Slot) (sg c o : Bool),
    Runs (e.length + 1) (cf .lim1 sy none sg c o e r l d)
      (cf .lim2 none none sg c o [] r l d) := by
  induction e with
  | nil =>
    intro sy r l d sg c o
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro sy r l d sg c o
    have h1 : Runs 1 (cf .lim1 sy none sg c o (t :: ts) r l d)
        (cf .lim1 (some t) none sg c o ts r l d) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) r l d sg c o)).mono (by rw [List.length_cons]; omega)

theorem lim2_laco (r : List Simbolo) : ∀ (sy : Option Simbolo) (l d : List Slot)
    (sg c o : Bool),
    Runs (r.length + 1) (cf .lim2 sy none sg c o [] r l d)
      (cf .lim3 none none sg c o [] [] l d) := by
  induction r with
  | nil =>
    intro sy l d sg c o
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro sy l d sg c o
    have h1 : Runs 1 (cf .lim2 sy none sg c o [] (t :: ts) l d)
        (cf .lim2 (some t) none sg c o [] ts l d) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) l d sg c o)).mono (by rw [List.length_cons]; omega)

theorem lim3_laco (d : List Slot) : ∀ (bi : Option Slot) (l : List Slot) (sg c o : Bool),
    Runs (d.length + 1) (cf .lim3 none bi sg c o [] [] l d)
      (cf .lim4 none none sg c o [] [] l []) := by
  induction d with
  | nil =>
    intro bi l sg c o
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro bi l sg c o
    have h1 : Runs 1 (cf .lim3 none bi sg c o [] [] l (t :: ts))
        (cf .lim3 none (some t) sg c o [] [] l ts) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) l sg c o)).mono (by rw [List.length_cons]; omega)

theorem lim4_laco (l : List Slot) : ∀ (bi : Option Slot) (sg c o : Bool),
    Runs (l.length + 1) (cf .lim4 none bi sg c o [] [] l [])
      (cf .fim none none sg c o [] [] [] []) := by
  induction l with
  | nil =>
    intro bi sg c o
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro bi sg c o
    have h1 : Runs 1 (cf .lim4 none bi sg c o [] [] (t :: ts) [])
        (cf .lim4 none (some t) sg c o [] [] ts []) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) sg c o)).mono (by rw [List.length_cons]; omega)

theorem fim_passo (sg c o : Bool) :
    Runs 1 (cf .fim none none sg c o [] [] [] []) (⟨none, dInit, pil [] [o] [] [] []⟩ : Cf) :=
  um rfl rfl (fun q => by cases q <;> rfl)


theorem limpeza (e r : List Simbolo) (l d : List Slot) (sg c o : Bool) :
    Runs (e.length + r.length + d.length + l.length + 5) (cf .lim1 none none sg c o e r l d)
      (⟨none, dInit, pil [] [o] [] [] []⟩ : Cf) :=
  ((lim1_laco e none r l d sg c o).trans ((lim2_laco r none l d sg c o).trans
    ((lim3_laco d none l sg c o).trans ((lim4_laco l none sg c o).trans
      (fim_passo sg c o))))).mono (by omega)
theorem init_eq (w : List Simbolo) :
    Turing.initList decTM w = cf .ini none none false false true w [] [] [] :=
  cfg_eq rfl rfl (fun q => by cases q <;> rfl)

theorem halt_eq (out : List Bool) :
    Turing.haltList decTM out = (⟨none, dInit, pil [] out [] [] []⟩ : Cf) :=
  cfg_eq rfl rfl (fun q => by cases q <;> rfl)


end Active418
#print axioms Active418.Runs.refl
#print axioms Active418.Runs.one
#print axioms Active418.Runs.trans
#print axioms Active418.Runs.mono
#print axioms Active418.Runs.conv
#print axioms Active418.cfg_eq
#print axioms Active418.um
#print axioms Active418.cf_congr
#print axioms Active418.rep_passa
#print axioms Active418.rev_passa
#print axioms Active418.cabeca_drop
#print axioms Active418.ou3
#print axioms Active418.e3
#print axioms Active418.verifica_eq
#print axioms Active418.ini_laco
#print axioms Active418.rst_laco
#print axioms Active418.lit_C
#print axioms Active418.lit_Fim
#print axioms Active418.tiq_laco
#print axioms Active418.vol_laco
#print axioms Active418.lit_bloco
#print axioms Active418.prox_nao_tick
#print axioms Active418.comp_literal
#print axioms Active418.lits_bloco
#print axioms Active418.comp_clausula
#print axioms Active418.clausula_bloco
#print axioms Active418.clausulas_bloco
#print axioms Active418.comp_formula
#print axioms Active418.varredura
#print axioms Active418.rodada
#print axioms Active418.dec_sim
#print axioms Active418.dec_nao
#print axioms Active418.vol2_laco
#print axioms Active418.lim1_laco
#print axioms Active418.lim2_laco
#print axioms Active418.lim3_laco
#print axioms Active418.lim4_laco
#print axioms Active418.fim_passo
#print axioms Active418.limpeza
#print axioms Active418.init_eq
#print axioms Active418.halt_eq
