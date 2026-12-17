import TGLExt.ALeituraDasSetas

/-!
# A máquina das setas (candidato, 15/12/2026)

A leitura das setas (`TGLExt.ALeituraDasSetas`) escrita como `Turing.FinTM2` do Mathlib, no
alfabeto da casa, recebendo SÓ a fórmula (`codificaSoFormula`), sem testemunha e sem oráculo.

* `setTM`: uma `Turing.FinTM2` fixa, com programa (`setM`), cinco pilhas e quinze rótulos. A
  pilha de entrada usa `Simbolo`, a de saída usa `Bool`; as duas de trabalho guardam um posto
  (`Cel`) por símbolo da fita.
* `execucao`: para TODA fórmula, a máquina para no `haltList` do Mathlib com `[leSetas F]`,
  dentro de `tempo L` passos, onde `L` é o comprimento da entrada e `tempo` é um polinômio de
  grau três.
* `★ aMaquinaDasSetas : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leSetas`.
* `★ a_seta_na_fita`: se toda cláusula tem até dois lados, a saída da máquina é
  `[decideSAT F]`, dentro do mesmo relógio polinomial.

O que NÃO está aqui: `AFronteira`. A função computada é `leSetas`, que só coincide com
`decideSAT` no triângulo aberto (cláusulas de até dois lados). Com três lados a máquina ainda
para dentro do mesmo relógio, mas o bit que escreve não é o sentido. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaDasSetas

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ALeituraDasSetas
open TGLExt.ODecisorExaustivo (rep_passa rev_passa comp_literal comp_clausula comp_formula
  prox_nao_tick ehTick ehLitT ehLitF ehFimC ehFimF)

/-! ## A máquina -/

/-- As cinco pilhas: entrada, saída, a entrada já lida (invertida) e os postos partidos em duas. -/
inductive SK : Type
  | ent | sai | rev | esq | dir
  deriving DecidableEq, Fintype

/-- O alfabeto de cada pilha. -/
@[reducible] def SΓ : SK → Type
  | .ent => Simbolo
  | .sai => Bool
  | .rev => Simbolo
  | .esq => Cel
  | .dir => Cel

/-- Os quinze rótulos do programa. -/
inductive SΛ : Type
  | ini | rst | lit | tiq | vol | rwc | swp | vol2 | esc | vol3 | lim1 | lim2 | lim3 | lim4 | fim
  deriving DecidableEq, Fintype

/-- O registrador finito. -/
structure Sσ : Type where
  sym : Option Simbolo
  cel : Option Cel
  sign : Bool
  mode : Bool
  sat : Bool
  u1 : Bool
  u2 : Bool
  ch : Bool
  fin : Bool
  ok : Bool

def sσEquiv : Sσ ≃ Option Simbolo × Option Cel × Bool × Bool × Bool × Bool × Bool × Bool ×
    Bool × Bool where
  toFun s := (s.sym, s.cel, s.sign, s.mode, s.sat, s.u1, s.u2, s.ch, s.fin, s.ok)
  invFun p := ⟨p.1, p.2.1, p.2.2.1, p.2.2.2.1, p.2.2.2.2.1, p.2.2.2.2.2.1, p.2.2.2.2.2.2.1,
    p.2.2.2.2.2.2.2.1, p.2.2.2.2.2.2.2.2.1, p.2.2.2.2.2.2.2.2.2⟩
  left_inv s := by cases s; rfl
  right_inv _ := rfl

instance : Fintype Sσ := Fintype.ofEquiv _ sσEquiv.symm

/-- O registrador entre cláusulas, com o resumo `x` da cláusula em leitura. -/
def rg (sg m : Bool) (x : Sm) (ch fin : Bool) : Sσ :=
  ⟨none, none, sg, m, x.c, x.u1, x.u2, ch, fin, true⟩

/-- O registrador limpo, no modo de ler. -/
def lmp (ch fin : Bool) : Sσ := ⟨none, none, false, false, false, false, false, ch, fin, true⟩

/-- O registrador limpo, no modo de obrigar. -/
def obr (ch fin : Bool) : Sσ := ⟨none, none, false, true, false, false, false, ch, fin, true⟩

/-- O registrador da limpeza final, com o veredito. -/
def fimR (b : Bool) : Sσ := ⟨none, none, false, false, false, false, false, false, true, b⟩

def sInit : Sσ := lmp false true

def comSym (s : Sσ) (o : Option Simbolo) : Sσ := { s with sym := o }

def comCel (s : Sσ) (o : Option Cel) : Sσ := { s with cel := o }

/-- O registrador depois de ler o posto de um literal. -/
def leu (s : Sσ) (o : Option Cel) : Sσ :=
  ⟨none, o, s.sign, s.mode, bat o s.sign || s.sat, liv o || s.u1, (liv o && s.u1) || s.u2,
    s.ch, s.fin, s.ok⟩

/-- O programa. -/
def setM : SΛ → Turing.TM2.Stmt SΓ SΛ Sσ
  | .ini =>
      Turing.TM2.Stmt.pop SK.ent comSym
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.push SK.rev (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.push SK.dir (fun _ => Cel.U)
              (Turing.TM2.Stmt.goto fun _ => SΛ.ini)))
          (Turing.TM2.Stmt.load (fun s => lmp false s.fin)
            (Turing.TM2.Stmt.goto fun _ => SΛ.rst)))
  | .rst =>
      Turing.TM2.Stmt.pop SK.rev comSym
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.push SK.ent (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.goto fun _ => SΛ.rst))
          (Turing.TM2.Stmt.load (fun s => lmp false s.fin)
            (Turing.TM2.Stmt.goto fun _ => SΛ.lit)))
  | .lit =>
      Turing.TM2.Stmt.pop SK.ent comSym
        (Turing.TM2.Stmt.branch (fun s => ehLitT s.sym)
          (Turing.TM2.Stmt.push SK.rev (fun _ => Simbolo.litT)
            (Turing.TM2.Stmt.load (fun s => { s with sym := none, sign := true })
              (Turing.TM2.Stmt.goto fun _ => SΛ.tiq)))
          (Turing.TM2.Stmt.branch (fun s => ehLitF s.sym)
            (Turing.TM2.Stmt.push SK.rev (fun _ => Simbolo.litF)
              (Turing.TM2.Stmt.load (fun s => { s with sym := none, sign := false })
                (Turing.TM2.Stmt.goto fun _ => SΛ.tiq)))
            (Turing.TM2.Stmt.branch (fun s => ehFimC s.sym)
              (Turing.TM2.Stmt.branch (fun s => s.mode || s.sat || (s.u1 && s.u2))
                (Turing.TM2.Stmt.push SK.rev (fun _ => Simbolo.fimC)
                  (Turing.TM2.Stmt.load (fun s => lmp (s.mode || s.ch) s.fin)
                    (Turing.TM2.Stmt.goto fun _ => SΛ.lit)))
                (Turing.TM2.Stmt.push SK.ent (fun _ => Simbolo.fimC)
                  (Turing.TM2.Stmt.branch (fun s => s.u1)
                    (Turing.TM2.Stmt.load (fun s => lmp s.ch s.fin)
                      (Turing.TM2.Stmt.goto fun _ => SΛ.rwc))
                    (Turing.TM2.Stmt.branch (fun s => s.fin)
                      (Turing.TM2.Stmt.load (fun _ => fimR false)
                        (Turing.TM2.Stmt.goto fun _ => SΛ.lim1))
                      (Turing.TM2.Stmt.load (fun _ => lmp false true)
                        (Turing.TM2.Stmt.goto fun _ => SΛ.swp))))))
              (Turing.TM2.Stmt.branch (fun s => ehFimF s.sym)
                (Turing.TM2.Stmt.push SK.rev (fun _ => Simbolo.fimF)
                  (Turing.TM2.Stmt.branch (fun s => s.ch)
                    (Turing.TM2.Stmt.load (fun s => lmp false s.fin)
                      (Turing.TM2.Stmt.goto fun _ => SΛ.rst))
                    (Turing.TM2.Stmt.load (fun _ => lmp false false)
                      (Turing.TM2.Stmt.goto fun _ => SΛ.swp))))
                (Turing.TM2.Stmt.load (fun _ => fimR false)
                  (Turing.TM2.Stmt.goto fun _ => SΛ.lim1))))))
  | .tiq =>
      Turing.TM2.Stmt.pop SK.ent comSym
        (Turing.TM2.Stmt.branch (fun s => ehTick s.sym)
          (Turing.TM2.Stmt.push SK.rev (fun _ => Simbolo.tick)
            (Turing.TM2.Stmt.pop SK.dir comCel
              (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
                (Turing.TM2.Stmt.push SK.esq (fun s => s.cel.getD Cel.U)
                  (Turing.TM2.Stmt.goto fun _ => SΛ.tiq))
                (Turing.TM2.Stmt.goto fun _ => SΛ.tiq))))
          (Turing.TM2.Stmt.push SK.ent (fun s => s.sym.getD Simbolo.tick)
            (Turing.TM2.Stmt.pop SK.dir leu
              (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
                (Turing.TM2.Stmt.push SK.dir (fun s => nova s.mode s.sign (s.cel.getD Cel.U))
                  (Turing.TM2.Stmt.goto fun _ => SΛ.vol))
                (Turing.TM2.Stmt.goto fun _ => SΛ.vol)))))
  | .vol =>
      Turing.TM2.Stmt.pop SK.esq comCel
        (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
          (Turing.TM2.Stmt.push SK.dir (fun s => s.cel.getD Cel.U)
            (Turing.TM2.Stmt.goto fun _ => SΛ.vol))
          (Turing.TM2.Stmt.goto fun _ => SΛ.lit))
  | .rwc =>
      Turing.TM2.Stmt.pop SK.rev comSym
        (Turing.TM2.Stmt.branch (fun s => ehFimC s.sym)
          (Turing.TM2.Stmt.push SK.rev (fun _ => Simbolo.fimC)
            (Turing.TM2.Stmt.load (fun s => obr s.ch s.fin)
              (Turing.TM2.Stmt.goto fun _ => SΛ.lit)))
          (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
            (Turing.TM2.Stmt.push SK.ent (fun s => s.sym.getD Simbolo.tick)
              (Turing.TM2.Stmt.goto fun _ => SΛ.rwc))
            (Turing.TM2.Stmt.load (fun s => obr s.ch s.fin)
              (Turing.TM2.Stmt.goto fun _ => SΛ.lit))))
  | .swp =>
      Turing.TM2.Stmt.pop SK.dir comCel
        (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
          (Turing.TM2.Stmt.push SK.esq (fun s => varre s.fin (s.cel.getD Cel.U))
            (Turing.TM2.Stmt.goto fun _ => SΛ.swp))
          (Turing.TM2.Stmt.goto fun _ => SΛ.vol2))
  | .vol2 =>
      Turing.TM2.Stmt.pop SK.esq comCel
        (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
          (Turing.TM2.Stmt.push SK.dir (fun s => s.cel.getD Cel.U)
            (Turing.TM2.Stmt.goto fun _ => SΛ.vol2))
          (Turing.TM2.Stmt.goto fun _ => SΛ.esc))
  | .esc =>
      Turing.TM2.Stmt.pop SK.dir comCel
        (Turing.TM2.Stmt.branch (fun s => liv s.cel)
          (Turing.TM2.Stmt.push SK.dir (fun s => tent (!s.fin))
            (Turing.TM2.Stmt.goto fun _ => SΛ.vol3))
          (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
            (Turing.TM2.Stmt.push SK.esq (fun s => s.cel.getD Cel.U)
              (Turing.TM2.Stmt.goto fun _ => SΛ.esc))
            (Turing.TM2.Stmt.load (fun _ => fimR true)
              (Turing.TM2.Stmt.goto fun _ => SΛ.lim1))))
  | .vol3 =>
      Turing.TM2.Stmt.pop SK.esq comCel
        (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
          (Turing.TM2.Stmt.push SK.dir (fun s => s.cel.getD Cel.U)
            (Turing.TM2.Stmt.goto fun _ => SΛ.vol3))
          (Turing.TM2.Stmt.goto fun _ => SΛ.rst))
  | .lim1 =>
      Turing.TM2.Stmt.pop SK.ent comSym
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim1)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim2))
  | .lim2 =>
      Turing.TM2.Stmt.pop SK.rev comSym
        (Turing.TM2.Stmt.branch (fun s => s.sym.isSome)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim2)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim3))
  | .lim3 =>
      Turing.TM2.Stmt.pop SK.dir comCel
        (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim3)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim4))
  | .lim4 =>
      Turing.TM2.Stmt.pop SK.esq comCel
        (Turing.TM2.Stmt.branch (fun s => s.cel.isSome)
          (Turing.TM2.Stmt.goto fun _ => SΛ.lim4)
          (Turing.TM2.Stmt.goto fun _ => SΛ.fim))
  | .fim =>
      Turing.TM2.Stmt.push SK.sai (fun s => s.ok)
        (Turing.TM2.Stmt.load (fun _ => sInit) Turing.TM2.Stmt.halt)

/-- A máquina: uma `FinTM2` do Mathlib, fixa. -/
@[reducible] def setTM : Turing.FinTM2 where
  K := SK
  k₀ := SK.ent
  k₁ := SK.sai
  Γ := SΓ
  Λ := SΛ
  main := SΛ.ini
  σ := Sσ
  initialState := sInit
  m := setM
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)

/-! ## Configurações e execução -/

abbrev Cf := Turing.TM2.Cfg SΓ SΛ Sσ

/-- As cinco pilhas, explícitas. -/
def pil (e : List Simbolo) (s : List Bool) (r : List Simbolo) (l d : List Cel) :
    ∀ k : SK, List (SΓ k)
  | .ent => e
  | .sai => s
  | .rev => r
  | .esq => l
  | .dir => d

/-- Configuração em marcha: rótulo, registrador e as quatro pilhas de trabalho (saída vazia). -/
@[reducible] def cf (lb : SΛ) (s : Sσ) (e r : List Simbolo) (l d : List Cel) : Cf :=
  ⟨some lb, s, pil e [] r l d⟩

/-- Trecho de execução real, limitado por `n` aplicações do passo do Mathlib. -/
def Runs (n : ℕ) (a b : Cf) : Prop :=
  Nonempty (StateTransition.EvalsToInTime (Turing.TM2.step setM) a (some b) n)

namespace Runs
variable {a b c : Cf} {n m : ℕ}

theorem refl (a : Cf) : Runs 0 a a :=
  ⟨StateTransition.EvalsToInTime.refl _ _⟩

theorem one (h : Turing.TM2.step setM a = some b) : Runs 1 a b :=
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

theorem cfg_eq {c : Cf} {l' : Option SΛ} {s' : Sσ} {S' : ∀ k, List (SΓ k)}
    (hl : c.l = l') (hs : c.var = s') (hS : ∀ k, c.stk k = S' k) : c = ⟨l', s', S'⟩ := by
  cases c with
  | mk l v S =>
    have h3 : S = S' := funext hS
    subst hl
    subst hs
    subst h3
    rfl

/-- Um passo, conferido componente a componente. -/
theorem um {lb : SΛ} {s : Sσ} {S : ∀ k, List (SΓ k)} {l' : Option SΛ} {s' : Sσ}
    {S' : ∀ k, List (SΓ k)}
    (hl : (Turing.TM2.stepAux (setM lb) s S).l = l')
    (hs : (Turing.TM2.stepAux (setM lb) s S).var = s')
    (hS : ∀ k, (Turing.TM2.stepAux (setM lb) s S).stk k = S' k) :
    Runs 1 (⟨some lb, s, S⟩ : Cf) ⟨l', s', S'⟩ :=
  Runs.one (congrArg some (cfg_eq hl hs hS))

theorem cf_congr {lb : SΛ} {s s' : Sσ} {e e' r r' : List Simbolo} {l l' d d' : List Cel}
    (hs : s = s') (he : e = e') (hr : r = r') (hl : l = l') (hd : d = d') :
    cf lb s e r l d = cf lb s' e' r' l' d' := by
  subst hs
  subst he
  subst hr
  subst hl
  subst hd
  rfl

/-! ## Os laços simples -/

theorem ini_laco (w : List Simbolo) : ∀ (s : Sσ) (r : List Simbolo) (d : List Cel),
    Runs (w.length + 1) (cf .ini s w r [] d)
      (cf .rst (lmp false s.fin) [] (w.reverse ++ r) []
        (List.replicate w.length Cel.U ++ d)) := by
  induction w with
  | nil =>
    intro s r d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro s r d
    have h1 : Runs 1 (cf .ini s (t :: ts) r [] d)
        (cf .ini (comSym s (some t)) ts (t :: r) [] (Cel.U :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comSym s (some t)) (t :: r) (Cel.U :: d))).conv rfl
      (cf_congr rfl rfl (rev_passa t ts r).symm rfl (rep_passa ts.length Cel.U d).symm)
      (by rw [List.length_cons]; omega)

theorem rst_laco (r : List Simbolo) : ∀ (s : Sσ) (e : List Simbolo) (d : List Cel),
    Runs (r.length + 1) (cf .rst s e r [] d)
      (cf .lit (lmp false s.fin) (r.reverse ++ e) [] [] d) := by
  induction r with
  | nil =>
    intro s e d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro s e d
    have h1 : Runs 1 (cf .rst s e (t :: ts) [] d)
        (cf .rst (comSym s (some t)) (t :: e) ts [] d) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comSym s (some t)) (t :: e) d)).conv rfl
      (cf_congr rfl (rev_passa t ts e).symm rfl rfl rfl)
      (by rw [List.length_cons]; omega)

theorem vol_laco (l : List Cel) : ∀ (s : Sσ) (d : List Cel) (e r : List Simbolo),
    Runs (l.length + 1) (cf .vol s e r l d) (cf .lit (comCel s none) e r [] (l.reverse ++ d)) := by
  induction l with
  | nil =>
    intro s d e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro s d e r
    have h1 : Runs 1 (cf .vol s e r (b :: t) d) (cf .vol (comCel s (some b)) e r t (b :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comCel s (some b)) (b :: d) e r)).conv rfl
      (cf_congr rfl rfl rfl rfl (rev_passa b t d).symm)
      (by rw [List.length_cons]; omega)

theorem vol2_laco (l : List Cel) : ∀ (s : Sσ) (d : List Cel) (e r : List Simbolo),
    Runs (l.length + 1) (cf .vol2 s e r l d)
      (cf .esc (comCel s none) e r [] (l.reverse ++ d)) := by
  induction l with
  | nil =>
    intro s d e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro s d e r
    have h1 : Runs 1 (cf .vol2 s e r (b :: t) d) (cf .vol2 (comCel s (some b)) e r t (b :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comCel s (some b)) (b :: d) e r)).conv rfl
      (cf_congr rfl rfl rfl rfl (rev_passa b t d).symm)
      (by rw [List.length_cons]; omega)

theorem vol3_laco (l : List Cel) : ∀ (s : Sσ) (d : List Cel) (e r : List Simbolo),
    Runs (l.length + 1) (cf .vol3 s e r l d)
      (cf .rst (comCel s none) e r [] (l.reverse ++ d)) := by
  induction l with
  | nil =>
    intro s d e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro s d e r
    have h1 : Runs 1 (cf .vol3 s e r (b :: t) d) (cf .vol3 (comCel s (some b)) e r t (b :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comCel s (some b)) (b :: d) e r)).conv rfl
      (cf_congr rfl rfl rfl rfl (rev_passa b t d).symm)
      (by rw [List.length_cons]; omega)

theorem swp_laco (d : List Cel) : ∀ (s : Sσ) (l : List Cel) (e r : List Simbolo),
    Runs (d.length + 1) (cf .swp s e r l d)
      (cf .vol2 (comCel s none) e r ((d.map (varre s.fin)).reverse ++ l) []) := by
  induction d with
  | nil =>
    intro s l e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro s l e r
    have h1 : Runs 1 (cf .swp s e r l (b :: t))
        (cf .swp (comCel s (some b)) e r (varre s.fin b :: l) t) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comCel s (some b)) (varre s.fin b :: l) e r)).conv rfl
      (cf_congr rfl rfl rfl (rev_passa (varre s.fin b) (t.map (varre s.fin)) l).symm rfl)
      (by rw [List.length_cons]; omega)

/-- A varredura inteira: firma ou desfaz todos os postos e volta ao começo deles. -/
theorem varredura (d : List Cel) (s : Sσ) (e r : List Simbolo) :
    Runs (2 * d.length + 2) (cf .swp s e r [] d)
      (cf .esc (comCel s none) e r [] (d.map (varre s.fin))) := by
  have h1 := swp_laco d s [] e r
  have h2 := vol2_laco ((d.map (varre s.fin)).reverse ++ []) (comCel s none) [] e r
  exact (h1.trans h2).conv rfl (cf_congr rfl rfl rfl rfl (by simp)) (by simp; omega)

/-! ## A limpeza final -/

theorem lim1_laco (e : List Simbolo) : ∀ (s : Sσ) (r : List Simbolo) (l d : List Cel),
    Runs (e.length + 1) (cf .lim1 s e r l d) (cf .lim2 (comSym s none) [] r l d) := by
  induction e with
  | nil =>
    intro s r l d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro s r l d
    have h1 : Runs 1 (cf .lim1 s (t :: ts) r l d) (cf .lim1 (comSym s (some t)) ts r l d) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comSym s (some t)) r l d)).mono (by rw [List.length_cons]; omega)

theorem lim2_laco (r : List Simbolo) : ∀ (s : Sσ) (l d : List Cel),
    Runs (r.length + 1) (cf .lim2 s [] r l d) (cf .lim3 (comSym s none) [] [] l d) := by
  induction r with
  | nil =>
    intro s l d
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro s l d
    have h1 : Runs 1 (cf .lim2 s [] (t :: ts) l d) (cf .lim2 (comSym s (some t)) [] ts l d) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comSym s (some t)) l d)).mono (by rw [List.length_cons]; omega)

theorem lim3_laco (d : List Cel) : ∀ (s : Sσ) (l : List Cel),
    Runs (d.length + 1) (cf .lim3 s [] [] l d) (cf .lim4 (comCel s none) [] [] l []) := by
  induction d with
  | nil =>
    intro s l
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro s l
    have h1 : Runs 1 (cf .lim3 s [] [] l (t :: ts)) (cf .lim3 (comCel s (some t)) [] [] l ts) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comCel s (some t)) l)).mono (by rw [List.length_cons]; omega)

theorem lim4_laco (l : List Cel) : ∀ (s : Sσ),
    Runs (l.length + 1) (cf .lim4 s [] [] l []) (cf .fim (comCel s none) [] [] [] []) := by
  induction l with
  | nil =>
    intro s
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons t ts ih =>
    intro s
    have h1 : Runs 1 (cf .lim4 s [] [] (t :: ts) []) (cf .lim4 (comCel s (some t)) [] [] ts []) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (comCel s (some t)))).mono (by rw [List.length_cons]; omega)

theorem fim_passo (s : Sσ) :
    Runs 1 (cf .fim s [] [] [] []) (⟨none, sInit, pil [] [s.ok] [] [] []⟩ : Cf) :=
  um rfl rfl (fun q => by cases q <;> rfl)

/-- A limpeza: esvazia as quatro pilhas de trabalho, escreve o veredito e para. -/
theorem limpeza (e r : List Simbolo) (l d : List Cel) (b : Bool) :
    Runs (e.length + r.length + d.length + l.length + 5) (cf .lim1 (fimR b) e r l d)
      (⟨none, sInit, pil [] [b] [] [] []⟩ : Cf) :=
  ((lim1_laco e (fimR b) r l d).trans ((lim2_laco r _ l d).trans
    ((lim3_laco d _ l).trans ((lim4_laco l _).trans (fim_passo _))))).mono (by omega)

/-! ## A leitura de um literal -/

theorem tiq_laco (j : ℕ) : ∀ (s : Sσ) (x : Simbolo) (_ : ehTick (some x) = false)
    (e r : List Simbolo) (l d : List Cel),
    Runs (j + 1) (cf .tiq s (List.replicate j Simbolo.tick ++ x :: e) r l d)
      (cf .vol (leu s (d.drop j).head?) (x :: e) (List.replicate j Simbolo.tick ++ r)
        ((d.take j).reverse ++ l) (aplica (nova s.mode s.sign) (d.drop j))) := by
  induction j with
  | zero =>
    intro s x hx e r l d
    cases d with
    | nil =>
      cases x <;> first
        | exact absurd hx (by decide)
        | exact um rfl rfl (fun q => by cases q <;> rfl)
    | cons c d' =>
      cases x <;> first
        | exact absurd hx (by decide)
        | exact um rfl rfl (fun q => by cases q <;> rfl)
  | succ j ih =>
    intro s x hx e r l d
    cases d with
    | nil =>
      have h1 : Runs 1
          (cf .tiq s (List.replicate (j + 1) Simbolo.tick ++ x :: e) r l [])
          (cf .tiq (comCel (comSym s (some Simbolo.tick)) none)
            (List.replicate j Simbolo.tick ++ x :: e) (Simbolo.tick :: r) l []) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact (h1.trans (ih (comCel (comSym s (some Simbolo.tick)) none) x hx e
        (Simbolo.tick :: r) l [])).conv rfl
        (cf_congr (by simp [leu, comCel, comSym]) rfl (rep_passa j Simbolo.tick r).symm
          (by simp) (by simp [comCel, comSym]))
        (by omega)
    | cons b d' =>
      have h1 : Runs 1
          (cf .tiq s (List.replicate (j + 1) Simbolo.tick ++ x :: e) r l (b :: d'))
          (cf .tiq (comCel (comSym s (some Simbolo.tick)) (some b))
            (List.replicate j Simbolo.tick ++ x :: e) (Simbolo.tick :: r) (b :: l) d') :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact (h1.trans (ih (comCel (comSym s (some Simbolo.tick)) (some b)) x hx e
        (Simbolo.tick :: r) (b :: l) d')).conv rfl
        (cf_congr rfl rfl (rep_passa j Simbolo.tick r).symm
          (rev_passa b (d'.take j) l).symm rfl)
        (by omega)

theorem cabeca_drop : ∀ (d : List Cel) (i : ℕ), (d.drop i).head? = d[i]?
  | [], i => by simp
  | b :: r, 0 => by simp
  | b :: r, i + 1 => by simp

/-- Um literal inteiro: lê a polaridade, desce os tiques, lê (ou obriga) o posto e volta. -/
theorem lit_bloco (i : ℕ) (b : Bool) (y : Simbolo) (hy : ehTick (some y) = false)
    (e r : List Simbolo) (A : List Cel) (sg m : Bool) (x : Sm) (ch fin : Bool) :
    Runs (3 * i + 3) (cf .lit (rg sg m x ch fin) (codificaLiteral (i, b) ++ y :: e) r [] A)
      (cf .lit (rg b m (passoL m (x, A) (i, b)).1 ch fin) (y :: e)
        ((codificaLiteral (i, b)).reverse ++ r) [] (passoL m (x, A) (i, b)).2) := by
  have h1 : Runs 1 (cf .lit (rg sg m x ch fin) (codificaLiteral (i, b) ++ y :: e) r [] A)
      (cf .tiq (rg b m x ch fin) (List.replicate i Simbolo.tick ++ y :: e)
        ((if b then Simbolo.litT else Simbolo.litF) :: r) [] A) := by
    cases b <;> exact um rfl rfl (fun q => by cases q <;> rfl)
  have h2 := tiq_laco i (rg b m x ch fin) y hy e
    ((if b then Simbolo.litT else Simbolo.litF) :: r) [] A
  have h3 := vol_laco ((A.take i).reverse ++ []) (leu (rg b m x ch fin) (A.drop i).head?)
    (aplica (nova (rg b m x ch fin).mode (rg b m x ch fin).sign) (A.drop i)) (y :: e)
    (List.replicate i Simbolo.tick ++ (if b then Simbolo.litT else Simbolo.litF) :: r)
  exact (h1.trans (h2.trans h3)).conv rfl
    (cf_congr (by rw [cabeca_drop]; rfl) rfl (by cases b <;> simp [codificaLiteral])
      rfl (by simp [passoL, troca, rg]))
    (by
      have hlen : ((A.take i).reverse ++ ([] : List Cel)).length ≤ i := by
        rw [List.append_nil, List.length_reverse, List.length_take]
        omega
      omega)

/-- Os literais de uma cláusula. -/
theorem lits_bloco (m : Bool) (C : List (ℕ × Bool)) : ∀ (e r : List Simbolo) (A : List Cel)
    (sg : Bool) (x : Sm) (ch fin : Bool),
    ∃ sg' : Bool, Runs (3 * (C.flatMap codificaLiteral).length)
      (cf .lit (rg sg m x ch fin) (C.flatMap codificaLiteral ++ Simbolo.fimC :: e) r [] A)
      (cf .lit (rg sg' m (lits m C (x, A)).1 ch fin) (Simbolo.fimC :: e)
        ((C.flatMap codificaLiteral).reverse ++ r) [] (lits m C (x, A)).2) := by
  induction C with
  | nil =>
    intro e r A sg x ch fin
    exact ⟨sg, (Runs.refl _).conv rfl (cf_congr rfl (by simp) (by simp) rfl rfl)
      (Nat.zero_le _)⟩
  | cons q C' ih =>
    intro e r A sg x ch fin
    obtain ⟨i, b⟩ := q
    obtain ⟨y, e', hye, hy⟩ := prox_nao_tick C' e
    have h1 := lit_bloco i b y hy e' r A sg m x ch fin
    rw [← hye] at h1
    obtain ⟨sg', h2⟩ := ih e ((codificaLiteral (i, b)).reverse ++ r) (passoL m (x, A) (i, b)).2
      b (passoL m (x, A) (i, b)).1 ch fin
    refine ⟨sg', (h1.trans h2).conv
      (cf_congr rfl (by simp [List.flatMap_cons]) rfl rfl rfl)
      (cf_congr rfl rfl (by simp [List.flatMap_cons]) rfl rfl) ?_⟩
    have hq := comp_literal (i, b)
    rw [List.flatMap_cons, List.length_append]
    omega

/-! ## O fim de uma cláusula -/

/-- A cláusula fecha: cumprida, ou com dois lados livres, ou lida no modo de obrigar. -/
theorem fimC_fecha (sg m : Bool) (x : Sm) (ch fin : Bool) (e r : List Simbolo) (A : List Cel)
    (h : (m || x.c || (x.u1 && x.u2)) = true) :
    Runs 1 (cf .lit (rg sg m x ch fin) (Simbolo.fimC :: e) r [] A)
      (cf .lit (lmp (m || ch) fin) e (Simbolo.fimC :: r) [] A) := by
  obtain ⟨c, u1, u2⟩ := x
  cases m <;> cases c <;> cases u1 <;> cases u2 <;> first
    | exact absurd h (by decide)
    | exact um rfl rfl (fun q => by cases q <;> rfl)

/-- Sobra um lado livre: a máquina volta ao começo da cláusula para obrigá-lo. -/
theorem fimC_seta (sg : Bool) (x : Sm) (ch fin : Bool) (e r : List Simbolo) (A : List Cel)
    (h : (x.c || (x.u1 && x.u2)) = false) (hu : x.u1 = true) :
    Runs 1 (cf .lit (rg sg false x ch fin) (Simbolo.fimC :: e) r [] A)
      (cf .rwc (lmp ch fin) (Simbolo.fimC :: e) r [] A) := by
  obtain ⟨c, u1, u2⟩ := x
  cases c <;> cases u1 <;> cases u2 <;> first
    | exact absurd h (by decide)
    | exact absurd hu (by decide)
    | exact um rfl rfl (fun q => by cases q <;> rfl)

/-- Onde a máquina vai quando a face cai: na tentativa final, à limpeza com `false`; na
primeira, a desfazer. -/
def choqueCf : Bool → List Simbolo → List Simbolo → List Cel → Cf
  | true, e, r, A => cf .lim1 (fimR false) e r [] A
  | false, e, r, A => cf .swp (lmp false true) e r [] A

/-- Não sobra lado: a face cai. -/
theorem fimC_cai (sg : Bool) (x : Sm) (ch fin : Bool) (e r : List Simbolo) (A : List Cel)
    (h : (x.c || (x.u1 && x.u2)) = false) (hu : x.u1 = false) :
    Runs 1 (cf .lit (rg sg false x ch fin) (Simbolo.fimC :: e) r [] A)
      (choqueCf fin (Simbolo.fimC :: e) r A) := by
  obtain ⟨c, u1, u2⟩ := x
  cases c <;> cases u1 <;> cases u2 <;> first
    | exact absurd h (by decide)
    | exact absurd hu (by decide)
    | (cases fin <;> exact um rfl rfl (fun q => by cases q <;> rfl))

/-- O começo de uma pilha invertida: vazio ou um fim de cláusula. -/
def Borda (r : List Simbolo) : Prop := r = [] ∨ ∃ r', r = Simbolo.fimC :: r'

theorem rwc_laco (u : List Simbolo) : (∀ y ∈ u, ehFimC (some y) = false) →
    ∀ (r : List Simbolo), Borda r → ∀ (s : Sσ) (e : List Simbolo) (A : List Cel),
    Runs (u.length + 1) (cf .rwc s e (u ++ r) [] A)
      (cf .lit (obr s.ch s.fin) (u.reverse ++ e) r [] A) := by
  induction u with
  | nil =>
    intro _ r hr s e A
    rcases hr with h | ⟨r', h⟩
    · subst h
      exact um rfl rfl (fun q => by cases q <;> rfl)
    · subst h
      exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons y u' ih =>
    intro hu r hr s e A
    have hy := hu y List.mem_cons_self
    have h1 : Runs 1 (cf .rwc s e (y :: u' ++ r) [] A)
        (cf .rwc (comSym s (some y)) (y :: e) (u' ++ r) [] A) := by
      cases y <;> first
        | exact absurd hy (by decide)
        | exact um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (fun z hz => hu z (List.mem_cons_of_mem _ hz)) r hr
      (comSym s (some y)) (y :: e) A)).conv rfl
      (cf_congr rfl (rev_passa y u' e).symm rfl rfl rfl)
      (by rw [List.length_cons]; omega)

theorem sem_fimC (C : List (ℕ × Bool)) :
    ∀ y ∈ (C.flatMap codificaLiteral).reverse, ehFimC (some y) = false := by
  intro y hy
  rw [List.mem_reverse, List.mem_flatMap] at hy
  obtain ⟨p, _, hp⟩ := hy
  unfold codificaLiteral at hp
  rcases List.mem_cons.mp hp with h | h
  · rw [h]
    cases p.2 <;> rfl
  · rw [(List.mem_replicate.mp h).2]
    rfl

/-! ## Uma cláusula inteira -/

theorem cod_clausula (C : List (ℕ × Bool)) (e : List Simbolo) :
    codificaClausula C ++ e = C.flatMap codificaLiteral ++ Simbolo.fimC :: e := by
  simp [codificaClausula]

theorem cod_clausula_rev (C : List (ℕ × Bool)) (r : List Simbolo) :
    (codificaClausula C).reverse ++ r =
      Simbolo.fimC :: ((C.flatMap codificaLiteral).reverse ++ r) := by
  simp [codificaClausula]

/-- A cláusula já cumprida ou com dois lados livres: a máquina segue. -/
theorem clausula_segue (C : List (ℕ × Bool)) (e r : List Simbolo) (A : List Cel)
    (ch fin : Bool)
    (h : ((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = true) :
    Runs (7 * (codificaClausula C).length)
      (cf .lit (lmp ch fin) (codificaClausula C ++ e) r [] A)
      (cf .lit (lmp ch fin) e ((codificaClausula C).reverse ++ r) [] A) := by
  obtain ⟨sg', h1⟩ := lits_bloco false C e r A false zero3 ch fin
  rw [lits_false] at h1
  have h2 := fimC_fecha sg' false (soma A zero3 C) ch fin e
    ((C.flatMap codificaLiteral).reverse ++ r) A h
  refine (h1.trans h2).conv (cf_congr rfl (cod_clausula C e).symm rfl rfl rfl)
    (cf_congr rfl rfl (cod_clausula_rev C r).symm rfl rfl) ?_
  have hq := comp_clausula C
  omega

/-- A cláusula com um só lado livre: a máquina volta e obriga esse lado. -/
theorem clausula_seta (C : List (ℕ × Bool)) (e r : List Simbolo) (hr : Borda r) (A : List Cel)
    (ch fin : Bool)
    (h : ((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = false)
    (hu : (soma A zero3 C).u1 = true) :
    Runs (7 * (codificaClausula C).length)
      (cf .lit (lmp ch fin) (codificaClausula C ++ e) r [] A)
      (cf .lit (lmp true fin) e ((codificaClausula C).reverse ++ r) []
        (lits true C (zero3, A)).2) := by
  obtain ⟨sg1, h1⟩ := lits_bloco false C e r A false zero3 ch fin
  rw [lits_false] at h1
  have h2 := fimC_seta sg1 (soma A zero3 C) ch fin e
    ((C.flatMap codificaLiteral).reverse ++ r) A h hu
  have h3 := rwc_laco (C.flatMap codificaLiteral).reverse (sem_fimC C) r hr (lmp ch fin)
    (Simbolo.fimC :: e) A
  rw [List.reverse_reverse] at h3
  obtain ⟨sg2, h4⟩ := lits_bloco true C e r A false zero3 ch fin
  have h5 := fimC_fecha sg2 true (lits true C (zero3, A)).1 ch fin e
    ((C.flatMap codificaLiteral).reverse ++ r) (lits true C (zero3, A)).2 rfl
  refine (h1.trans (h2.trans (h3.trans (h4.trans h5)))).conv
    (cf_congr rfl (cod_clausula C e).symm rfl rfl rfl)
    (cf_congr rfl rfl (cod_clausula_rev C r).symm rfl rfl) ?_
  have hq := comp_clausula C
  rw [List.length_reverse]
  omega

/-- A cláusula sem lado livre e sem lado cumprido: a face cai. -/
theorem clausula_cai (C : List (ℕ × Bool)) (e r : List Simbolo) (A : List Cel)
    (ch fin : Bool)
    (h : ((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = false)
    (hu : (soma A zero3 C).u1 = false) :
    Runs (7 * (codificaClausula C).length)
      (cf .lit (lmp ch fin) (codificaClausula C ++ e) r [] A)
      (choqueCf fin (Simbolo.fimC :: e) ((C.flatMap codificaLiteral).reverse ++ r) A) := by
  obtain ⟨sg1, h1⟩ := lits_bloco false C e r A false zero3 ch fin
  rw [lits_false] at h1
  have h2 := fimC_cai sg1 (soma A zero3 C) ch fin e
    ((C.flatMap codificaLiteral).reverse ++ r) A h hu
  refine (h1.trans h2).conv (cf_congr rfl (cod_clausula C e).symm rfl rfl rfl) rfl ?_
  have hq := comp_clausula C
  omega

/-! ## Um passe sobre a fórmula -/

theorem borda_clausula (C : List (ℕ × Bool)) (r : List Simbolo) :
    Borda ((codificaClausula C).reverse ++ r) :=
  Or.inr ⟨_, cod_clausula_rev C r⟩

theorem passe_bloco (fin : Bool) : ∀ (F : List (List (ℕ × Bool))) (e r : List Simbolo),
    Borda r → ∀ (A : List Cel) (ch : Bool),
    (∀ B ch', passe F A ch = .segue B ch' →
      Runs (7 * (F.flatMap codificaClausula).length)
        (cf .lit (lmp ch fin) (F.flatMap codificaClausula ++ e) r [] A)
        (cf .lit (lmp ch' fin) e ((F.flatMap codificaClausula).reverse ++ r) [] B)) ∧
    (∀ B, passe F A ch = .choque B →
      ∃ e' r', r'.reverse ++ e' = r.reverse ++ (F.flatMap codificaClausula ++ e) ∧
        Runs (7 * (F.flatMap codificaClausula).length)
          (cf .lit (lmp ch fin) (F.flatMap codificaClausula ++ e) r [] A)
          (choqueCf fin e' r' B))
  | [], e, r, _, A, ch => by
      have e0 : passe [] A ch = .segue A ch := rfl
      constructor
      · intro B ch' h
        rw [e0] at h
        injection h with h1 h2
        subst h1
        subst h2
        exact (Runs.refl _).conv (cf_congr rfl (by simp) rfl rfl rfl)
          (cf_congr rfl rfl (by simp) rfl rfl) (Nat.zero_le _)
      · intro B h
        rw [e0] at h
        cases h
  | C :: F, e, r, hr, A, ch => by
      have hlen : ((C :: F).flatMap codificaClausula).length =
          (codificaClausula C).length + (F.flatMap codificaClausula).length := by
        rw [List.flatMap_cons, List.length_append]
      have ecod : (C :: F).flatMap codificaClausula ++ e =
          codificaClausula C ++ (F.flatMap codificaClausula ++ e) := by
        simp [List.flatMap_cons]
      have erev : ((C :: F).flatMap codificaClausula).reverse ++ r =
          (F.flatMap codificaClausula).reverse ++ ((codificaClausula C).reverse ++ r) := by
        simp [List.flatMap_cons]
      rw [ecod, erev, hlen]
      rcases passoC_casos C A ch with ⟨h1, hc⟩ | ⟨h1, hu, hc⟩ | ⟨h1, hu, hc⟩
      · have ep : passe (C :: F) A ch = passe F A ch := by simp only [passe, hc]
        have hrun := clausula_segue C (F.flatMap codificaClausula ++ e) r A ch fin h1
        have ih := passe_bloco fin F e ((codificaClausula C).reverse ++ r) (borda_clausula C r)
          A ch
        constructor
        · intro B ch' h
          rw [ep] at h
          exact (hrun.trans (ih.1 B ch' h)).mono (by omega)
        · intro B h
          rw [ep] at h
          obtain ⟨e', r', he, hR⟩ := ih.2 B h
          exact ⟨e', r', by rw [he]; simp, (hrun.trans hR).mono (by omega)⟩
      · have ep : passe (C :: F) A ch = passe F (lits true C (zero3, A)).2 true := by
          simp only [passe, hc]
        have hrun := clausula_seta C (F.flatMap codificaClausula ++ e) r hr A ch fin h1 hu
        have ih := passe_bloco fin F e ((codificaClausula C).reverse ++ r) (borda_clausula C r)
          (lits true C (zero3, A)).2 true
        constructor
        · intro B ch' h
          rw [ep] at h
          exact (hrun.trans (ih.1 B ch' h)).mono (by omega)
        · intro B h
          rw [ep] at h
          obtain ⟨e', r', he, hR⟩ := ih.2 B h
          exact ⟨e', r', by rw [he]; simp, (hrun.trans hR).mono (by omega)⟩
      · have ep : passe (C :: F) A ch = .choque A := by simp only [passe, hc]
        constructor
        · intro B ch' h
          rw [ep] at h
          cases h
        · intro B h
          rw [ep] at h
          injection h with hB
          subst hB
          exact ⟨Simbolo.fimC :: (F.flatMap codificaClausula ++ e),
            (C.flatMap codificaLiteral).reverse ++ r, by simp [codificaClausula],
            (clausula_cai C (F.flatMap codificaClausula ++ e) r A ch fin h1 hu).mono
              (by omega)⟩

/-! ## Passes repetidos até nada mudar -/

theorem cod_formula_ap (F : List (List (ℕ × Bool))) :
    codificaFormula F ++ [Simbolo.sep] =
      F.flatMap codificaClausula ++ Simbolo.fimF :: [Simbolo.sep] := by
  simp [codificaFormula]

theorem fimF_muda (fin : Bool) (e r : List Simbolo) (A : List Cel) :
    Runs 1 (cf .lit (lmp true fin) (Simbolo.fimF :: e) r [] A)
      (cf .rst (lmp false fin) e (Simbolo.fimF :: r) [] A) :=
  um rfl rfl (fun q => by cases q <;> rfl)

theorem fimF_fixo (fin : Bool) (e r : List Simbolo) (A : List Cel) :
    Runs 1 (cf .lit (lmp false fin) (Simbolo.fimF :: e) r [] A)
      (cf .swp (lmp false false) e (Simbolo.fimF :: r) [] A) :=
  um rfl rfl (fun q => by cases q <;> rfl)

/-- A propagação inteira: de `rst`, com a fita toda entre as duas pilhas, a máquina chega ao
ponto fixo (pronta para firmar) ou à face caída. -/
theorem prop_bloco (F : List (List (ℕ × Bool))) : ∀ (n : ℕ) (A : List Cel) (s : Sσ)
    (e r : List Simbolo), r.reverse ++ e = codificaFormula F ++ [Simbolo.sep] → livres A < n →
    (∀ B ch', prop n F A = .segue B ch' →
      Runs (n * (8 * (codificaFormula F).length + 3)) (cf .rst s e r [] A)
        (cf .swp (lmp false false) [Simbolo.sep] (codificaFormula F).reverse [] B)) ∧
    (∀ B, prop n F A = .choque B →
      ∃ e' r', r'.reverse ++ e' = codificaFormula F ++ [Simbolo.sep] ∧
        Runs (n * (8 * (codificaFormula F).length + 3)) (cf .rst s e r [] A)
          (choqueCf s.fin e' r' B))
  | 0, _, _, _, _, _, hlt => absurd hlt (Nat.not_lt_zero _)
  | n + 1, A, s, e, r, he, hlt => by
      have hr : r.length ≤ (codificaFormula F).length + 1 := by
        have h := congrArg List.length he
        simp at h
        omega
      have hq := comp_formula F
      have hmul : (n + 1) * (8 * (codificaFormula F).length + 3) =
          n * (8 * (codificaFormula F).length + 3) + (8 * (codificaFormula F).length + 3) :=
        Nat.succ_mul _ _
      have h1 := rst_laco r s e A
      rw [he, cod_formula_ap] at h1
      have hpb := passe_bloco s.fin F (Simbolo.fimF :: [Simbolo.sep]) [] (Or.inl rfl) A false
      cases hp : passe F A false with
      | segue B0 ch0 =>
        have h2 := hpb.1 B0 ch0 hp
        cases ch0 with
        | true =>
          have ep : prop (n + 1) F A = prop n F B0 := by simp only [prop, hp]
          have h3 := fimF_muda s.fin [Simbolo.sep] ((F.flatMap codificaClausula).reverse ++ []) B0
          have hlt' : livres B0 < n := by
            rcases passe_muda F A false B0 hp with h | h
            · cases h
            · omega
          have ih := prop_bloco F n B0 (lmp false s.fin) [Simbolo.sep]
            (Simbolo.fimF :: ((F.flatMap codificaClausula).reverse ++ []))
            (by simp [codificaFormula]) hlt'
          rw [ep]
          constructor
          · intro B ch' h
            exact (h1.trans (h2.trans (h3.trans (ih.1 B ch' h)))).mono (by omega)
          · intro B h
            obtain ⟨e', r', he', hR⟩ := ih.2 B h
            exact ⟨e', r', he', (h1.trans (h2.trans (h3.trans hR))).mono (by omega)⟩
        | false =>
          have ep : prop (n + 1) F A = .segue B0 false := by simp only [prop, hp]
          have h3 := fimF_fixo s.fin [Simbolo.sep] ((F.flatMap codificaClausula).reverse ++ []) B0
          rw [ep]
          constructor
          · intro B ch' h
            injection h with hB _
            subst hB
            exact (h1.trans (h2.trans h3)).conv rfl
              (cf_congr rfl rfl (by simp [codificaFormula]) rfl rfl) (by omega)
          · intro B h
            cases h
      | choque B0 =>
        have ep : prop (n + 1) F A = .choque B0 := by simp only [prop, hp]
        obtain ⟨e', r', he', hR⟩ := hpb.2 B0 hp
        rw [ep]
        constructor
        · intro B ch' h
          cases h
        · intro B h
          injection h with hB
          subst hB
          exact ⟨e', r', by rw [he']; simp [codificaFormula], (h1.trans hR).mono (by omega)⟩

/-! ## A escolha do posto -/

/-- A escolha: marca o primeiro posto livre e volta ao começo dos postos; ou, sem posto
livre, vai à limpeza com `true`. -/
theorem esc_laco : ∀ (A : List Cel) (s : Sσ) (l : List Cel) (e r : List Simbolo),
    (∀ A1, marca (tent (!s.fin)) A = some A1 →
      Runs (2 * A.length + l.length + 2) (cf .esc s e r l A)
        (cf .rst (comCel s none) e r [] (l.reverse ++ A1))) ∧
    (marca (tent (!s.fin)) A = none →
      Runs (A.length + 1) (cf .esc s e r l A) (cf .lim1 (fimR true) e r (A.reverse ++ l) []))
  | [], s, l, e, r => by
      constructor
      · intro A1 h
        cases h
      · intro _
        exact um rfl rfl (fun q => by cases q <;> rfl)
  | Cel.U :: A, s, l, e, r => by
      constructor
      · intro A1 h
        have e0 : marca (tent (!s.fin)) (Cel.U :: A) = some (tent (!s.fin) :: A) := rfl
        rw [e0] at h
        have hA : tent (!s.fin) :: A = A1 := Option.some.inj h
        subst hA
        have h1 : Runs 1 (cf .esc s e r l (Cel.U :: A))
            (cf .vol3 (comCel s (some Cel.U)) e r l (tent (!s.fin) :: A)) :=
          um rfl rfl (fun q => by cases q <;> rfl)
        have h2 := vol3_laco l (comCel s (some Cel.U)) (tent (!s.fin) :: A) e r
        exact (h1.trans h2).mono (by omega)
      · intro h
        cases h
  | Cel.T :: A, s, l, e, r => by
      have h1 : Runs 1 (cf .esc s e r l (Cel.T :: A))
          (cf .esc (comCel s (some Cel.T)) e r (Cel.T :: l) A) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      have ih := esc_laco A (comCel s (some Cel.T)) (Cel.T :: l) e r
      have e0 : marca (tent (!s.fin)) (Cel.T :: A) =
          (marca (tent (!s.fin)) A).map (Cel.T :: ·) := rfl
      rw [e0]
      constructor
      · intro A1 h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          rw [hm] at h
          cases h
        | some A0 =>
          rw [hm] at h
          have hA : Cel.T :: A0 = A1 := Option.some.inj h
          subst hA
          exact (h1.trans (ih.1 A0 hm)).conv rfl
            (cf_congr rfl rfl rfl rfl (rev_passa Cel.T l A0)) (by simp; omega)
      · intro h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          exact (h1.trans (ih.2 hm)).conv rfl
            (cf_congr rfl rfl rfl (rev_passa Cel.T A l).symm rfl) (by simp; omega)
        | some A0 =>
          rw [hm] at h
          cases h
  | Cel.F :: A, s, l, e, r => by
      have h1 : Runs 1 (cf .esc s e r l (Cel.F :: A))
          (cf .esc (comCel s (some Cel.F)) e r (Cel.F :: l) A) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      have ih := esc_laco A (comCel s (some Cel.F)) (Cel.F :: l) e r
      have e0 : marca (tent (!s.fin)) (Cel.F :: A) =
          (marca (tent (!s.fin)) A).map (Cel.F :: ·) := rfl
      rw [e0]
      constructor
      · intro A1 h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          rw [hm] at h
          cases h
        | some A0 =>
          rw [hm] at h
          have hA : Cel.F :: A0 = A1 := Option.some.inj h
          subst hA
          exact (h1.trans (ih.1 A0 hm)).conv rfl
            (cf_congr rfl rfl rfl rfl (rev_passa Cel.F l A0)) (by simp; omega)
      · intro h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          exact (h1.trans (ih.2 hm)).conv rfl
            (cf_congr rfl rfl rfl (rev_passa Cel.F A l).symm rfl) (by simp; omega)
        | some A0 =>
          rw [hm] at h
          cases h
  | Cel.Tt :: A, s, l, e, r => by
      have h1 : Runs 1 (cf .esc s e r l (Cel.Tt :: A))
          (cf .esc (comCel s (some Cel.Tt)) e r (Cel.Tt :: l) A) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      have ih := esc_laco A (comCel s (some Cel.Tt)) (Cel.Tt :: l) e r
      have e0 : marca (tent (!s.fin)) (Cel.Tt :: A) =
          (marca (tent (!s.fin)) A).map (Cel.Tt :: ·) := rfl
      rw [e0]
      constructor
      · intro A1 h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          rw [hm] at h
          cases h
        | some A0 =>
          rw [hm] at h
          have hA : Cel.Tt :: A0 = A1 := Option.some.inj h
          subst hA
          exact (h1.trans (ih.1 A0 hm)).conv rfl
            (cf_congr rfl rfl rfl rfl (rev_passa Cel.Tt l A0)) (by simp; omega)
      · intro h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          exact (h1.trans (ih.2 hm)).conv rfl
            (cf_congr rfl rfl rfl (rev_passa Cel.Tt A l).symm rfl) (by simp; omega)
        | some A0 =>
          rw [hm] at h
          cases h
  | Cel.Ft :: A, s, l, e, r => by
      have h1 : Runs 1 (cf .esc s e r l (Cel.Ft :: A))
          (cf .esc (comCel s (some Cel.Ft)) e r (Cel.Ft :: l) A) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      have ih := esc_laco A (comCel s (some Cel.Ft)) (Cel.Ft :: l) e r
      have e0 : marca (tent (!s.fin)) (Cel.Ft :: A) =
          (marca (tent (!s.fin)) A).map (Cel.Ft :: ·) := rfl
      rw [e0]
      constructor
      · intro A1 h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          rw [hm] at h
          cases h
        | some A0 =>
          rw [hm] at h
          have hA : Cel.Ft :: A0 = A1 := Option.some.inj h
          subst hA
          exact (h1.trans (ih.1 A0 hm)).conv rfl
            (cf_congr rfl rfl rfl rfl (rev_passa Cel.Ft l A0)) (by simp; omega)
      · intro h
        cases hm : marca (tent (!s.fin)) A with
        | none =>
          exact (h1.trans (ih.2 hm)).conv rfl
            (cf_congr rfl rfl rfl (rev_passa Cel.Ft A l).symm rfl) (by simp; omega)
        | some A0 =>
          rw [hm] at h
          cases h

/-! ## A busca inteira -/

theorem livres_le_length : ∀ A : List Cel, livres A ≤ A.length
  | [] => Nat.le_refl _
  | c :: t => by
      have ih := livres_le_length t
      have h : (bif liv (some c) then 1 else 0) ≤ 1 := by cases liv (some c) <;> decide
      simp only [livres, List.length_cons]
      omega

theorem varre_firma (B : List Cel) : B.map (varre false) = B.map firma :=
  List.map_congr_left (fun _ _ => rfl)

theorem varre_desfaz (B : List Cel) : B.map (varre true) = B.map desfaz :=
  List.map_congr_left (fun _ _ => rfl)

/-- A busca inteira: de `esc`, com os postos firmes, a máquina chega à limpeza com o bit de
`busca`. -/
theorem busca_bloco (F : List (List (ℕ × Bool))) (L : ℕ)
    (hL : L = (codificaFormula F).length + 1) : ∀ (m : ℕ) (A : List Cel) (e r : List Simbolo),
    r.reverse ++ e = codificaFormula F ++ [Simbolo.sep] → A.length = L → firme A →
    livres A < m →
    ∃ (e' r' : List Simbolo) (l' d' : List Cel),
      r'.reverse ++ e' = codificaFormula F ++ [Simbolo.sep] ∧ l'.length + d'.length = L ∧
      Runs (m * (2 * (L * (8 * (codificaFormula F).length + 3)) + 8 * L + 8))
        (cf .esc (lmp false false) e r [] A) (cf .lim1 (fimR (busca m F A)) e' r' l' d')
  | 0, _, _, _, _, _, _, hlt => absurd hlt (Nat.not_lt_zero _)
  | m + 1, A, e, r, he, hlen, hfm, hlt => by
      have hLA := livres_le_length A
      have hmul : (m + 1) * (2 * (L * (8 * (codificaFormula F).length + 3)) + 8 * L + 8) =
          m * (2 * (L * (8 * (codificaFormula F).length + 3)) + 8 * L + 8) +
            (2 * (L * (8 * (codificaFormula F).length + 3)) + 8 * L + 8) := Nat.succ_mul _ _
      have hesc := esc_laco A (lmp false false) [] e r
      cases hm : marca Cel.Tt A with
      | none =>
        have eb : busca (m + 1) F A = true := by simp only [busca, hm]
        rw [eb]
        exact ⟨e, r, A.reverse ++ [], [], he, by simp [hlen], (hesc.2 hm).mono (by omega)⟩
      | some A1 =>
        obtain ⟨j, hj, hall⟩ := marca_some _ A A1 hm
        have eA1 : A1 = troca (fun _ => Cel.Tt) j A := by
          have h1 := hall Cel.Tt
          rw [hm] at h1
          exact Option.some.inj h1
        subst eA1
        have hl1 := livres_marca Cel.Tt rfl j A hj
        have hl2 := livres_marca Cel.Ft rfl j A hj
        have h1 : Runs (2 * A.length + 2) (cf .esc (lmp false false) e r [] A)
            (cf .rst (lmp false false) e r [] (troca (fun _ => Cel.Tt) j A)) :=
          (hesc.1 _ hm).conv rfl rfl (by simp)
        have hpb := prop_bloco F (livres (troca (fun _ => Cel.Tt) j A) + 1)
          (troca (fun _ => Cel.Tt) j A) (lmp false false) e r he (Nat.lt_succ_self _)
        have hP1 : (livres (troca (fun _ => Cel.Tt) j A) + 1) *
            (8 * (codificaFormula F).length + 3) ≤ L * (8 * (codificaFormula F).length + 3) :=
          Nat.mul_le_mul_right _ (by omega)
        have hlis := prop_lista (livres (troca (fun _ => Cel.Tt) j A) + 1) F
          (troca (fun _ => Cel.Tt) j A)
        cases hp : prop (livres (troca (fun _ => Cel.Tt) j A) + 1) F
            (troca (fun _ => Cel.Tt) j A) with
        | segue B ch =>
          have eb : busca (m + 1) F A = busca m F (B.map firma) := by simp only [busca, hm, hp]
          rw [hp] at hlis
          have hB1 : B.length = (troca (fun _ => Cel.Tt) j A).length := hlis.1
          have hB3 : livres B ≤ livres (troca (fun _ => Cel.Tt) j A) := hlis.2.2
          rw [troca_length] at hB1
          have h2 := hpb.1 B ch hp
          have h3 : Runs (2 * B.length + 2)
              (cf .swp (lmp false false) [Simbolo.sep] (codificaFormula F).reverse [] B)
              (cf .esc (lmp false false) [Simbolo.sep] (codificaFormula F).reverse []
                (B.map firma)) :=
            (varredura B (lmp false false) [Simbolo.sep] (codificaFormula F).reverse).conv rfl
              (cf_congr rfl rfl rfl rfl (varre_firma B)) (le_refl _)
          obtain ⟨e', r', l', d', he', hld, hR⟩ := busca_bloco F L hL m (B.map firma)
            [Simbolo.sep] (codificaFormula F).reverse (by simp)
            (by rw [List.length_map, hB1]; exact hlen) (firme_firma B)
            (by rw [livres_map_firma]; omega)
          rw [eb]
          exact ⟨e', r', l', d', he', hld, (h1.trans (h2.trans (h3.trans hR))).mono (by omega)⟩
        | choque B =>
          rw [hp] at hlis
          have hB1 : B.length = (troca (fun _ => Cel.Tt) j A).length := hlis.1
          have hB2 : B.map desfaz = (troca (fun _ => Cel.Tt) j A).map desfaz := hlis.2.1
          rw [troca_length] at hB1
          have eB : B.map desfaz = A := by
            rw [hB2, troca_map_em _ desfaz j A Cel.U hj rfl]
            exact hfm
          obtain ⟨e1, r1, he1, h2⟩ := hpb.2 B hp
          have h2' : Runs ((livres (troca (fun _ => Cel.Tt) j A) + 1) *
              (8 * (codificaFormula F).length + 3))
              (cf .rst (lmp false false) e r [] (troca (fun _ => Cel.Tt) j A))
              (cf .swp (lmp false true) e1 r1 [] B) := h2
          have h3 : Runs (2 * B.length + 2) (cf .swp (lmp false true) e1 r1 [] B)
              (cf .esc (lmp false true) e1 r1 [] A) :=
            (varredura B (lmp false true) e1 r1).conv rfl
              (cf_congr rfl rfl rfl rfl ((varre_desfaz B).trans eB)) (le_refl _)
          have hesc2 := esc_laco A (lmp false true) [] e1 r1
          have h4 : Runs (2 * A.length + 2) (cf .esc (lmp false true) e1 r1 [] A)
              (cf .rst (lmp false true) e1 r1 [] (troca (fun _ => Cel.Ft) j A)) :=
            (hesc2.1 _ (hall Cel.Ft)).conv rfl rfl (by simp)
          have hpb2 := prop_bloco F (livres (troca (fun _ => Cel.Ft) j A) + 1)
            (troca (fun _ => Cel.Ft) j A) (lmp false true) e1 r1 he1 (Nat.lt_succ_self _)
          have hP2 : (livres (troca (fun _ => Cel.Ft) j A) + 1) *
              (8 * (codificaFormula F).length + 3) ≤
              L * (8 * (codificaFormula F).length + 3) :=
            Nat.mul_le_mul_right _ (by omega)
          have hlis2 := prop_lista (livres (troca (fun _ => Cel.Ft) j A) + 1) F
            (troca (fun _ => Cel.Ft) j A)
          cases hp2 : prop (livres (troca (fun _ => Cel.Ft) j A) + 1) F
              (troca (fun _ => Cel.Ft) j A) with
          | segue B' ch' =>
            have eb : busca (m + 1) F A = busca m F (B'.map firma) := by
              simp only [busca, hm, hp, eB, hall Cel.Ft, hp2]
            rw [hp2] at hlis2
            have hC1 : B'.length = (troca (fun _ => Cel.Ft) j A).length := hlis2.1
            have hC3 : livres B' ≤ livres (troca (fun _ => Cel.Ft) j A) := hlis2.2.2
            rw [troca_length] at hC1
            have h5 := hpb2.1 B' ch' hp2
            have h6 : Runs (2 * B'.length + 2)
                (cf .swp (lmp false false) [Simbolo.sep] (codificaFormula F).reverse [] B')
                (cf .esc (lmp false false) [Simbolo.sep] (codificaFormula F).reverse []
                  (B'.map firma)) :=
              (varredura B' (lmp false false) [Simbolo.sep] (codificaFormula F).reverse).conv rfl
                (cf_congr rfl rfl rfl rfl (varre_firma B')) (le_refl _)
            obtain ⟨e', r', l', d', he', hld, hR⟩ := busca_bloco F L hL m (B'.map firma)
              [Simbolo.sep] (codificaFormula F).reverse (by simp)
              (by rw [List.length_map, hC1]; exact hlen) (firme_firma B')
              (by rw [livres_map_firma]; omega)
            rw [eb]
            exact ⟨e', r', l', d', he', hld,
              (h1.trans (h2'.trans (h3.trans (h4.trans (h5.trans (h6.trans hR)))))).mono
                (by omega)⟩
          | choque B' =>
            have eb : busca (m + 1) F A = false := by
              simp only [busca, hm, hp, eB, hall Cel.Ft, hp2]
            rw [hp2] at hlis2
            have hC1 : B'.length = (troca (fun _ => Cel.Ft) j A).length := hlis2.1
            rw [troca_length] at hC1
            obtain ⟨e2, r2, he2, h5⟩ := hpb2.2 B' hp2
            have h5' : Runs ((livres (troca (fun _ => Cel.Ft) j A) + 1) *
                (8 * (codificaFormula F).length + 3))
                (cf .rst (lmp false true) e1 r1 [] (troca (fun _ => Cel.Ft) j A))
                (cf .lim1 (fimR false) e2 r2 [] B') := h5
            rw [eb]
            exact ⟨e2, r2, [], B', he2, by simp [hC1, hlen],
              (h1.trans (h2'.trans (h3.trans (h4.trans h5')))).mono (by omega)⟩

/-! ## A execução inteira e o contrato do Mathlib -/

/-- O relógio da máquina das setas: um polinômio de grau três no comprimento da entrada. -/
def tempo (L : ℕ) : ℕ :=
  (L + 1) + (L + 1) * (8 * L + 3) + (2 * L + 2) +
    (L + 1) * (2 * (L * (8 * L + 3)) + 8 * L + 8) + (2 * L + 5)

/-- O relógio, por extenso: `16·L³ + 38·L² + 38·L + 19`. -/
theorem tempo_por_extenso (L : ℕ) : tempo L = 16 * L ^ 3 + 38 * L ^ 2 + 38 * L + 19 := by
  unfold tempo
  ring

theorem init_eq (w : List Simbolo) :
    Turing.initList setTM w = cf .ini sInit w [] [] [] :=
  cfg_eq rfl rfl (fun q => by cases q <;> rfl)

theorem halt_eq (out : List Bool) :
    Turing.haltList setTM out = (⟨none, sInit, pil [] out [] [] []⟩ : Cf) :=
  cfg_eq rfl rfl (fun q => by cases q <;> rfl)

/-- ★ A execução inteira: recebendo só a fórmula, a máquina para em `haltList` com
`[leSetas F]`, dentro de `tempo` passos. Vale para TODA fórmula. -/
theorem execucao (F : List (List (ℕ × Bool))) :
    Runs (tempo (codificaSoFormula F).length) (Turing.initList setTM (codificaSoFormula F))
      (Turing.haltList setTM [leSetas F]) := by
  obtain ⟨w, hw⟩ : ∃ w, w = codificaFormula F ++ [Simbolo.sep] := ⟨_, rfl⟩
  have hcod : codificaSoFormula F = w := by
    rw [hw]
    simp [codificaSoFormula, codificaEntrada, codificaBits]
  have hlen : w.length = (codificaFormula F).length + 1 := by
    rw [hw, List.length_append]
    rfl
  unfold leSetas leSetasEm
  rw [hcod, init_eq, halt_eq]
  have h1 : Runs (w.length + 1) (cf .ini sInit w [] [] [])
      (cf .rst (lmp false true) [] w.reverse [] (List.replicate w.length Cel.U)) :=
    (ini_laco w sInit [] []).conv rfl
      (cf_congr rfl rfl (List.append_nil _) rfl (List.append_nil _)) (le_refl _)
  have hpb := prop_bloco F (w.length + 1) (List.replicate w.length Cel.U) (lmp false true) []
    w.reverse (by rw [hw]; simp) (by rw [livres_replicate]; omega)
  have hlis := prop_lista (w.length + 1) F (List.replicate w.length Cel.U)
  have hPa : (codificaFormula F).length ≤ w.length := by omega
  have hP1 : (w.length + 1) * (8 * (codificaFormula F).length + 3) ≤
      (w.length + 1) * (8 * w.length + 3) := Nat.mul_le_mul_left _ (by omega)
  have hP2 : w.length * (8 * (codificaFormula F).length + 3) ≤
      w.length * (8 * w.length + 3) := Nat.mul_le_mul_left _ (by omega)
  have hP3 : (w.length + 1) *
      (2 * (w.length * (8 * (codificaFormula F).length + 3)) + 8 * w.length + 8) ≤
      (w.length + 1) * (2 * (w.length * (8 * w.length + 3)) + 8 * w.length + 8) :=
    Nat.mul_le_mul_left _ (by omega)
  cases hp : prop (w.length + 1) F (List.replicate w.length Cel.U) with
  | choque B =>
    rw [hp] at hlis
    have hB1 : B.length = (List.replicate w.length Cel.U).length := hlis.1
    rw [List.length_replicate] at hB1
    obtain ⟨e', r', he', h2⟩ := hpb.2 B hp
    have h2' : Runs ((w.length + 1) * (8 * (codificaFormula F).length + 3))
        (cf .rst (lmp false true) [] w.reverse [] (List.replicate w.length Cel.U))
        (cf .lim1 (fimR false) e' r' [] B) := h2
    have h3 := limpeza e' r' [] B false
    have hel : r'.length + e'.length = w.length := by
      have h := congrArg List.length he'
      rw [← hw] at h
      simpa using h
    show Runs (tempo w.length) (cf .ini sInit w [] [] [])
      (⟨none, sInit, pil [] [false] [] [] []⟩ : Cf)
    refine (h1.trans (h2'.trans h3)).mono ?_
    have e0 : ([] : List Cel).length = 0 := rfl
    unfold tempo
    omega
  | segue B ch =>
    rw [hp] at hlis
    have hB1 : B.length = (List.replicate w.length Cel.U).length := hlis.1
    have hB3 : livres B ≤ livres (List.replicate w.length Cel.U) := hlis.2.2
    rw [List.length_replicate] at hB1
    rw [livres_replicate] at hB3
    have h2 := hpb.1 B ch hp
    have h3 : Runs (2 * B.length + 2)
        (cf .swp (lmp false false) [Simbolo.sep] (codificaFormula F).reverse [] B)
        (cf .esc (lmp false false) [Simbolo.sep] (codificaFormula F).reverse []
          (B.map firma)) :=
      (varredura B (lmp false false) [Simbolo.sep] (codificaFormula F).reverse).conv rfl
        (cf_congr rfl rfl rfl rfl (varre_firma B)) (le_refl _)
    obtain ⟨e', r', l', d', he', hld, h4⟩ := busca_bloco F w.length hlen (w.length + 1)
      (B.map firma) [Simbolo.sep] (codificaFormula F).reverse (by simp)
      (by rw [List.length_map, hB1]) (firme_firma B) (by rw [livres_map_firma]; omega)
    have h5 := limpeza e' r' l' d' (busca (w.length + 1) F (B.map firma))
    have hel : r'.length + e'.length = w.length := by
      have h := congrArg List.length he'
      rw [← hw] at h
      simpa using h
    show Runs (tempo w.length) (cf .ini sInit w [] [] [])
      (⟨none, sInit, pil [] [busca (w.length + 1) F (B.map firma)] [] [] []⟩ : Cf)
    refine (h1.trans (h2.trans (h3.trans (h4.trans h5)))).mono ?_
    unfold tempo
    omega

/-- O relógio como polinômio do Mathlib. -/
noncomputable def relogio : Polynomial ℕ :=
  (Polynomial.X + 1) + (Polynomial.X + 1) * (8 * Polynomial.X + 3) + (2 * Polynomial.X + 2) +
    (Polynomial.X + 1) *
      (2 * (Polynomial.X * (8 * Polynomial.X + 3)) + 8 * Polynomial.X + 8) +
    (2 * Polynomial.X + 5)

theorem relogio_eval (L : ℕ) : relogio.eval L = tempo L := by
  simp [relogio, tempo]

/-- ★ A saída no contrato do Mathlib, para toda fórmula. -/
theorem setas_saida (F : List (List (ℕ × Bool))) :
    Nonempty (Turing.TM2OutputsInTime setTM (codificaSoFormula F)
      (some (codificaSaida (leSetas F))) (relogio.eval (codificaSoFormula F).length)) := by
  rw [relogio_eval]
  exact execucao F

/-- ★ O habitante: a leitura das setas, recebendo só a fórmula, é computada por uma `FinTM2`
fixa no alfabeto da casa, com relógio polinomial. -/
noncomputable def aMaquinaDasSetas :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leSetas where
  tm := setTM
  inputAlphabet := Equiv.refl Simbolo
  outputAlphabet := Equiv.refl Bool
  time := relogio
  outputsFun := fun F => by
    show Turing.TM2OutputsInTime setTM (List.map id (codificaSoFormula F))
      (some (List.map id (codificaSaida (leSetas F)))) (relogio.eval (codificaSoFormula F).length)
    rw [List.map_id, List.map_id]
    exact Classical.choice (setas_saida F)

/-- A classe polinomial do Mathlib está habitada pela leitura das setas. -/
theorem a_leitura_das_setas_e_polinomial :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leSetas) :=
  ⟨aMaquinaDasSetas⟩

/-- O relógio do habitante é o polinômio cúbico declarado. -/
theorem o_relogio_das_setas (L : ℕ) : aMaquinaDasSetas.time.eval L = tempo L :=
  relogio_eval L

/-- ★ A seta na fita: se toda cláusula tem até dois lados, a máquina, recebendo só a fórmula,
escreve `[decideSAT F]` e para, dentro do relógio polinomial. -/
theorem a_seta_na_fita (F : List (List (ℕ × Bool))) (hw : ∀ C ∈ F, C.length ≤ 2) :
    Nonempty (Turing.TM2OutputsInTime setTM (codificaSoFormula F)
      (some (codificaSaida (decideSAT F))) (relogio.eval (codificaSoFormula F).length)) := by
  rw [← a_leitura_das_setas_le_o_sentido F hw]
  exact setas_saida F

/-- As fórmulas do triângulo aberto: toda cláusula tem até dois lados. -/
def Aberta : Type := { F : List (List (ℕ × Bool)) // ∀ C ∈ F, C.length ≤ 2 }

/-- ★ O triângulo aberto na classe do Mathlib: restrita às fórmulas de até dois lados, a
própria `decideSAT`, com a codificação da fronteira, é computada em tempo polinomial por uma
`FinTM2`. É a forma de `AFronteira` com o domínio restrito ao triângulo aberto. -/
noncomputable def oTrianguloAbertoNaFita :
    Turing.TM2ComputableInPolyTime (fun F : Aberta => codificaSoFormula F.1) codificaSaida
      (fun F : Aberta => decideSAT F.1) where
  tm := setTM
  inputAlphabet := Equiv.refl Simbolo
  outputAlphabet := Equiv.refl Bool
  time := relogio
  outputsFun := fun F => by
    show Turing.TM2OutputsInTime setTM (List.map id (codificaSoFormula F.1))
      (some (List.map id (codificaSaida (decideSAT F.1))))
      (relogio.eval (codificaSoFormula F.1).length)
    rw [List.map_id, List.map_id]
    exact Classical.choice (a_seta_na_fita F.1 F.2)

/-- ★ O triângulo aberto está em P, no modelo e na codificação da fronteira. -/
theorem o_triangulo_aberto_esta_em_P :
    Nonempty (Turing.TM2ComputableInPolyTime (fun F : Aberta => codificaSoFormula F.1)
      codificaSaida (fun F : Aberta => decideSAT F.1)) :=
  ⟨oTrianguloAbertoNaFita⟩

end TGLExt.AMaquinaDasSetas
