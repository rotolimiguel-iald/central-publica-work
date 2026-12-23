import TGLExt.Fronteira418.PombosMontagem
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Machine

/-!
# A leitura de `(p, b)` na fita, por contagem (candidato, 19/12/2026)

Peça da cadeia dos pombos (`TGLExt.Fronteira418`, do operador com o Kimi). A
montagem `montaCandidatoPHP` recebe a entrada unária `marcadosPHP p b`; aqui a fita
da fórmula crua dá essa entrada numa única passada, sem a busca em `L²` pares de
`encontraPHP`:

* `p` conta as cláusulas que não começam por `litF`;
* `b` conta os literais da primeira cláusula;
* `buscaAjusta` devolve `(p, b)` quando `b < p`; senão um par cujo candidato nunca é a
  própria fita (`(p, b+1)` se `p ≥ 1`, `(1, 1)` se `p = 0`).

Teoremas: `busca_na_fita_PHP` (para toda fórmula PHP com `p ≥ 1` a passada lê
exatamente `(p, b)`), `buscaPar_PHP` (com `b < p` o par lido é o da fórmula),
`busca_execucao` (a máquina para em `haltCfg` com a saída certa em ≤ 20L + 40 passos,
para toda lista de símbolos) e `buscaPar_TM2 : TM2ComputableInPolyTime
codificaSoFormula entradaPHP buscaPar`.

Não decide SAT de fórmula nenhuma: só lê os dois números da escrita.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-! ## A leitura funcional -/

/-- Fases da passada: início da primeira cláusula, dentro dela, início de uma
cláusula seguinte, dentro dela, e o resto depois de `fimF`. -/
inductive FaseBusca
  | ini0 | prim | ini | dentro | drena
  deriving DecidableEq, Fintype

/-- Próxima fase. -/
def buscaNf : FaseBusca → Simbolo → FaseBusca
  | .ini0, .fimC => .ini
  | .ini0, .fimF => .drena
  | .ini0, _ => .prim
  | .prim, .fimC => .ini
  | .prim, .fimF => .drena
  | .prim, _ => .prim
  | .ini, .fimF => .drena
  | .ini, .fimC => .ini
  | .ini, _ => .dentro
  | .dentro, .fimC => .ini
  | .dentro, .fimF => .drena
  | .dentro, _ => .dentro
  | .drena, _ => .drena

/-- Incremento de `p`: uma cláusula que não começa por `litF`. -/
def buscaDp : FaseBusca → Simbolo → ℕ
  | .ini0, .litF => 0
  | .ini0, .fimF => 0
  | .ini0, _ => 1
  | .ini, .fimF => 0
  | .ini, .litF => 0
  | .ini, _ => 1
  | _, _ => 0

/-- Incremento de `b`: um literal da primeira cláusula. -/
def buscaDb : FaseBusca → Simbolo → ℕ
  | .ini0, .litT => 1
  | .ini0, .litF => 1
  | .prim, .litT => 1
  | .prim, .litF => 1
  | _, _ => 0

/-- A contagem. -/
def buscaConta : FaseBusca → List Simbolo → ℕ → ℕ → ℕ × ℕ
  | _, [], p, b => (p, b)
  | f, s :: r, p, b => buscaConta (buscaNf f s) r (p + buscaDp f s) (b + buscaDb f s)

/-- A fase ao fim de um trecho. -/
def buscaFase : FaseBusca → List Simbolo → FaseBusca
  | f, [] => f
  | f, s :: r => buscaFase (buscaNf f s) r

/-- Passos da máquina na passada (um por símbolo, mais os incrementos, mais o
teste da fita vazia). -/
def buscaPassos : FaseBusca → List Simbolo → ℕ
  | _, [] => 1
  | f, s :: r => buscaPassos (buscaNf f s) r + (1 + buscaDp f s + buscaDb f s)

/-- O par devolvido. -/
def buscaAjusta (q : ℕ × ℕ) : ℕ × ℕ :=
  if q.2 < q.1 then q else if 1 ≤ q.1 then (q.1, q.2 + 1) else (1, 1)

/-- A leitura de `(p, b)` na fita da fórmula crua. -/
def buscaPar (f : List (List (ℕ × Bool))) : ℕ × ℕ :=
  buscaAjusta (buscaConta .ini0 (codificaSoFormula f) 0 0)

/-- A mesma leitura, sobre listas de símbolos. -/
def buscaLista (x : List Simbolo) : List Bool :=
  marcadosPHP (buscaAjusta (buscaConta .ini0 x 0 0)).1 (buscaAjusta (buscaConta .ini0 x 0 0)).2

theorem buscaAjusta_menor (p b : ℕ) (h : b < p) : buscaAjusta (p, b) = (p, b) := by
  simp [buscaAjusta, h]

theorem buscaAjusta_maior (p b : ℕ) (h : ¬ b < p) (hp : 1 ≤ p) :
    buscaAjusta (p, b) = (p, b + 1) := by
  simp [buscaAjusta, h, hp]

theorem buscaAjusta_zero (b : ℕ) : buscaAjusta (0, b) = (1, 1) := by
  simp [buscaAjusta]

theorem busca_dp_le (f : FaseBusca) (s : Simbolo) : buscaDp f s ≤ 1 := by
  cases f <;> cases s <;> decide

theorem busca_db_le (f : FaseBusca) (s : Simbolo) : buscaDb f s ≤ 1 := by
  cases f <;> cases s <;> decide

theorem busca_conta_le (x : List Simbolo) : ∀ (f : FaseBusca) (p b : ℕ),
    (buscaConta f x p b).1 ≤ p + x.length ∧ (buscaConta f x p b).2 ≤ b + x.length := by
  induction x with
  | nil => intro f p b; simp [buscaConta]
  | cons s r ih =>
    intro f p b
    have h := ih (buscaNf f s) (p + buscaDp f s) (b + buscaDb f s)
    have hp := busca_dp_le f s
    have hb := busca_db_le f s
    simp only [buscaConta, List.length_cons]
    omega

theorem busca_passos_le (x : List Simbolo) : ∀ (f : FaseBusca),
    buscaPassos f x ≤ 3 * x.length + 1 := by
  induction x with
  | nil => intro f; simp [buscaPassos]
  | cons s r ih =>
    intro f
    have h := ih (buscaNf f s)
    have hp := busca_dp_le f s
    have hb := busca_db_le f s
    simp only [buscaPassos, List.length_cons]
    omega

/-! ## A leitura nas cláusulas (em forma de continuação) -/

/-- A cláusula começa por um literal negativo. -/
def buscaComecaNeg : List (ℕ × Bool) → Bool
  | [] => false
  | (_, pol) :: _ => !pol

theorem busca_ticks (v : ℕ) (f : FaseBusca) (hf : f = .prim ∨ f = .dentro)
    (R : List Simbolo) (p b : ℕ) :
    buscaConta f (List.replicate v Simbolo.tick ++ R) p b = buscaConta f R p b ∧
      buscaFase f (List.replicate v Simbolo.tick ++ R) = buscaFase f R := by
  induction v with
  | zero => exact ⟨rfl, rfl⟩
  | succ v ih =>
    rw [List.replicate_succ, List.cons_append]
    rcases hf with rfl | rfl <;> exact ih

theorem busca_literal_prim (l : ℕ × Bool) (R : List Simbolo) (p b : ℕ) :
    buscaConta .prim (codificaLiteral l ++ R) p b = buscaConta .prim R p (b + 1) ∧
      buscaFase .prim (codificaLiteral l ++ R) = buscaFase .prim R := by
  obtain ⟨v, pol⟩ := l
  have ht := busca_ticks v .prim (Or.inl rfl) R p (b + 1)
  cases pol
  · exact ht
  · exact ht

theorem busca_literal_dentro (l : ℕ × Bool) (R : List Simbolo) (p b : ℕ) :
    buscaConta .dentro (codificaLiteral l ++ R) p b = buscaConta .dentro R p b ∧
      buscaFase .dentro (codificaLiteral l ++ R) = buscaFase .dentro R := by
  obtain ⟨v, pol⟩ := l
  have ht := busca_ticks v .dentro (Or.inr rfl) R p b
  cases pol
  · exact ht
  · exact ht

theorem busca_literais_prim (C : List (ℕ × Bool)) (R : List Simbolo) : ∀ (p b : ℕ),
    buscaConta .prim (C.flatMap codificaLiteral ++ R) p b =
      buscaConta .prim R p (b + C.length) ∧
      buscaFase .prim (C.flatMap codificaLiteral ++ R) = buscaFase .prim R := by
  induction C with
  | nil => intro p b; exact ⟨rfl, rfl⟩
  | cons l C ih =>
    intro p b
    rw [List.flatMap_cons, List.append_assoc, (busca_literal_prim l _ p b).1,
      (busca_literal_prim l _ p b).2, (ih p (b + 1)).1, (ih p (b + 1)).2, List.length_cons,
      show b + 1 + C.length = b + (C.length + 1) by omega]
    exact ⟨rfl, rfl⟩

theorem busca_literais_dentro (C : List (ℕ × Bool)) (R : List Simbolo) : ∀ (p b : ℕ),
    buscaConta .dentro (C.flatMap codificaLiteral ++ R) p b = buscaConta .dentro R p b ∧
      buscaFase .dentro (C.flatMap codificaLiteral ++ R) = buscaFase .dentro R := by
  induction C with
  | nil => intro p b; exact ⟨rfl, rfl⟩
  | cons l C ih =>
    intro p b
    rw [List.flatMap_cons, List.append_assoc, (busca_literal_dentro l _ p b).1,
      (busca_literal_dentro l _ p b).2, (ih p b).1, (ih p b).2]
    exact ⟨rfl, rfl⟩

theorem busca_clausula_forma (v : ℕ) (pol : Bool) (C : List (ℕ × Bool)) (R : List Simbolo) :
    codificaClausula ((v, pol) :: C) ++ R =
      (if pol then Simbolo.litT else Simbolo.litF) ::
        (List.replicate v Simbolo.tick ++ (C.flatMap codificaLiteral ++ (Simbolo.fimC :: R))) := by
  simp [codificaClausula, codificaLiteral, List.flatMap_cons, List.append_assoc]

/-- Uma cláusula lida no início de uma cláusula seguinte. -/
theorem busca_clausula_ini (C : List (ℕ × Bool)) (R : List Simbolo) (p b : ℕ) :
    buscaConta .ini (codificaClausula C ++ R) p b =
      buscaConta .ini R (p + (if buscaComecaNeg C then 0 else 1)) b ∧
      buscaFase .ini (codificaClausula C ++ R) = buscaFase .ini R := by
  cases C with
  | nil => exact ⟨rfl, rfl⟩
  | cons l C =>
    obtain ⟨v, pol⟩ := l
    rw [busca_clausula_forma]
    cases pol
    · have ht := busca_ticks v .dentro (Or.inr rfl)
        (C.flatMap codificaLiteral ++ (Simbolo.fimC :: R)) (p + 0) (b + 0)
      have hl := busca_literais_dentro C (Simbolo.fimC :: R) (p + 0) (b + 0)
      exact ⟨ht.1.trans hl.1, ht.2.trans hl.2⟩
    · have ht := busca_ticks v .dentro (Or.inr rfl)
        (C.flatMap codificaLiteral ++ (Simbolo.fimC :: R)) (p + 1) (b + 0)
      have hl := busca_literais_dentro C (Simbolo.fimC :: R) (p + 1) (b + 0)
      exact ⟨ht.1.trans hl.1, ht.2.trans hl.2⟩

/-- Uma lista de cláusulas lida a partir do início de uma cláusula seguinte. -/
theorem busca_clausulas_ini (Cs : List (List (ℕ × Bool))) (R : List Simbolo) : ∀ (p b : ℕ),
    buscaConta .ini (Cs.flatMap codificaClausula ++ R) p b =
      buscaConta .ini R (p + Cs.countP (fun C => !buscaComecaNeg C)) b ∧
      buscaFase .ini (Cs.flatMap codificaClausula ++ R) = buscaFase .ini R := by
  induction Cs with
  | nil => intro p b; exact ⟨rfl, rfl⟩
  | cons C Cs ih =>
    intro p b
    rw [List.flatMap_cons, List.append_assoc, (busca_clausula_ini C _ p b).1,
      (busca_clausula_ini C _ p b).2, (ih _ b).1, (ih 0 b).2, List.countP_cons]
    refine ⟨?_, rfl⟩
    congr 1
    have hb : buscaComecaNeg C = true ∨ buscaComecaNeg C = false := by
      cases buscaComecaNeg C <;> simp
    rcases hb with hb | hb <;> simp [hb]
    omega

/-- A primeira cláusula, quando não começa por `litF`. -/
theorem busca_primeira (C : List (ℕ × Bool)) (hC : buscaComecaNeg C = false)
    (R : List Simbolo) (p b : ℕ) :
    buscaConta .ini0 (codificaClausula C ++ R) p b = buscaConta .ini R (p + 1) (b + C.length) ∧
      buscaFase .ini0 (codificaClausula C ++ R) = buscaFase .ini R := by
  cases C with
  | nil => exact ⟨rfl, rfl⟩
  | cons l C =>
    obtain ⟨v, pol⟩ := l
    cases pol
    · simp [buscaComecaNeg] at hC
    · rw [busca_clausula_forma]
      have ht := busca_ticks v .prim (Or.inl rfl)
        (C.flatMap codificaLiteral ++ (Simbolo.fimC :: R)) (p + 1) (b + 1)
      have hl := busca_literais_prim C (Simbolo.fimC :: R) (p + 1) (b + 1)
      refine ⟨ht.1.trans (hl.1.trans ?_), ht.2.trans hl.2⟩
      show buscaConta .ini R (p + 1 + 0) (b + 1 + C.length + 0) =
        buscaConta .ini R (p + 1) (b + (C.length + 1))
      congr 1
      omega

/-! ## A leitura da fórmula PHP -/

theorem buscaComecaNeg_bloco (b base : ℕ) : buscaComecaNeg (blocoPHPSerial b base) = false := by
  cases b with
  | zero => rfl
  | succ b => simp [blocoPHPSerial, List.range_succ_eq_map, buscaComecaNeg]

theorem buscaComecaNeg_negativo (p b : ℕ) :
    ∀ C ∈ negativosPHPSerial p b, buscaComecaNeg C = true := by
  intro C hC
  simp only [negativosPHPSerial, aFormulaNaFita, negativosPHP, List.mem_map,
    List.mem_filterMap] at hC
  obtain ⟨D, ⟨uv, _, huv⟩, rfl⟩ := hC
  split_ifs at huv
  try cases huv
  rfl

theorem busca_fim (P B : ℕ) :
    buscaConta .ini ([Simbolo.fimF] ++ ([Simbolo.sep] ++ codificaBits [])) P B = (P, B) := rfl

/-- ★ Para toda fórmula PHP com pelo menos um pombo, a passada lê `(p, b)`. -/
theorem busca_na_fita_PHP (p b : ℕ) (hp : 1 ≤ p) :
    buscaConta .ini0 (codificaSoFormula (aFormulaNaFita (phpCNF p b))) 0 0 = (p, b) := by
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  have hpos : positivosPHPSerial (q + 1) b =
      blocoPHPSerial b 0 :: (List.range q).map (fun i => blocoPHPSerial b (b * (i + 1))) := by
    simp [positivosPHPSerial, List.range_succ_eq_map]
  rw [codificaSoFormula, codificaEntrada, codificaFormula_php_serial, hpos, List.flatMap_cons]
  simp only [List.append_assoc]
  rw [(busca_primeira (blocoPHPSerial b 0) (buscaComecaNeg_bloco b 0) _ 0 0).1,
    (busca_clausulas_ini _ _ _ _).1, (busca_clausulas_ini _ _ _ _).1, busca_fim]
  have hc1 : ((List.range q).map (fun i => blocoPHPSerial b (b * (i + 1)))).countP
      (fun C => !buscaComecaNeg C) = q := by
    rw [List.countP_eq_length.mpr]
    · simp
    · intro C hC
      simp only [List.mem_map] at hC
      obtain ⟨i, _, rfl⟩ := hC
      simp [buscaComecaNeg_bloco]
  have hc2 : (negativosPHPSerial (q + 1) b).countP (fun C => !buscaComecaNeg C) = 0 := by
    rw [List.countP_eq_zero]
    intro C hC
    simp [buscaComecaNeg_negativo (q + 1) b C hC]
  have hlen : (blocoPHPSerial b 0).length = b := by simp [blocoPHPSerial]
  rw [hc1, hc2, hlen]
  ext <;> simp
  omega

/-- Com `b < p`, o par lido é o da fórmula. -/
theorem buscaPar_PHP (p b : ℕ) (h : b < p) :
    buscaPar (aFormulaNaFita (phpCNF p b)) = (p, b) := by
  rw [buscaPar, busca_na_fita_PHP p b (by omega), buscaAjusta_menor p b h]

/-! ## A máquina -/

/-- Rótulos do construtor. -/
inductive BuscaLabel
  | le (f : FaseBusca)
  | incP (f : FaseBusca)
  | incB (f : FaseBusca)
  | incPB (f : FaseBusca)
  | cmp | bMov | cmpP | pMov | bZero | menorMov
  | menorT | menorTp | menorF1 | menorF1p | menorF2 | menorF2p
  | maior | maiorRe | maiorT0 | maiorT1 | maiorT1p | maiorT2 | maiorT2p | maiorF | maiorFp
  | um1 | um2 | um3 | um4
  | fim
  deriving DecidableEq, Fintype

/-- O rótulo depois de ler um símbolo (a tabela de `buscaNf`, `buscaDp`, `buscaDb`). -/
def buscaProx : FaseBusca → Simbolo → BuscaLabel
  | .ini0, .litF => .incB .prim
  | .ini0, .litT => .incPB .prim
  | .ini0, .fimC => .incP .ini
  | .ini0, .fimF => .le .drena
  | .ini0, _ => .incP .prim
  | .prim, .litT => .incB .prim
  | .prim, .litF => .incB .prim
  | .prim, .fimC => .le .ini
  | .prim, .fimF => .le .drena
  | .prim, _ => .le .prim
  | .ini, .fimF => .le .drena
  | .ini, .litF => .le .dentro
  | .ini, .fimC => .incP .ini
  | .ini, _ => .incP .dentro
  | .dentro, .fimC => .le .ini
  | .dentro, .fimF => .le .drena
  | .dentro, _ => .le .dentro
  | .drena, _ => .le .drena

/-- O programa: passada com `p` no contador 1 e `b` no contador 2; comparação
movendo as unidades para as pilhas de trabalho; emissão dos `true` e depois
dos `false` (a pilha de saída fica `false^p' ++ true^b'`). -/
def buscaProgram : CLRS.Chapter34.Turing.PolyBuilder.Program Simbolo Bool where
  Label := BuscaLabel
  main := .le .ini0
  op
    | .le f => .popInput .cmp (buscaProx f)
    | .incP f => .inc₁ (.le f)
    | .incB f => .inc₂ (.le f)
    | .incPB f => .inc₁ (.incB f)
    | .cmp => .dec₂ .bZero .bMov
    | .bMov => .pushWork₁ .tick .cmpP
    | .cmpP => .dec₁ .maior .pMov
    | .pMov => .pushWork₂ .tick .cmp
    | .bZero => .dec₁ .maior .menorMov
    | .menorMov => .pushWork₂ .tick .menorT
    | .menorT => .popWork₁ .menorF1 (fun _ => .menorTp)
    | .menorTp => .pushOutput true .menorT
    | .menorF1 => .popWork₂ .menorF2 (fun _ => .menorF1p)
    | .menorF1p => .pushOutput false .menorF1
    | .menorF2 => .dec₁ .fim .menorF2p
    | .menorF2p => .pushOutput false .menorF2
    | .maior => .popWork₂ .um1 (fun _ => .maiorRe)
    | .maiorRe => .pushWork₂ .tick .maiorT0
    | .maiorT0 => .pushOutput true .maiorT1
    | .maiorT1 => .popWork₁ .maiorT2 (fun _ => .maiorT1p)
    | .maiorT1p => .pushOutput true .maiorT1
    | .maiorT2 => .dec₂ .maiorF .maiorT2p
    | .maiorT2p => .pushOutput true .maiorT2
    | .maiorF => .popWork₂ .fim (fun _ => .maiorFp)
    | .maiorFp => .pushOutput false .maiorF
    | .um1 => .pushOutput true .um2
    | .um2 => .pushOutput false .um3
    | .um3 => .popWork₁ .um4 (fun _ => .um3)
    | .um4 => .dec₂ .fim .um4
    | .fim => .halt

/-- Configuração do construtor (o contador 3 não é usado). -/
def buscaCfg (l : BuscaLabel) (b1 b2 : Option Simbolo) (t : Bool) (inp : List Simbolo)
    (out : List Bool) (w1 w2 : List Simbolo) (c1 c2 : List Unit) :
    CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg buscaProgram where
  label := some l
  buffer₁ := b1
  buffer₂ := b2
  test := t
  input := inp
  output := out
  work₁ := w1
  work₂ := w2
  counter₁ := c1
  counter₂ := c2
  counter₃ := []

/-- Um passo do construtor. -/
abbrev buscaAvanca : Option (CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg buscaProgram) →
    Option (CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg buscaProgram) :=
  flip Option.bind (CLRS.Chapter34.Turing.PolyBuilder.step buscaProgram)

/-- Pilha de `k` marcas. -/
abbrev buscaTicks (k : ℕ) : List Simbolo := List.replicate k Simbolo.tick

theorem busca_itera {m n : ℕ}
    {a b c : Option (CLRS.Chapter34.Turing.PolyBuilder.BuilderCfg buscaProgram)}
    (h1 : buscaAvanca^[m] a = b) (h2 : buscaAvanca^[n] b = c) : buscaAvanca^[n + m] a = c := by
  rw [Function.iterate_add_apply, h1, h2]

theorem busca_rep_succ {α : Type} (k : ℕ) (a : α) (l : List α) :
    List.replicate (k + 1) a ++ l = List.replicate k a ++ a :: l := by
  rw [List.replicate_succ', List.append_assoc, List.singleton_append]

theorem busca_um_simbolo (f : FaseBusca) (s : Simbolo) (r : List Simbolo)
    (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool) (w1 w2 : List Simbolo) (p b : ℕ) :
    buscaAvanca^[1 + buscaDp f s + buscaDb f s] (some (buscaCfg (.le f) b1 b2 t (s :: r) out w1 w2
      (List.replicate p ()) (List.replicate b ()))) =
    some (buscaCfg (.le (buscaNf f s)) (some s) b2 t r out w1 w2
      (List.replicate (p + buscaDp f s) ()) (List.replicate (b + buscaDb f s) ())) := by
  cases f <;> cases s <;> rfl

/-- A passada inteira. -/
theorem busca_varre (x : List Simbolo) : ∀ (f : FaseBusca) (b1 b2 : Option Simbolo) (t : Bool)
    (out : List Bool) (w1 w2 : List Simbolo) (p b : ℕ),
    buscaAvanca^[buscaPassos f x] (some (buscaCfg (.le f) b1 b2 t x out w1 w2
      (List.replicate p ()) (List.replicate b ()))) =
    some (buscaCfg .cmp none b2 t [] out w1 w2
      (List.replicate (buscaConta f x p b).1 ()) (List.replicate (buscaConta f x p b).2 ())) := by
  induction x with
  | nil => intro f b1 b2 t out w1 w2 p b; rfl
  | cons s r ih =>
    intro f b1 b2 t out w1 w2 p b
    have h := busca_itera (busca_um_simbolo f s r b1 b2 t out w1 w2 p b)
      (ih (buscaNf f s) (some s) b2 t out w1 w2 (p + buscaDp f s) (b + buscaDb f s))
    exact h

/-- A comparação: `k` rodadas tiram uma unidade de cada contador. -/
theorem busca_ciclo (k : ℕ) : ∀ (p b : ℕ) (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w1 w2 : List Simbolo), ∃ t' : Bool,
    buscaAvanca^[4 * k] (some (buscaCfg .cmp b1 b2 t [] out w1 w2
      (List.replicate (p + k) ()) (List.replicate (b + k) ()))) =
    some (buscaCfg .cmp b1 b2 t' [] out (buscaTicks k ++ w1) (buscaTicks k ++ w2)
      (List.replicate p ()) (List.replicate b ())) := by
  induction k with
  | zero => intro p b b1 b2 t out w1 w2; exact ⟨t, rfl⟩
  | succ k ih =>
    intro p b b1 b2 t out w1 w2
    obtain ⟨t', h⟩ := ih p b b1 b2 true out (.tick :: w1) (.tick :: w2)
    refine ⟨t', ?_⟩
    have h4 : buscaAvanca^[4] (some (buscaCfg .cmp b1 b2 t [] out w1 w2
        (List.replicate (p + (k + 1)) ()) (List.replicate (b + (k + 1)) ()))) =
        some (buscaCfg .cmp b1 b2 true [] out (.tick :: w1) (.tick :: w2)
        (List.replicate (p + k) ()) (List.replicate (b + k) ())) := rfl
    rw [show 4 * (k + 1) = 4 * k + 4 by omega, Function.iterate_add_apply, h4, h,
      busca_rep_succ, busca_rep_succ]

theorem busca_sai_menor (q : ℕ) (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w1 w2 : List Simbolo) :
    buscaAvanca^[3] (some (buscaCfg .cmp b1 b2 t [] out w1 w2 (List.replicate (q + 1) ()) [])) =
    some (buscaCfg .menorT b1 b2 true [] out w1 (.tick :: w2) (List.replicate q ()) []) := rfl

theorem busca_sai_igual (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w1 w2 : List Simbolo) :
    buscaAvanca^[2] (some (buscaCfg .cmp b1 b2 t [] out w1 w2 [] [])) =
    some (buscaCfg .maior b1 b2 false [] out w1 w2 [] []) := rfl

theorem busca_sai_maior (q : ℕ) (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w1 w2 : List Simbolo) :
    buscaAvanca^[3] (some (buscaCfg .cmp b1 b2 t [] out w1 w2 [] (List.replicate (q + 1) ()))) =
    some (buscaCfg .maior b1 b2 false [] out (.tick :: w1) w2 [] (List.replicate q ())) := rfl

theorem busca_menorT (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w2 : List Simbolo) (c1 : List Unit),
    buscaAvanca^[2 * k + 1] (some (buscaCfg .menorT b1 b2 t [] out (buscaTicks k) w2 c1 [])) =
    some (buscaCfg .menorF1 none b2 t [] (List.replicate k true ++ out) [] w2 c1 []) := by
  induction k with
  | zero => intro b1 b2 t out w2 c1; rfl
  | succ k ih =>
    intro b1 b2 t out w2 c1
    have h2 : buscaAvanca^[2] (some (buscaCfg .menorT b1 b2 t [] out (buscaTicks (k + 1)) w2 c1 [])) =
        some (buscaCfg .menorT (some .tick) b2 t [] (true :: out) (buscaTicks k) w2 c1 []) := rfl
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by omega, Function.iterate_add_apply, h2,
      ih (some .tick) b2 t (true :: out) w2 c1, busca_rep_succ]

theorem busca_menorF1 (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (c1 : List Unit),
    buscaAvanca^[2 * k + 1] (some (buscaCfg .menorF1 b1 b2 t [] out [] (buscaTicks k) c1 [])) =
    some (buscaCfg .menorF2 b1 none t [] (List.replicate k false ++ out) [] [] c1 []) := by
  induction k with
  | zero => intro b1 b2 t out c1; rfl
  | succ k ih =>
    intro b1 b2 t out c1
    have h2 : buscaAvanca^[2] (some (buscaCfg .menorF1 b1 b2 t [] out [] (buscaTicks (k + 1)) c1 [])) =
        some (buscaCfg .menorF1 b1 (some .tick) t [] (false :: out) [] (buscaTicks k) c1 []) := rfl
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by omega, Function.iterate_add_apply, h2,
      ih b1 (some .tick) t (false :: out) c1, busca_rep_succ]

theorem busca_menorF2 (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool),
    buscaAvanca^[2 * k + 1] (some (buscaCfg .menorF2 b1 b2 t [] out [] []
      (List.replicate k ()) [])) =
    some (buscaCfg .fim b1 b2 false [] (List.replicate k false ++ out) [] [] [] []) := by
  induction k with
  | zero => intro b1 b2 t out; rfl
  | succ k ih =>
    intro b1 b2 t out
    have h2 : buscaAvanca^[2] (some (buscaCfg .menorF2 b1 b2 t [] out [] []
        (List.replicate (k + 1) ()) [])) =
        some (buscaCfg .menorF2 b1 b2 true [] (false :: out) [] [] (List.replicate k ()) []) := rfl
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by omega, Function.iterate_add_apply, h2,
      ih b1 b2 true (false :: out), busca_rep_succ]

theorem busca_maiorT1 (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w2 : List Simbolo) (c2 : List Unit),
    buscaAvanca^[2 * k + 1] (some (buscaCfg .maiorT1 b1 b2 t [] out (buscaTicks k) w2 [] c2)) =
    some (buscaCfg .maiorT2 none b2 t [] (List.replicate k true ++ out) [] w2 [] c2) := by
  induction k with
  | zero => intro b1 b2 t out w2 c2; rfl
  | succ k ih =>
    intro b1 b2 t out w2 c2
    have h2 : buscaAvanca^[2] (some (buscaCfg .maiorT1 b1 b2 t [] out (buscaTicks (k + 1)) w2 [] c2)) =
        some (buscaCfg .maiorT1 (some .tick) b2 t [] (true :: out) (buscaTicks k) w2 [] c2) := rfl
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by omega, Function.iterate_add_apply, h2,
      ih (some .tick) b2 t (true :: out) w2 c2, busca_rep_succ]

theorem busca_maiorT2 (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w2 : List Simbolo),
    buscaAvanca^[2 * k + 1] (some (buscaCfg .maiorT2 b1 b2 t [] out [] w2 []
      (List.replicate k ()))) =
    some (buscaCfg .maiorF b1 b2 false [] (List.replicate k true ++ out) [] w2 [] []) := by
  induction k with
  | zero => intro b1 b2 t out w2; rfl
  | succ k ih =>
    intro b1 b2 t out w2
    have h2 : buscaAvanca^[2] (some (buscaCfg .maiorT2 b1 b2 t [] out [] w2 []
        (List.replicate (k + 1) ()))) =
        some (buscaCfg .maiorT2 b1 b2 true [] (true :: out) [] w2 [] (List.replicate k ())) := rfl
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by omega, Function.iterate_add_apply, h2,
      ih b1 b2 true (true :: out) w2, busca_rep_succ]

theorem busca_maiorF (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool),
    buscaAvanca^[2 * k + 1] (some (buscaCfg .maiorF b1 b2 t [] out [] (buscaTicks k) [] [])) =
    some (buscaCfg .fim b1 none t [] (List.replicate k false ++ out) [] [] [] []) := by
  induction k with
  | zero => intro b1 b2 t out; rfl
  | succ k ih =>
    intro b1 b2 t out
    have h2 : buscaAvanca^[2] (some (buscaCfg .maiorF b1 b2 t [] out [] (buscaTicks (k + 1)) [] [])) =
        some (buscaCfg .maiorF b1 (some .tick) t [] (false :: out) [] (buscaTicks k) [] []) := rfl
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 2 by omega, Function.iterate_add_apply, h2,
      ih b1 (some .tick) t (false :: out), busca_rep_succ]

theorem busca_um3 (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (c2 : List Unit),
    buscaAvanca^[k + 1] (some (buscaCfg .um3 b1 b2 t [] out (buscaTicks k) [] [] c2)) =
    some (buscaCfg .um4 none b2 t [] out [] [] [] c2) := by
  induction k with
  | zero => intro b1 b2 t out c2; rfl
  | succ k ih =>
    intro b1 b2 t out c2
    have h1 : buscaAvanca^[1] (some (buscaCfg .um3 b1 b2 t [] out (buscaTicks (k + 1)) [] [] c2)) =
        some (buscaCfg .um3 (some .tick) b2 t [] out (buscaTicks k) [] [] c2) := rfl
    rw [Function.iterate_add_apply, h1, ih (some .tick) b2 t out c2]

theorem busca_um4 (k : ℕ) : ∀ (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool),
    buscaAvanca^[k + 1] (some (buscaCfg .um4 b1 b2 t [] out [] [] [] (List.replicate k ()))) =
    some (buscaCfg .fim b1 b2 false [] out [] [] [] []) := by
  induction k with
  | zero => intro b1 b2 t out; rfl
  | succ k ih =>
    intro b1 b2 t out
    have h1 : buscaAvanca^[1] (some (buscaCfg .um4 b1 b2 t [] out [] [] []
        (List.replicate (k + 1) ()))) =
        some (buscaCfg .um4 b1 b2 true [] out [] [] [] (List.replicate k ())) := rfl
    rw [Function.iterate_add_apply, h1, ih b1 b2 true out]

theorem busca_entra_maior (q : ℕ) (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w1 : List Simbolo) (c2 : List Unit) :
    buscaAvanca^[3] (some (buscaCfg .maior b1 b2 t [] out w1 (buscaTicks (q + 1)) [] c2)) =
    some (buscaCfg .maiorT1 b1 (some .tick) t [] (true :: out) w1 (buscaTicks (q + 1)) [] c2) :=
  rfl

theorem busca_entra_um (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool)
    (w1 : List Simbolo) (c2 : List Unit) :
    buscaAvanca^[3] (some (buscaCfg .maior b1 b2 t [] out w1 [] [] c2)) =
    some (buscaCfg .um3 b1 none t [] (false :: true :: out) w1 [] [] c2) := rfl

theorem busca_para (b1 b2 : Option Simbolo) (t : Bool) (out : List Bool) :
    buscaAvanca^[1] (some (buscaCfg .fim b1 b2 t [] out [] [] [] [])) =
    some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram out) := rfl

/-- Cota de passos. -/
def buscaSteps (x : List Simbolo) : ℕ := 20 * x.length + 40

/-- ★ Execução exata, para toda lista de símbolos: termina em `haltCfg` com
`buscaLista x`, dentro da cota. -/
theorem busca_execucao (x : List Simbolo) :
    ∃ n, n ≤ buscaSteps x ∧
      buscaAvanca^[n] (some (CLRS.Chapter34.Turing.PolyBuilder.initialCfg buscaProgram x)) =
        some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram (buscaLista x)) := by
  have hinit : CLRS.Chapter34.Turing.PolyBuilder.initialCfg buscaProgram x =
      buscaCfg (.le .ini0) none none false x [] [] [] (List.replicate 0 ())
        (List.replicate 0 ()) := rfl
  have hv := busca_varre x .ini0 none none false [] [] [] 0 0
  rw [← hinit] at hv
  have hpl := busca_passos_le x .ini0
  have hcp : (buscaConta .ini0 x 0 0).1 ≤ x.length := by
    have := (busca_conta_le x .ini0 0 0).1; omega
  have hcb : (buscaConta .ini0 x 0 0).2 ≤ x.length := by
    have := (busca_conta_le x .ini0 0 0).2; omega
  unfold buscaLista
  generalize buscaConta .ini0 x 0 0 = q at hv hcp hcb ⊢
  obtain ⟨p, b⟩ := q
  change p ≤ x.length at hcp
  change b ≤ x.length at hcb
  by_cases hbp : b < p
  · -- b < p: devolve (p, b)
    obtain ⟨d, rfl⟩ : ∃ d, p = (d + 1) + b := ⟨p - b - 1, by omega⟩
    obtain ⟨t1, hc⟩ := busca_ciclo b (d + 1) 0 none none false [] [] []
    simp only [Nat.zero_add, List.append_nil] at hc
    have h := busca_itera hv hc
    have h := busca_itera h (busca_sai_menor d none none t1 [] (buscaTicks b) (buscaTicks b))
    have h := busca_itera h (busca_menorT b none none true [] (buscaTicks (b + 1))
      (List.replicate d ()))
    have h := busca_itera h (busca_menorF1 (b + 1) none none true (List.replicate b true ++ [])
      (List.replicate d ()))
    have h := busca_itera h (busca_menorF2 d none none true
      (List.replicate (b + 1) false ++ (List.replicate b true ++ [])))
    have h := busca_itera h (busca_para none none false
      (List.replicate d false ++ (List.replicate (b + 1) false ++ (List.replicate b true ++ []))))
    refine ⟨_, ?_, h.trans ?_⟩
    · simp only [buscaSteps]; omega
    · rw [buscaAjusta_menor _ _ hbp]
      show some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram _) =
        some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram
          (List.replicate (d + 1 + b) false ++ List.replicate b true))
      rw [List.append_nil, ← List.append_assoc, ← List.replicate_add,
        show d + (b + 1) = d + 1 + b by omega]
  · by_cases hp1 : 1 ≤ p
    · -- p ≤ b, p ≥ 1: devolve (p, b + 1)
      rw [buscaAjusta_maior _ _ hbp hp1]
      obtain ⟨e, rfl⟩ : ∃ e, b = e + p := ⟨b - p, by omega⟩
      obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
      cases e with
      | zero =>
        simp only [Nat.zero_add] at hv ⊢
        obtain ⟨t1, hc⟩ := busca_ciclo (q + 1) 0 0 none none false [] [] []
        simp only [Nat.zero_add, List.append_nil] at hc
        have h := busca_itera hv hc
        have h := busca_itera h (busca_sai_igual none none t1 [] (buscaTicks (q + 1))
          (buscaTicks (q + 1)))
        have h := busca_itera h (busca_entra_maior q none none false [] (buscaTicks (q + 1)) [])
        have h := busca_itera h (busca_maiorT1 (q + 1) none (some .tick) false [true]
          (buscaTicks (q + 1)) [])
        have h := busca_itera h (busca_maiorT2 0 none (some .tick) false
          (List.replicate (q + 1) true ++ [true]) (buscaTicks (q + 1)))
        have h := busca_itera h (busca_maiorF (q + 1) none (some .tick) false
          (List.replicate 0 true ++ (List.replicate (q + 1) true ++ [true])))
        have h := busca_itera h (busca_para none none false (List.replicate (q + 1) false ++
          (List.replicate 0 true ++ (List.replicate (q + 1) true ++ [true]))))
        refine ⟨_, ?_, h.trans ?_⟩
        · simp only [buscaSteps]; omega
        · show some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram _) =
            some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram
              (List.replicate (q + 1) false ++ List.replicate (q + 1 + 1) true))
          rw [List.replicate_zero, List.nil_append, ← List.replicate_succ']
      | succ e =>
        obtain ⟨t1, hc⟩ := busca_ciclo (q + 1) 0 (e + 1) none none false [] [] []
        simp only [Nat.zero_add, List.append_nil] at hc
        have h := busca_itera hv hc
        have h := busca_itera h (busca_sai_maior e none none t1 [] (buscaTicks (q + 1))
          (buscaTicks (q + 1)))
        have h := busca_itera h (busca_entra_maior q none none false [] (buscaTicks (q + 2))
          (List.replicate e ()))
        have h := busca_itera h (busca_maiorT1 (q + 2) none (some .tick) false [true]
          (buscaTicks (q + 1)) (List.replicate e ()))
        have h := busca_itera h (busca_maiorT2 e none (some .tick) false
          (List.replicate (q + 2) true ++ [true]) (buscaTicks (q + 1)))
        have h := busca_itera h (busca_maiorF (q + 1) none (some .tick) false
          (List.replicate e true ++ (List.replicate (q + 2) true ++ [true])))
        have h := busca_itera h (busca_para none none false (List.replicate (q + 1) false ++
          (List.replicate e true ++ (List.replicate (q + 2) true ++ [true]))))
        refine ⟨_, ?_, h.trans ?_⟩
        · simp only [buscaSteps]; omega
        · show some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram _) =
            some (CLRS.Chapter34.Turing.PolyBuilder.haltCfg buscaProgram
              (List.replicate (q + 1) false ++ List.replicate (e + 1 + (q + 1) + 1) true))
          rw [← List.replicate_succ', ← List.replicate_add,
            show e + (q + 2 + 1) = e + 1 + (q + 1) + 1 by omega]
    · -- p = 0: devolve (1, 1)
      obtain rfl : p = 0 := by omega
      rw [buscaAjusta_zero]
      cases b with
      | zero =>
        have h := busca_itera hv (busca_sai_igual none none false [] [] [])
        have h := busca_itera h (busca_entra_um none none false [] [] [])
        have h := busca_itera h (busca_um3 0 none none false [false, true] [])
        have h := busca_itera h (busca_um4 0 none none false [false, true])
        have h := busca_itera h (busca_para none none false [false, true])
        exact ⟨_, by simp only [buscaSteps]; omega, h⟩
      | succ e =>
        have h := busca_itera hv (busca_sai_maior e none none false [] [] [])
        have h := busca_itera h (busca_entra_um none none false [] [.tick] (List.replicate e ()))
        have h := busca_itera h (busca_um3 1 none none false [false, true] (List.replicate e ()))
        have h := busca_itera h (busca_um4 e none none false [false, true])
        have h := busca_itera h (busca_para none none false [false, true])
        exact ⟨_, by simp only [buscaSteps]; omega, h⟩

theorem busca_builderOutputs :
    CLRS.Chapter34.Turing.PolyBuilder.BuilderOutputs buscaProgram buscaLista buscaSteps := by
  intro x
  obtain ⟨n, hn, h⟩ := busca_execucao x
  exact ⟨⟨⟨n, h⟩, hn⟩⟩

noncomputable def busca_polyBound : CLRS.Chapter34.Turing.PolyBuilder.PolyBound buscaSteps where
  polynomial := 20 * Polynomial.X + 40
  bound x := by
    simp [buscaSteps, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X]

/-- A leitura sobre listas de símbolos, no contrato polinomial do Mathlib. -/
noncomputable def buscaLista_TM2 : Turing.TM2ComputableInPolyTime id id buscaLista :=
  CLRS.Chapter34.Turing.PolyBuilder.ComputableInPolyTime buscaProgram buscaLista buscaSteps
    (CLRS.Chapter34.Turing.PolyBuilder.Outputs.of_builder_run busca_builderOutputs)
    busca_polyBound

/-- ★ A leitura de `(p, b)` na fita da fórmula crua, no contrato polinomial. -/
noncomputable def buscaPar_TM2 :
    Turing.TM2ComputableInPolyTime codificaSoFormula entradaPHP buscaPar where
  tm := buscaLista_TM2.tm
  inputAlphabet := buscaLista_TM2.inputAlphabet
  outputAlphabet := buscaLista_TM2.outputAlphabet
  time := buscaLista_TM2.time
  outputsFun f := by
    simpa [entradaPHP, buscaPar, buscaLista] using
      buscaLista_TM2.outputsFun (codificaSoFormula f)

end Fronteira418

#print axioms Fronteira418.busca_clausulas_ini
#print axioms Fronteira418.busca_primeira
#print axioms Fronteira418.busca_na_fita_PHP
#print axioms Fronteira418.buscaPar_PHP
#print axioms Fronteira418.busca_varre
#print axioms Fronteira418.busca_ciclo
#print axioms Fronteira418.busca_execucao
#print axioms Fronteira418.buscaLista_TM2
#print axioms Fronteira418.buscaPar_TM2
