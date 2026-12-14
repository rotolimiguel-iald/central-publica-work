import Mathlib
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O decisor exaustivo, escrito como `FinTM2` no alfabeto da casa (oficina, 10/12/2026)

`AFronteira` pede `Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT`.
Este módulo escreve a máquina inteira que cumpre TUDO o que a fronteira pede, menos o
relógio polinomial:

* `decTM`: uma `Turing.FinTM2` fixa, com programa (`decM`), cinco pilhas e treze rótulos;
  a pilha de entrada usa o alfabeto `Simbolo` e a de saída usa `Bool`;
* recebe SÓ a fórmula (`codificaSoFormula`), sem testemunha;
* percorre as atribuições de comprimento `L` (o comprimento da entrada) como um contador
  binário, confere cada uma contra a fórmula e termina no `haltList` do Mathlib com
  `[decideSAT F]`;
* `oDecisorExaustivo : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT`,
  com relógio `tempo L = 2 ^ L * (6 * L + 4) + 7 * L + 8`.

O relógio é exponencial. Nada aqui habita `AFronteira`: o que falta é exatamente trocar
`tempo` por um polinômio, e isso é o problema em aberto.
-/

set_option autoImplicit false

namespace TGLExt.ODecisorExaustivo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-! ## A máquina -/

/-- As cinco pilhas: entrada, saída, a entrada já lida (invertida) e a atribuição partida em duas. -/
inductive DK : Type
  | ent | sai | rev | esq | dir
  deriving DecidableEq, Fintype

/-- O alfabeto de cada pilha. -/
@[reducible] def DΓ : DK → Type
  | .ent => Simbolo
  | .sai => Bool
  | .rev => Simbolo
  | .esq => Bool
  | .dir => Bool

/-- Os treze rótulos do programa. -/
inductive DΛ : Type
  | ini | rst | lit | tiq | vol | dec | inc | vol2 | lim1 | lim2 | lim3 | lim4 | fim
  deriving DecidableEq, Fintype

/-- O registrador finito. -/
structure Dσ : Type where
  sym : Option Simbolo
  bit : Option Bool
  sign : Bool
  cs : Bool
  ok : Bool

def dσEquiv : Dσ ≃ Option Simbolo × Option Bool × Bool × Bool × Bool where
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

def ehUm : Option Bool → Bool
  | some true => true
  | _ => false

/-- O bit lido bate com a polaridade do literal. -/
def bate : Option Bool → Bool → Bool
  | none, _ => false
  | some true, true => true
  | some true, false => false
  | some false, true => false
  | some false, false => true

/-- O programa. -/
def decM : DΛ → Turing.TM2.Stmt DΓ DΛ Dσ
  | .ini =>
      Turing.TM2.Stmt.pop DK.ent (fun s o => { s with sym := o })
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.push DK.rev (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.push DK.dir (fun _ => false)
              (Turing.TM2.Stmt.goto fun _ => DΛ.ini)))
          (Turing.TM2.Stmt.goto fun _ => DΛ.rst))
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
                (Turing.TM2.Stmt.push DK.esq (fun s => s.bit.getD false)
                  (Turing.TM2.Stmt.goto fun _ => DΛ.tiq))
                (Turing.TM2.Stmt.goto fun _ => DΛ.tiq))))
          (Turing.TM2.Stmt.push DK.ent (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.peek DK.dir (fun s o => ⟨none, none, s.sign, bate o s.sign || s.cs, s.ok⟩)
              (Turing.TM2.Stmt.goto fun _ => DΛ.vol))))
  | .vol =>
      Turing.TM2.Stmt.pop DK.esq (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
          (Turing.TM2.Stmt.push DK.dir (fun s => s.bit.getD false)
            (Turing.TM2.Stmt.goto fun _ => DΛ.vol))
          (Turing.TM2.Stmt.goto fun _ => DΛ.lit))
  | .dec =>
      Turing.TM2.Stmt.branch (fun s => s.ok)
        (Turing.TM2.Stmt.goto fun _ => DΛ.lim1)
        (Turing.TM2.Stmt.goto fun _ => DΛ.inc)
  | .inc =>
      Turing.TM2.Stmt.pop DK.dir (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => ehUm s.bit)
          (Turing.TM2.Stmt.push DK.esq (fun _ => false)
            (Turing.TM2.Stmt.goto fun _ => DΛ.inc))
          (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
            (Turing.TM2.Stmt.push DK.dir (fun _ => true)
              (Turing.TM2.Stmt.goto fun _ => DΛ.vol2))
            (Turing.TM2.Stmt.goto fun _ => DΛ.lim1)))
  | .vol2 =>
      Turing.TM2.Stmt.pop DK.esq (fun s o => { s with bit := o })
        (Turing.TM2.Stmt.branch (fun s => s.bit.isSome)
          (Turing.TM2.Stmt.push DK.dir (fun s => s.bit.getD false)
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

/-- A máquina: uma `FinTM2` do Mathlib, fixa. -/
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

/-! ## Configurações e execução -/

abbrev Cf := Turing.TM2.Cfg DΓ DΛ Dσ

/-- As cinco pilhas, explícitas. -/
def pil (e : List Simbolo) (s : List Bool) (r : List Simbolo) (l d : List Bool) :
    ∀ k : DK, List (DΓ k)
  | .ent => e
  | .sai => s
  | .rev => r
  | .esq => l
  | .dir => d

/-- Configuração em marcha: rótulo, registrador e as quatro pilhas de trabalho (saída vazia). -/
@[reducible] def cf (lb : DΛ) (sy : Option Simbolo) (bi : Option Bool) (sg c o : Bool)
    (e r : List Simbolo) (l d : List Bool) : Cf :=
  ⟨some lb, ⟨sy, bi, sg, c, o⟩, pil e [] r l d⟩

/-- Trecho de execução real, limitado por `n` aplicações do passo do Mathlib. -/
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

/-- Um passo, conferido componente a componente. -/
theorem um {lb : DΛ} {s : Dσ} {S : ∀ k, List (DΓ k)} {l' : Option DΛ} {s' : Dσ}
    {S' : ∀ k, List (DΓ k)}
    (hl : (Turing.TM2.stepAux (decM lb) s S).l = l')
    (hs : (Turing.TM2.stepAux (decM lb) s S).var = s')
    (hS : ∀ k, (Turing.TM2.stepAux (decM lb) s S).stk k = S' k) :
    Runs 1 (⟨some lb, s, S⟩ : Cf) ⟨l', s', S'⟩ :=
  Runs.one (congrArg some (cfg_eq hl hs hS))

theorem cf_congr {lb : DΛ} {sy : Option Simbolo} {bi : Option Bool} {sg : Bool}
    {c c' o o' : Bool} {e e' r r' : List Simbolo} {l l' d d' : List Bool}
    (hc : c = c') (ho : o = o') (he : e = e') (hr : r = r') (hl : l = l') (hd : d = d') :
    cf lb sy bi sg c o e r l d = cf lb sy bi sg c' o' e' r' l' d' := by
  subst hc
  subst ho
  subst he
  subst hr
  subst hl
  subst hd
  rfl

/-! ## Lemas de listas e de bits -/

theorem rep_passa {α : Type} (j : ℕ) (a : α) (r : List α) :
    List.replicate (j + 1) a ++ r = List.replicate j a ++ (a :: r) := by
  rw [List.replicate_succ', List.append_assoc]
  rfl

theorem rev_passa {α : Type} (b : α) (t l : List α) :
    (b :: t).reverse ++ l = t.reverse ++ (b :: l) := by
  rw [List.reverse_cons, List.append_assoc]
  rfl

theorem cabeca_drop : ∀ (d : List Bool) (i : ℕ), (d.drop i).head? = d[i]?
  | [], i => by simp
  | b :: r, 0 => by simp
  | b :: r, i + 1 => by simp

theorem ou3 (a b c : Bool) : (b || (a || c)) = ((a || b) || c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem e3 (a b c : Bool) : (b && (a && c)) = ((a && b) && c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem bate_iff (o : Option Bool) (s : Bool) : bate o s = true ↔ o = some s := by
  rcases o with _ | (_ | _) <;> cases s <;> decide

/-- A verificação da casa, dita com `bate`. -/
theorem verifica_eq (F : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita F bs = F.all (fun C => C.any (fun p => bate bs[p.1]? p.2)) := by
  unfold verificaNaFita
  congr 1
  funext C
  congr 1
  funext p
  generalize bs[p.1]? = o
  generalize p.2 = s
  rcases o with _ | (_ | _) <;> cases s <;> rfl

/-! ## Os laços, um a um -/

theorem ini_laco (w : List Simbolo) : ∀ (sy : Option Simbolo) (r : List Simbolo) (d : List Bool),
    Runs (w.length + 1) (cf .ini sy none false false true w r [] d)
      (cf .rst none none false false true [] (w.reverse ++ r) []
        (List.replicate w.length false ++ d)) := by
  induction w with
  | nil =>
    intro sy r d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro sy r d
    have h1 : Runs 1 (cf .ini sy none false false true (t :: ts) r [] d)
        (cf .ini (some t) none false false true ts (t :: r) [] (false :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some t) (t :: r) (false :: d))).conv rfl
      (cf_congr rfl rfl rfl (rev_passa t ts r).symm rfl (rep_passa ts.length false d).symm)
      (by rw [List.length_cons]; omega)

theorem rst_laco (r : List Simbolo) : ∀ (sy : Option Simbolo) (sg c o : Bool) (e : List Simbolo)
    (d : List Bool),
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

theorem lit_C (sg c o : Bool) (e r : List Simbolo) (d : List Bool) :
    Runs 1 (cf .lit none none sg c o (Simbolo.fimC :: e) r [] d)
      (cf .lit none none sg false (c && o) e (Simbolo.fimC :: r) [] d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem lit_Fim (sg c o : Bool) (e r : List Simbolo) (d : List Bool) :
    Runs 1 (cf .lit none none sg c o (Simbolo.fimF :: e) r [] d)
      (cf .dec none none sg c o e (Simbolo.fimF :: r) [] d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem tiq_laco (j : ℕ) : ∀ (sy : Option Simbolo) (bi : Option Bool) (x : Simbolo)
    (_ : ehTick (some x) = false) (e r : List Simbolo) (l d : List Bool) (sg c o : Bool),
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

theorem vol_laco (l : List Bool) : ∀ (bi : Option Bool) (d : List Bool) (sg c o : Bool)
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

/-- Um literal inteiro: lê a polaridade, desce os tiques, confere o bit e devolve a atribuição. -/
theorem lit_bloco (i : ℕ) (s : Bool) (x : Simbolo) (hx : ehTick (some x) = false)
    (e r : List Simbolo) (d : List Bool) (sg c o : Bool) :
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
      have hlen : ((d.take i).reverse ++ ([] : List Bool)).length ≤ i := by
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

/-- Os literais de uma cláusula. -/
theorem lits_bloco (C : List (ℕ × Bool)) : ∀ (e r : List Simbolo) (d : List Bool) (sg c o : Bool),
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

/-- Uma cláusula inteira. -/
theorem clausula_bloco (C : List (ℕ × Bool)) (e r : List Simbolo) (d : List Bool) (sg o : Bool) :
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

/-- Todas as cláusulas. -/
theorem clausulas_bloco (F : List (List (ℕ × Bool))) : ∀ (e r : List Simbolo) (d : List Bool)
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

/-- A varredura inteira: a máquina confere a atribuição `d` contra a fórmula. -/
theorem varredura (F : List (List (ℕ × Bool))) (d : List Bool) (sg : Bool) :
    ∃ sg' : Bool, Runs (3 * (codificaFormula F).length)
      (cf .lit none none sg false true (codificaFormula F ++ [Simbolo.sep]) [] [] d)
      (cf .dec none none sg' false (verificaNaFita F d) [Simbolo.sep]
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

/-- Uma rodada: devolve a entrada à pilha e confere a atribuição corrente. -/
theorem rodada (F : List (List (ℕ × Bool))) (d : List Bool) (sg c o : Bool)
    (e r : List Simbolo) (he : r.reverse ++ e = codificaFormula F ++ [Simbolo.sep]) :
    ∃ sg' : Bool, Runs (r.length + 1 + 3 * (codificaFormula F).length)
      (cf .rst none none sg c o e r [] d)
      (cf .dec none none sg' false (verificaNaFita F d) [Simbolo.sep]
        (codificaFormula F).reverse [] d) := by
  have h1 := rst_laco r none sg c o e d
  rw [he] at h1
  obtain ⟨sg', h2⟩ := varredura F d sg
  exact ⟨sg', h1.trans h2⟩

theorem dec_sim (sg c : Bool) (e r : List Simbolo) (l d : List Bool) :
    Runs 1 (cf .dec none none sg c true e r l d) (cf .lim1 none none sg c true e r l d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem dec_nao (sg c : Bool) (e r : List Simbolo) (l d : List Bool) :
    Runs 1 (cf .dec none none sg c false e r l d) (cf .inc none none sg c false e r l d) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem inc_laco (k : ℕ) : ∀ (l : List Bool) (bi : Option Bool) (rest : List Bool)
    (sg c o : Bool) (e r : List Simbolo),
    Runs (k + 1) (cf .inc none bi sg c o e r l (List.replicate k true ++ false :: rest))
      (cf .vol2 none (some false) sg c o e r (List.replicate k false ++ l) (true :: rest)) := by
  induction k with
  | zero =>
    intro l bi rest sg c o e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | succ k ih =>
    intro l bi rest sg c o e r
    have h1 : Runs 1
        (cf .inc none bi sg c o e r l (List.replicate (k + 1) true ++ false :: rest))
        (cf .inc none (some true) sg c o e r (false :: l)
          (List.replicate k true ++ false :: rest)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (false :: l) (some true) rest sg c o e r)).conv rfl
      (cf_congr rfl rfl rfl rfl (rep_passa k false l).symm rfl) (by omega)

theorem inc_estouro (k : ℕ) : ∀ (l : List Bool) (bi : Option Bool) (sg c o : Bool)
    (e r : List Simbolo),
    Runs (k + 1) (cf .inc none bi sg c o e r l (List.replicate k true))
      (cf .lim1 none none sg c o e r (List.replicate k false ++ l) []) := by
  induction k with
  | zero =>
    intro l bi sg c o e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | succ k ih =>
    intro l bi sg c o e r
    have h1 : Runs 1 (cf .inc none bi sg c o e r l (List.replicate (k + 1) true))
        (cf .inc none (some true) sg c o e r (false :: l) (List.replicate k true)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (false :: l) (some true) sg c o e r)).conv rfl
      (cf_congr rfl rfl rfl rfl (rep_passa k false l).symm rfl) (by omega)

theorem vol2_laco (l : List Bool) : ∀ (bi : Option Bool) (d : List Bool) (sg c o : Bool)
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

/-! ## A limpeza final -/

theorem lim1_laco (e : List Simbolo) : ∀ (sy : Option Simbolo) (r : List Simbolo)
    (l d : List Bool) (sg c o : Bool),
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

theorem lim2_laco (r : List Simbolo) : ∀ (sy : Option Simbolo) (l d : List Bool)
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

theorem lim3_laco (d : List Bool) : ∀ (bi : Option Bool) (l : List Bool) (sg c o : Bool),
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

theorem lim4_laco (l : List Bool) : ∀ (bi : Option Bool) (sg c o : Bool),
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

/-- A limpeza: esvazia as quatro pilhas de trabalho, escreve o veredito e para. -/
theorem limpeza (e r : List Simbolo) (l d : List Bool) (sg c o : Bool) :
    Runs (e.length + r.length + d.length + l.length + 5) (cf .lim1 none none sg c o e r l d)
      (⟨none, dInit, pil [] [o] [] [] []⟩ : Cf) :=
  ((lim1_laco e none r l d sg c o).trans ((lim2_laco r none l d sg c o).trans
    ((lim3_laco d none l sg c o).trans ((lim4_laco l none sg c o).trans
      (fim_passo sg c o))))).mono (by omega)

/-! ## O contador binário -/

/-- O valor de uma atribuição lida como número binário (bit menos significativo primeiro). -/
def val : List Bool → ℕ
  | [] => 0
  | true :: r => 1 + 2 * val r
  | false :: r => 0 + 2 * val r

theorem val_lt (d : List Bool) : val d < 2 ^ d.length := by
  induction d with
  | nil => exact Nat.one_pos
  | cons b r ih =>
    have h2 : 2 ^ (b :: r).length = 2 * 2 ^ r.length := by
      rw [List.length_cons, pow_succ, Nat.mul_comm]
    rw [h2]
    cases b
    · show 0 + 2 * val r < 2 * 2 ^ r.length
      omega
    · show 1 + 2 * val r < 2 * 2 ^ r.length
      omega

theorem val_rep_false (k : ℕ) : val (List.replicate k false) = 0 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    show 0 + 2 * val (List.replicate k false) = 0
    omega

theorem val_rep_true (k : ℕ) : val (List.replicate k true) + 1 = 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    show 1 + 2 * val (List.replicate k true) + 1 = 2 ^ (k + 1)
    rw [pow_succ]
    omega

theorem val_inc (k : ℕ) (rest : List Bool) :
    val (List.replicate k false ++ true :: rest) =
      val (List.replicate k true ++ false :: rest) + 1 := by
  induction k with
  | zero =>
    show 1 + 2 * val rest = 0 + 2 * val rest + 1
    omega
  | succ k ih =>
    show 0 + 2 * val (List.replicate k false ++ true :: rest) =
      1 + 2 * val (List.replicate k true ++ false :: rest) + 1
    omega

theorem val_inj : ∀ (a b : List Bool), a.length = b.length → val a = val b → a = b := by
  intro a
  induction a with
  | nil =>
    intro b hl _
    cases b with
    | nil => rfl
    | cons y b' => simp at hl
  | cons x a' ih =>
    intro b hl hv
    cases b with
    | nil => simp at hl
    | cons y b' =>
      have hl' : a'.length = b'.length := by simpa using hl
      cases x <;> cases y
      · have h : val a' = val b' := by
          change 0 + 2 * val a' = 0 + 2 * val b' at hv
          omega
        rw [ih b' hl' h]
      · exfalso
        change 0 + 2 * val a' = 1 + 2 * val b' at hv
        omega
      · exfalso
        change 1 + 2 * val a' = 0 + 2 * val b' at hv
        omega
      · have h : val a' = val b' := by
          change 1 + 2 * val a' = 1 + 2 * val b' at hv
          omega
        rw [ih b' hl' h]

/-- Toda atribuição ou tem um `false` depois de `k` uns, ou é toda de uns. -/
theorem forma (d : List Bool) :
    (∃ k rest, d = List.replicate k true ++ false :: rest) ∨ d = List.replicate d.length true := by
  induction d with
  | nil => exact Or.inr rfl
  | cons b r ih =>
    cases b
    · exact Or.inl ⟨0, r, rfl⟩
    · rcases ih with ⟨k, rest, h⟩ | h
      · exact Or.inl ⟨k + 1, rest, congrArg (List.cons true) h⟩
      · exact Or.inr (congrArg (List.cons true) h)

/-! ## A busca inteira -/

/-- A busca: do veredito da atribuição `d` em diante, a máquina percorre todas as atribuições
seguintes do contador e chega à limpeza com o veredito certo. -/
theorem busca (F : List (List (ℕ × Bool))) (L R : ℕ)
    (hR : 4 * (codificaFormula F).length + 2 * L + 4 ≤ R) :
    ∀ (n : ℕ) (d : List Bool) (sg : Bool), d.length = L → val d + n = 2 ^ L →
      ∃ (b sg' : Bool) (l' d' : List Bool), l'.length + d'.length = L ∧
        Runs (n * R)
          (cf .dec none none sg false (verificaNaFita F d) [Simbolo.sep]
            (codificaFormula F).reverse [] d)
          (cf .lim1 none none sg' false b [Simbolo.sep] (codificaFormula F).reverse l' d') ∧
        (b = true → ∃ x : List Bool, verificaNaFita F x = true) ∧
        (b = false → ∀ x : List Bool, x.length = L → val d ≤ val x →
          verificaNaFita F x = false) := by
  intro n
  induction n with
  | zero =>
    intro d sg hL hv
    exfalso
    have h := val_lt d
    rw [hL] at h
    omega
  | succ n ih =>
    intro d sg hL hv
    have hmul := Nat.add_one_mul n R
    cases hver : verificaNaFita F d with
    | true =>
      refine ⟨true, sg, [], d, by simpa using hL, ?_, fun _ => ⟨d, hver⟩, fun h => by cases h⟩
      exact (dec_sim sg false [Simbolo.sep] (codificaFormula F).reverse [] d).mono (by omega)
    | false =>
      have h0 := dec_nao sg false [Simbolo.sep] (codificaFormula F).reverse [] d
      rcases forma d with ⟨k, rest, hd⟩ | hd
      · subst hd
        have hk : k + 1 + rest.length = L := by
          rw [← hL, List.length_append, List.length_replicate, List.length_cons]
          omega
        have h1 := inc_laco k [] none rest sg false false [Simbolo.sep]
          (codificaFormula F).reverse
        have h2 := vol2_laco (List.replicate k false ++ []) (some false) (true :: rest) sg false
          false [Simbolo.sep] (codificaFormula F).reverse
        have hd2 : (List.replicate k false ++ ([] : List Bool)).reverse ++ true :: rest =
            List.replicate k false ++ true :: rest := by simp
        rw [hd2] at h2
        obtain ⟨sg1, h3⟩ := rodada F (List.replicate k false ++ true :: rest) sg false false
          [Simbolo.sep] (codificaFormula F).reverse (by simp)
        obtain ⟨b, sg', l', d', hlen, hrun, ht, hf⟩ :=
          ih (List.replicate k false ++ true :: rest) sg1
            (by rw [List.length_append, List.length_replicate, List.length_cons]; omega)
            (by rw [val_inc]; omega)
        refine ⟨b, sg', l', d', hlen, ?_, ht, ?_⟩
        · refine (h0.trans (h1.trans (h2.trans (h3.trans hrun)))).mono ?_
          have e1 : (List.replicate k false ++ ([] : List Bool)).length = k := by simp
          have e2 : (codificaFormula F).reverse.length = (codificaFormula F).length := by simp
          omega
        · intro hb x hx hle
          by_cases hxe : val x = val (List.replicate k true ++ false :: rest)
          · have hxd : x = List.replicate k true ++ false :: rest :=
              val_inj x _ (by rw [hx, ← hL]) hxe
            rw [hxd]
            exact hver
          · exact hf hb x hx (by rw [val_inc]; omega)
      · rw [hL] at hd
        subst hd
        have h1 := inc_estouro L [] none sg false false [Simbolo.sep] (codificaFormula F).reverse
        refine ⟨false, sg, List.replicate L false ++ [], [], by simp,
          (h0.trans h1).mono (by omega), (fun h => by cases h), ?_⟩
        intro _ x hx _
        have hv1 := val_rep_true L
        have hv2 := val_lt x
        rw [hx] at hv2
        have hxd : x = List.replicate L true :=
          val_inj x _ (by rw [hx, List.length_replicate]) (by omega)
        rw [hxd]
        exact hver

/-! ## A completude: basta procurar entre as atribuições de comprimento `L` -/

/-- Ajusta uma atribuição ao comprimento `n` (corta ou completa com `false`). -/
def ajusta : ℕ → List Bool → List Bool
  | 0, _ => []
  | n + 1, [] => false :: ajusta n []
  | n + 1, b :: bs => b :: ajusta n bs

theorem ajusta_len : ∀ (n : ℕ) (bs : List Bool), (ajusta n bs).length = n
  | 0, _ => by simp [ajusta]
  | n + 1, [] => by simp [ajusta, ajusta_len n []]
  | n + 1, b :: bs => by simp [ajusta, ajusta_len n bs]

theorem ajusta_get : ∀ (n : ℕ) (bs : List Bool) (i : ℕ) (v : Bool),
    bs[i]? = some v → i < n → (ajusta n bs)[i]? = some v
  | 0, _, _, _, _, h => absurd h (Nat.not_lt_zero _)
  | n + 1, [], i, v, h, _ => by simp at h
  | n + 1, b :: bs, 0, v, h, _ => by simpa [ajusta] using h
  | n + 1, b :: bs, i + 1, v, h, hi => by
      have h' : bs[i]? = some v := by simpa using h
      have h2 := ajusta_get n bs i v h' (by omega)
      simpa [ajusta] using h2

theorem lit_no_comp (C : List (ℕ × Bool)) :
    ∀ p ∈ C, p.1 < (C.flatMap codificaLiteral).length := by
  induction C with
  | nil =>
    intro p hp
    cases hp
  | cons q C' ih =>
    intro p hp
    have hq := comp_literal q
    rw [List.flatMap_cons, List.length_append]
    rcases List.mem_cons.mp hp with hpq | hp'
    · rw [hpq]
      omega
    · have h := ih p hp'
      omega

theorem cl_no_comp (F : List (List (ℕ × Bool))) :
    ∀ C ∈ F, ∀ p ∈ C, p.1 < (F.flatMap codificaClausula).length := by
  induction F with
  | nil =>
    intro C hC
    cases hC
  | cons C0 F' ih =>
    intro C hC p hp
    have hq := comp_clausula C0
    rw [List.flatMap_cons, List.length_append]
    rcases List.mem_cons.mp hC with hCq | hC'
    · have h := lit_no_comp C p hp
      rw [hCq] at h
      omega
    · have h := ih C hC' p hp
      omega

/-- Se a fórmula é satisfazível, é satisfeita por uma atribuição de comprimento `L`, desde que
`L` passe de todos os índices. -/
theorem completa (F : List (List (ℕ × Bool))) (L : ℕ) (hL : ∀ C ∈ F, ∀ p ∈ C, p.1 < L)
    (h : satisfazivel F) : ∃ x : List Bool, x.length = L ∧ verificaNaFita F x = true := by
  obtain ⟨bs, hbs⟩ := h
  refine ⟨ajusta L bs, ajusta_len L bs, ?_⟩
  rw [verifica_eq] at hbs ⊢
  rw [List.all_eq_true] at hbs ⊢
  intro C hC
  have h1 : C.any (fun p => bate bs[p.1]? p.2) = true := hbs C hC
  show C.any (fun p => bate (ajusta L bs)[p.1]? p.2) = true
  rw [List.any_eq_true] at h1 ⊢
  obtain ⟨p, hp, hb⟩ := h1
  exact ⟨p, hp, (bate_iff _ _).mpr
    (ajusta_get L bs p.1 p.2 ((bate_iff _ _).mp hb) (hL C hC p hp))⟩

theorem decide_de_b (F : List (List (ℕ × Bool))) (b : Bool) (h1 : b = true → satisfazivel F)
    (h2 : b = false → ¬ satisfazivel F) : decideSAT F = b := by
  classical
  cases b with
  | true =>
    unfold decideSAT
    simp only [decide_eq_true_eq]
    exact h1 rfl
  | false =>
    unfold decideSAT
    simp only [decide_eq_false_iff_not]
    exact h2 rfl

/-! ## A execução inteira e o contrato do Mathlib -/

/-- O relógio do decisor: exponencial no comprimento da entrada. -/
def tempo (L : ℕ) : ℕ := 2 ^ L * (6 * L + 4) + 7 * L + 8

theorem init_eq (w : List Simbolo) :
    Turing.initList decTM w = cf .ini none none false false true w [] [] [] :=
  cfg_eq rfl rfl (fun q => by cases q <;> rfl)

theorem halt_eq (out : List Bool) :
    Turing.haltList decTM out = (⟨none, dInit, pil [] out [] [] []⟩ : Cf) :=
  cfg_eq rfl rfl (fun q => by cases q <;> rfl)

/-- ★ A execução inteira: recebendo só a fórmula, a máquina para em `haltList` com
`[decideSAT F]`, dentro de `tempo` passos. -/
theorem execucao (F : List (List (ℕ × Bool))) :
    Runs (tempo (codificaSoFormula F).length) (Turing.initList decTM (codificaSoFormula F))
      (Turing.haltList decTM [decideSAT F]) := by
  obtain ⟨w, hw⟩ : ∃ w, w = codificaFormula F ++ [Simbolo.sep] := ⟨_, rfl⟩
  have hcod : codificaSoFormula F = w := by
    rw [hw]
    simp [codificaSoFormula, codificaEntrada, codificaBits]
  have hlen : w.length = (codificaFormula F).length + 1 := by
    rw [hw, List.length_append]
    rfl
  rw [hcod]
  have h1 := (ini_laco w none [] []).conv rfl
    (cf_congr rfl rfl rfl (List.append_nil _) rfl (List.append_nil _)) (le_refl _)
  obtain ⟨sg1, h2⟩ := rodada F (List.replicate w.length false) false false true [] w.reverse
    (by rw [hw]; simp)
  obtain ⟨b, sg2, l', d', hlen', h3, ht, hf⟩ :=
    busca F w.length (6 * w.length + 4) (by omega) (2 ^ w.length)
      (List.replicate w.length false) sg1 (List.length_replicate ..)
      (by rw [val_rep_false]; omega)
  have h4 := limpeza [Simbolo.sep] (codificaFormula F).reverse l' d' sg2 false b
  have hb : decideSAT F = b := by
    refine decide_de_b F b (fun hb => ht hb) (fun hb hsat => ?_)
    obtain ⟨x, hxl, hxv⟩ := completa F w.length (fun C hC p hp => by
      have h := cl_no_comp F C hC p hp
      have hq := comp_formula F
      omega) hsat
    have hx0 := hf hb x hxl (by rw [val_rep_false]; exact Nat.zero_le _)
    rw [hx0] at hxv
    cases hxv
  rw [hb, init_eq, halt_eq]
  refine (h1.trans (h2.trans (h3.trans h4))).mono ?_
  have e1 : w.reverse.length = w.length := by simp
  have e2 : (codificaFormula F).reverse.length = (codificaFormula F).length := by simp
  have e3 : ([Simbolo.sep] : List Simbolo).length = 1 := rfl
  unfold tempo
  omega

/-- ★ A saída no contrato do Mathlib. -/
theorem decisor_saida (F : List (List (ℕ × Bool))) :
    Nonempty (Turing.TM2OutputsInTime decTM (codificaSoFormula F)
      (some (codificaSaida (decideSAT F))) (tempo (codificaSoFormula F).length)) :=
  execucao F

/-- ★ O habitante: `decideSAT`, recebendo só a fórmula, é computado por uma `FinTM2` fixa no
alfabeto da casa, com relógio exponencial. -/
noncomputable def oDecisorExaustivo :
    Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT where
  tm := decTM
  inputAlphabet := Equiv.refl Simbolo
  outputAlphabet := Equiv.refl Bool
  time := tempo
  outputsFun := fun F => by
    show Turing.TM2OutputsInTime decTM (List.map id (codificaSoFormula F))
      (some (List.map id (codificaSaida (decideSAT F)))) (tempo (codificaSoFormula F).length)
    rw [List.map_id, List.map_id]
    exact Classical.choice (decisor_saida F)

/-- ★ SAT, com a codificação da fronteira, é computável por máquina TM2 do Mathlib em tempo
`tempo`. É a mesma forma de `AFronteira`, com relógio exponencial no lugar do polinômio. -/
theorem o_decisor_exaustivo_existe :
    Nonempty (Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT) :=
  ⟨oDecisorExaustivo⟩

/-- A decisão é computável na máquina padrão (sem cota). -/
theorem decideSAT_e_tm2_computavel :
    Nonempty (Turing.TM2Computable codificaSoFormula codificaSaida decideSAT) :=
  ⟨oDecisorExaustivo.toTM2Computable⟩

/-- O relógio do habitante é o exponencial declarado. -/
theorem o_relogio_do_decisor (L : ℕ) :
    oDecisorExaustivo.time L = 2 ^ L * (6 * L + 4) + 7 * L + 8 := rfl

/-- O relógio escrito passa de `2 ^ L`: este habitante não é o da fronteira. -/
theorem o_relogio_passa_de_dois_a_L (L : ℕ) : 2 ^ L ≤ oDecisorExaustivo.time L := by
  rw [o_relogio_do_decisor]
  have h : 2 ^ L * 1 ≤ 2 ^ L * (6 * L + 4) := Nat.mul_le_mul_left _ (by omega)
  omega

end TGLExt.ODecisorExaustivo
