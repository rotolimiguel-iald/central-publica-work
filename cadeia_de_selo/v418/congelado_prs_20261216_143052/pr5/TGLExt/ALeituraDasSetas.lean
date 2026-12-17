import TGLExt.ODecisorExaustivo

/-!
# A leitura das setas (candidato, 15/12/2026)

O triângulo aberto é a cláusula de dois lados, e uma cláusula de dois lados é uma seta: se um
lado cai, o outro fica obrigado. Este módulo escreve a leitura que só segue setas, sem colar
cláusulas e sem deslocar índices, na forma exata em que a fita a executa
(`TGLExt.AMaquinaDasSetas`), e prova que ela devolve o sentido em todo triângulo aberto.

* `Cel`: o que está escrito no posto de cada letra: livre, firmado (`T`, `F`) ou tentado
  (`Tt`, `Ft`).
* `passoC`: a leitura de uma cláusula. Se já está cumprida ou tem dois lados livres, segue.
  Se sobra um só lado livre e nenhum cumprido, a seta obriga esse lado. Se não sobra lado
  nenhum, a face cai (`choque`).
* `passe`, `prop`: a fórmula inteira, repetida até nada mudar.
* `busca`: escolhe o primeiro posto livre, tenta `true`; se a face cai, desfaz e tenta `false`;
  se as duas caem, não há Nome.
* `★ a_leitura_das_setas_le_o_sentido`: se toda cláusula tem até dois lados,
  `leSetas f = decideSAT f`.

O que NÃO está aqui: nada sobre cláusulas de três lados. Com três lados uma cláusula pode
ficar com dois lados livres depois de tocada, e a leitura deixa de ser o sentido. `AFronteira`
segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ALeituraDasSetas

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo

/-! ## O posto de cada letra -/

/-- O que está no posto: livre, firmado ou tentado. -/
inductive Cel : Type
  | U | T | F | Tt | Ft
  deriving DecidableEq, Fintype

def valor : Cel → Option Bool
  | .U => none
  | .T => some true
  | .F => some false
  | .Tt => some true
  | .Ft => some false

/-- A tentativa com a polaridade `s`. -/
def tent : Bool → Cel
  | true => .Tt
  | false => .Ft

/-- Firmar: o tentado vira firmado. -/
def firma : Cel → Cel
  | .Tt => .T
  | .Ft => .F
  | .U => .U
  | .T => .T
  | .F => .F

/-- Desfazer: o tentado volta a livre. -/
def desfaz : Cel → Cel
  | .Tt => .U
  | .Ft => .U
  | .U => .U
  | .T => .T
  | .F => .F

/-- A varredura do fim de uma tentativa: desfaz (`true`) ou firma (`false`). -/
def varre : Bool → Cel → Cel
  | true, c => desfaz c
  | false, c => firma c

/-- O posto está livre. -/
def liv : Option Cel → Bool
  | some .U => true
  | _ => false

/-- O posto cumpre o literal de polaridade `s`. -/
def bat : Option Cel → Bool → Bool
  | some .T, true => true
  | some .Tt, true => true
  | some .F, false => true
  | some .Ft, false => true
  | _, _ => false

/-- O que a máquina devolve ao posto: no modo de obrigar (`m`), o livre vira tentado. -/
def nova (m s : Bool) (c : Cel) : Cel :=
  bif m && liv (some c) then tent s else c

/-- Aplica `g` à cabeça. -/
def aplica (g : Cel → Cel) : List Cel → List Cel
  | [] => []
  | c :: t => g c :: t

/-- Aplica `g` ao posto `i` (nada, se o posto não existe). -/
def troca (g : Cel → Cel) (i : ℕ) (A : List Cel) : List Cel :=
  A.take i ++ aplica g (A.drop i)

theorem troca_nil (g : Cel → Cel) (i : ℕ) : troca g i [] = [] := by
  simp [troca, aplica]

theorem troca_zero (g : Cel → Cel) (c : Cel) (t : List Cel) :
    troca g 0 (c :: t) = g c :: t := rfl

theorem troca_succ (g : Cel → Cel) (i : ℕ) (c : Cel) (t : List Cel) :
    troca g (i + 1) (c :: t) = c :: troca g i t := rfl

theorem troca_length (g : Cel → Cel) : ∀ (i : ℕ) (A : List Cel),
    (troca g i A).length = A.length
  | _, [] => by rw [troca_nil]
  | 0, c :: t => by rw [troca_zero]; rfl
  | i + 1, c :: t => by
      rw [troca_succ, List.length_cons, List.length_cons, troca_length g i t]

theorem troca_get (g : Cel → Cel) : ∀ (i : ℕ) (A : List Cel) (j : ℕ),
    (troca g i A)[j]? = if j = i then (A[i]?).map g else A[j]?
  | i, [], j => by
      rw [troca_nil]
      by_cases h : j = i <;> simp [h]
  | 0, c :: t, 0 => by rw [troca_zero]; simp
  | 0, c :: t, j + 1 => by rw [troca_zero]; simp
  | i + 1, c :: t, 0 => by rw [troca_succ]; simp
  | i + 1, c :: t, j + 1 => by
      rw [troca_succ]
      have ih := troca_get g i t j
      by_cases h : j = i
      · subst h
        simpa using ih
      · have h' : ¬ j + 1 = i + 1 := by omega
        rw [if_neg h] at ih
        rw [if_neg h']
        simpa using ih

theorem troca_id (g : Cel → Cel) (hg : ∀ c, g c = c) : ∀ (i : ℕ) (A : List Cel),
    troca g i A = A
  | _, [] => troca_nil g _
  | 0, c :: t => by rw [troca_zero, hg]
  | i + 1, c :: t => by rw [troca_succ, troca_id g hg i t]

theorem troca_map (g h : Cel → Cel) (hh : ∀ c, h (g c) = h c) : ∀ (i : ℕ) (A : List Cel),
    (troca g i A).map h = A.map h
  | _, [] => by rw [troca_nil]
  | 0, c :: t => by rw [troca_zero, List.map_cons, List.map_cons, hh]
  | i + 1, c :: t => by
      rw [troca_succ, List.map_cons, List.map_cons, troca_map g h hh i t]

/-! ## Quantos postos estão livres -/

def livres : List Cel → ℕ
  | [] => 0
  | c :: t => (bif liv (some c) then 1 else 0) + livres t

theorem livres_troca_le (m s : Bool) : ∀ (i : ℕ) (A : List Cel),
    livres (troca (nova m s) i A) ≤ livres A
  | _, [] => by rw [troca_nil]
  | 0, c :: t => by
      rw [troca_zero]
      cases m <;> cases s <;> cases c <;> simp [livres, nova, liv, tent]
  | i + 1, c :: t => by
      rw [troca_succ]
      have ih := livres_troca_le m s i t
      simp only [livres]
      omega

theorem livres_troca_lt (s : Bool) : ∀ (i : ℕ) (A : List Cel), liv A[i]? = true →
    livres (troca (nova true s) i A) < livres A
  | _, [], h => by simp [liv] at h
  | 0, c :: t, h => by
      rw [troca_zero]
      cases c <;> cases s <;> simp [livres, nova, liv, tent] at h ⊢
  | i + 1, c :: t, h => by
      rw [troca_succ]
      have h' : liv t[i]? = true := by simpa using h
      have ih := livres_troca_lt s i t h'
      simp only [livres]
      omega

theorem livres_map_firma : ∀ A : List Cel, livres (A.map firma) = livres A
  | [] => rfl
  | c :: t => by
      rw [List.map_cons]
      have ih := livres_map_firma t
      cases c <;> simp [livres, firma, liv, ih]

theorem livres_replicate : ∀ L : ℕ, livres (List.replicate L Cel.U) = L
  | 0 => rfl
  | L + 1 => by
      rw [List.replicate_succ]
      have ih := livres_replicate L
      simp [livres, liv, ih]
      omega

/-! ## A leitura de uma cláusula -/

/-- O que a máquina guarda de uma cláusula: cumprida, um lado livre, dois lados livres. -/
structure Sm : Type where
  c : Bool
  u1 : Bool
  u2 : Bool

def zero3 : Sm := ⟨false, false, false⟩

/-- A leitura de um literal: atualiza o resumo e, no modo de obrigar, o posto. -/
def passoL (m : Bool) (x : Sm × List Cel) (p : ℕ × Bool) : Sm × List Cel :=
  (⟨bat x.2[p.1]? p.2 || x.1.c, liv x.2[p.1]? || x.1.u1, (liv x.2[p.1]? && x.1.u1) || x.1.u2⟩,
    troca (nova m p.2) p.1 x.2)

/-- A leitura dos literais de uma cláusula, da esquerda para a direita. -/
def lits (m : Bool) (C : List (ℕ × Bool)) (x : Sm × List Cel) : Sm × List Cel :=
  C.foldl (passoL m) x

theorem lits_nil (m : Bool) (x : Sm × List Cel) : lits m [] x = x := rfl

theorem lits_cons (m : Bool) (p : ℕ × Bool) (C : List (ℕ × Bool)) (x : Sm × List Cel) :
    lits m (p :: C) x = lits m C (passoL m x p) := rfl

/-- O resumo de uma cláusula sobre postos que não mudam. -/
def soma (A : List Cel) (s : Sm) (C : List (ℕ × Bool)) : Sm :=
  C.foldl (fun s p => ⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1,
    (liv A[p.1]? && s.u1) || s.u2⟩) s

theorem nova_false (s : Bool) (c : Cel) : nova false s c = c := rfl

theorem lits_false : ∀ (C : List (ℕ × Bool)) (s : Sm) (A : List Cel),
    lits false C (s, A) = (soma A s C, A)
  | [], _, _ => rfl
  | p :: C, s, A => by
      rw [lits_cons]
      have e : passoL false (s, A) p =
          (⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1, (liv A[p.1]? && s.u1) || s.u2⟩, A) := by
        unfold passoL
        rw [troca_id _ (nova_false p.2)]
      rw [e, lits_false C]
      rfl

theorem soma_c : ∀ (C : List (ℕ × Bool)) (A : List Cel) (s : Sm),
    (soma A s C).c = (C.any (fun p => bat A[p.1]? p.2) || s.c)
  | [], _, _ => by simp [soma]
  | p :: C, A, s => by
      have ih := soma_c C A ⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1,
        (liv A[p.1]? && s.u1) || s.u2⟩
      have e : soma A s (p :: C) = soma A ⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1,
        (liv A[p.1]? && s.u1) || s.u2⟩ C := rfl
      rw [e, ih, List.any_cons]
      cases bat A[p.1]? p.2 <;> cases s.c <;> simp

theorem soma_u1 : ∀ (C : List (ℕ × Bool)) (A : List Cel) (s : Sm),
    (soma A s C).u1 = (C.any (fun p => liv A[p.1]?) || s.u1)
  | [], _, _ => by simp [soma]
  | p :: C, A, s => by
      have ih := soma_u1 C A ⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1,
        (liv A[p.1]? && s.u1) || s.u2⟩
      have e : soma A s (p :: C) = soma A ⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1,
        (liv A[p.1]? && s.u1) || s.u2⟩ C := rfl
      rw [e, ih, List.any_cons]
      cases liv A[p.1]? <;> cases s.u1 <;> simp

/-- O resultado de uma leitura: segue (com os postos e o sinal de mudança) ou a face cai. -/
inductive Res : Type
  | segue (A : List Cel) (ch : Bool)
  | choque (A : List Cel)

def Res.lista : Res → List Cel
  | .segue A _ => A
  | .choque A => A

/-- A leitura de uma cláusula. -/
def passoC (C : List (ℕ × Bool)) (A : List Cel) (ch : Bool) : Res :=
  bif (soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2) then .segue A ch
  else bif (soma A zero3 C).u1 then .segue (lits true C (zero3, A)).2 true
  else .choque A

/-- Um passe sobre a fórmula inteira. -/
def passe : List (List (ℕ × Bool)) → List Cel → Bool → Res
  | [], A, ch => .segue A ch
  | C :: f, A, ch =>
    match passoC C A ch with
    | .segue B ch' => passe f B ch'
    | .choque B => .choque B

/-- Passes repetidos até nada mudar (com combustível `n`). -/
def prop : ℕ → List (List (ℕ × Bool)) → List Cel → Res
  | 0, _, A => .choque A
  | n + 1, f, A =>
    match passe f A false with
    | .segue B true => prop n f B
    | .segue B false => .segue B false
    | .choque B => .choque B

/-- Marca o primeiro posto livre com `t`. -/
def marca (t : Cel) : List Cel → Option (List Cel)
  | [] => none
  | .U :: A => some (t :: A)
  | .T :: A => (marca t A).map (Cel.T :: ·)
  | .F :: A => (marca t A).map (Cel.F :: ·)
  | .Tt :: A => (marca t A).map (Cel.Tt :: ·)
  | .Ft :: A => (marca t A).map (Cel.Ft :: ·)

/-- A busca: a cada posto livre, tenta `true`; se a face cai, desfaz e tenta `false`. -/
def busca : ℕ → List (List (ℕ × Bool)) → List Cel → Bool
  | 0, _, _ => true
  | m + 1, f, A =>
    match marca .Tt A with
    | none => true
    | some A1 =>
      match prop (livres A1 + 1) f A1 with
      | .segue B _ => busca m f (B.map firma)
      | .choque B =>
        match marca .Ft (B.map desfaz) with
        | none => true
        | some A2 =>
          match prop (livres A2 + 1) f A2 with
          | .segue B' _ => busca m f (B'.map firma)
          | .choque _ => false

/-- A leitura das setas com `L` postos. -/
def leSetasEm (L : ℕ) (f : List (List (ℕ × Bool))) : Bool :=
  match prop (L + 1) f (List.replicate L Cel.U) with
  | .segue B _ => busca (L + 1) f (B.map firma)
  | .choque _ => false

/-- A leitura das setas: um posto por símbolo da fita. -/
def leSetas (f : List (List (ℕ × Bool))) : Bool :=
  leSetasEm (codificaSoFormula f).length f

/-! ## Comprimento, desfazer e postos livres ao longo da leitura -/

theorem lits_length (m : Bool) : ∀ (C : List (ℕ × Bool)) (x : Sm × List Cel),
    (lits m C x).2.length = x.2.length
  | [], _ => rfl
  | p :: C, x => by
      rw [lits_cons, lits_length m C]
      exact troca_length _ _ _

theorem desfaz_nova (m s : Bool) (c : Cel) : desfaz (nova m s c) = desfaz c := by
  cases m <;> cases s <;> cases c <;> rfl

theorem lits_desfaz (m : Bool) : ∀ (C : List (ℕ × Bool)) (x : Sm × List Cel),
    (lits m C x).2.map desfaz = x.2.map desfaz
  | [], _ => rfl
  | p :: C, x => by
      rw [lits_cons, lits_desfaz m C]
      exact troca_map _ _ (desfaz_nova m p.2) _ _

theorem lits_livres_le (m : Bool) : ∀ (C : List (ℕ × Bool)) (x : Sm × List Cel),
    livres (lits m C x).2 ≤ livres x.2
  | [], _ => Nat.le_refl _
  | p :: C, x => by
      rw [lits_cons]
      exact Nat.le_trans (lits_livres_le m C _) (livres_troca_le m p.2 p.1 x.2)

theorem liv_iff (o : Option Cel) : liv o = true ↔ o = some Cel.U := by
  rcases o with _ | c
  · simp [liv]
  · cases c <;> simp [liv]

theorem liv_troca (m s : Bool) (i : ℕ) (A : List Cel) (j : ℕ)
    (h : liv A[j]? = true) (hji : j ≠ i) : liv (troca (nova m s) i A)[j]? = true := by
  rw [troca_get, if_neg hji]
  exact h

theorem lits_livres_lt : ∀ (C : List (ℕ × Bool)) (x : Sm × List Cel),
    (∃ p ∈ C, liv x.2[p.1]? = true) → livres (lits true C x).2 < livres x.2
  | [], _, h => by
      obtain ⟨p, hp, _⟩ := h
      cases hp
  | q :: C, x, h => by
      rw [lits_cons]
      by_cases hq : liv x.2[q.1]? = true
      · exact Nat.lt_of_le_of_lt (lits_livres_le true C _) (livres_troca_lt q.2 q.1 x.2 hq)
      · obtain ⟨p, hp, hl⟩ := h
        rcases List.mem_cons.mp hp with hpq | hp'
        · rw [hpq] at hl
          exact absurd hl hq
        · have hne : p.1 ≠ q.1 := by
            intro e
            rw [e] at hl
            exact hq hl
          have h2 : liv (passoL true x q).2[p.1]? = true := liv_troca true q.2 q.1 x.2 p.1 hl hne
          exact Nat.lt_of_lt_of_le (lits_livres_lt C _ ⟨p, hp', h2⟩)
            (livres_troca_le true q.2 q.1 x.2)

/-- As três saídas da leitura de uma cláusula. -/
theorem passoC_casos (C : List (ℕ × Bool)) (A : List Cel) (ch : Bool) :
    (((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = true ∧
        passoC C A ch = .segue A ch) ∨
      (((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = false ∧
        (soma A zero3 C).u1 = true ∧
        passoC C A ch = .segue (lits true C (zero3, A)).2 true) ∨
      (((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = false ∧
        (soma A zero3 C).u1 = false ∧ passoC C A ch = .choque A) := by
  unfold passoC
  cases h1 : ((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2))
  · cases h2 : (soma A zero3 C).u1
    · exact Or.inr (Or.inr ⟨rfl, rfl, rfl⟩)
    · exact Or.inr (Or.inl ⟨rfl, rfl, rfl⟩)
  · exact Or.inl ⟨rfl, rfl⟩

theorem passoC_lista (C : List (ℕ × Bool)) (A : List Cel) (ch : Bool) :
    (passoC C A ch).lista.length = A.length ∧
      (passoC C A ch).lista.map desfaz = A.map desfaz ∧
      livres (passoC C A ch).lista ≤ livres A := by
  rcases passoC_casos C A ch with ⟨_, h⟩ | ⟨_, _, h⟩ | ⟨_, _, h⟩
  · rw [h]
    exact ⟨rfl, rfl, Nat.le_refl _⟩
  · rw [h]
    exact ⟨lits_length true C _, lits_desfaz true C _, lits_livres_le true C _⟩
  · rw [h]
    exact ⟨rfl, rfl, Nat.le_refl _⟩

theorem passe_lista : ∀ (f : List (List (ℕ × Bool))) (A : List Cel) (ch : Bool),
    (passe f A ch).lista.length = A.length ∧
      (passe f A ch).lista.map desfaz = A.map desfaz ∧
      livres (passe f A ch).lista ≤ livres A
  | [], A, ch => ⟨rfl, rfl, Nat.le_refl _⟩
  | C :: f, A, ch => by
      have h0 := passoC_lista C A ch
      cases h : passoC C A ch with
      | segue B ch' =>
        have e : passe (C :: f) A ch = passe f B ch' := by simp only [passe, h]
        rw [h] at h0
        have ih := passe_lista f B ch'
        rw [e]
        exact ⟨ih.1.trans h0.1, ih.2.1.trans h0.2.1, Nat.le_trans ih.2.2 h0.2.2⟩
      | choque B =>
        have e : passe (C :: f) A ch = .choque B := by simp only [passe, h]
        rw [h] at h0
        rw [e]
        exact h0

/-- Quem sai de um passe com o sinal de mudança aceso, sem tê-lo recebido aceso, perdeu um
posto livre. -/
theorem passe_muda : ∀ (f : List (List (ℕ × Bool))) (A : List Cel) (ch : Bool) (B : List Cel),
    passe f A ch = .segue B true → ch = true ∨ livres B < livres A
  | [], A, ch, B, h => by
      have e : passe [] A ch = .segue A ch := rfl
      rw [e] at h
      injection h with _ h2
      exact Or.inl h2
  | C :: f, A, ch, B, h => by
      rcases passoC_casos C A ch with ⟨_, hc⟩ | ⟨_, hu, hc⟩ | ⟨_, _, hc⟩
      · have e : passe (C :: f) A ch = passe f A ch := by simp only [passe, hc]
        rw [e] at h
        exact passe_muda f A ch B h
      · have e : passe (C :: f) A ch = passe f (lits true C (zero3, A)).2 true := by
          simp only [passe, hc]
        rw [e] at h
        right
        have h1 := (passe_lista f (lits true C (zero3, A)).2 true).2.2
        rw [h] at h1
        have hex : ∃ p ∈ C, liv A[p.1]? = true := by
          rw [soma_u1] at hu
          have hu' : C.any (fun p => liv A[p.1]?) = true := by simpa [zero3] using hu
          obtain ⟨p, hp, hl⟩ := List.any_eq_true.mp hu'
          exact ⟨p, hp, hl⟩
        have h2 := lits_livres_lt C (zero3, A) hex
        exact Nat.lt_of_le_of_lt h1 h2
      · have e : passe (C :: f) A ch = .choque A := by simp only [passe, hc]
        rw [e] at h
        cases h

theorem prop_lista : ∀ (n : ℕ) (f : List (List (ℕ × Bool))) (A : List Cel),
    (prop n f A).lista.length = A.length ∧
      (prop n f A).lista.map desfaz = A.map desfaz ∧
      livres (prop n f A).lista ≤ livres A
  | 0, _, A => ⟨rfl, rfl, Nat.le_refl _⟩
  | n + 1, f, A => by
      have h0 := passe_lista f A false
      cases h : passe f A false with
      | segue B ch' =>
        rw [h] at h0
        cases ch' with
        | true =>
          have e : prop (n + 1) f A = prop n f B := by simp only [prop, h]
          have ih := prop_lista n f B
          rw [e]
          exact ⟨ih.1.trans h0.1, ih.2.1.trans h0.2.1, Nat.le_trans ih.2.2 h0.2.2⟩
        | false =>
          have e : prop (n + 1) f A = .segue B false := by simp only [prop, h]
          rw [e]
          exact h0
      | choque B =>
        rw [h] at h0
        have e : prop (n + 1) f A = .choque B := by simp only [prop, h]
        rw [e]
        exact h0

/-! ## A leitura contra uma atribuição -/

/-- A atribuição `bs` concorda com tudo o que já está escrito nos postos. -/
def ext (bs : List Bool) (A : List Cel) : Prop :=
  bs.length = A.length ∧ ∀ (i : ℕ) (c : Cel) (b : Bool), A[i]? = some c → valor c = some b →
    bs[i]? = some b

theorem bat_ext (bs : List Bool) (A : List Cel) (h : ext bs A) (i : ℕ) (s : Bool)
    (hb : bat A[i]? s = true) : bs[i]? = some s := by
  rcases ho : A[i]? with _ | c
  · rw [ho] at hb
    cases s <;> simp [bat] at hb
  · rw [ho] at hb
    cases c <;> cases s <;> first
      | (simp [bat] at hb; done)
      | exact h.2 i _ _ ho rfl

theorem nao_bate_ext (bs : List Bool) (A : List Cel) (h : ext bs A) (i : ℕ) (s : Bool)
    (hl : liv A[i]? = false) (hb : bat A[i]? s = false) : (bs[i]? == some s) = false := by
  rcases ho : A[i]? with _ | c
  · have hi : A.length ≤ i := List.getElem?_eq_none_iff.mp ho
    have hn : bs[i]? = none := List.getElem?_eq_none_iff.mpr (by rw [h.1]; exact hi)
    rw [hn]
    rfl
  · rw [ho] at hl hb
    cases c <;> cases s <;> first
      | (simp [liv] at hl; done)
      | (simp [bat] at hb; done)
      | (rw [h.2 i _ _ ho rfl]; rfl)

theorem ext_troca (bs : List Bool) (A : List Cel) (h : ext bs A) (g : Cel → Cel) (i : ℕ)
    (hg : ∀ c b, A[i]? = some c → valor (g c) = some b → bs[i]? = some b) :
    ext bs (troca g i A) := by
  refine ⟨by rw [troca_length]; exact h.1, ?_⟩
  intro j c b hj hv
  rw [troca_get] at hj
  by_cases hji : j = i
  · rw [if_pos hji] at hj
    rcases ho : A[i]? with _ | c0
    · rw [ho] at hj
      cases hj
    · rw [ho] at hj
      have hc : g c0 = c := by simpa using hj
      rw [hji]
      exact hg c0 b ho (by rw [hc]; exact hv)
  · rw [if_neg hji] at hj
    exact h.2 j c b hj hv

theorem ext_nova (bs : List Bool) (A : List Cel) (h : ext bs A) (m s : Bool) (i : ℕ)
    (hs : liv A[i]? = true → bs[i]? = some s) : ext bs (troca (nova m s) i A) := by
  refine ext_troca bs A h _ i ?_
  intro c b ho hv
  cases m
  · exact h.2 i c b ho hv
  · cases c
    · have h1 := hs (by rw [ho]; rfl)
      cases s
      · have hb : b = false := by
          have : valor (nova true false Cel.U) = some false := rfl
          rw [this] at hv
          exact (Option.some.inj hv).symm
        rw [hb]
        exact h1
      · have hb : b = true := by
          have : valor (nova true true Cel.U) = some true := rfl
          rw [this] at hv
          exact (Option.some.inj hv).symm
        rw [hb]
        exact h1
    all_goals exact h.2 i _ b ho hv

theorem liv_de_troca (m s : Bool) (i : ℕ) (A : List Cel) (j : ℕ)
    (h : liv (troca (nova m s) i A)[j]? = true) : liv A[j]? = true := by
  rw [troca_get] at h
  by_cases hji : j = i
  · rw [if_pos hji] at h
    rw [hji]
    rcases ho : A[i]? with _ | c
    · rw [ho] at h
      simp [liv] at h
    · rw [ho] at h
      cases m <;> cases s <;> cases c <;> simp [liv, nova, tent] at h ⊢
  · rw [if_neg hji] at h
    exact h

/-- Obrigar é seguro quando todo lado livre da cláusula é verdadeiro na atribuição. -/
theorem lits_ext (bs : List Bool) : ∀ (C : List (ℕ × Bool)) (x : Sm × List Cel),
    ext bs x.2 → (∀ p ∈ C, liv x.2[p.1]? = true → bs[p.1]? = some p.2) →
    ext bs (lits true C x).2
  | [], _, h, _ => h
  | q :: C, x, h, hv => by
      rw [lits_cons]
      refine lits_ext bs C _ (ext_nova bs x.2 h true q.2 q.1 (hv q List.mem_cons_self)) ?_
      intro p hp hl
      exact hv p (List.mem_cons_of_mem _ hp) (liv_de_troca true q.2 q.1 x.2 p.1 hl)

/-- Com até dois lados: se nenhum lado cumpre, um está livre e não há dois livres, o lado
livre é verdadeiro em toda atribuição que cumpre a cláusula. -/
theorem o_lado_que_sobra (bs : List Bool) (A : List Cel) (h : ext bs A)
    (C : List (ℕ × Bool)) (hw : C.length ≤ 2)
    (hs : C.any (fun p => (bs[p.1]? == some p.2)) = true)
    (h1 : ((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = false) :
    ∀ p ∈ C, liv A[p.1]? = true → bs[p.1]? = some p.2 := by
  match C, hw, hs, h1 with
  | [], _, hs, _ => simp at hs
  | [p], _, hs, _ =>
    intro q hq _
    have e : q = p := by simpa using hq
    rw [e]
    simpa using hs
  | [p, q], _, hs, h1 =>
    have e : soma A zero3 [p, q] =
        ⟨bat A[q.1]? q.2 || (bat A[p.1]? p.2 || false), liv A[q.1]? || (liv A[p.1]? || false),
          (liv A[q.1]? && (liv A[p.1]? || false)) || ((liv A[p.1]? && false) || false)⟩ := rfl
    rw [e] at h1
    have hs' : (bs[p.1]? == some p.2) = true ∨ (bs[q.1]? == some q.2) = true := by
      simpa using hs
    intro r hr hl
    have hr' : r = p ∨ r = q := by simpa using hr
    cases hbp : bat A[p.1]? p.2 <;> cases hbq : bat A[q.1]? q.2 <;>
      cases hlp : liv A[p.1]? <;> cases hlq : liv A[q.1]? <;>
      rw [hbp, hbq, hlp, hlq] at h1 <;> first
        | (exact absurd h1 (by decide))
        | skip
    · rcases hr' with e | e <;> rw [e] at hl <;> simp [hlp, hlq] at hl
    · have hp0 := nao_bate_ext bs A h p.1 p.2 hlp hbp
      rcases hr' with e | e
      · rw [e] at hl
        simp [hlp] at hl
      · rw [e]
        rcases hs' with h2 | h2
        · rw [hp0] at h2
          cases h2
        · simpa using h2
    · have hq0 := nao_bate_ext bs A h q.1 q.2 hlq hbq
      rcases hr' with e | e
      · rw [e]
        rcases hs' with h2 | h2
        · simpa using h2
        · rw [hq0] at h2
          cases h2
      · rw [e] at hl
        simp [hlq] at hl
  | _ :: _ :: _ :: _, hw, _, _ => simp at hw

/-- A leitura de uma cláusula de até dois lados não perde nenhuma atribuição que a cumpre. -/
theorem passoC_ext (bs : List Bool) (A : List Cel) (h : ext bs A) (C : List (ℕ × Bool))
    (hw : C.length ≤ 2) (hs : C.any (fun p => (bs[p.1]? == some p.2)) = true) (ch : Bool) :
    (∀ B ch', passoC C A ch = .segue B ch' → ext bs B) ∧ ∀ B, passoC C A ch ≠ .choque B := by
  rcases passoC_casos C A ch with ⟨_, hc⟩ | ⟨h1, _, hc⟩ | ⟨h1, hu, hc⟩
  · rw [hc]
    refine ⟨?_, fun B hB => by cases hB⟩
    intro B ch' e
    injection e with e1 _
    rw [← e1]
    exact h
  · rw [hc]
    refine ⟨?_, fun B hB => by cases hB⟩
    intro B ch' e
    injection e with e1 _
    rw [← e1]
    exact lits_ext bs C (zero3, A) h (o_lado_que_sobra bs A h C hw hs h1)
  · exfalso
    have hc0 : (soma A zero3 C).c = false := by
      cases hcc : (soma A zero3 C).c
      · rfl
      · rw [hcc] at h1
        cases h1
    rw [soma_c] at hc0
    rw [soma_u1] at hu
    have hb : C.any (fun p => bat A[p.1]? p.2) = false := by simpa [zero3] using hc0
    have hl : C.any (fun p => liv A[p.1]?) = false := by simpa [zero3] using hu
    obtain ⟨p, hp, hpv⟩ := List.any_eq_true.mp hs
    have hbp : bat A[p.1]? p.2 = false := by
      cases hx : bat A[p.1]? p.2
      · rfl
      · have : C.any (fun p => bat A[p.1]? p.2) = true := List.any_eq_true.mpr ⟨p, hp, hx⟩
        rw [hb] at this
        cases this
    have hlp : liv A[p.1]? = false := by
      cases hx : liv A[p.1]?
      · rfl
      · have : C.any (fun p => liv A[p.1]?) = true := List.any_eq_true.mpr ⟨p, hp, hx⟩
        rw [hl] at this
        cases this
    have := nao_bate_ext bs A h p.1 p.2 hlp hbp
    rw [this] at hpv
    cases hpv

theorem passe_ext (bs : List Bool) : ∀ (f : List (List (ℕ × Bool))) (A : List Cel) (ch : Bool),
    (∀ C ∈ f, C.length ≤ 2) → ext bs A → verificaNaFita f bs = true →
    (∀ B ch', passe f A ch = .segue B ch' → ext bs B) ∧ ∀ B, passe f A ch ≠ .choque B
  | [], A, ch, _, h, _ => by
      refine ⟨?_, fun B hB => by cases hB⟩
      intro B ch' e
      have e0 : passe [] A ch = .segue A ch := rfl
      rw [e0] at e
      injection e with e1 _
      rw [← e1]
      exact h
  | C :: f, A, ch, hw, h, hv => by
      have hv' : (C.any (fun p => (bs[p.1]? == some p.2)) && verificaNaFita f bs) = true := hv
      rw [Bool.and_eq_true] at hv'
      have h0 := passoC_ext bs A h C (hw C List.mem_cons_self) hv'.1 ch
      cases hc : passoC C A ch with
      | segue B0 ch0 =>
        have e : passe (C :: f) A ch = passe f B0 ch0 := by simp only [passe, hc]
        rw [e]
        exact passe_ext bs f B0 ch0 (fun D hD => hw D (List.mem_cons_of_mem _ hD))
          (h0.1 B0 ch0 hc) hv'.2
      | choque B0 => exact absurd hc (h0.2 B0)

theorem prop_ext (bs : List Bool) (f : List (List (ℕ × Bool))) (hw : ∀ C ∈ f, C.length ≤ 2)
    (hv : verificaNaFita f bs = true) : ∀ (n : ℕ) (A : List Cel), ext bs A →
    (∀ B ch', prop n f A = .segue B ch' → ext bs B) ∧
      (livres A < n → ∀ B, prop n f A ≠ .choque B)
  | 0, A, _ => by
      refine ⟨?_, fun hl => absurd hl (Nat.not_lt_zero _)⟩
      intro B ch' e
      cases e
  | n + 1, A, h => by
      have h0 := passe_ext bs f A false hw h hv
      cases hp : passe f A false with
      | segue B0 ch0 =>
        cases ch0 with
        | true =>
          have e : prop (n + 1) f A = prop n f B0 := by simp only [prop, hp]
          rw [e]
          have ih := prop_ext bs f hw hv n B0 (h0.1 B0 true hp)
          refine ⟨ih.1, fun hl => ih.2 ?_⟩
          rcases passe_muda f A false B0 hp with h1 | h1
          · cases h1
          · omega
        | false =>
          have e : prop (n + 1) f A = .segue B0 false := by simp only [prop, hp]
          rw [e]
          refine ⟨?_, fun _ B hB => by cases hB⟩
          intro B ch' e2
          injection e2 with e1 _
          rw [← e1]
          exact h0.1 B0 false hp
      | choque B0 => exact absurd hp (h0.2 B0)

/-! ## O ponto fixo -/

/-- Nada mais a obrigar: toda cláusula está cumprida ou tem dois lados livres. -/
def fixo (f : List (List (ℕ × Bool))) (A : List Cel) : Prop :=
  ∀ C ∈ f, ((soma A zero3 C).c || ((soma A zero3 C).u1 && (soma A zero3 C).u2)) = true

theorem passe_aceso : ∀ (f : List (List (ℕ × Bool))) (A : List Cel) (B : List Cel) (ch' : Bool),
    passe f A true = .segue B ch' → ch' = true
  | [], A, B, ch', h => by
      have e : passe [] A true = .segue A true := rfl
      rw [e] at h
      injection h with _ h2
      exact h2.symm
  | C :: f, A, B, ch', h => by
      rcases passoC_casos C A true with ⟨_, hc⟩ | ⟨_, _, hc⟩ | ⟨_, _, hc⟩
      · have e : passe (C :: f) A true = passe f A true := by simp only [passe, hc]
        rw [e] at h
        exact passe_aceso f A B ch' h
      · have e : passe (C :: f) A true = passe f (lits true C (zero3, A)).2 true := by
          simp only [passe, hc]
        rw [e] at h
        exact passe_aceso f _ B ch' h
      · have e : passe (C :: f) A true = .choque A := by simp only [passe, hc]
        rw [e] at h
        cases h

theorem passe_fixo : ∀ (f : List (List (ℕ × Bool))) (A : List Cel) (ch : Bool) (B : List Cel),
    passe f A ch = .segue B false → B = A ∧ fixo f A
  | [], A, ch, B, h => by
      have e : passe [] A ch = .segue A ch := rfl
      rw [e] at h
      injection h with h1 _
      exact ⟨h1.symm, fun C hC => by cases hC⟩
  | C :: f, A, ch, B, h => by
      rcases passoC_casos C A ch with ⟨h1, hc⟩ | ⟨_, _, hc⟩ | ⟨_, _, hc⟩
      · have e : passe (C :: f) A ch = passe f A ch := by simp only [passe, hc]
        rw [e] at h
        have ih := passe_fixo f A ch B h
        refine ⟨ih.1, ?_⟩
        intro D hD
        rcases List.mem_cons.mp hD with e1 | hD'
        · rw [e1]
          exact h1
        · exact ih.2 D hD'
      · have e : passe (C :: f) A ch = passe f (lits true C (zero3, A)).2 true := by
          simp only [passe, hc]
        rw [e] at h
        have := passe_aceso f _ B false h
        cases this
      · have e : passe (C :: f) A ch = .choque A := by simp only [passe, hc]
        rw [e] at h
        cases h

theorem prop_fixo : ∀ (n : ℕ) (f : List (List (ℕ × Bool))) (A B : List Cel) (ch' : Bool),
    prop n f A = .segue B ch' → fixo f B
  | 0, _, _, _, _, h => by cases h
  | n + 1, f, A, B, ch', h => by
      cases hp : passe f A false with
      | segue B0 ch0 =>
        cases ch0 with
        | true =>
          have e : prop (n + 1) f A = prop n f B0 := by simp only [prop, hp]
          rw [e] at h
          exact prop_fixo n f B0 B ch' h
        | false =>
          have e : prop (n + 1) f A = .segue B0 false := by simp only [prop, hp]
          rw [e] at h
          injection h with h1 _
          have h2 := passe_fixo f A false B0 hp
          rw [← h1, h2.1]
          exact h2.2
      | choque B0 =>
        have e : prop (n + 1) f A = .choque B0 := by simp only [prop, hp]
        rw [e] at h
        cases h

theorem bat_firma (o : Option Cel) (s : Bool) : bat (o.map firma) s = bat o s := by
  rcases o with _ | c
  · rfl
  · cases c <;> cases s <;> rfl

theorem liv_firma (o : Option Cel) : liv (o.map firma) = liv o := by
  rcases o with _ | c
  · rfl
  · cases c <;> rfl

theorem soma_firma (A : List Cel) : ∀ (C : List (ℕ × Bool)) (s : Sm),
    soma (A.map firma) s C = soma A s C
  | [], _ => rfl
  | p :: C, s => by
      have e1 : soma (A.map firma) s (p :: C) = soma (A.map firma)
          ⟨bat (A.map firma)[p.1]? p.2 || s.c, liv (A.map firma)[p.1]? || s.u1,
            (liv (A.map firma)[p.1]? && s.u1) || s.u2⟩ C := rfl
      have e2 : soma A s (p :: C) = soma A ⟨bat A[p.1]? p.2 || s.c, liv A[p.1]? || s.u1,
        (liv A[p.1]? && s.u1) || s.u2⟩ C := rfl
      rw [e1, e2, soma_firma A C, List.getElem?_map, bat_firma, liv_firma]

theorem fixo_firma (f : List (List (ℕ × Bool))) (A : List Cel) (h : fixo f A) :
    fixo f (A.map firma) := by
  intro C hC
  rw [soma_firma]
  exact h C hC

/-! ## A fusão: quem cumpre a fórmula pode adotar o que já está escrito num ponto fixo -/

/-- A atribuição que segue os postos escritos e, nos livres, segue `bs`. -/
def funde : List Cel → List Bool → List Bool
  | c :: A, b :: bs => (valor c).getD b :: funde A bs
  | _, _ => []

theorem funde_length : ∀ (A : List Cel) (bs : List Bool), bs.length = A.length →
    (funde A bs).length = A.length
  | [], [], _ => rfl
  | [], _ :: _, h => by simp at h
  | _ :: _, [], h => by simp at h
  | c :: A, b :: bs, h => by
      have h' : bs.length = A.length := by simpa using h
      simp [funde, funde_length A bs h']

theorem funde_get : ∀ (A : List Cel) (bs : List Bool) (i : ℕ) (c : Cel) (b : Bool),
    A[i]? = some c → bs[i]? = some b → (funde A bs)[i]? = some ((valor c).getD b)
  | [], _, _, _, _, h, _ => by simp at h
  | _ :: _, [], _, _, _, _, h => by simp at h
  | c0 :: A, b0 :: bs, 0, c, b, h1, h2 => by
      have e1 : c0 = c := by simpa using h1
      have e2 : b0 = b := by simpa using h2
      simp [funde, e1, e2]
  | c0 :: A, b0 :: bs, i + 1, c, b, h1, h2 => by
      have h1' : A[i]? = some c := by simpa using h1
      have h2' : bs[i]? = some b := by simpa using h2
      have ih := funde_get A bs i c b h1' h2'
      simpa [funde] using ih

theorem tem_bit (bs : List Bool) (A : List Cel) (hl : bs.length = A.length) (i : ℕ) (c : Cel)
    (h : A[i]? = some c) : ∃ b, bs[i]? = some b := by
  have hi : i < A.length := by
    by_contra hn
    have : A[i]? = none := List.getElem?_eq_none_iff.mpr (by omega)
    rw [this] at h
    cases h
  exact ⟨bs[i]'(by omega), List.getElem?_eq_getElem (by omega)⟩

theorem funde_ext (A : List Cel) (bs : List Bool) (hl : bs.length = A.length) :
    ext (funde A bs) A := by
  refine ⟨funde_length A bs hl, ?_⟩
  intro i c b hc hv
  obtain ⟨b0, hb0⟩ := tem_bit bs A hl i c hc
  rw [funde_get A bs i c b0 hc hb0, hv]
  rfl

/-- Num ponto fixo de cláusulas de até dois lados, a fusão ainda cumpre a fórmula. -/
theorem funde_cumpre (f : List (List (ℕ × Bool))) (hw : ∀ C ∈ f, C.length ≤ 2)
    (A : List Cel) (hf : fixo f A) (bs : List Bool) (hl : bs.length = A.length)
    (hv : verificaNaFita f bs = true) : verificaNaFita f (funde A bs) = true := by
  unfold verificaNaFita at hv ⊢
  rw [List.all_eq_true] at hv ⊢
  intro C hC
  have hC1 := hf C hC
  have hC2 : C.any (fun p => (bs[p.1]? == some p.2)) = true := hv C hC
  have hC3 := hw C hC
  have hex := funde_ext A bs hl
  show C.any (fun p => ((funde A bs)[p.1]? == some p.2)) = true
  cases hcc : (soma A zero3 C).c with
  | true =>
    rw [soma_c] at hcc
    have hb : C.any (fun p => bat A[p.1]? p.2) = true := by simpa [zero3] using hcc
    obtain ⟨p, hp, hpb⟩ := List.any_eq_true.mp hb
    exact List.any_eq_true.mpr ⟨p, hp, by rw [bat_ext _ A hex p.1 p.2 hpb]; simp⟩
  | false =>
    rw [hcc, Bool.false_or] at hC1
    match C, hC3, hC2, hC1 with
    | [], _, h2, _ => simp at h2
    | [p], _, _, h1 =>
      have e : soma A zero3 [p] =
          ⟨bat A[p.1]? p.2 || false, liv A[p.1]? || false, (liv A[p.1]? && false) || false⟩ := rfl
      rw [e] at h1
      simp at h1
    | [p, q], _, h2, h1 =>
      have e : soma A zero3 [p, q] =
          ⟨bat A[q.1]? q.2 || (bat A[p.1]? p.2 || false), liv A[q.1]? || (liv A[p.1]? || false),
            (liv A[q.1]? && (liv A[p.1]? || false)) || ((liv A[p.1]? && false) || false)⟩ := rfl
      rw [e] at h1
      have h1' : liv A[q.1]? = true ∧ liv A[p.1]? = true := by
        have h1s := h1
        simp at h1s
        exact h1s.2
      have hp := (liv_iff _).mp h1'.2
      have hq := (liv_iff _).mp h1'.1
      have h2' : (bs[p.1]? == some p.2) = true ∨ (bs[q.1]? == some q.2) = true := by
        simpa using h2
      rcases h2' with h3 | h3
      · have h4 : bs[p.1]? = some p.2 := by simpa using h3
        have h5 := funde_get A bs p.1 Cel.U p.2 hp h4
        exact List.any_eq_true.mpr ⟨p, by simp, by rw [h5]; simp [valor]⟩
      · have h4 : bs[q.1]? = some q.2 := by simpa using h3
        have h5 := funde_get A bs q.1 Cel.U q.2 hq h4
        exact List.any_eq_true.mpr ⟨q, by simp, by rw [h5]; simp [valor]⟩
    | _ :: _ :: _ :: _, h3, _, _ => simp at h3

/-- Ponto fixo sem posto livre: os postos escritos cumprem a fórmula. -/
theorem sem_livre_cumpre (f : List (List (ℕ × Bool))) (A : List Cel) (hf : fixo f A)
    (hn : ∀ i : ℕ, liv A[i]? = false) : satisfazivel f := by
  refine ⟨funde A (List.replicate A.length false), ?_⟩
  have hex := funde_ext A (List.replicate A.length false) (List.length_replicate ..)
  unfold verificaNaFita
  rw [List.all_eq_true]
  intro C hC
  have h1 := hf C hC
  have hu : (soma A zero3 C).u1 = false := by
    rw [soma_u1]
    have : C.any (fun p => liv A[p.1]?) = false := by
      rw [List.any_eq_false]
      intro p _
      rw [hn]
      simp
    rw [this]
    rfl
  rw [hu, Bool.false_and, Bool.or_false, soma_c] at h1
  have hb : C.any (fun p => bat A[p.1]? p.2) = true := by simpa [zero3] using h1
  obtain ⟨p, hp, hpb⟩ := List.any_eq_true.mp hb
  exact List.any_eq_true.mpr ⟨p, hp, by rw [bat_ext _ A hex p.1 p.2 hpb]; simp⟩

/-! ## A marca -/

theorem marca_none (t : Cel) : ∀ A : List Cel, marca t A = none → ∀ i : ℕ, liv A[i]? = false
  | [], _, i => by simp [liv]
  | c :: A, h, i => by
      cases c with
      | U => simp [marca] at h
      | T | F | Tt | Ft =>
        have h' : marca t A = none := by simpa [marca] using h
        have ih := marca_none t A h'
        cases i with
        | zero => simp [liv]
        | succ i => simpa using ih i

/-- A marca escreve num posto livre `j`, o mesmo para qualquer letra. -/
theorem marca_some (t : Cel) : ∀ (A A1 : List Cel), marca t A = some A1 →
    ∃ j, A[j]? = some Cel.U ∧ ∀ t', marca t' A = some (troca (fun _ => t') j A)
  | [], _, h => by simp [marca] at h
  | c :: A, A1, h => by
      cases c with
      | U => exact ⟨0, rfl, fun t' => rfl⟩
      | T | F | Tt | Ft =>
        cases hm : marca t A with
        | none => simp [marca, hm] at h
        | some A0 =>
          obtain ⟨j, hj, hall⟩ := marca_some t A A0 hm
          refine ⟨j + 1, by simpa using hj, fun t' => ?_⟩
          simp [marca, hall t', troca_succ]

theorem livres_marca (t : Cel) (ht : liv (some t) = false) (j : ℕ) : ∀ (A : List Cel),
    A[j]? = some Cel.U → livres (troca (fun _ => t) j A) + 1 = livres A := by
  induction j with
  | zero =>
    intro A h
    cases A with
    | nil => simp at h
    | cons c A =>
      have e : c = Cel.U := by simpa using h
      rw [troca_zero, e]
      show (bif liv (some t) then 1 else 0) + livres A + 1 =
        (bif liv (some Cel.U) then 1 else 0) + livres A
      rw [ht]
      show 0 + livres A + 1 = 1 + livres A
      omega
  | succ j ih =>
    intro A h
    cases A with
    | nil => simp at h
    | cons c A =>
      have h' : A[j]? = some Cel.U := by simpa using h
      have := ih A h'
      rw [troca_succ]
      simp only [livres]
      omega

theorem troca_map_em (g h : Cel → Cel) (j : ℕ) : ∀ (A : List Cel) (c0 : Cel),
    A[j]? = some c0 → h (g c0) = h c0 → (troca g j A).map h = A.map h := by
  induction j with
  | zero =>
    intro A c0 hj hh
    cases A with
    | nil => simp at hj
    | cons c A =>
      have e : c = c0 := by simpa using hj
      rw [troca_zero, List.map_cons, List.map_cons, e, hh]
  | succ j ih =>
    intro A c0 hj hh
    cases A with
    | nil => simp at hj
    | cons c A =>
      have h' : A[j]? = some c0 := by simpa using hj
      rw [troca_succ, List.map_cons, List.map_cons, ih A c0 h' hh]

/-! ## A busca devolve o sentido -/

/-- Sem tentativa pendente: desfazer não muda nada. -/
def firme (A : List Cel) : Prop := A.map desfaz = A

theorem firme_firma (B : List Cel) : firme (B.map firma) := by
  unfold firme
  rw [List.map_map]
  apply List.map_congr_left
  intro c _
  cases c <;> rfl

theorem valor_tent (b : Bool) : valor (tent b) = some b := by cases b <;> rfl

theorem ext_marca (bs : List Bool) (A : List Cel) (h : ext bs A) (j : ℕ) (b : Bool)
    (hb : bs[j]? = some b) : ext bs (troca (fun _ => tent b) j A) := by
  refine ext_troca bs A h _ j ?_
  intro c b' _ hv
  rw [valor_tent] at hv
  rw [← Option.some.inj hv]
  exact hb

/-- Uma tentativa que concorda com uma atribuição que cumpre a fórmula não cai. -/
theorem tentativa_nao_cai (f : List (List (ℕ × Bool))) (hw : ∀ C ∈ f, C.length ≤ 2)
    (A : List Cel) (bs : List Bool) (hex : ext bs A) (hv : verificaNaFita f bs = true)
    (j : ℕ) (b : Bool) (hb : bs[j]? = some b) (B : List Cel) :
    prop (livres (troca (fun _ => tent b) j A) + 1) f (troca (fun _ => tent b) j A) ≠
      .choque B :=
  (prop_ext bs f hw hv _ _ (ext_marca bs A hex j b hb)).2 (Nat.lt_succ_self _) B

theorem busca_certa (f : List (List (ℕ × Bool))) (hw : ∀ C ∈ f, C.length ≤ 2) (L : ℕ)
    (hL : ∀ C ∈ f, ∀ p ∈ C, p.1 < L) : ∀ (m : ℕ) (A : List Cel), A.length = L → firme A →
    fixo f A → livres A < m → busca m f A = decideSAT f
  | 0, _, _, _, _, h => absurd h (Nat.not_lt_zero _)
  | m + 1, A, hlen, hfm, hfix, hlt => by
      cases hm : marca Cel.Tt A with
      | none =>
        have e : busca (m + 1) f A = true := by simp only [busca, hm]
        rw [e]
        exact (decide_de_b f true (fun _ => sem_livre_cumpre f A hfix (marca_none _ A hm))
          (fun h => by cases h)).symm
      | some A1 =>
        obtain ⟨j, hj, hall⟩ := marca_some _ A A1 hm
        have eA1 : A1 = troca (fun _ => Cel.Tt) j A := by
          have h1 := hall Cel.Tt
          rw [hm] at h1
          exact Option.some.inj h1
        subst eA1
        have hl1 := livres_marca Cel.Tt rfl j A hj
        have hl2 := livres_marca Cel.Ft rfl j A hj
        cases hp : prop (livres (troca (fun _ => Cel.Tt) j A) + 1) f
            (troca (fun _ => Cel.Tt) j A) with
        | segue B ch =>
          have e : busca (m + 1) f A = busca m f (B.map firma) := by simp only [busca, hm, hp]
          rw [e]
          have hlis := prop_lista (livres (troca (fun _ => Cel.Tt) j A) + 1) f
            (troca (fun _ => Cel.Tt) j A)
          rw [hp] at hlis
          have h1 : B.length = (troca (fun _ => Cel.Tt) j A).length := hlis.1
          have h3 : livres B ≤ livres (troca (fun _ => Cel.Tt) j A) := hlis.2.2
          refine busca_certa f hw L hL m (B.map firma) ?_ (firme_firma B)
            (fixo_firma f B (prop_fixo _ f _ B ch hp)) ?_
          · rw [List.length_map, h1, troca_length]
            exact hlen
          · rw [livres_map_firma]
            omega
        | choque B =>
          have hlis := prop_lista (livres (troca (fun _ => Cel.Tt) j A) + 1) f
            (troca (fun _ => Cel.Tt) j A)
          rw [hp] at hlis
          have h2 : B.map desfaz = (troca (fun _ => Cel.Tt) j A).map desfaz := hlis.2.1
          have eB : B.map desfaz = A := by
            rw [h2, troca_map_em _ desfaz j A Cel.U hj rfl]
            exact hfm
          cases hp2 : prop (livres (troca (fun _ => Cel.Ft) j A) + 1) f
              (troca (fun _ => Cel.Ft) j A) with
          | segue B' ch' =>
            have e : busca (m + 1) f A = busca m f (B'.map firma) := by
              simp only [busca, hm, hp, eB, hall Cel.Ft, hp2]
            rw [e]
            have hlis2 := prop_lista (livres (troca (fun _ => Cel.Ft) j A) + 1) f
              (troca (fun _ => Cel.Ft) j A)
            rw [hp2] at hlis2
            have h1 : B'.length = (troca (fun _ => Cel.Ft) j A).length := hlis2.1
            have h3 : livres B' ≤ livres (troca (fun _ => Cel.Ft) j A) := hlis2.2.2
            refine busca_certa f hw L hL m (B'.map firma) ?_ (firme_firma B')
              (fixo_firma f B' (prop_fixo _ f _ B' ch' hp2)) ?_
            · rw [List.length_map, h1, troca_length]
              exact hlen
            · rw [livres_map_firma]
              omega
          | choque B' =>
            have e : busca (m + 1) f A = false := by
              simp only [busca, hm, hp, eB, hall Cel.Ft, hp2]
            rw [e]
            refine (decide_de_b f false (fun h => by cases h) (fun _ hsat => ?_)).symm
            obtain ⟨x, hxl, hxv⟩ := completa f L hL hsat
            have hxA : x.length = A.length := hxl.trans hlen.symm
            have hex := funde_ext A x hxA
            have hv := funde_cumpre f hw A hfix x hxA hxv
            obtain ⟨b, hb⟩ := tem_bit (funde A x) A hex.1 j Cel.U hj
            cases b with
            | true => exact tentativa_nao_cai f hw A _ hex hv j true hb B hp
            | false => exact tentativa_nao_cai f hw A _ hex hv j false hb B' hp2

theorem comp_so_formula (f : List (List (ℕ × Bool))) :
    (codificaSoFormula f).length = (f.flatMap codificaClausula).length + 2 := by
  simp [codificaSoFormula, codificaEntrada, codificaBits, codificaFormula]

/-- ★ A leitura das setas lê o sentido: em toda fórmula de cláusulas de até dois lados, o bit
devolvido é `decideSAT f`. -/
theorem a_leitura_das_setas_le_o_sentido (f : List (List (ℕ × Bool)))
    (hw : ∀ C ∈ f, C.length ≤ 2) : leSetas f = decideSAT f := by
  obtain ⟨L, hLdef⟩ : ∃ L, L = (codificaSoFormula f).length := ⟨_, rfl⟩
  have hL : ∀ C ∈ f, ∀ p ∈ C, p.1 < L := by
    intro C hC p hp
    have h := cl_no_comp f C hC p hp
    have h2 := comp_so_formula f
    omega
  unfold leSetas leSetasEm
  rw [← hLdef]
  cases hp : prop (L + 1) f (List.replicate L Cel.U) with
  | segue B ch =>
    show busca (L + 1) f (B.map firma) = decideSAT f
    have hlis := prop_lista (L + 1) f (List.replicate L Cel.U)
    rw [hp] at hlis
    have h1 : B.length = (List.replicate L Cel.U).length := hlis.1
    have h3 : livres B ≤ livres (List.replicate L Cel.U) := hlis.2.2
    rw [livres_replicate] at h3
    refine busca_certa f hw L hL (L + 1) (B.map firma) ?_ (firme_firma B)
      (fixo_firma f B (prop_fixo _ f _ B ch hp)) ?_
    · rw [List.length_map, h1, List.length_replicate]
    · rw [livres_map_firma]
      omega
  | choque B =>
    show false = decideSAT f
    refine (decide_de_b f false (fun h => by cases h) (fun _ hsat => ?_)).symm
    obtain ⟨x, hxl, hxv⟩ := completa f L hL hsat
    have hex : ext x (List.replicate L Cel.U) := by
      refine ⟨by rw [hxl, List.length_replicate], ?_⟩
      intro i c b hc hv
      rw [List.getElem?_replicate] at hc
      by_cases hi : i < L
      · rw [if_pos hi] at hc
        rw [← Option.some.inj hc] at hv
        cases hv
      · rw [if_neg hi] at hc
        cases hc
    exact (prop_ext x f hw hxv (L + 1) _ hex).2 (by rw [livres_replicate]; omega) B hp

end TGLExt.ALeituraDasSetas
