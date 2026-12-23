import TGLExt.AFronteiraNaLinguaClassica
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/-!
# A máquina das mortes na fita (passo 2, segunda etapa)

O algoritmo de `TGLExt.AMaquinaDasMortes` (as mortes feitas sobre a sombra, sem repetição) escrito como
`Turing.FinTM2` do Mathlib, no alfabeto da fronteira: recebe SÓ a fórmula (`codificaSoFormula`) e escreve um bit.

* Cada cláusula vira um vetor de `2L` bits (`L` = comprimento da entrada): a letra `i` ocupa as posições `2i`
  (afirma) e `2i+1` (nega). É a `marca` da cláusula, escrita em bits.
* `mortesTM`: doze pilhas de trabalho e 38 rótulos. Uma rodada mata a letra do topo de todos os vetores:
  separa os que só afirmam (`A`), só negam (`B`) e não a têm (`C`); a tautologia sai; insere `C` e cada
  par `a ∨ b` (`ou`) na nova sombra, SEM REPETIÇÃO (comparação bit a bit com cada vetor já escrito).
  Depois de `L` rodadas a sombra é vazia ou é o vetor vazio.
* `algo f`: o mesmo algoritmo em listas, exatamente como a máquina o executa.

**Derivado.**

1. ★ `execucao`: para TODA fórmula, a máquina para em `haltList` com `[algo f]`, dentro de
   `tempo L (tamanho f)` passos, `tamanho f` = a maior sombra ao longo das rodadas. `a_saida`: o mesmo, no
   contrato `Turing.TM2OutputsInTime` do Mathlib.
2. ★ `tempo_poli`: `tempo L M ≤ 400·(L+1)³·(M+1)³`. O relógio é polinomial no comprimento da entrada e no
   tamanho da maior sombra; `tempo_mono`: monótono em `M`.

O que este módulo NÃO diz: que `algo f = decideSAT f` (isso é a ponte com a sombra, no módulo seguinte) nem
que a maior sombra é polinomial em toda fórmula (não é: casa dos pombos, Haken [KNOWN]). `AFronteira` segue
[OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaDasMortesNaFita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-! ## O algoritmo em listas, como a máquina o executa -/

/-- Liga o bit `j` do vetor. -/
def liga (v : List Bool) (j : ℕ) : List Bool := v.set j true

/-- O vetor da cláusula: `2L` bits, a letra `i` nas posições `2i` (afirma) e `2i+1` (nega). -/
def passoLit (v : List Bool) (q : ℕ × Bool) : List Bool := liga v (2 * q.1 + if q.2 then 0 else 1)

def vetor (L : ℕ) (C : List (ℕ × Bool)) : List Bool :=
  C.foldl passoLit (List.replicate (2 * L) false)

/-- Inserir sem repetir. -/
def ins (S : List (List Bool)) (r : List Bool) : List (List Bool) :=
  if r ∈ S then S else r :: S

/-- A sombra inicial. -/
def inicial (L : ℕ) (f : List (List (ℕ × Bool))) : List (List Bool) :=
  f.foldl (fun S C => ins S (vetor L C)) []

/-- Separar pela letra do topo: só afirma, só nega, sem a letra (a tautologia sai). -/
def parte (ABC : List (List Bool) × List (List Bool) × List (List Bool)) (v : List Bool) :
    List (List Bool) × List (List Bool) × List (List Bool) :=
  match v with
  | true :: false :: t => (t :: ABC.1, ABC.2.1, ABC.2.2)
  | false :: true :: t => (ABC.1, t :: ABC.2.1, ABC.2.2)
  | false :: false :: t => (ABC.1, ABC.2.1, t :: ABC.2.2)
  | _ => ABC

def ou (a b : List Bool) : List Bool := List.zipWith (· || ·) a b

/-- Os pares de um `a` com todos os `b`. -/
def comTodos (B : List (List Bool)) (S : List (List Bool)) (a : List Bool) : List (List Bool) :=
  B.foldl (fun S b => ins S (ou a b)) S

/-- Uma rodada: a morte da letra do topo. -/
def rodada (S : List (List Bool)) : List (List Bool) :=
  let ABC := S.foldl parte ([], [], [])
  ABC.1.foldl (comTodos ABC.2.1) (ABC.2.2.foldl ins [])

/-- O que a máquina escreve. -/
def algo (f : List (List (ℕ × Bool))) : Bool :=
  let L := (codificaSoFormula f).length
  (rodada^[L] (inicial L f)).isEmpty

/-! ## A máquina -/

/-- As células das pilhas de trabalho. -/
inductive Cel : Type
  | z | u | s | sy (x : Simbolo)
  deriving DecidableEq, Fintype

/-- As doze pilhas de trabalho. -/
inductive W : Type
  | E | Z | Z2 | R | R2 | S | Sd | A | B | C | Ad | Bd
  deriving DecidableEq, Fintype

inductive K : Type
  | ent | sai | w (x : W)
  deriving DecidableEq, Fintype

@[reducible] def Γ : K → Type
  | .ent => Simbolo
  | .sai => Bool
  | .w _ => Cel

inductive Ret : Type
  | parse | cc | ab
  deriving DecidableEq, Fintype

inductive Λ : Type
  | len | vol | cla | zer | zer2 | lit | tiq | bit | volR
  | cmp | rR | insV | insD | limR | insP | insQ | insR | volta
  | rod | sep | mvA | mvB | mvC | mvN | cc | ccm | ccx | ao | ai | zip | vA | vB | dA | limB
  | fin | limS | fim0 | fim1
  deriving DecidableEq, Fintype

@[ext] structure Reg : Type where
  sym : Option Simbolo
  c1 : Option Cel
  c2 : Option Cel
  pol : Bool
  eq : Bool
  achou : Bool
  ret : Ret

def regEquiv : Reg ≃ Option Simbolo × Option Cel × Option Cel × Bool × Bool × Bool × Ret where
  toFun s := (s.sym, s.c1, s.c2, s.pol, s.eq, s.achou, s.ret)
  invFun p := ⟨p.1, p.2.1, p.2.2.1, p.2.2.2.1, p.2.2.2.2.1, p.2.2.2.2.2.1, p.2.2.2.2.2.2⟩
  left_inv s := by cases s; rfl
  right_inv _ := rfl

instance : Fintype Reg := Fintype.ofEquiv _ regEquiv.symm

def r0 : Reg := ⟨none, none, none, false, true, false, .parse⟩

abbrev St := Turing.TM2.Stmt Γ Λ Reg

def cel (b : Bool) : Cel := if b then .u else .z

/-- Corpo de bloco: uma célula que não é o separador. -/
def corpo : Option Cel → Bool
  | some .s => false
  | none => false
  | _ => true

def simDe : Option Cel → Simbolo
  | some (.sy x) => x
  | _ => .tick

def ehU : Option Cel → Bool
  | some .u => true
  | _ => false

def ehZ : Option Cel → Bool
  | some .z => true
  | _ => false

def ehS : Option Cel → Bool
  | some .s => true
  | _ => false

def orC (a b : Option Cel) : Cel := if ehU a || ehU b then .u else .z

def ehTick : Option Simbolo → Bool
  | some .tick => true
  | _ => false
def ehLitT : Option Simbolo → Bool
  | some .litT => true
  | _ => false
def ehLitF : Option Simbolo → Bool
  | some .litF => true
  | _ => false
def ehFimF : Option Simbolo → Bool
  | some .fimF => true
  | _ => false

open Turing.TM2.Stmt in
/-- Mover a pilha `X` inteira para `Y`. -/
def movS (X Y : W) (lb nx : Λ) : St :=
  pop (K.w X) (fun s o => { s with c1 := o })
    (branch (fun s => s.c1.isSome)
      (push (K.w Y) (fun s => s.c1.getD .z) (goto fun _ => lb))
      (goto fun _ => nx))

open Turing.TM2.Stmt in
/-- Esvaziar a pilha `X`. -/
def limS (X : W) (lb nx : Λ) : St :=
  pop (K.w X) (fun s o => { s with c1 := o })
    (branch (fun s => s.c1.isSome) (goto fun _ => lb) (goto fun _ => nx))

open Turing.TM2.Stmt in
/-- Mover de `X` para `Y` até o separador (que é consumido). -/
def ateS (X Y : W) (lb nx : Λ) : St :=
  pop (K.w X) (fun s o => { s with c1 := o })
    (branch (fun s => corpo s.c1)
      (push (K.w Y) (fun s => s.c1.getD .z) (goto fun _ => lb))
      (goto fun _ => nx))

open Turing.TM2.Stmt in
/-- Descartar de `X` até o separador. -/
def jogaS (X : W) (lb nx : Λ) : St :=
  pop (K.w X) (fun s o => { s with c1 := o })
    (branch (fun s => corpo s.c1) (goto fun _ => lb) (goto fun _ => nx))

def chama (r : Ret) (s : Reg) : Reg := { s with ret := r, eq := true, achou := false, c2 := none }

open Turing.TM2.Stmt in
/-- O programa. -/
def prog : Λ → St
  | .len =>
      pop K.ent (fun s o => { s with sym := o })
        (branch (fun s => s.sym.isSome)
          (push (K.w .E) (fun s => Cel.sy (s.sym.getD .tick))
            (push (K.w .Z) (fun _ => Cel.z) (goto fun _ => .len)))
          (goto fun _ => .vol))
  | .vol =>
      pop (K.w .E) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome)
          (push K.ent (fun s => simDe s.c1) (goto fun _ => .vol))
          (goto fun _ => .cla))
  | .cla =>
      peek K.ent (fun s o => { s with sym := o })
        (branch (fun s => ehFimF s.sym)
          (pop K.ent (fun s _ => s) (pop K.ent (fun s _ => s) (goto fun _ => .rod)))
          (goto fun _ => .zer))
  | .zer =>
      pop (K.w .Z) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome)
          (push (K.w .Z2) (fun _ => Cel.z)
            (push (K.w .R) (fun _ => Cel.z) (push (K.w .R) (fun _ => Cel.z) (goto fun _ => .zer))))
          (goto fun _ => .zer2))
  | .zer2 => movS .Z2 .Z .zer2 .lit
  | .lit =>
      pop K.ent (fun s o => { s with sym := o })
        (branch (fun s => ehLitT s.sym)
          (load (fun s => { s with pol := true }) (goto fun _ => .tiq))
          (branch (fun s => ehLitF s.sym)
            (load (fun s => { s with pol := false }) (goto fun _ => .tiq))
            (load (chama .parse) (goto fun _ => .cmp))))
  | .tiq =>
      peek K.ent (fun s o => { s with sym := o })
        (branch (fun s => ehTick s.sym)
          (pop K.ent (fun s _ => s)
            (pop (K.w .R) (fun s o => { s with c1 := o })
              (push (K.w .R2) (fun s => s.c1.getD .z)
                (pop (K.w .R) (fun s o => { s with c1 := o })
                  (push (K.w .R2) (fun s => s.c1.getD .z) (goto fun _ => .tiq))))))
          (goto fun _ => .bit))
  | .bit =>
      branch (fun s => s.pol)
        (pop (K.w .R) (fun s _ => s) (push (K.w .R) (fun _ => Cel.u) (goto fun _ => .volR)))
        (pop (K.w .R) (fun s o => { s with c1 := o })
          (push (K.w .R2) (fun s => s.c1.getD .z)
            (pop (K.w .R) (fun s _ => s) (push (K.w .R) (fun _ => Cel.u) (goto fun _ => .volR)))))
  | .volR => movS .R2 .R .volR .lit
  | .cmp =>
      pop (K.w .S) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isNone)
          (goto fun _ => .insV)
          (branch (fun s => ehS s.c1)
            (push (K.w .Sd) (fun _ => Cel.s)
              (load (fun s => { s with achou := s.achou || s.eq, eq := true, c2 := none })
                (goto fun _ => .rR)))
            (pop (K.w .R) (fun s o => { s with c2 := o })
              (push (K.w .R2) (fun s => s.c2.getD .z)
                (push (K.w .Sd) (fun s => s.c1.getD .z)
                  (load (fun s => { s with eq := s.eq && decide (s.c1 = s.c2) })
                    (goto fun _ => .cmp)))))))
  | .rR => movS .R2 .R .rR .cmp
  | .insV => movS .Sd .S .insV .insD
  | .insD => branch (fun s => s.achou) (goto fun _ => .limR) (goto fun _ => .insP)
  | .limR => limS .R .limR .volta
  | .insP => movS .R .R2 .insP .insQ
  | .insQ => push (K.w .S) (fun _ => Cel.s) (goto fun _ => .insR)
  | .insR => movS .R2 .S .insR .volta
  | .volta =>
      branch (fun s => decide (s.ret = .parse)) (goto fun _ => .cla)
        (branch (fun s => decide (s.ret = .cc)) (goto fun _ => .cc) (goto fun _ => .ai))
  | .rod =>
      pop (K.w .Z) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome) (goto fun _ => .sep) (goto fun _ => .fin))
  | .sep =>
      pop (K.w .S) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isNone)
          (goto fun _ => .cc)
          (pop (K.w .S) (fun s o => { s with c2 := o })
            (branch (fun s => ehU s.c1 && ehZ s.c2)
              (push (K.w .A) (fun _ => Cel.s) (goto fun _ => .mvA))
              (branch (fun s => ehZ s.c1 && ehU s.c2)
                (push (K.w .B) (fun _ => Cel.s) (goto fun _ => .mvB))
                (branch (fun s => ehZ s.c1 && ehZ s.c2)
                  (push (K.w .C) (fun _ => Cel.s) (goto fun _ => .mvC))
                  (goto fun _ => .mvN))))))
  | .mvA => ateS .S .A .mvA .sep
  | .mvB => ateS .S .B .mvB .sep
  | .mvC => ateS .S .C .mvC .sep
  | .mvN => jogaS .S .mvN .sep
  | .cc =>
      peek (K.w .C) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome) (goto fun _ => .ccm) (goto fun _ => .ao))
  | .ccm => ateS .C .R .ccm .ccx
  | .ccx => load (chama .cc) (goto fun _ => .cmp)
  | .ao =>
      peek (K.w .A) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome) (goto fun _ => .ai) (goto fun _ => .limB))
  | .ai =>
      peek (K.w .B) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome) (goto fun _ => .zip) (goto fun _ => .vB))
  | .zip =>
      pop (K.w .A) (fun s o => { s with c1 := o })
        (pop (K.w .B) (fun s o => { s with c2 := o })
          (branch (fun s => ehS s.c1)
            (push (K.w .Ad) (fun _ => Cel.s)
              (push (K.w .Bd) (fun _ => Cel.s) (load (chama .ab) (goto fun _ => .vA))))
            (push (K.w .R) (fun s => orC s.c1 s.c2)
              (push (K.w .Ad) (fun s => s.c1.getD .z)
                (push (K.w .Bd) (fun s => s.c2.getD .z) (goto fun _ => .zip))))))
  | .vA => movS .Ad .A .vA .cmp
  | .vB => movS .Bd .B .vB .dA
  | .dA => jogaS .A .dA .ao
  | .limB => limS .B .limB .rod
  | .fin =>
      peek (K.w .S) (fun s o => { s with c1 := o })
        (branch (fun s => s.c1.isSome) (goto fun _ => .limS) (goto fun _ => .fim1))
  | .limS => limS .S .limS .fim0
  | .fim1 => push K.sai (fun _ => true) (load (fun _ => r0) halt)
  | .fim0 => push K.sai (fun _ => false) (load (fun _ => r0) halt)

/-- A máquina das mortes: uma `FinTM2` fixa. -/
@[reducible] def mortesTM : Turing.FinTM2 where
  K := K
  k₀ := K.ent
  k₁ := K.sai
  Γ := Γ
  Λ := Λ
  main := Λ.len
  σ := Reg
  initialState := r0
  m := prog
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)

/-! ## Configurações -/

abbrev Cf := Turing.TM2.Cfg Γ Λ Reg

/-- As doze pilhas de trabalho, com nome. -/
@[ext] structure Pi : Type where
  E : List Cel
  Z : List Cel
  Z2 : List Cel
  R : List Cel
  R2 : List Cel
  S : List Cel
  Sd : List Cel
  A : List Cel
  B : List Cel
  C : List Cel
  Ad : List Cel
  Bd : List Cel

def Pi.get (p : Pi) : W → List Cel
  | .E => p.E | .Z => p.Z | .Z2 => p.Z2 | .R => p.R | .R2 => p.R2 | .S => p.S | .Sd => p.Sd
  | .A => p.A | .B => p.B | .C => p.C | .Ad => p.Ad | .Bd => p.Bd

def Pi.set (p : Pi) : W → List Cel → Pi
  | .E, v => { p with E := v } | .Z, v => { p with Z := v } | .Z2, v => { p with Z2 := v }
  | .R, v => { p with R := v } | .R2, v => { p with R2 := v } | .S, v => { p with S := v }
  | .Sd, v => { p with Sd := v } | .A, v => { p with A := v } | .B, v => { p with B := v }
  | .C, v => { p with C := v } | .Ad, v => { p with Ad := v } | .Bd, v => { p with Bd := v }

@[simp] theorem get_set_self (p : Pi) (X : W) (v : List Cel) : (p.set X v).get X = v := by
  cases X <;> rfl

@[simp] theorem get_set_ne (p : Pi) (X Y : W) (v : List Cel) (h : Y ≠ X) :
    (p.set X v).get Y = p.get Y := by
  cases X <;> cases Y <;> first | rfl | exact absurd rfl h

@[simp] theorem set_set_self (p : Pi) (X : W) (v v' : List Cel) :
    (p.set X v).set X v' = p.set X v' := by
  cases X <;> rfl

theorem set_get (p : Pi) (X : W) : p.set X (p.get X) = p := by
  cases X <;> rfl

theorem set_comm (p : Pi) (X Y : W) (a b : List Cel) (h : X ≠ Y) :
    (p.set X a).set Y b = (p.set Y b).set X a := by
  cases X <;> cases Y <;> first | exact absurd rfl h | rfl

def stks (e : List Simbolo) (o : List Bool) (p : Pi) : ∀ k : K, List (Γ k)
  | .ent => e
  | .sai => o
  | .w x => p.get x

@[reducible] def cfg (lb : Λ) (σ : Reg) (e : List Simbolo) (p : Pi) : Cf :=
  ⟨some lb, σ, stks e [] p⟩

def Runs (n : ℕ) (a b : Cf) : Prop :=
  Nonempty (StateTransition.EvalsToInTime (Turing.TM2.step prog) a (some b) n)

namespace Runs
variable {a b c : Cf} {n m : ℕ}

theorem refl (a : Cf) : Runs 0 a a :=
  ⟨StateTransition.EvalsToInTime.refl _ _⟩

theorem one (h : Turing.TM2.step prog a = some b) : Runs 1 a b :=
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

theorem upd_stks (e : List Simbolo) (o : List Bool) (p : Pi) (X : W) (v : List Cel) :
    Function.update (stks e o p) (K.w X) v = stks e o (p.set X v) := by
  funext k
  cases k with
  | ent => rfl
  | sai => rfl
  | w Y =>
    by_cases h : Y = X
    · subst h
      simp [stks]
    · rw [Function.update_of_ne (by simpa using h)]
      simp [stks, get_set_ne p X Y v h]

theorem upd_ent (e : List Simbolo) (o : List Bool) (p : Pi) (v : List Simbolo) :
    Function.update (stks e o p) K.ent v = stks v o p := by
  funext k
  cases k with
  | ent => rfl
  | sai => rfl
  | w Y => rfl

theorem upd_sai (e : List Simbolo) (o : List Bool) (p : Pi) (v : List Bool) :
    Function.update (stks e o p) K.sai v = stks e v p := by
  funext k
  cases k with
  | ent => rfl
  | sai => rfl
  | w Y => rfl

/-! ## As instruções, uma a uma -/

section Passo
open Turing.TM2

variable (e : List Simbolo) (o : List Bool) (p : Pi) (σ : Reg)

theorem s_popW (X : W) (f : Reg → Option Cel → Reg) (q : St) :
    stepAux (Stmt.pop (K.w X) f q) σ (stks e o p) =
      stepAux q (f σ (p.get X).head?) (stks e o (p.set X (p.get X).tail)) := by
  show stepAux q _ (Function.update (stks e o p) (K.w X) (p.get X).tail) = _
  rw [upd_stks]
  rfl

theorem s_peekW (X : W) (f : Reg → Option Cel → Reg) (q : St) :
    stepAux (Stmt.peek (K.w X) f q) σ (stks e o p) = stepAux q (f σ (p.get X).head?) (stks e o p) :=
  rfl

theorem s_pushW (X : W) (f : Reg → Cel) (q : St) :
    stepAux (Stmt.push (K.w X) f q) σ (stks e o p) =
      stepAux q σ (stks e o (p.set X (f σ :: p.get X))) := by
  show stepAux q σ (Function.update (stks e o p) (K.w X) (f σ :: p.get X)) = _
  rw [upd_stks]

theorem s_popE (f : Reg → Option Simbolo → Reg) (q : St) :
    stepAux (Stmt.pop K.ent f q) σ (stks e o p) = stepAux q (f σ e.head?) (stks e.tail o p) := by
  show stepAux q _ (Function.update (stks e o p) K.ent e.tail) = _
  rw [upd_ent]
  rfl

theorem s_peekE (f : Reg → Option Simbolo → Reg) (q : St) :
    stepAux (Stmt.peek K.ent f q) σ (stks e o p) = stepAux q (f σ e.head?) (stks e o p) := rfl

theorem s_pushE (f : Reg → Simbolo) (q : St) :
    stepAux (Stmt.push K.ent f q) σ (stks e o p) = stepAux q σ (stks (f σ :: e) o p) := by
  show stepAux q σ (Function.update (stks e o p) K.ent (f σ :: e)) = _
  rw [upd_ent]

theorem s_pushO (f : Reg → Bool) (q : St) :
    stepAux (Stmt.push K.sai f q) σ (stks e o p) = stepAux q σ (stks e (f σ :: o) p) := by
  show stepAux q σ (Function.update (stks e o p) K.sai (f σ :: o)) = _
  rw [upd_sai]

theorem s_load (f : Reg → Reg) (q : St) (S : ∀ k, List (Γ k)) :
    stepAux (Stmt.load f q) σ S = stepAux q (f σ) S := rfl

theorem s_branch (c : Reg → Bool) (q1 q2 : St) (S : ∀ k, List (Γ k)) :
    stepAux (Stmt.branch c q1 q2) σ S = if c σ then stepAux q1 σ S else stepAux q2 σ S := by
  show (cond (c σ) _ _) = _
  cases c σ <;> rfl

theorem s_goto (l : Reg → Λ) (S : ∀ k, List (Γ k)) :
    stepAux (Stmt.goto l) σ S = ⟨some (l σ), σ, S⟩ := rfl

theorem s_halt (S : ∀ k, List (Γ k)) :
    stepAux (Stmt.halt : St) σ S = ⟨none, σ, S⟩ := rfl

end Passo

theorem passo (lb : Λ) (σ : Reg) (e : List Simbolo) (o : List Bool) (p : Pi) :
    Turing.TM2.step prog ⟨some lb, σ, stks e o p⟩ =
      some (Turing.TM2.stepAux (prog lb) σ (stks e o p)) :=
  rfl

theorem cfg_P {lb : Λ} {σ : Reg} {e : List Simbolo} {p p' : Pi} (h : p = p') :
    cfg lb σ e p = cfg lb σ e p' := by rw [h]

/-! ## Laços genéricos -/

theorem mov_laco (X Y : W) (hXY : X ≠ Y) (lb nx : Λ) (hp : prog lb = movS X Y lb nx) :
    ∀ (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi), p.get X = l →
      Runs (l.length + 1) (cfg lb σ e p)
        (cfg nx { σ with c1 := none } e ((p.set X []).set Y (l.reverse ++ p.get Y))) := by
  intro l
  induction l with
  | nil =>
    intro σ e p hX
    apply Runs.one
    rw [passo, hp]
    simp only [movS, s_popW, s_branch, s_goto, hX, List.head?_nil, Option.isSome_none,
      Bool.false_eq_true, if_false, List.tail_nil, List.reverse_nil, List.nil_append]
    congr 3
    rw [← hX, set_get, ← get_set_ne p X Y (p.get X) (Ne.symm hXY), set_get, set_get]
  | cons c l ih =>
    intro σ e p hX
    have h1 : Runs 1 (cfg lb σ e p)
        (cfg lb { σ with c1 := some c } e ((p.set X l).set Y (c :: p.get Y))) := by
      apply Runs.one
      rw [passo, hp]
      simp only [movS, s_popW, s_pushW, s_branch, s_goto, hX, List.head?_cons, Option.isSome_some,
        if_true, List.tail_cons, Option.getD_some, get_set_ne p X Y l (Ne.symm hXY)]
    have h2 := ih { σ with c1 := some c } e ((p.set X l).set Y (c :: p.get Y))
      (by rw [get_set_ne _ _ _ _ hXY, get_set_self])
    refine (h1.trans h2).conv rfl (cfg_P ?_) (by simp; omega)
    rw [get_set_self, set_comm _ Y X _ _ (Ne.symm hXY), set_set_self, set_set_self]
    simp

theorem mov (X Y : W) (hXY : X ≠ Y) (lb nx : Λ) (hp : prog lb = movS X Y lb nx) (σ : Reg)
    (e : List Simbolo) (p : Pi) :
    Runs ((p.get X).length + 1) (cfg lb σ e p)
      (cfg nx { σ with c1 := none } e ((p.set X []).set Y ((p.get X).reverse ++ p.get Y))) :=
  mov_laco X Y hXY lb nx hp _ σ e p rfl

theorem lim_laco (X : W) (lb nx : Λ) (hp : prog lb = limS X lb nx) :
    ∀ (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi), p.get X = l →
      Runs (l.length + 1) (cfg lb σ e p) (cfg nx { σ with c1 := none } e (p.set X [])) := by
  intro l
  induction l with
  | nil =>
    intro σ e p hX
    apply Runs.one
    rw [passo, hp]
    simp only [limS, s_popW, s_branch, s_goto, hX, List.head?_nil, Option.isSome_none,
      Bool.false_eq_true, if_false, List.tail_nil]
  | cons c l ih =>
    intro σ e p hX
    have h1 : Runs 1 (cfg lb σ e p) (cfg lb { σ with c1 := some c } e (p.set X l)) := by
      apply Runs.one
      rw [passo, hp]
      simp only [limS, s_popW, s_branch, s_goto, hX, List.head?_cons, Option.isSome_some,
        if_true, List.tail_cons]
    have h2 := ih { σ with c1 := some c } e (p.set X l) (by rw [get_set_self])
    refine (h1.trans h2).conv rfl (cfg_P ?_) (by simp; omega)
    rw [set_set_self]

theorem lim (X : W) (lb nx : Λ) (hp : prog lb = limS X lb nx) (σ : Reg) (e : List Simbolo)
    (p : Pi) :
    Runs ((p.get X).length + 1) (cfg lb σ e p) (cfg nx { σ with c1 := none } e (p.set X [])) :=
  lim_laco X lb nx hp _ σ e p rfl

/-- Células de corpo (não separador). -/
def SemS (l : List Cel) : Prop := ∀ c ∈ l, c ≠ Cel.s

theorem corpo_de (c : Cel) (h : c ≠ Cel.s) : corpo (some c) = true := by
  cases c <;> simp_all [corpo]

theorem ate_laco (X Y : W) (hXY : X ≠ Y) (lb nx : Λ) (hp : prog lb = ateS X Y lb nx) :
    ∀ (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi) (r : List Cel), SemS l →
      p.get X = l ++ Cel.s :: r →
      Runs (l.length + 1) (cfg lb σ e p)
        (cfg nx { σ with c1 := some Cel.s } e ((p.set X r).set Y (l.reverse ++ p.get Y))) := by
  intro l
  induction l with
  | nil =>
    intro σ e p r _ hX
    apply Runs.one
    rw [passo, hp]
    simp only [ateS, s_popW, s_branch, s_goto, hX, List.nil_append, List.head?_cons, corpo,
      Bool.false_eq_true, if_false, List.tail_cons, List.reverse_nil]
    congr 3
    rw [← get_set_ne p X Y r (Ne.symm hXY), set_get]
  | cons c l ih =>
    intro σ e p r hS hX
    have hc : c ≠ Cel.s := hS c List.mem_cons_self
    have h1 : Runs 1 (cfg lb σ e p)
        (cfg lb { σ with c1 := some c } e ((p.set X (l ++ Cel.s :: r)).set Y (c :: p.get Y))) := by
      apply Runs.one
      rw [passo, hp]
      simp only [ateS, s_popW, s_pushW, s_branch, s_goto, hX, List.cons_append, List.head?_cons,
        corpo_de c hc, if_true, List.tail_cons, Option.getD_some,
        get_set_ne p X Y _ (Ne.symm hXY)]
    have h2 := ih { σ with c1 := some c } e ((p.set X (l ++ Cel.s :: r)).set Y (c :: p.get Y)) r
      (fun d hd => hS d (List.mem_cons_of_mem _ hd))
      (by rw [get_set_ne _ _ _ _ hXY, get_set_self])
    refine (h1.trans h2).conv rfl (cfg_P ?_) (by simp; omega)
    rw [get_set_self, set_comm _ Y X _ _ (Ne.symm hXY), set_set_self, set_set_self]
    simp

theorem joga_laco (X : W) (lb nx : Λ) (hp : prog lb = jogaS X lb nx) :
    ∀ (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi) (r : List Cel), SemS l →
      p.get X = l ++ Cel.s :: r →
      Runs (l.length + 1) (cfg lb σ e p) (cfg nx { σ with c1 := some Cel.s } e (p.set X r)) := by
  intro l
  induction l with
  | nil =>
    intro σ e p r _ hX
    apply Runs.one
    rw [passo, hp]
    simp only [jogaS, s_popW, s_branch, s_goto, hX, List.nil_append, List.head?_cons, corpo,
      Bool.false_eq_true, if_false, List.tail_cons]
  | cons c l ih =>
    intro σ e p r hS hX
    have hc : c ≠ Cel.s := hS c List.mem_cons_self
    have h1 : Runs 1 (cfg lb σ e p)
        (cfg lb { σ with c1 := some c } e (p.set X (l ++ Cel.s :: r))) := by
      apply Runs.one
      rw [passo, hp]
      simp only [jogaS, s_popW, s_branch, s_goto, hX, List.cons_append, List.head?_cons,
        corpo_de c hc, if_true, List.tail_cons]
    have h2 := ih { σ with c1 := some c } e (p.set X (l ++ Cel.s :: r)) r
      (fun d hd => hS d (List.mem_cons_of_mem _ hd)) (by rw [get_set_self])
    refine (h1.trans h2).conv rfl (cfg_P ?_) (by simp; omega)
    rw [set_set_self]


/-! ## A inserção sem repetição -/

theorem cfg_eq {lb : Λ} {σ σ' : Reg} {e : List Simbolo} {p p' : Pi} (h1 : σ = σ') (h2 : p = p') :
    cfg lb σ e p = cfg lb σ' e p' := by rw [h1, h2]

def blocos (S : List (List Bool)) : List Cel := S.flatMap fun v => v.map cel ++ [Cel.s]

def blocosR (S : List (List Bool)) : List Cel := S.flatMap fun v => v.reverse.map cel ++ [Cel.s]

theorem blocos_cons (v : List Bool) (S : List (List Bool)) :
    blocos (v :: S) = v.map cel ++ Cel.s :: blocos S := by
  simp [blocos]

theorem blocosR_cons (v : List Bool) (S : List (List Bool)) :
    blocosR (v :: S) = v.reverse.map cel ++ Cel.s :: blocosR S := by
  simp [blocosR]

theorem len_blocos (ℓ : ℕ) : ∀ (S : List (List Bool)), (∀ v ∈ S, v.length = ℓ) →
    (blocos S).length = S.length * (ℓ + 1)
  | [], _ => by simp [blocos]
  | v :: S, h => by
    rw [blocos_cons, List.length_append, List.length_map, List.length_cons,
      len_blocos ℓ S (fun w hw => h w (List.mem_cons_of_mem _ hw)), h v List.mem_cons_self,
      List.length_cons]
    ring

theorem len_blocosR (ℓ : ℕ) : ∀ (S : List (List Bool)), (∀ v ∈ S, v.length = ℓ) →
    (blocosR S).length = S.length * (ℓ + 1)
  | [], _ => by simp [blocosR]
  | v :: S, h => by
    rw [blocosR_cons, List.length_append, List.length_map, List.length_reverse, List.length_cons,
      len_blocosR ℓ S (fun w hw => h w (List.mem_cons_of_mem _ hw)), h v List.mem_cons_self,
      List.length_cons]
    ring

theorem semS_map (v : List Bool) : SemS (v.map cel) := by
  intro c hc
  obtain ⟨b, _, rfl⟩ := List.mem_map.mp hc
  cases b <;> simp [cel]

theorem ehS_cel (x : Bool) : ehS (some (cel x)) = false := by cases x <;> rfl

theorem dec_cel (x y : Bool) : decide (some (cel x) = some (cel y)) = decide (x = y) := by
  cases x <;> cases y <;> rfl

/-- O registrador no fim de um bloco comparado. -/
def fimBloco (σ : Reg) (b : Bool) : Reg := { σ with c1 := some Cel.s, c2 := none, eq := true, achou := σ.achou || (σ.eq && b) }

theorem cmp_bloco : ∀ (v r : List Bool) (σ : Reg) (e : List Simbolo) (p : Pi)
    (rest q acc : List Cel), v.length = r.length → p.S = v.map cel ++ Cel.s :: rest →
    p.R = r.map cel → p.R2 = q → p.Sd = acc →
    Runs (v.length + 1) (cfg .cmp σ e p)
      (cfg .rR (fimBloco σ (decide (v = r))) e
        { p with S := rest, R := [], R2 := (r.map cel).reverse ++ q, Sd := Cel.s :: (v.map cel).reverse ++ acc })
  | [], r, σ, e, p, rest, q, acc, hl, hS, hR, hR2, hSd => by
    have hr : r = [] := List.eq_nil_of_length_eq_zero (by simpa using hl.symm)
    subst hr
    apply Runs.one
    rw [passo]
    simp only [prog, s_popW, s_pushW, s_branch, s_goto, s_load, Pi.get, hS, List.map_nil,
      List.nil_append, List.head?_cons, Option.isNone_some, ehS, Bool.false_eq_true, if_false,
      if_true, List.tail_cons]
    refine congrArg some (cfg_eq ?_ ?_)
    · apply Reg.ext <;> simp [fimBloco]
    · apply Pi.ext <;> simp_all [Pi.set, Pi.get]
  | x :: v, r, σ, e, p, rest, q, acc, hl, hS, hR, hR2, hSd => by
    obtain ⟨y, r', rfl⟩ : ∃ y r', r = y :: r' := by
      cases r with
      | nil => simp at hl
      | cons y r' => exact ⟨y, r', rfl⟩
    have hl' : v.length = r'.length := by simpa using hl
    have h1 : Runs 1 (cfg .cmp σ e p)
        (cfg .cmp { σ with c1 := some (cel x), c2 := some (cel y), eq := σ.eq && decide (x = y) } e
          { p with S := v.map cel ++ Cel.s :: rest, R := r'.map cel, R2 := cel y :: q, Sd := cel x :: acc }) := by
      apply Runs.one
      rw [passo]
      simp only [prog, s_popW, s_pushW, s_branch, s_goto, s_load, Pi.get, hS, List.map_cons,
        List.cons_append, List.head?_cons, Option.isNone_some, ehS_cel, Bool.false_eq_true,
        if_false, List.tail_cons]
      simp only [Pi.set, hR, List.map_cons, List.head?_cons, List.tail_cons, Option.getD_some,
        dec_cel, hR2, hSd]
    refine (h1.trans (cmp_bloco v r' _ e _ rest (cel y :: q) (cel x :: acc) hl' rfl rfl rfl rfl)).conv
      rfl ?_ (by simp; omega)
    refine cfg_eq ?_ ?_
    · apply Reg.ext <;> simp [fimBloco]
      cases σ.achou <;> cases σ.eq <;> by_cases hxy : x = y <;> simp [hxy]
    · apply Pi.ext <;> simp

/-- O registrador depois da inserção. -/
def depoisIns (σ : Reg) (ret : Ret) (a : Bool) : Reg :=
  { σ with ret := ret, eq := true, achou := a, c2 := none, c1 := none }

theorem cmp_todos (r : List Bool) : ∀ (S' : List (List Bool)) (σ : Reg) (e : List Simbolo)
    (p : Pi) (acc : List Cel), σ.eq = true → σ.c2 = none → (∀ v ∈ S', v.length = r.length) →
    p.S = blocos S' → p.R = r.map cel → p.R2 = [] → p.Sd = acc →
    Runs (S'.length * (2 * r.length + 2) + 1) (cfg .cmp σ e p)
      (cfg .insV { σ with c1 := none, achou := σ.achou || decide (r ∈ S') } e
        { p with S := [], Sd := (blocos S').reverse ++ acc })
  | [], σ, e, p, acc, _, _, _, hS, _, _, hSd => by
    refine (Runs.one ?_).mono (by simp)
    rw [passo]
    simp only [prog, s_popW, s_branch, s_goto, Pi.get, hS, blocos, List.flatMap_nil,
      List.head?_nil, Option.isNone_none, if_true, List.tail_nil]
    refine congrArg some (cfg_eq ?_ ?_)
    · apply Reg.ext <;> simp
    · apply Pi.ext <;> simp_all [Pi.set, Pi.get]
  | v :: S', σ, e, p, acc, heq, hc2, hlen, hS, hR, hR2, hSd => by
    have hv := hlen v List.mem_cons_self
    refine ((cmp_bloco v r σ e p (blocos S') [] acc hv (by rw [hS, blocos_cons]) hR hR2 hSd).trans
      ((mov .R2 .R (by decide) .rR .cmp rfl _ e _).trans
      (cmp_todos r S' _ e _ (Cel.s :: (v.map cel).reverse ++ acc) rfl rfl
        (fun w hw => hlen w (List.mem_cons_of_mem _ hw)) rfl ?_ rfl rfl))).conv rfl ?_ ?_
    · simp [Pi.set, Pi.get]
    · refine cfg_eq ?_ ?_
      · apply Reg.ext <;> simp [fimBloco, heq, hc2]
        by_cases h : r ∈ S'
        · simp [h]
        · by_cases h' : v = r
          · subst h'; simp
          · have h'' : r ≠ v := fun hh => h' hh.symm
            simp [h, h', h'']
      · apply Pi.ext <;> simp [Pi.set, Pi.get, blocos_cons, hR, hR2]
    · simp only [List.length_cons, List.length_append, List.length_reverse, List.length_map,
        List.length_nil, Pi.get, hv]
      ring_nf
      omega

/-- O custo da inserção. -/
def cIns (m ℓ : ℕ) : ℕ := 3 * m * (ℓ + 1) + 2 * ℓ + 6

theorem insD_sim (σ : Reg) (e : List Simbolo) (p : Pi) (h : σ.achou = true) :
    Runs 1 (cfg .insD σ e p) (cfg .limR σ e p) := by
  apply Runs.one
  rw [passo]
  simp [prog, s_branch, s_goto, h]

theorem insD_nao (σ : Reg) (e : List Simbolo) (p : Pi) (h : σ.achou = false) :
    Runs 1 (cfg .insD σ e p) (cfg .insP σ e p) := by
  apply Runs.one
  rw [passo]
  simp [prog, s_branch, s_goto, h]

theorem insQ_passo (σ : Reg) (e : List Simbolo) (p : Pi) :
    Runs 1 (cfg .insQ σ e p) (cfg .insR σ e (p.set .S (Cel.s :: p.S))) := by
  apply Runs.one
  rw [passo]
  simp only [prog, s_pushW, s_goto]
  rfl

theorem ins_rotina (r : List Bool) (S' : List (List Bool)) (ret : Ret) (σ : Reg)
    (e : List Simbolo) (p : Pi) (hlen : ∀ v ∈ S', v.length = r.length)
    (hS : p.S = blocos S') (hR : p.R = r.map cel) (hR2 : p.R2 = []) (hSd : p.Sd = []) :
    Runs (cIns S'.length r.length) (cfg .cmp (chama ret σ) e p)
      (cfg .volta (depoisIns σ ret (decide (r ∈ S'))) e
        { p with S := blocos (ins S' r), R := [] }) := by
  have h1 := cmp_todos r S' (chama ret σ) e p [] rfl rfl hlen hS hR hR2 hSd
  have hb := len_blocos r.length S' hlen
  by_cases hin : r ∈ S'
  · refine ((h1.trans (mov .Sd .S (by decide) .insV .insD rfl _ e _)).trans
      ((insD_sim _ e _ ?_).trans (lim .R .limR .volta rfl _ e _))).conv rfl ?_ ?_
    · simp [chama, hin]
    · refine cfg_eq ?_ ?_
      · apply Reg.ext <;> simp [depoisIns, chama, hin]
      · apply Pi.ext <;> simp [Pi.set, Pi.get, ins, hin, hR2, hSd]
    · simp only [Pi.get, Pi.set, List.length_append, List.length_reverse, List.length_nil, hR,
        List.length_map, hb, cIns]
      nlinarith
  · refine ((h1.trans (mov .Sd .S (by decide) .insV .insD rfl _ e _)).trans
      ((insD_nao _ e _ ?_).trans ((mov .R .R2 (by decide) .insP .insQ rfl _ e _).trans
        ((insQ_passo _ e _).trans (mov .R2 .S (by decide) .insR .volta rfl _ e _))))).conv rfl ?_ ?_
    · simp [chama, hin]
    · refine cfg_eq ?_ ?_
      · apply Reg.ext <;> simp [depoisIns, chama, hin]
      · apply Pi.ext <;> simp [Pi.set, Pi.get, ins, hin, hR, hR2, hSd, blocos_cons]
    · simp only [Pi.get, Pi.set, List.length_append, List.length_reverse, List.length_nil, hR,
        List.length_map, hb, cIns, List.length_cons, hR2]
      nlinarith


/-! ## A rodada: separar pela letra do topo -/

theorem volta_parse (σ : Reg) (e : List Simbolo) (p : Pi) (h : σ.ret = .parse) :
    Runs 1 (cfg .volta σ e p) (cfg .cla σ e p) := by
  apply Runs.one; rw [passo]; simp [prog, s_branch, s_goto, h]

theorem volta_cc (σ : Reg) (e : List Simbolo) (p : Pi) (h : σ.ret = .cc) :
    Runs 1 (cfg .volta σ e p) (cfg .cc σ e p) := by
  apply Runs.one; rw [passo]; simp [prog, s_branch, s_goto, h]

theorem volta_ab (σ : Reg) (e : List Simbolo) (p : Pi) (h : σ.ret = .ab) :
    Runs 1 (cfg .volta σ e p) (cfg .ai σ e p) := by
  apply Runs.one; rw [passo]; simp [prog, s_branch, s_goto, h]

theorem cel_t : cel true = Cel.u := rfl
theorem cel_f : cel false = Cel.z := rfl

theorem sep_passo (x y : Bool) (rest : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi)
    (hS : p.S = cel x :: cel y :: rest) :
    Runs 1 (cfg .sep σ e p)
      (match x, y with
        | true, false => cfg .mvA { σ with c1 := some (cel x), c2 := some (cel y) } e
            { p with S := rest, A := Cel.s :: p.A }
        | false, true => cfg .mvB { σ with c1 := some (cel x), c2 := some (cel y) } e
            { p with S := rest, B := Cel.s :: p.B }
        | false, false => cfg .mvC { σ with c1 := some (cel x), c2 := some (cel y) } e
            { p with S := rest, C := Cel.s :: p.C }
        | true, true => cfg .mvN { σ with c1 := some (cel x), c2 := some (cel y) } e
            { p with S := rest }) := by
  apply Runs.one
  rw [passo]
  cases x <;> cases y <;>
    simp only [prog, s_popW, s_pushW, s_branch, s_goto, s_load, get_set_self, hS, List.head?_cons,
      List.tail_cons, Option.isNone_some, cel, ehU, ehZ, Bool.false_eq_true, if_false, if_true,
      Bool.and_true, Bool.and_false, Bool.true_and, Bool.false_and, Pi.get] <;> rfl

theorem sep_fim (σ : Reg) (e : List Simbolo) (p : Pi) (hS : p.S = []) :
    Runs 1 (cfg .sep σ e p) (cfg .cc { σ with c1 := none } e p) := by
  apply Runs.one
  rw [passo]
  simp only [prog, s_popW, s_branch, s_goto, Pi.get, hS, List.head?_nil, Option.isNone_none,
    if_true, List.tail_nil]
  refine congrArg some (cfg_eq rfl ?_)
  rw [← hS]
  exact set_get p .S

abbrev Tri := List (List Bool) × List (List Bool) × List (List Bool)

def comABC (p : Pi) (abc : Tri) : Pi :=
  { p with A := blocosR abc.1, B := blocosR abc.2.1, C := blocosR abc.2.2 }

theorem separa : ∀ (S' : List (List Bool)) (ℓ : ℕ) (σ : Reg) (e : List Simbolo) (p : Pi) (abc : Tri),
    (∀ v ∈ S', v.length = ℓ + 2) → p.S = blocos S' → p.A = blocosR abc.1 →
    p.B = blocosR abc.2.1 → p.C = blocosR abc.2.2 →
    ∃ σ' : Reg, Runs (S'.length * (ℓ + 2) + 1) (cfg .sep σ e p)
      (cfg .cc σ' e { comABC p (S'.foldl parte abc) with S := [] })
  | [], ℓ, σ, e, p, abc, _, hS, hA, hB, hC => by
    refine ⟨_, (sep_fim σ e p (by simpa [blocos] using hS)).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [comABC, hA, hB, hC, hS, blocos]
  | v :: S', ℓ, σ, e, p, abc, hlen, hS, hA, hB, hC => by
    obtain ⟨x, y, t, rfl⟩ : ∃ x y t, v = x :: y :: t := by
      have h := hlen v List.mem_cons_self
      match v, h with
      | x :: y :: t, _ => exact ⟨x, y, t, rfl⟩
    have ht : t.length = ℓ := by simpa using hlen _ List.mem_cons_self
    have hS' : p.S = cel x :: cel y :: (t.map cel ++ Cel.s :: blocos S') := by
      rw [hS, blocos_cons]; simp
    have hrest : ∀ w ∈ S', w.length = ℓ + 2 := fun w hw => hlen w (List.mem_cons_of_mem _ hw)
    have h1 := sep_passo x y _ σ e p hS'
    cases x <;> cases y
    · -- sem a letra
      obtain ⟨σ2, h3⟩ := separa S' ℓ { σ with c1 := some Cel.s, c2 := some (cel false) } e
        { p with S := blocos S', C := (t.map cel).reverse ++ Cel.s :: p.C }
        (abc.1, abc.2.1, t :: abc.2.2) hrest rfl hA hB
        (by simp [hC, blocosR_cons, List.map_reverse])
      refine ⟨σ2, (h1.trans ((ate_laco .S .C (by decide) .mvC .sep rfl (t.map cel) _ e _
        (blocos S') (semS_map t) rfl).trans h3)).conv rfl (cfg_eq rfl ?_) ?_⟩
      · apply Pi.ext <;> simp [comABC, Pi.set, Pi.get, parte]
      · simp [ht]; ring_nf; omega
    · -- só nega
      obtain ⟨σ2, h3⟩ := separa S' ℓ { σ with c1 := some Cel.s, c2 := some (cel true) } e
        { p with S := blocos S', B := (t.map cel).reverse ++ Cel.s :: p.B }
        (abc.1, t :: abc.2.1, abc.2.2) hrest rfl hA
        (by simp [hB, blocosR_cons, List.map_reverse]) hC
      refine ⟨σ2, (h1.trans ((ate_laco .S .B (by decide) .mvB .sep rfl (t.map cel) _ e _
        (blocos S') (semS_map t) rfl).trans h3)).conv rfl (cfg_eq rfl ?_) ?_⟩
      · apply Pi.ext <;> simp [comABC, Pi.set, Pi.get, parte]
      · simp [ht]; ring_nf; omega
    · -- só afirma
      obtain ⟨σ2, h3⟩ := separa S' ℓ { σ with c1 := some Cel.s, c2 := some (cel false) } e
        { p with S := blocos S', A := (t.map cel).reverse ++ Cel.s :: p.A }
        (t :: abc.1, abc.2.1, abc.2.2) hrest rfl
        (by simp [hA, blocosR_cons, List.map_reverse]) hB hC
      refine ⟨σ2, (h1.trans ((ate_laco .S .A (by decide) .mvA .sep rfl (t.map cel) _ e _
        (blocos S') (semS_map t) rfl).trans h3)).conv rfl (cfg_eq rfl ?_) ?_⟩
      · apply Pi.ext <;> simp [comABC, Pi.set, Pi.get, parte]
      · simp [ht]; ring_nf; omega
    · -- tautologia
      obtain ⟨σ2, h3⟩ := separa S' ℓ { σ with c1 := some Cel.s, c2 := some (cel true) } e
        { p with S := blocos S' } abc hrest rfl hA hB hC
      refine ⟨σ2, (h1.trans ((joga_laco .S .mvN .sep rfl (t.map cel) _ e _
        (blocos S') (semS_map t) rfl).trans h3)).conv rfl (cfg_eq rfl ?_) ?_⟩
      · apply Pi.ext <;> simp [comABC, Pi.set, Pi.get, parte]
      · simp [ht]; ring_nf; omega


/-! ## Tamanhos -/

theorem len_ins (S : List (List Bool)) (r : List Bool) : S.length ≤ (ins S r).length := by
  unfold ins; split_ifs <;> simp

theorem len_foldl_ins (f : List Bool → List Bool) : ∀ (l : List (List Bool)) (S : List (List Bool)),
    S.length ≤ (l.foldl (fun S b => ins S (f b)) S).length
  | [], S => le_refl _
  | b :: l, S => (len_ins S (f b)).trans (len_foldl_ins f l (ins S (f b)))

theorem len_foldl_ins' : ∀ (l : List (List Bool)) (S : List (List Bool)),
    S.length ≤ (l.foldl ins S).length
  | [], S => le_refl _
  | b :: l, S => (len_ins S b).trans (len_foldl_ins' l (ins S b))

theorem ins_len (ℓ : ℕ) (S : List (List Bool)) (r : List Bool) (hS : ∀ v ∈ S, v.length = ℓ)
    (hr : r.length = ℓ) : ∀ v ∈ ins S r, v.length = ℓ := by
  intro v hv
  unfold ins at hv
  split_ifs at hv
  · exact hS v hv
  · rcases List.mem_cons.mp hv with h | h
    · rw [h]; exact hr
    · exact hS v h

theorem cIns_mono {m M : ℕ} (ℓ : ℕ) (h : m ≤ M) : cIns m ℓ ≤ cIns M ℓ := by
  unfold cIns
  have := Nat.mul_le_mul_right (ℓ + 1) (Nat.mul_le_mul_left 3 h)
  omega

/-! ## A fase das cláusulas sem a letra -/

theorem cc_some (x : Cel) (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.C = x :: l) :
    Runs 1 (cfg .cc σ e p) (cfg .ccm { σ with c1 := some x } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekW, s_branch, s_goto, Pi.get, h, List.head?_cons, Option.isSome_some, if_true]

theorem cc_none (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.C = []) :
    Runs 1 (cfg .cc σ e p) (cfg .ao { σ with c1 := none } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekW, s_branch, s_goto, Pi.get, h, List.head?_nil, Option.isSome_none,
    Bool.false_eq_true, if_false]

theorem ccx_passo (σ : Reg) (e : List Simbolo) (p : Pi) :
    Runs 1 (cfg .ccx σ e p) (cfg .cmp (chama .cc σ) e p) := by
  apply Runs.one; rw [passo]; simp only [prog, s_load, s_goto]

theorem fase_c (ℓ M : ℕ) : ∀ (C' S1 : List (List Bool)) (σ : Reg) (e : List Simbolo) (p : Pi),
    (∀ c ∈ C', c.length = ℓ) → (∀ v ∈ S1, v.length = ℓ) → (C'.foldl ins S1).length ≤ M →
    p.C = blocosR C' → p.S = blocos S1 → p.R = [] → p.R2 = [] → p.Sd = [] →
    ∃ σ' : Reg, Runs (C'.length * (ℓ + 4 + cIns M ℓ) + 1) (cfg .cc σ e p)
      (cfg .ao σ' e { p with C := [], S := blocos (C'.foldl ins S1) })
  | [], S1, σ, e, p, _, _, _, hC, hS, _, _, _ => by
    refine ⟨_, (cc_none σ e p (by simpa [blocosR] using hC)).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [hS, hC, blocosR]
  | c :: C', S1, σ, e, p, hc, hS1, hM, hC, hS, hR, hR2, hSd => by
    have hcl : c.length = ℓ := hc c List.mem_cons_self
    have hC' : p.C = (c.reverse.map cel) ++ Cel.s :: blocosR C' := by rw [hC, blocosR_cons]
    obtain ⟨x, l, hxl⟩ : ∃ x l, p.C = x :: l := by
      cases hcr : c.reverse with
      | nil => exact ⟨Cel.s, blocosR C', by rw [hC', hcr]; rfl⟩
      | cons y ys => exact ⟨cel y, ys.map cel ++ Cel.s :: blocosR C', by rw [hC', hcr]; rfl⟩
    have hins := ins_len ℓ S1 c hS1 hcl
    have hM1 : (ins S1 c).length ≤ M := (len_foldl_ins' C' (ins S1 c)).trans hM
    have hM0 : S1.length ≤ M := (len_ins S1 c).trans hM1
    obtain ⟨σ2, h5⟩ := fase_c ℓ M C' (ins S1 c)
      (depoisIns { σ with c1 := some Cel.s } .cc (decide (c ∈ S1))) e
      { p with C := blocosR C', S := blocos (ins S1 c), R := [] }
      (fun d hd => hc d (List.mem_cons_of_mem _ hd)) hins hM rfl rfl rfl hR2 hSd
    refine ⟨σ2, ((((cc_some x l σ e p hxl).trans
      (ate_laco .C .R (by decide) .ccm .ccx rfl (c.reverse.map cel) _ e p (blocosR C')
        (semS_map _) hC')).trans
      ((ccx_passo _ e _).trans
      ((ins_rotina c S1 .cc { σ with c1 := some Cel.s } e _ (by rw [hcl]; exact hS1) (by exact hS)
        (by simp [Pi.set, Pi.get, hR, List.map_reverse]) (by exact hR2) (by exact hSd)).trans
      (volta_cc _ e _ rfl)))).trans h5).conv rfl (cfg_eq rfl ?_) ?_⟩
    · apply Pi.ext <;> simp [Pi.set, hR]
    · have := cIns_mono (m := S1.length) ℓ hM0
      rw [hcl]
      simp only [List.length_cons, List.length_map, List.length_reverse, hcl]
      nlinarith

/-! ## A fase dos pares -/

theorem orC_cel (x y : Bool) : orC (some (cel x)) (some (cel y)) = cel (x || y) := by
  cases x <;> cases y <;> rfl

theorem zip_laco : ∀ (a' b' : List Bool) (σ : Reg) (e : List Simbolo) (p : Pi)
    (Ar Br rr ad bd : List Cel), a'.length = b'.length →
    p.A = a'.map cel ++ Cel.s :: Ar → p.B = b'.map cel ++ Cel.s :: Br → p.R = rr → p.Ad = ad →
    p.Bd = bd →
    Runs (a'.length + 1) (cfg .zip σ e p)
      (cfg .vA (chama .ab { σ with c1 := some Cel.s, c2 := some Cel.s }) e
        { p with A := Ar, B := Br, R := ((List.zipWith (· || ·) a' b').map cel).reverse ++ rr, Ad := Cel.s :: (a'.map cel).reverse ++ ad, Bd := Cel.s :: (b'.map cel).reverse ++ bd })
  | [], b', σ, e, p, Ar, Br, rr, ad, bd, hl, hA, hB, hR, hAd, hBd => by
    have hb : b' = [] := List.eq_nil_of_length_eq_zero (by simpa using hl.symm)
    subst hb
    apply Runs.one; rw [passo]
    simp only [prog, s_popW, s_pushW, s_branch, s_goto, s_load, get_set_self, Pi.get, hA,
      List.map_nil, List.nil_append, List.head?_cons, List.tail_cons, ehS, if_true]
    refine congrArg some (cfg_eq rfl ?_)
    apply Pi.ext <;> simp_all [Pi.set, Pi.get]
  | x :: a', [], σ, e, p, Ar, Br, rr, ad, bd, hl, _, _, _, _, _ => by simp at hl
  | x :: a', y :: b', σ, e, p, Ar, Br, rr, ad, bd, hl, hA, hB, hR, hAd, hBd => by
    have h1 : Runs 1 (cfg .zip σ e p)
        (cfg .zip { σ with c1 := some (cel x), c2 := some (cel y) } e
          { p with A := a'.map cel ++ Cel.s :: Ar, B := b'.map cel ++ Cel.s :: Br, R := cel (x || y) :: rr, Ad := cel x :: ad, Bd := cel y :: bd }) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_popW, s_pushW, s_branch, s_goto, s_load, Pi.get, hA, List.map_cons,
        List.cons_append, List.head?_cons, List.tail_cons, ehS_cel, Bool.false_eq_true, if_false]
      simp only [Pi.set, hB, List.map_cons, List.cons_append, List.head?_cons, List.tail_cons,
        Option.getD_some, orC_cel, hR, hAd, hBd]
    refine (h1.trans (zip_laco a' b' _ e _ Ar Br (cel (x || y) :: rr) (cel x :: ad) (cel y :: bd)
      (by simpa using hl) rfl rfl rfl rfl rfl)).conv rfl (cfg_eq rfl ?_) (by simp; omega)
    apply Pi.ext <;> simp

theorem ai_some (x : Cel) (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.B = x :: l) :
    Runs 1 (cfg .ai σ e p) (cfg .zip { σ with c1 := some x } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekW, s_branch, s_goto, Pi.get, h, List.head?_cons, Option.isSome_some, if_true]

theorem ai_none (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.B = []) :
    Runs 1 (cfg .ai σ e p) (cfg .vB { σ with c1 := none } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekW, s_branch, s_goto, Pi.get, h, List.head?_nil, Option.isSome_none,
    Bool.false_eq_true, if_false]

theorem ao_some (x : Cel) (l : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.A = x :: l) :
    Runs 1 (cfg .ao σ e p) (cfg .ai { σ with c1 := some x } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekW, s_branch, s_goto, Pi.get, h, List.head?_cons, Option.isSome_some, if_true]

theorem ao_none (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.A = []) :
    Runs 1 (cfg .ao σ e p) (cfg .limB { σ with c1 := none } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekW, s_branch, s_goto, Pi.get, h, List.head?_nil, Option.isSome_none,
    Bool.false_eq_true, if_false]

theorem cabeca_blocosR (b : List Bool) (Bs : List (List Bool)) :
    ∃ x l, blocosR (b :: Bs) = x :: l := by
  rw [blocosR_cons]
  cases hb : b.reverse with
  | nil => exact ⟨Cel.s, blocosR Bs, rfl⟩
  | cons y ys => exact ⟨cel y, ys.map cel ++ Cel.s :: blocosR Bs, rfl⟩

theorem ou_len (a b : List Bool) (h : a.length = b.length) : (ou a b).length = a.length := by
  simp [ou, h]

theorem ou_rev (a b : List Bool) (h : a.length = b.length) :
    ((List.zipWith (· || ·) a.reverse b.reverse).map cel).reverse = (ou a b).map cel := by
  rw [← List.map_reverse, ← List.reverse_zipWith (by simpa using h), List.reverse_reverse]
  rfl

theorem interno (a : List Bool) (ℓ M : ℕ) : ∀ (Bs S2 : List (List Bool)) (acc Ar : List Cel)
    (σ : Reg) (e : List Simbolo) (p : Pi), a.length = ℓ → (∀ b ∈ Bs, b.length = ℓ) →
    (∀ v ∈ S2, v.length = ℓ) → (Bs.foldl (fun S b => ins S (ou a b)) S2).length ≤ M →
    p.A = a.reverse.map cel ++ Cel.s :: Ar → p.B = blocosR Bs → p.Bd = acc → p.S = blocos S2 →
    p.R = [] → p.R2 = [] → p.Sd = [] → p.Ad = [] →
    ∃ σ' : Reg, Runs (Bs.length * (2 * ℓ + 5 + cIns M ℓ) + 1) (cfg .ai σ e p)
      (cfg .vB σ' e { p with B := [], Bd := (blocosR Bs).reverse ++ acc, S := blocos (Bs.foldl (fun S b => ins S (ou a b)) S2) })
  | [], S2, acc, Ar, σ, e, p, _, _, _, _, _, hB, hBd, hS, _, _, _, _ => by
    refine ⟨_, (ai_none σ e p (by simpa [blocosR] using hB)).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [hS, hB, hBd, blocosR]
  | b :: Bs, S2, acc, Ar, σ, e, p, ha, hb, hS2, hM, hA, hB, hBd, hS, hR, hR2, hSd, hAd => by
    have hbl : b.length = ℓ := hb b List.mem_cons_self
    have hab : a.length = b.length := by rw [ha, hbl]
    obtain ⟨x, l, hxl⟩ := cabeca_blocosR b Bs
    have hrl : (ou a b).length = ℓ := by rw [ou_len a b hab, ha]
    have hins := ins_len ℓ S2 (ou a b) hS2 hrl
    have hM1 : (ins S2 (ou a b)).length ≤ M := (len_foldl_ins (ou a) Bs _).trans hM
    have hM0 : S2.length ≤ M := (len_ins S2 _).trans hM1
    obtain ⟨σ2, h5⟩ := interno a ℓ M Bs (ins S2 (ou a b))
      (Cel.s :: (b.reverse.map cel).reverse ++ acc) Ar
      (depoisIns { σ with c1 := none } .ab (decide (ou a b ∈ S2))) e
      { p with B := blocosR Bs, Bd := Cel.s :: (b.reverse.map cel).reverse ++ acc, S := blocos (ins S2 (ou a b)) }
      ha (fun d hd => hb d (List.mem_cons_of_mem _ hd)) hins hM hA rfl rfl rfl hR hR2 hSd hAd
    refine ⟨σ2, (((ai_some x l σ e p (by rw [hB, hxl])).trans
      ((zip_laco a.reverse b.reverse _ e p Ar (blocosR Bs) [] [] acc (by simpa using hab) hA
        (by rw [hB, blocosR_cons]) hR hAd hBd).trans
      ((mov .Ad .A (by decide) .vA .cmp rfl _ e _).trans
      ((ins_rotina (ou a b) S2 .ab { σ with c1 := none } e _ (by rw [hrl]; exact hS2) (by exact hS)
        (by simp only [Pi.set, Pi.get, List.append_nil]; exact ou_rev a b hab) (by exact hR2) (by exact hSd)).trans
      (volta_ab _ e _ rfl))))).trans (h5.conv ?_ rfl le_rfl)).conv rfl (cfg_eq rfl ?_) ?_⟩
    · refine cfg_eq rfl ?_
      apply Pi.ext <;> simp [Pi.set, Pi.get, hA, hR, hAd]
    · apply Pi.ext <;> simp [Pi.set, Pi.get, hA, blocosR_cons]
    · have := cIns_mono (m := S2.length) ℓ hM0
      simp only [List.length_cons, List.length_map, List.length_reverse, List.length_append,
        Pi.get, Pi.set, ha, hAd, List.length_nil]
      rw [show (ou a b).length = ℓ from hrl]
      nlinarith


theorem len_foldl_comTodos (Bs : List (List Bool)) : ∀ (As S : List (List Bool)),
    S.length ≤ (As.foldl (comTodos Bs) S).length
  | [], S => le_refl _
  | a :: As, S => (len_foldl_ins (ou a) Bs S).trans (len_foldl_comTodos Bs As _)

theorem comTodos_len (ℓ : ℕ) (Bs : List (List Bool)) (hB : ∀ b ∈ Bs, b.length = ℓ) (a : List Bool)
    (ha : a.length = ℓ) : ∀ (S : List (List Bool)), (∀ v ∈ S, v.length = ℓ) →
    ∀ v ∈ comTodos Bs S a, v.length = ℓ := by
  unfold comTodos
  induction Bs with
  | nil => intro S hS; simpa using hS
  | cons b Bs ih =>
    intro S hS
    simp only [List.foldl_cons]
    have hbl := hB b List.mem_cons_self
    exact ih (fun d hd => hB d (List.mem_cons_of_mem _ hd)) _
      (ins_len ℓ S _ hS (by rw [ou_len a b (by rw [ha, hbl]), ha]))

theorem foldl_ins_len (ℓ : ℕ) : ∀ (C' S : List (List Bool)), (∀ c ∈ C', c.length = ℓ) →
    (∀ v ∈ S, v.length = ℓ) → ∀ v ∈ C'.foldl ins S, v.length = ℓ
  | [], S, _, hS => hS
  | c :: C', S, hc, hS => foldl_ins_len ℓ C' (ins S c) (fun d hd => hc d (List.mem_cons_of_mem _ hd))
      (ins_len ℓ S c hS (hc c List.mem_cons_self))

theorem foldl_comTodos_len (ℓ : ℕ) (Bs : List (List Bool)) (hB : ∀ b ∈ Bs, b.length = ℓ) :
    ∀ (As S : List (List Bool)), (∀ a ∈ As, a.length = ℓ) → (∀ v ∈ S, v.length = ℓ) →
    ∀ v ∈ As.foldl (comTodos Bs) S, v.length = ℓ
  | [], S, _, hS => hS
  | a :: As, S, ha, hS => foldl_comTodos_len ℓ Bs hB As _ (fun d hd => ha d (List.mem_cons_of_mem _ hd))
      (comTodos_len ℓ Bs hB a (ha a List.mem_cons_self) S hS)

/-- O custo de um `a` contra todos os `b`. -/
def cQ (n M ℓ : ℕ) : ℕ := n * (2 * ℓ + 5 + cIns M ℓ) + n * (ℓ + 1) + ℓ + 4

theorem vB_dA (a : List Bool) (As Bs : List (List Bool)) (σ : Reg) (e : List Simbolo) (p : Pi)
    (hA : p.A = blocosR (a :: As)) (hB : p.B = []) (hBd : p.Bd = (blocosR Bs).reverse) :
    Runs ((blocosR Bs).length + 1 + (a.length + 1)) (cfg .vB σ e p)
      (cfg .ao { σ with c1 := some Cel.s } e { p with A := blocosR As, B := blocosR Bs, Bd := [] }) := by
  refine ((mov .Bd .B (by decide) .vB .dA rfl σ e p).trans
    (joga_laco .A .dA .ao rfl (a.reverse.map cel) _ e _ (blocosR As) (semS_map _)
      (by simp [Pi.set, Pi.get, hA, blocosR_cons]))).conv rfl (cfg_eq rfl ?_) ?_
  · apply Pi.ext <;> simp [Pi.set, Pi.get, hB, hBd]
  · simp [Pi.get, hBd]

theorem externo (ℓ M : ℕ) (Bs : List (List Bool)) (hB : ∀ b ∈ Bs, b.length = ℓ) :
    ∀ (As S1 : List (List Bool)) (σ : Reg) (e : List Simbolo) (p : Pi),
    (∀ a ∈ As, a.length = ℓ) → (∀ v ∈ S1, v.length = ℓ) → (As.foldl (comTodos Bs) S1).length ≤ M →
    p.A = blocosR As → p.B = blocosR Bs → p.Bd = [] → p.S = blocos S1 → p.R = [] → p.R2 = [] →
    p.Sd = [] → p.Ad = [] →
    ∃ σ' : Reg, Runs (As.length * cQ Bs.length M ℓ + 1) (cfg .ao σ e p)
      (cfg .limB σ' e { p with A := [], S := blocos (As.foldl (comTodos Bs) S1) })
  | [], S1, σ, e, p, _, _, _, hA, _, _, hS, _, _, _, _ => by
    refine ⟨_, (ao_none σ e p (by simpa [blocosR] using hA)).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [hS, hA, blocosR]
  | a :: As, S1, σ, e, p, ha, hS1, hM, hA, hBp, hBd, hS, hR, hR2, hSd, hAd => by
    have hal : a.length = ℓ := ha a List.mem_cons_self
    obtain ⟨x, l, hxl⟩ := cabeca_blocosR a As
    have hM1 : (comTodos Bs S1 a).length ≤ M := (len_foldl_comTodos Bs As _).trans hM
    have hlen1 := comTodos_len ℓ Bs hB a hal S1 hS1
    obtain ⟨σ1, h2⟩ := interno a ℓ M Bs S1 [] (blocosR As) { σ with c1 := some x } e p hal hB hS1 hM1
      (by rw [hA, blocosR_cons]) hBp hBd hS hR hR2 hSd hAd
    obtain ⟨σ2, h4⟩ := externo ℓ M Bs hB As (comTodos Bs S1 a) { σ1 with c1 := some Cel.s } e
      { p with A := blocosR As, B := blocosR Bs, Bd := [], S := blocos (comTodos Bs S1 a) }
      (fun d hd => ha d (List.mem_cons_of_mem _ hd)) hlen1 hM rfl rfl rfl rfl hR hR2 hSd hAd
    refine ⟨σ2, (((ao_some x l σ e p (by rw [hA, hxl])).trans h2).trans
      ((vB_dA a As Bs σ1 e _ (by simp [hA]) rfl (by simp [hBd])).trans
      (h4.conv (cfg_eq rfl ?_) rfl le_rfl))).conv rfl (cfg_eq rfl ?_) ?_⟩
    · apply Pi.ext <;> simp [comTodos]
    · apply Pi.ext <;> simp [hBp, hBd]
    · have hb := len_blocosR ℓ Bs hB
      simp only [List.length_cons, hb, hal, cQ]
      ring_nf
      omega

/-! ## A rodada inteira -/

theorem rod_some (x : Cel) (zs : List Cel) (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.Z = x :: zs) :
    Runs 1 (cfg .rod σ e p) (cfg .sep { σ with c1 := some x } e { p with Z := zs }) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_popW, s_branch, s_goto, Pi.get, h, List.head?_cons, Option.isSome_some,
    if_true, List.tail_cons]
  rfl

theorem rod_none (σ : Reg) (e : List Simbolo) (p : Pi) (h : p.Z = []) :
    Runs 1 (cfg .rod σ e p) (cfg .fin { σ with c1 := none } e p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_popW, s_branch, s_goto, Pi.get, h, List.head?_nil, Option.isSome_none,
    Bool.false_eq_true, if_false, List.tail_nil]
  refine congrArg some (cfg_eq rfl ?_)
  apply Pi.ext <;> simp [Pi.set, h]

theorem parte_len (ℓ : ℕ) : ∀ (S' : List (List Bool)) (abc : Tri), (∀ v ∈ S', v.length = ℓ + 2) →
    (∀ a ∈ abc.1, a.length = ℓ) → (∀ a ∈ abc.2.1, a.length = ℓ) → (∀ a ∈ abc.2.2, a.length = ℓ) →
    (∀ a ∈ (S'.foldl parte abc).1, a.length = ℓ) ∧ (∀ a ∈ (S'.foldl parte abc).2.1, a.length = ℓ) ∧
      (∀ a ∈ (S'.foldl parte abc).2.2, a.length = ℓ) ∧
      (S'.foldl parte abc).1.length + (S'.foldl parte abc).2.1.length +
        (S'.foldl parte abc).2.2.length ≤ S'.length + abc.1.length + abc.2.1.length + abc.2.2.length
  | [], abc, _, h1, h2, h3 => ⟨h1, h2, h3, by simp⟩
  | v :: S', abc, hv, h1, h2, h3 => by
    obtain ⟨x, y, t, rfl⟩ : ∃ x y t, v = x :: y :: t := by
      have h := hv v List.mem_cons_self
      match v, h with
      | x :: y :: t, _ => exact ⟨x, y, t, rfl⟩
    have ht : t.length = ℓ := by simpa using hv _ List.mem_cons_self
    have hrest : ∀ w ∈ S', w.length = ℓ + 2 := fun w hw => hv w (List.mem_cons_of_mem _ hw)
    simp only [List.foldl_cons, List.length_cons]
    cases x <;> cases y
    · obtain ⟨a1, a2, a3, a4⟩ := parte_len ℓ S' (abc.1, abc.2.1, t :: abc.2.2) hrest h1 h2
        (by intro a ha; rcases List.mem_cons.mp ha with rfl | ha; exact ht; exact h3 a ha)
      exact ⟨a1, a2, a3, by simp at a4; simp [parte]; omega⟩
    · obtain ⟨a1, a2, a3, a4⟩ := parte_len ℓ S' (abc.1, t :: abc.2.1, abc.2.2) hrest h1
        (by intro a ha; rcases List.mem_cons.mp ha with rfl | ha; exact ht; exact h2 a ha) h3
      exact ⟨a1, a2, a3, by simp at a4; simp [parte]; omega⟩
    · obtain ⟨a1, a2, a3, a4⟩ := parte_len ℓ S' (t :: abc.1, abc.2.1, abc.2.2) hrest
        (by intro a ha; rcases List.mem_cons.mp ha with rfl | ha; exact ht; exact h1 a ha) h2 h3
      exact ⟨a1, a2, a3, by simp at a4; simp [parte]; omega⟩
    · obtain ⟨a1, a2, a3, a4⟩ := parte_len ℓ S' abc hrest h1 h2 h3
      exact ⟨a1, a2, a3, by simp [parte]; omega⟩

/-- O custo de uma rodada, com `n` vetores na entrada, sombra até `M` e vetores de `ℓ + 2` bits. -/
def cRod (n M ℓ : ℕ) : ℕ :=
  1 + (n * (ℓ + 2) + 1) + (n * (ℓ + 4 + cIns M ℓ) + 1) + (n * cQ n M ℓ + 1) + (n * (ℓ + 1) + 1)

theorem cRod_mono {n M ℓ n' M' ℓ' : ℕ} (hn : n ≤ n') (hM : M ≤ M') (hl : ℓ ≤ ℓ') :
    cRod n M ℓ ≤ cRod n' M' ℓ' := by
  unfold cRod cQ cIns
  gcongr

theorem rodada_maquina (ℓ M : ℕ) (S' : List (List Bool)) (σ : Reg) (e : List Simbolo) (p : Pi)
    (zs : List Cel) (hlen : ∀ v ∈ S', v.length = ℓ + 2) (hM : (rodada S').length ≤ M)
    (hZ : p.Z = Cel.z :: zs) (hS : p.S = blocos S') (hA : p.A = []) (hB : p.B = []) (hC : p.C = [])
    (hR : p.R = []) (hR2 : p.R2 = []) (hSd : p.Sd = []) (hAd : p.Ad = []) (hBd : p.Bd = []) :
    ∃ σ' : Reg, Runs (cRod S'.length M ℓ) (cfg .rod σ e p)
      (cfg .rod σ' e { p with Z := zs, S := blocos (rodada S') }) := by
  obtain ⟨l1, l2, l3, l4⟩ := parte_len ℓ S' ([], [], []) hlen (by simp) (by simp) (by simp)
  simp only [List.length_nil, Nat.add_zero] at l4
  set abc := S'.foldl parte ([], [], []) with habc
  have hrod : rodada S' = abc.1.foldl (comTodos abc.2.1) (abc.2.2.foldl ins []) := rfl
  have hC1 : (abc.2.2.foldl ins []).length ≤ M :=
    (len_foldl_comTodos abc.2.1 abc.1 _).trans (hrod ▸ hM)
  have hc1len := foldl_ins_len ℓ abc.2.2 [] l3 (by simp)
  obtain ⟨σ1, h2⟩ := separa S' ℓ { σ with c1 := some Cel.z } e { p with Z := zs } ([], [], []) hlen
    hS (by simp [hA, blocosR]) (by simp [hB, blocosR]) (by simp [hC, blocosR])
  obtain ⟨σ2, h3⟩ := fase_c ℓ M abc.2.2 [] σ1 e { comABC { p with Z := zs } abc with S := [] } l3
    (by simp) hC1 rfl (by simp [blocos]) hR hR2 hSd
  obtain ⟨σ3, h4⟩ := externo ℓ M abc.2.1 l2 abc.1 (abc.2.2.foldl ins []) σ2 e
    { { comABC { p with Z := zs } abc with S := [] } with C := [], S := blocos (abc.2.2.foldl ins []) }
    l1 hc1len (hrod ▸ hM) rfl rfl hBd rfl hR hR2 hSd hAd
  refine ⟨_, ((((rod_some Cel.z zs σ e p hZ).trans h2).trans h3).trans
    (h4.trans (lim .B .limB .rod rfl _ e _))).conv rfl (cfg_eq rfl ?_) ?_⟩
  · apply Pi.ext <;> simp [Pi.set, comABC, hA, hB, hC, hrod]
  · have hb := len_blocosR ℓ abc.2.1 l2
    have hA1 : abc.1.length ≤ S'.length := by omega
    have hB1 : abc.2.1.length ≤ S'.length := by omega
    have hC1' : abc.2.2.length ≤ S'.length := by omega
    have q1 : cQ abc.2.1.length M ℓ ≤ cQ S'.length M ℓ := by unfold cQ; gcongr
    have q2 := Nat.mul_le_mul hA1 q1
    have q3 := Nat.mul_le_mul_right (ℓ + 4 + cIns M ℓ) hC1'
    have q4 := Nat.mul_le_mul_right (ℓ + 1) hB1
    simp only [Pi.set, Pi.get, comABC, hb, cRod]
    linarith


/-! ## As rodadas e o fim -/

theorem rodada_len (ℓ : ℕ) (S' : List (List Bool)) (h : ∀ v ∈ S', v.length = ℓ + 2) :
    ∀ v ∈ rodada S', v.length = ℓ := by
  obtain ⟨l1, l2, l3, _⟩ := parte_len ℓ S' ([], [], []) h (by simp) (by simp) (by simp)
  exact foldl_comTodos_len ℓ _ l2 _ _ l1 (foldl_ins_len ℓ _ [] l3 (by simp))

theorem rodadas (M Lm : ℕ) : ∀ (j : ℕ) (S' : List (List Bool)) (σ : Reg) (e : List Simbolo) (p : Pi),
    (∀ v ∈ S', v.length = 2 * j) → (∀ k ≤ j, (rodada^[k] S').length ≤ M) → j ≤ Lm →
    p.Z = List.replicate j Cel.z → p.S = blocos S' → p.A = [] → p.B = [] → p.C = [] → p.R = [] →
    p.R2 = [] → p.Sd = [] → p.Ad = [] → p.Bd = [] →
    ∃ σ' : Reg, Runs (j * cRod M M (2 * Lm) + 1) (cfg .rod σ e p)
      (cfg .fin σ' e { p with Z := [], S := blocos (rodada^[j] S') })
  | 0, S', σ, e, p, _, _, _, hZ, hS, _, _, _, _, _, _, _, _ => by
    refine ⟨_, (rod_none σ e p (by simpa using hZ)).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [hZ, hS]
  | j + 1, S', σ, e, p, hlen, hM, hj, hZ, hS, hA, hB, hC, hR, hR2, hSd, hAd, hBd => by
    have hlen' : ∀ v ∈ S', v.length = 2 * j + 2 := fun v hv => by rw [hlen v hv]; ring
    have hM1 : (rodada S').length ≤ M := by simpa using hM 1 (by omega)
    have hM0 : S'.length ≤ M := by simpa using hM 0 (by omega)
    obtain ⟨σ1, h1⟩ := rodada_maquina (2 * j) M S' σ e p (List.replicate j Cel.z) hlen' hM1
      (by rw [hZ, List.replicate_succ]) hS hA hB hC hR hR2 hSd hAd hBd
    obtain ⟨σ2, h2⟩ := rodadas M Lm j (rodada S') σ1 e
      { p with Z := List.replicate j Cel.z, S := blocos (rodada S') } (rodada_len (2 * j) S' hlen')
      (fun k hk => by
        have := hM (k + 1) (by omega)
        rwa [Function.iterate_succ_apply] at this) (by omega) rfl rfl hA hB hC hR hR2 hSd hAd hBd
    refine ⟨σ2, (h1.trans h2).conv rfl (cfg_eq rfl ?_) ?_⟩
    · apply Pi.ext <;> simp [Function.iterate_succ_apply]
    · have := cRod_mono (n := S'.length) (M := M) (ℓ := 2 * j) (n' := M) (M' := M) (ℓ' := 2 * Lm)
        hM0 le_rfl (by omega)
      have e1 : (j + 1) * cRod M M (2 * Lm) = j * cRod M M (2 * Lm) + cRod M M (2 * Lm) := by ring
      linarith

/-- As pilhas vazias. -/
def vazio : Pi := ⟨[], [], [], [], [], [], [], [], [], [], [], []⟩

theorem fim_vazio (σ : Reg) (p : Pi) (hS : p.S = []) (hE : p.E = []) (hZ : p.Z = []) (hZ2 : p.Z2 = [])
    (hA : p.A = []) (hB : p.B = []) (hC : p.C = []) (hR : p.R = []) (hR2 : p.R2 = [])
    (hSd : p.Sd = []) (hAd : p.Ad = []) (hBd : p.Bd = []) :
    Runs 2 (cfg .fin σ [] p) ⟨none, r0, stks [] [true] vazio⟩ := by
  have hp : p = vazio := by apply Pi.ext <;> simp_all [vazio]
  subst hp
  have h1 : Runs 1 (cfg .fin σ [] vazio) (cfg .fim1 { σ with c1 := none } [] vazio) := by
    apply Runs.one; rw [passo]
    simp only [prog, s_peekW, s_branch, s_goto, Pi.get, vazio, List.head?_nil, Option.isSome_none,
      Bool.false_eq_true, if_false]
  have h2 : Runs 1 (cfg .fim1 { σ with c1 := none } [] vazio) ⟨none, r0, stks [] [true] vazio⟩ := by
    apply Runs.one; rw [passo]
    simp only [prog, s_pushO, s_load, s_halt]
  exact h1.trans h2

theorem fim_cheio (σ : Reg) (p : Pi) (x : Cel) (l : List Cel) (hS : p.S = x :: l) (hE : p.E = [])
    (hZ : p.Z = []) (hZ2 : p.Z2 = []) (hA : p.A = []) (hB : p.B = []) (hC : p.C = []) (hR : p.R = [])
    (hR2 : p.R2 = []) (hSd : p.Sd = []) (hAd : p.Ad = []) (hBd : p.Bd = []) :
    Runs ((x :: l).length + 3) (cfg .fin σ [] p) ⟨none, r0, stks [] [false] vazio⟩ := by
  have h1 : Runs 1 (cfg .fin σ [] p) (cfg .limS { σ with c1 := some x } [] p) := by
    apply Runs.one; rw [passo]
    simp only [prog, s_peekW, s_branch, s_goto, Pi.get, hS, List.head?_cons, Option.isSome_some,
      if_true]
  have h2 := lim .S .limS .fim0 rfl { σ with c1 := some x } [] p
  have hv : p.set .S [] = vazio := by apply Pi.ext <;> simp_all [Pi.set, vazio]
  rw [hv] at h2
  have h3 : Runs 1 (cfg .fim0 { { σ with c1 := some x } with c1 := none } [] vazio)
      ⟨none, r0, stks [] [false] vazio⟩ := by
    apply Runs.one; rw [passo]
    simp only [prog, s_pushO, s_load, s_halt]
  refine ((h1.trans h2).trans h3).mono ?_
  simp [Pi.get, hS]
  omega

theorem halt_eq (b : Bool) : Turing.haltList mortesTM [b] = ⟨none, r0, stks [] [b] vazio⟩ := by
  unfold Turing.haltList
  congr 1
  funext k
  cases k with
  | ent => rfl
  | sai => rfl
  | w x => cases x <;> rfl

theorem init_eq (w : List Simbolo) : Turing.initList mortesTM w = cfg .len r0 w vazio := by
  unfold Turing.initList
  congr 1
  funext k
  cases k with
  | ent => rfl
  | sai => rfl
  | w x => cases x <;> rfl


/-! ## A leitura da fórmula -/

theorem len_laco : ∀ (w : List Simbolo) (σ : Reg) (p : Pi),
    ∃ σ' : Reg, Runs (w.length + 1) (cfg .len σ w p)
      (cfg .vol σ' [] { p with E := (w.map Cel.sy).reverse ++ p.E, Z := List.replicate w.length Cel.z ++ p.Z })
  | [], σ, p => by
    have h : Runs 1 (cfg .len σ [] p) (cfg .vol { σ with sym := none } [] p) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_popE, s_branch, s_goto, List.head?_nil, Option.isSome_none,
        Bool.false_eq_true, if_false, List.tail_nil]
    refine ⟨_, h.conv rfl (cfg_eq rfl ?_) (le_refl _)⟩
    apply Pi.ext <;> simp
  | x :: w, σ, p => by
    have h1 : Runs 1 (cfg .len σ (x :: w) p)
        (cfg .len { σ with sym := some x } w { p with E := Cel.sy x :: p.E, Z := Cel.z :: p.Z }) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_popE, s_pushW, s_branch, s_goto, List.head?_cons, Option.isSome_some,
        if_true, List.tail_cons, Option.getD_some]
      rfl
    obtain ⟨σ', h2⟩ := len_laco w { σ with sym := some x } { p with E := Cel.sy x :: p.E, Z := Cel.z :: p.Z }
    refine ⟨σ', (h1.trans h2).conv rfl (cfg_eq rfl ?_) (by simp; omega)⟩
    apply Pi.ext <;> simp [List.replicate_succ']

theorem vol_laco : ∀ (xs : List Simbolo) (σ : Reg) (e : List Simbolo) (p : Pi), p.E = xs.map Cel.sy →
    ∃ σ' : Reg, Runs (xs.length + 1) (cfg .vol σ e p) (cfg .cla σ' (xs.reverse ++ e) { p with E := [] })
  | [], σ, e, p, hE => by
    have h : Runs 1 (cfg .vol σ e p) (cfg .cla { σ with c1 := none } e p) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_popW, s_branch, s_goto, Pi.get, hE, List.map_nil, List.head?_nil,
        Option.isSome_none, Bool.false_eq_true, if_false, List.tail_nil]
      refine congrArg some (cfg_eq rfl ?_)
      apply Pi.ext <;> simp [Pi.set, hE]
    refine ⟨_, h.conv rfl (cfg_eq rfl ?_) (le_refl _)⟩
    apply Pi.ext <;> simp [hE]
  | x :: xs, σ, e, p, hE => by
    have h1 : Runs 1 (cfg .vol σ e p)
        (cfg .vol { σ with c1 := some (Cel.sy x) } (x :: e) { p with E := xs.map Cel.sy }) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_popW, s_pushE, s_branch, s_goto, Pi.get, hE, List.map_cons,
        List.head?_cons, Option.isSome_some, if_true, List.tail_cons, simDe]
      rfl
    obtain ⟨σ', h2⟩ := vol_laco xs { σ with c1 := some (Cel.sy x) } (x :: e) { p with E := xs.map Cel.sy } rfl
    refine ⟨σ', (h1.trans h2).conv rfl ?_ (by simp; omega)⟩
    rw [List.reverse_cons, List.append_assoc]
    rfl

theorem zer_laco : ∀ (n : ℕ) (σ : Reg) (e : List Simbolo) (p : Pi), p.Z = List.replicate n Cel.z →
    Runs (n + 1) (cfg .zer σ e p)
      (cfg .zer2 { σ with c1 := none } e
        { p with Z := [], Z2 := List.replicate n Cel.z ++ p.Z2, R := List.replicate (2 * n) Cel.z ++ p.R })
  | 0, σ, e, p, hZ => by
    apply Runs.one; rw [passo]
    simp only [prog, s_popW, s_branch, s_goto, Pi.get, hZ, List.replicate_zero, List.head?_nil,
      Option.isSome_none, Bool.false_eq_true, if_false, List.tail_nil]
    refine congrArg some (cfg_eq rfl ?_)
    apply Pi.ext <;> simp [Pi.set, hZ]
  | n + 1, σ, e, p, hZ => by
    have h1 : Runs 1 (cfg .zer σ e p)
        (cfg .zer { σ with c1 := some Cel.z } e
          { p with Z := List.replicate n Cel.z, Z2 := Cel.z :: p.Z2, R := Cel.z :: Cel.z :: p.R }) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_popW, s_pushW, s_branch, s_goto, Pi.get, hZ, List.replicate_succ,
        List.head?_cons, Option.isSome_some, if_true, List.tail_cons]
      rfl
    refine (h1.trans (zer_laco n _ e _ rfl)).conv rfl (cfg_eq rfl ?_) (by omega)
    apply Pi.ext <;> simp [List.replicate_succ', Nat.mul_succ, List.replicate_add]

theorem tiq_laco : ∀ (i : ℕ) (u w : List Bool) (σ : Reg) (x : Simbolo) (rest : List Simbolo) (p : Pi)
    (q : List Cel), u.length = 2 * i → ehTick (some x) = false → p.R = (u ++ w).map cel →
    p.R2 = q →
    ∃ σ' : Reg, σ'.pol = σ.pol ∧ Runs (i + 1) (cfg .tiq σ (List.replicate i Simbolo.tick ++ x :: rest) p)
      (cfg .bit σ' (x :: rest) { p with R := w.map cel, R2 := (u.map cel).reverse ++ q })
  | 0, u, w, σ, x, rest, p, q, hu, hx, hR, hR2 => by
    have hu0 : u = [] := List.eq_nil_of_length_eq_zero hu
    subst hu0
    refine ⟨{ σ with sym := some x }, rfl, ?_⟩
    apply Runs.one; rw [passo]
    simp only [prog, s_peekE, s_branch, s_goto, List.replicate_zero, List.nil_append,
      List.head?_cons, hx, Bool.false_eq_true, if_false]
    refine congrArg some (cfg_eq rfl ?_)
    apply Pi.ext <;> simp [hR, hR2]
  | i + 1, u, w, σ, x, rest, p, q, hu, hx, hR, hR2 => by
    obtain ⟨a, b, u', rfl⟩ : ∃ a b u', u = a :: b :: u' := by
      match u, hu with
      | a :: b :: u', _ => exact ⟨a, b, u', rfl⟩
    have h1 : Runs 1 (cfg .tiq σ (List.replicate (i + 1) Simbolo.tick ++ x :: rest) p)
        (cfg .tiq { σ with sym := some Simbolo.tick, c1 := some (cel b) }
          (List.replicate i Simbolo.tick ++ x :: rest)
          { p with R := (u' ++ w).map cel, R2 := cel b :: cel a :: q }) := by
      apply Runs.one; rw [passo]
      simp only [prog, s_peekE, s_popE, s_popW, s_pushW, s_branch, s_goto, List.replicate_succ,
        List.cons_append, List.head?_cons, ehTick, if_true, List.tail_cons, Pi.get, hR,
        List.map_cons, Option.getD_some, get_set_self, Pi.set, hR2]
    obtain ⟨σ', hp, h2⟩ := tiq_laco i u' w { σ with sym := some Simbolo.tick, c1 := some (cel b) } x rest
      { p with R := (u' ++ w).map cel, R2 := cel b :: cel a :: q } (cel b :: cel a :: q)
      (by simp [Nat.mul_succ] at hu; omega) hx rfl rfl
    refine ⟨σ', hp, (h1.trans h2).conv rfl (cfg_eq rfl ?_) (by omega)⟩
    apply Pi.ext <;> simp

theorem liga_meio (u : List Bool) (h : Bool) (t : List Bool) :
    liga (u ++ h :: t) u.length = u ++ true :: t := by
  induction u with
  | nil => simp [liga]
  | cons a u ih => simp [liga] at ih ⊢

theorem liga_meio1 (u : List Bool) (h0 h : Bool) (t : List Bool) :
    liga (u ++ h0 :: h :: t) (u.length + 1) = u ++ h0 :: true :: t := by
  have := liga_meio (u ++ [h0]) h t
  simpa using this

theorem ehTick_de (x : Simbolo) (h : x ≠ Simbolo.tick) : ehTick (some x) = false := by
  cases x <;> simp_all [ehTick]

/-- Um literal: o marcador, os tiques, o bit ligado. -/
theorem literal (i : ℕ) (b : Bool) (u : List Bool) (h0 h1 : Bool) (t : List Bool) (σ : Reg)
    (x : Simbolo) (rest : List Simbolo) (p : Pi) (hu : u.length = 2 * i) (hx : x ≠ Simbolo.tick)
    (hR : p.R = (u ++ h0 :: h1 :: t).map cel) (hR2 : p.R2 = []) :
    ∃ σ' : Reg, Runs (3 * i + 5) (cfg .lit σ (codificaLiteral (i, b) ++ x :: rest) p)
      (cfg .lit σ' (x :: rest)
        { p with R := (liga (u ++ h0 :: h1 :: t) (2 * i + if b then 0 else 1)).map cel }) := by
  have h1' : Runs 1 (cfg .lit σ (codificaLiteral (i, b) ++ x :: rest) p)
      (cfg .tiq { σ with sym := some (if b then Simbolo.litT else Simbolo.litF), pol := b }
        (List.replicate i Simbolo.tick ++ x :: rest) p) := by
    apply Runs.one; rw [passo]
    cases b <;> simp only [prog, s_popE, s_branch, s_load, s_goto, codificaLiteral, List.cons_append,
      List.head?_cons, ehLitT, ehLitF, if_true, if_false, Bool.false_eq_true, List.tail_cons,
      Bool.false_eq_true, ite_true, ite_false] <;> rfl
  obtain ⟨σ2, hp2, h2⟩ := tiq_laco i u (h0 :: h1 :: t)
    { σ with sym := some (if b then Simbolo.litT else Simbolo.litF), pol := b } x rest p [] hu
    (ehTick_de x hx) hR hR2
  cases b with
  | true =>
    have h3 : Runs 1 (cfg .bit σ2 (x :: rest) { p with R := (h0 :: h1 :: t).map cel, R2 := (u.map cel).reverse ++ [] })
        (cfg .volR σ2 (x :: rest) { p with R := Cel.u :: (h1 :: t).map cel, R2 := (u.map cel).reverse }) := by
      apply Runs.one; rw [passo]
      have : σ2.pol = true := by simpa using hp2
      simp only [prog, s_branch, this, if_true, s_popW, s_pushW, s_goto, Pi.get, List.map_cons,
        List.tail_cons, get_set_self]
      simp [Pi.set]
    refine ⟨_, ((h1'.trans h2).trans (h3.trans (mov .R2 .R (by decide) .volR .lit rfl _ _ _))).conv rfl
      (cfg_eq rfl ?_) ?_⟩
    · have := liga_meio u h0 (h1 :: t)
      rw [hu] at this
      apply Pi.ext <;> simp [Pi.set, Pi.get, this, cel, hR2]
    · simp only [Pi.get, Pi.set, List.length_append, List.length_reverse, List.length_map,
        List.length_cons, List.length_nil]
      omega
  | false =>
    have h3 : Runs 1 (cfg .bit σ2 (x :: rest) { p with R := (h0 :: h1 :: t).map cel, R2 := (u.map cel).reverse ++ [] })
        (cfg .volR { σ2 with c1 := some (cel h0) } (x :: rest)
          { p with R := Cel.u :: t.map cel, R2 := cel h0 :: (u.map cel).reverse }) := by
      apply Runs.one; rw [passo]
      have : σ2.pol = false := by simpa using hp2
      simp only [prog, s_branch, this, Bool.false_eq_true, if_false, s_popW, s_pushW, s_goto,
        Pi.get, List.map_cons, List.head?_cons, List.tail_cons, get_set_self, Option.getD_some]
      simp [Pi.set]
    refine ⟨_, ((h1'.trans h2).trans (h3.trans (mov .R2 .R (by decide) .volR .lit rfl _ _ _))).conv rfl
      (cfg_eq rfl ?_) ?_⟩
    · have := liga_meio1 u h0 h1 t
      rw [hu] at this
      apply Pi.ext <;> simp [Pi.set, Pi.get, this, cel, hR2]
    · simp only [Pi.get, Pi.set, List.length_append, List.length_reverse, List.length_map,
        List.length_cons, List.length_nil]
      omega


theorem cabeca_lits (C : List (ℕ × Bool)) (rest : List Simbolo) :
    ∃ x r, C.flatMap codificaLiteral ++ Simbolo.fimC :: rest = x :: r ∧ x ≠ Simbolo.tick ∧
      x ≠ Simbolo.fimF := by
  cases C with
  | nil => exact ⟨Simbolo.fimC, rest, rfl, by decide, by decide⟩
  | cons q C =>
    refine ⟨if q.2 then Simbolo.litT else Simbolo.litF,
      List.replicate q.1 Simbolo.tick ++ (C.flatMap codificaLiteral ++ Simbolo.fimC :: rest), ?_, ?_, ?_⟩
    · simp [codificaLiteral, List.flatMap_cons, List.append_assoc]
    · split <;> decide
    · split <;> decide

theorem lit_fim (σ : Reg) (rest : List Simbolo) (p : Pi) :
    Runs 1 (cfg .lit σ (Simbolo.fimC :: rest) p)
      (cfg .cmp (chama .parse { σ with sym := some Simbolo.fimC }) rest p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_popE, s_branch, s_load, s_goto, List.head?_cons, ehLitT, ehLitF,
    Bool.false_eq_true, if_false, List.tail_cons]

theorem len_passoLit (v : List Bool) (q : ℕ × Bool) : (passoLit v q).length = v.length := by
  simp [passoLit, liga]

theorem lits (L : ℕ) : ∀ (C : List (ℕ × Bool)) (v : List Bool) (σ : Reg) (rest : List Simbolo) (p : Pi),
    (∀ q ∈ C, q.1 < L) → v.length = 2 * L → p.R = v.map cel → p.R2 = [] →
    ∃ σ' : Reg, Runs (C.length * (3 * L + 5) + 1)
      (cfg .lit σ (C.flatMap codificaLiteral ++ Simbolo.fimC :: rest) p)
      (cfg .cmp (chama .parse σ') rest { p with R := (C.foldl passoLit v).map cel })
  | [], v, σ, rest, p, _, _, hR, _ => by
    refine ⟨_, (lit_fim σ rest p).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [hR]
  | (i, b) :: C, v, σ, rest, p, hC, hv, hR, hR2 => by
    have hi : i < L := hC (i, b) List.mem_cons_self
    obtain ⟨x, r, hxr, hx, _⟩ := cabeca_lits C rest
    obtain ⟨h0, h1, t, hw⟩ : ∃ h0 h1 t, v.drop (2 * i) = h0 :: h1 :: t := by
      have hl : (v.drop (2 * i)).length = 2 * L - 2 * i := by simp [hv]
      match hd : v.drop (2 * i), hl with
      | h0 :: h1 :: t, _ => exact ⟨h0, h1, t, rfl⟩
      | [], hl => simp at hl; omega
      | [_], hl => simp at hl; omega
    have hu : (v.take (2 * i)).length = 2 * i := by simp [hv]; omega
    have hvd : v = v.take (2 * i) ++ h0 :: h1 :: t := by rw [← hw, List.take_append_drop]
    obtain ⟨σ1, h1'⟩ := literal i b (v.take (2 * i)) h0 h1 t σ x r p hu hx (by rw [hR, ← hvd]) hR2
    have hpl : liga (v.take (2 * i) ++ h0 :: h1 :: t) (2 * i + if b then 0 else 1) = passoLit v (i, b) := by
      rw [← hvd]; rfl
    rw [hpl] at h1'
    obtain ⟨σ2, h2⟩ := lits L C (passoLit v (i, b)) σ1 rest { p with R := (passoLit v (i, b)).map cel }
      (fun q hq => hC q (List.mem_cons_of_mem _ hq)) (by rw [len_passoLit, hv]) rfl (by simpa using hR2)
    refine ⟨σ2, (h1'.trans (h2.conv ?_ rfl le_rfl)).conv ?_ (cfg_eq rfl ?_) ?_⟩
    · rw [hxr]
    · simp [List.flatMap_cons, List.append_assoc, hxr]
    · apply Pi.ext <;> simp
    · simp; nlinarith

/-- O custo de ler uma cláusula. -/
def cCla (L M : ℕ) : ℕ := 2 * L + 6 + L * (3 * L + 5) + cIns M (2 * L)

theorem cla_nao (σ : Reg) (x : Simbolo) (r : List Simbolo) (p : Pi) (hx : x ≠ Simbolo.fimF) :
    Runs 1 (cfg .cla σ (x :: r) p) (cfg .zer { σ with sym := some x } (x :: r) p) := by
  apply Runs.one; rw [passo]
  have : ehFimF (some x) = false := by cases x <;> simp_all [ehFimF]
  simp only [prog, s_peekE, s_branch, s_goto, List.head?_cons, this, Bool.false_eq_true, if_false]

theorem cla_fim (σ : Reg) (p : Pi) :
    Runs 1 (cfg .cla σ [Simbolo.fimF, Simbolo.sep] p) (cfg .rod { σ with sym := some Simbolo.fimF } [] p) := by
  apply Runs.one; rw [passo]
  simp only [prog, s_peekE, s_popE, s_branch, s_goto, List.head?_cons, ehFimF, if_true, List.tail_cons]

theorem map_cel_rep (n : ℕ) : (List.replicate n false).map cel = List.replicate n Cel.z := by
  simp [cel]

theorem foldl_passoLit_len : ∀ (C : List (ℕ × Bool)) (v : List Bool),
    (C.foldl passoLit v).length = v.length
  | [], v => rfl
  | q :: C, v => by rw [List.foldl_cons, foldl_passoLit_len C, len_passoLit]

theorem vetor_len (L : ℕ) (C : List (ℕ × Bool)) : (vetor L C).length = 2 * L := by
  unfold vetor
  rw [foldl_passoLit_len, List.length_replicate]

theorem clausula (L M : ℕ) (C : List (ℕ × Bool)) (S1 : List (List Bool)) (σ : Reg) (rest : List Simbolo)
    (p : Pi) (hC : ∀ q ∈ C, q.1 < L) (hCl : C.length ≤ L) (hS1 : ∀ v ∈ S1, v.length = 2 * L)
    (hM : S1.length ≤ M) (hZ : p.Z = List.replicate L Cel.z) (hZ2 : p.Z2 = []) (hS : p.S = blocos S1)
    (hR : p.R = []) (hR2 : p.R2 = []) (hSd : p.Sd = []) :
    ∃ σ' : Reg, Runs (cCla L M) (cfg .cla σ (codificaClausula C ++ rest) p)
      (cfg .cla σ' rest { p with S := blocos (ins S1 (vetor L C)) }) := by
  obtain ⟨x, r, hxr, _, hxF⟩ := cabeca_lits C rest
  have hE0 : codificaClausula C ++ rest = C.flatMap codificaLiteral ++ Simbolo.fimC :: rest := by
    simp [codificaClausula]
  rw [hE0, hxr]
  have hz := zer_laco L { σ with sym := some x } (x :: r) p hZ
  obtain ⟨σ3, h3⟩ := lits L C (List.replicate (2 * L) false) { { { σ with sym := some x } with c1 := none } with c1 := none } rest
    { { p with Z := [], Z2 := List.replicate L Cel.z ++ p.Z2, R := List.replicate (2 * L) Cel.z ++ p.R } with Z2 := [], Z := List.replicate L Cel.z }
    hC (by simp) (by simp [cel, hR]) (by simpa using hR2)
  have hvl := vetor_len L C
  have h4 := ins_rotina (vetor L C) S1 .parse σ3 rest
    { { { p with Z := [], Z2 := List.replicate L Cel.z ++ p.Z2, R := List.replicate (2 * L) Cel.z ++ p.R } with Z2 := [], Z := List.replicate L Cel.z } with R := (vetor L C).map cel }
    (by rw [hvl]; exact hS1) (by simpa using hS) rfl (by simpa using hR2) (by simpa using hSd)
  refine ⟨_, ((((cla_nao σ x r p hxF).trans hz).trans
    ((mov .Z2 .Z (by decide) .zer2 .lit rfl _ _ _).trans
    ((h3.conv (by rw [hxr]; exact cfg_eq rfl (by apply Pi.ext <;> simp [Pi.set, Pi.get, hZ2])) rfl le_rfl).trans
    (h4.trans (volta_parse _ _ _ rfl))))).conv rfl (cfg_eq rfl ?_) ?_)⟩
  · apply Pi.ext <;> simp [hZ, hR, hZ2]
  · have := cIns_mono (m := S1.length) (2 * L) hM
    have := Nat.mul_le_mul_right (3 * L + 5) hCl
    simp only [Pi.get, Pi.set, List.length_append, List.length_replicate, hZ2, List.length_nil, cCla, hvl]
    nlinarith


/-! ## A fórmula inteira -/

theorem len_foldl_insG {α : Type} (g : α → List Bool) : ∀ (l : List α) (S : List (List Bool)),
    S.length ≤ (l.foldl (fun S a => ins S (g a)) S).length
  | [], S => le_refl _
  | a :: l, S => (len_ins S (g a)).trans (len_foldl_insG g l (ins S (g a)))

theorem clausulas (L M : ℕ) : ∀ (f : List (List (ℕ × Bool))) (S1 : List (List Bool)) (σ : Reg) (p : Pi),
    (∀ C ∈ f, ∀ q ∈ C, q.1 < L) → (∀ C ∈ f, C.length ≤ L) → (∀ v ∈ S1, v.length = 2 * L) →
    (f.foldl (fun S C => ins S (vetor L C)) S1).length ≤ M →
    p.Z = List.replicate L Cel.z → p.Z2 = [] → p.S = blocos S1 → p.R = [] → p.R2 = [] → p.Sd = [] →
    ∃ σ' : Reg, Runs (f.length * cCla L M + 1)
      (cfg .cla σ (f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep]) p)
      (cfg .rod σ' [] { p with S := blocos (f.foldl (fun S C => ins S (vetor L C)) S1) })
  | [], S1, σ, p, _, _, _, _, _, _, hS, _, _, _ => by
    refine ⟨_, (cla_fim σ p).conv rfl (cfg_eq rfl ?_) (by simp)⟩
    apply Pi.ext <;> simp [hS]
  | C :: f, S1, σ, p, hC, hCl, hS1, hM, hZ, hZ2, hS, hR, hR2, hSd => by
    have hM1 : (ins S1 (vetor L C)).length ≤ M := (len_foldl_insG (vetor L) f _).trans hM
    have hM0 : S1.length ≤ M := (len_ins S1 _).trans hM1
    obtain ⟨σ1, h1⟩ := clausula L M C S1 σ (f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep]) p
      (hC C List.mem_cons_self) (hCl C List.mem_cons_self) hS1 hM0 hZ hZ2 hS hR hR2 hSd
    obtain ⟨σ2, h2⟩ := clausulas L M f (ins S1 (vetor L C)) σ1 { p with S := blocos (ins S1 (vetor L C)) }
      (fun D hD => hC D (List.mem_cons_of_mem _ hD)) (fun D hD => hCl D (List.mem_cons_of_mem _ hD))
      (ins_len (2 * L) S1 _ hS1 (vetor_len L C)) hM hZ hZ2 rfl hR hR2 hSd
    refine ⟨σ2, (h1.trans h2).conv (by simp [List.flatMap_cons, List.append_assoc]) (cfg_eq rfl ?_) ?_⟩
    · apply Pi.ext <;> simp
    · simp only [List.length_cons]
      nlinarith

/-! ## Os índices cabem na entrada -/

theorem sem_formula (f : List (List (ℕ × Bool))) :
    codificaSoFormula f = f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep] := by
  simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits]

theorem flat_mem {α β : Type} (g : α → List β) : ∀ (l : List α) (a : α), a ∈ l →
    (g a).length ≤ (l.flatMap g).length
  | [], _, h => absurd h List.not_mem_nil
  | b :: l, a, h => by
    rw [List.flatMap_cons, List.length_append]
    rcases List.mem_cons.mp h with rfl | h
    · omega
    · have := flat_mem g l a h; omega

theorem flat_len {α β : Type} (g : α → List β) (hg : ∀ a, 1 ≤ (g a).length) : ∀ (l : List α),
    l.length ≤ (l.flatMap g).length
  | [] => by simp
  | b :: l => by
    rw [List.flatMap_cons, List.length_append, List.length_cons]
    have := flat_len g hg l; have := hg b; omega

theorem indices (f : List (List (ℕ × Bool))) :
    (∀ C ∈ f, ∀ q ∈ C, q.1 < (codificaSoFormula f).length) ∧
      (∀ C ∈ f, C.length ≤ (codificaSoFormula f).length) ∧ f.length ≤ (codificaSoFormula f).length := by
  have hL : (codificaSoFormula f).length = (f.flatMap codificaClausula).length + 2 := by
    rw [sem_formula]; simp
  have hcl : ∀ C, (codificaClausula C).length = (C.flatMap codificaLiteral).length + 1 := by
    intro C; simp [codificaClausula]
  refine ⟨fun C hC q hq => ?_, fun C hC => ?_, ?_⟩
  · have h1 := flat_mem codificaClausula f C hC
    have h2 := flat_mem codificaLiteral C q hq
    have h3 : (codificaLiteral q).length = q.1 + 1 := by simp [codificaLiteral]
    rw [hcl] at h1
    omega
  · have h1 := flat_mem codificaClausula f C hC
    have h2 := flat_len codificaLiteral (fun q => by simp [codificaLiteral]) C
    rw [hcl] at h1
    omega
  · have := flat_len codificaClausula (fun C => by simp [codificaClausula]) f
    omega

/-! ## A execução inteira -/

theorem iter_len (j : ℕ) : ∀ (k : ℕ) (S : List (List Bool)), (∀ v ∈ S, v.length = 2 * (j + k)) →
    ∀ v ∈ rodada^[k] S, v.length = 2 * j
  | 0, S, h => by simpa using h
  | k + 1, S, h => by
    rw [Function.iterate_succ_apply]
    exact iter_len j k (rodada S) (rodada_len (2 * (j + k)) S (fun v hv => by rw [h v hv]; ring))

/-- O relógio da máquina das mortes: `L` é o comprimento da entrada, `M` a maior sombra. -/
def tempo (L M : ℕ) : ℕ :=
  (L + 1) + (L + 1) + (L * cCla L M + 1) + (L * cRod M M (2 * L) + 1) + (M + 3)

theorem execucao_com (f : List (List (ℕ × Bool))) (M : ℕ)
    (hM : ∀ k ≤ (codificaSoFormula f).length,
      (rodada^[k] (inicial (codificaSoFormula f).length f)).length ≤ M) :
    Runs (tempo (codificaSoFormula f).length M)
      (Turing.initList mortesTM (codificaSoFormula f)) (Turing.haltList mortesTM [algo f]) := by
  set w := codificaSoFormula f with hw
  set L := w.length with hL
  obtain ⟨i1, i2, i3⟩ := indices f
  rw [← hw, ← hL] at i1 i2 i3
  obtain ⟨σ1, h1⟩ := len_laco w r0 vazio
  obtain ⟨σ2, h2⟩ := vol_laco w.reverse σ1 [] { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z }
    (by simp [vazio, List.map_reverse])
  have hw' : w.reverse.reverse ++ [] = f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep] := by
    rw [List.reverse_reverse, List.append_nil, hw, sem_formula]
  rw [hw'] at h2
  obtain ⟨σ3, h3⟩ := clausulas L M f [] σ2 { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] }
    i1 i2 (by simp) (by simpa [inicial] using hM 0 (Nat.zero_le _)) (by simp [vazio, hL]) rfl rfl rfl rfl rfl
  have hS0 : ∀ v ∈ inicial L f, v.length = 2 * L := by
    unfold inicial
    exact (fun v hv => by
      have key : ∀ (g : List (List (ℕ × Bool))) (S : List (List Bool)), (∀ v ∈ S, v.length = 2 * L) →
          ∀ v ∈ g.foldl (fun S C => ins S (vetor L C)) S, v.length = 2 * L := by
        intro g
        induction g with
        | nil => intro S hS; simpa using hS
        | cons C g ih => intro S hS; exact ih _ (ins_len (2 * L) S _ hS (vetor_len L C))
      exact key f [] (by simp) v hv)
  obtain ⟨σ4, h4⟩ := rodadas M L L (inicial L f) σ3 []
    { { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] } with S := blocos (inicial L f) }
    hS0 hM le_rfl (by simp [vazio, hL]) rfl rfl rfl rfl rfl rfl rfl rfl rfl
  have hlast := iter_len 0 L (inicial L f) (by simpa using hS0)
  have hML : (rodada^[L] (inicial L f)).length ≤ M := hM L le_rfl
  have hchain := ((h1.trans h2).trans (h3.conv rfl rfl le_rfl)).trans h4
  rw [halt_eq, init_eq]
  show Runs _ _ ⟨none, r0, stks [] [(rodada^[L] (inicial L f)).isEmpty] vazio⟩
  cases hSL : rodada^[L] (inicial L f) with
  | nil =>
    have h5 := fim_vazio σ4
      { { { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] } with S := blocos (inicial L f) } with Z := [], S := blocos (rodada^[L] (inicial L f)) }
      (by simp [hSL, blocos]) rfl rfl rfl rfl rfl rfl rfl rfl rfl rfl rfl
    refine (hchain.trans h5).mono ?_
    have := Nat.mul_le_mul_right (cCla L M) i3
    unfold tempo
    simp only [List.length_reverse]
    omega
  | cons v S =>
    have hv0 : v.length = 0 := by simpa using hlast v (by rw [hSL]; exact List.mem_cons_self)
    obtain ⟨x, l, hxl⟩ : ∃ x l, blocos (rodada^[L] (inicial L f)) = x :: l := by
      rw [hSL, blocos_cons, List.eq_nil_of_length_eq_zero hv0]
      exact ⟨Cel.s, blocos S, rfl⟩
    have h5 := fim_cheio σ4
      { { { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] } with S := blocos (inicial L f) } with Z := [], S := blocos (rodada^[L] (inicial L f)) }
      x l hxl rfl rfl rfl rfl rfl rfl rfl rfl rfl rfl rfl
    have hbl := len_blocos 0 (rodada^[L] (inicial L f)) (by simpa using hlast)
    rw [hxl] at hbl
    refine (hchain.trans h5).mono ?_
    have := Nat.mul_le_mul_right (cCla L M) i3
    rw [hSL] at hML hbl
    unfold tempo
    simp only [List.length_reverse, Nat.mul_one] at hbl ⊢
    omega


/-- A maior sombra ao longo das rodadas. -/
def tamanho (f : List (List (ℕ × Bool))) : ℕ :=
  ((List.range ((codificaSoFormula f).length + 1)).map fun k =>
    (rodada^[k] (inicial (codificaSoFormula f).length f)).length).foldr max 0

theorem le_foldr_max : ∀ (l : List ℕ) (a : ℕ), a ∈ l → a ≤ l.foldr max 0
  | [], _, h => absurd h List.not_mem_nil
  | b :: l, a, h => by
    rw [List.foldr_cons]
    rcases List.mem_cons.mp h with rfl | h
    · exact le_max_left _ _
    · exact (le_foldr_max l a h).trans (le_max_right _ _)

theorem le_tamanho (f : List (List (ℕ × Bool))) (k : ℕ) (hk : k ≤ (codificaSoFormula f).length) :
    (rodada^[k] (inicial (codificaSoFormula f).length f)).length ≤ tamanho f :=
  le_foldr_max _ _ (List.mem_map.mpr ⟨k, List.mem_range.mpr (by omega), rfl⟩)

/-- ★ **A EXECUÇÃO.** Para toda fórmula, a máquina das mortes para em `haltList` com `[algo f]`
dentro de `tempo L (tamanho f)` passos. -/
theorem execucao (f : List (List (ℕ × Bool))) :
    Runs (tempo (codificaSoFormula f).length (tamanho f))
      (Turing.initList mortesTM (codificaSoFormula f)) (Turing.haltList mortesTM [algo f]) :=
  execucao_com f (tamanho f) (fun k hk => le_tamanho f k hk)

/-- ★ A saída no contrato do Mathlib. -/
theorem a_saida (f : List (List (ℕ × Bool))) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) (some (codificaSaida (algo f)))
      (tempo (codificaSoFormula f).length (tamanho f))) :=
  execucao f

/-- Com uma cota `M` para todas as sombras, o relógio é `tempo L M`. -/
theorem a_saida_com (f : List (List (ℕ × Bool))) (M : ℕ)
    (hM : ∀ k ≤ (codificaSoFormula f).length,
      (rodada^[k] (inicial (codificaSoFormula f).length f)).length ≤ M) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) (some (codificaSaida (algo f)))
      (tempo (codificaSoFormula f).length M)) :=
  execucao_com f M hM

theorem tempo_mono {L M M' : ℕ} (h : M ≤ M') : tempo L M ≤ tempo L M' := by
  unfold tempo cCla cRod cQ cIns
  gcongr

/-- O relógio é um polinômio de grau 3 em `L` e em `M`. -/
theorem tempo_poli (L M : ℕ) : tempo L M ≤ 400 * (L + 1) ^ 3 * (M + 1) ^ 3 := by
  unfold tempo cCla cRod cQ cIns
  have hL : 1 ≤ L + 1 := by omega
  have hM : 1 ≤ M + 1 := by omega
  nlinarith [Nat.zero_le L, Nat.zero_le M, Nat.mul_le_mul hL hM, Nat.zero_le (L * M),
    Nat.zero_le (L * L), Nat.zero_le (M * M), Nat.zero_le (L * M * M), Nat.zero_le (L * L * M),
    Nat.zero_le (L * L * M * M), Nat.zero_le (L * M * M * M), Nat.zero_le (L * L * M * M * M)]

end TGLExt.AMaquinaDasMortesNaFita

#print axioms TGLExt.AMaquinaDasMortesNaFita.execucao
#print axioms TGLExt.AMaquinaDasMortesNaFita.a_saida
#print axioms TGLExt.AMaquinaDasMortesNaFita.tempo_poli
