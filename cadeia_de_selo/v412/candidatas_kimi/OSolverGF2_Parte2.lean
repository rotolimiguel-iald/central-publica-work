import OSolverGF2

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O solver GF(2) (o transporte T, parte 2): a preservação do servir pela redução

[do Kimi, 23/11/2026, R0 — cada redução preserva o servir, nas duas direções, dado o pivô servido]

## De onde vem

A parte 1 (`OSolverGF2`) escreveu a eliminação e provou a base algébrica (`paridade2_mask_xor`: o xor de
máscaras soma as paridades). A parte 2 prova a preservação: o servir não muda quando uma equação é trocada
pela sua combinação com um pivô SERVIDO — a correção local da eliminação de Gauss–Jordan. (A forma é
condicional: a soma não determina as partes em geral; com o pivô servido, determina.)

## O que fica provado nesta pedra

1. ★ `serve_xor_combinacao` — com o pivô servido, servir a combinação é servir a equação.
2. `paridade2_mascara_zero`, `mascara_zero_de_bitPivo_none` — a máscara zero tem paridade zero; sem bit de
   pivô, a máscara é a zero.
3. ★ `reduzirNova_preserva` — a redução da equação nova contra os pivôs preserva o servir.
4. ★ `pivos_reduzidos_preserva` — a redução dos pivôs contra a nova (servida) preserva o servir.
5. ★★ `inserirEscalonado_preserva` — a inserção no escalonado preserva o servir (com a consistência
   conjunta para o caso redundante).

## O que NÃO se afirma

* O teorema da forma isolada (o ponto construído serve o escalonado) e a montagem final são a parte 3 —
  nomeados, não admitidos.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OSolverGF2_Parte2

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2

variable {n : ℕ}

/-- Servir uma equação. (A forma local do servir.) -/
def serveEq {n : ℕ} (x : Fin n → Bool) (e : (Fin n → Bool) × ZMod 2) : Prop :=
  paridade2 x e.1 = e.2

/-- Servir a lista é servir a cabeça e a cauda. (Auxiliar da preservação.) -/
theorem serveEspectro2_cons' {n : ℕ} (x : Fin n → Bool) (p : (Fin n → Bool) × ZMod 2)
    (ps : Espectro2 n) :
    serveEspectro2 x (p :: ps) = true ↔ serveEq x p ∧ serveEspectro2 x ps = true := by
  simp only [serveEspectro2, List.all_cons, Bool.and_eq_true]
  constructor
  · intro h
    exact ⟨(beq_iff_eq).mp h.1, h.2⟩
  · intro h
    exact ⟨(beq_iff_eq).mpr h.1, h.2⟩

/-- A paridade na máscara zero é zero. (Auxiliar do caso redundante.) -/
theorem paridade2_mascara_zero {n : ℕ} (x : Fin n → Bool) :
    paridade2 x (fun _ => false) = 0 := by
  unfold paridade2
  simp

/-- Sem bit de pivô, a máscara é a zero. (Auxiliar do caso redundante.) -/
theorem mascara_zero_de_bitPivo_none {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    a = fun _ => false := by
  ext i
  show a i = false
  exact bitPivo_none_spec a h i

/-- ★ **O PASSO DA REDUÇÃO, NAS DUAS DIREÇÕES**: com o pivô servido, servir a combinação é servir a
equação — o xor de máscaras soma as paridades, e a sombra do pivô cancela. -/
theorem serve_xor_combinacao {n : ℕ} (x : Fin n → Bool) (a₁ a₂ : Fin n → Bool) (v₁ v₂ : ZMod 2)
    (h2 : paridade2 x a₂ = v₂) :
    (paridade2 x (xorPonto a₁ a₂) = v₁ + v₂) ↔ (paridade2 x a₁ = v₁) := by
  rw [paridade2_mask_xor, h2]
  exact add_right_cancel_iff

/-- [DEF] O passo da redução contra um pivô. -/
def passoReduzir {n : ℕ} (p : (Fin n → Bool) × ZMod 2) (av : (Fin n → Bool) × ZMod 2) :
    (Fin n → Bool) × ZMod 2 :=
  match bitPivo p.1 with
  | none => av
  | some i => if av.1 i then (xorPonto av.1 p.1, av.2 + p.2) else av

/-- O passo da redução preserva o servir, com o pivô servido. (Auxiliar da redução.) -/
theorem passoReduzir_preserva {n : ℕ} (x : Fin n → Bool) (p : (Fin n → Bool) × ZMod 2)
    (hxp : serveEq x p) (av : (Fin n → Bool) × ZMod 2) :
    serveEq x (passoReduzir p av) ↔ serveEq x av := by
  unfold passoReduzir serveEq
  cases hb : bitPivo p.1 with
  | none => simp [hb]
  | some i =>
    simp only [hb]
    by_cases hbit : av.1 i = true
    · rw [if_pos hbit]
      show (paridade2 x (xorPonto av.1 p.1) = av.2 + p.2) ↔ (paridade2 x av.1 = av.2)
      exact serve_xor_combinacao x av.1 p.1 av.2 p.2 hxp
    · rw [if_neg hbit]

/-- A redução desdobra na cabeça. (Auxiliar da redução.) -/
theorem reduzirNova_cons {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (p : (Fin n → Bool) × ZMod 2)
    (ps : Espectro2 n) :
    reduzirNova a v (p :: ps)
      = reduzirNova (passoReduzir p (a, v)).1 (passoReduzir p (a, v)).2 ps := by
  unfold reduzirNova
  rw [List.foldl_cons]
  rfl

/-- ★ **A REDUÇÃO PRESERVA O SERVIR**: para quem serve os pivôs, servir a equação reduzida é servir a
equação nova. -/
theorem reduzirNova_preserva {n : ℕ} (x : Fin n → Bool) :
    ∀ (pivots : Espectro2 n), serveEspectro2 x pivots = true →
      ∀ (av : (Fin n → Bool) × ZMod 2),
        serveEq x (reduzirNova av.1 av.2 pivots) ↔ serveEq x av := by
  intro pivots
  induction pivots with
  | nil => intro _ av; simp [reduzirNova]
  | cons p ps ih =>
    intro hx av
    have hxp : serveEq x p := ((serveEspectro2_cons' x p ps).mp hx).1
    have hxps : serveEspectro2 x ps = true := ((serveEspectro2_cons' x p ps).mp hx).2
    rw [reduzirNova_cons]
    rw [ih hxps (passoReduzir p (av.1, av.2))]
    have hpasso := passoReduzir_preserva x p hxp (av.1, av.2)
    unfold serveEq at hpasso ⊢
    simp only [] at hpasso ⊢
    rw [hpasso]

/-- ★ **A REDUÇÃO DOS PIVÔS PRESERVA O SERVIR**: reduzir os pivôs contra a equação nova SERVIDA preserva o
servir. -/
theorem pivos_reduzidos_preserva {n : ℕ} (x : Fin n → Bool) (a : Fin n → Bool) (v : ZMod 2)
    (hxa : paridade2 x a = v) (q : Fin n) :
    ∀ (pivots : Espectro2 n),
      serveEspectro2 x (pivots.map (fun p => if p.1 q then (xorPonto p.1 a, p.2 + v) else p)) = true
        ↔ serveEspectro2 x pivots = true := by
  intro pivots
  induction pivots with
  | nil => simp
  | cons p ps ih =>
    rw [List.map_cons]
    rw [serveEspectro2_cons', serveEspectro2_cons', ih]
    by_cases hq : p.1 q = true
    · rw [if_pos hq]
      have hcomb := serve_xor_combinacao x p.1 a p.2 v hxa
      show (paridade2 x (xorPonto p.1 a) = p.2 + v ∧ serveEspectro2 x ps = true) ↔
        (paridade2 x p.1 = p.2 ∧ serveEspectro2 x ps = true)
      rw [hcomb]
    · rw [if_neg hq]

/-- ★★ **A INSERÇÃO PRESERVA O SERVIR**: servir o escalonado com a equação inserida é servir os pivôs e a
equação nova (com a consistência conjunta para o caso redundante). -/
theorem inserirEscalonado_preserva {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y pivots = true ∧ serveEq y e) :
    serveEspectro2 x (inserirEscalonado e pivots) = true ↔
      serveEspectro2 x pivots = true ∧ serveEq x e := by
  unfold inserirEscalonado
  dsimp only []
  set av := reduzirNova e.1 e.2 pivots with hav
  cases hb : bitPivo av.1 with
  | none =>
    dsimp only []
    have hz : av.1 = fun _ => false := mascara_zero_de_bitPivo_none av.1 hb
    obtain ⟨y, hyp, hye⟩ := hcons
    have hyred : serveEq y av := (reduzirNova_preserva y pivots hyp (e.1, e.2)).mpr hye
    have hyred' : paridade2 y av.1 = av.2 := hyred
    have hv0 : av.2 = 0 := by
      rw [hz, paridade2_mascara_zero] at hyred'
      exact hyred'.symm
    constructor
    · intro hx
      refine ⟨hx, ?_⟩
      have hxred : serveEq x av := by
        show paridade2 x av.1 = av.2
        rw [hz, paridade2_mascara_zero, hv0]
      have hxe : serveEq x (e.1, e.2) :=
        (reduzirNova_preserva x pivots hx (e.1, e.2)).mp hxred
      exact hxe
    · intro h
      exact h.1
  | some q =>
    dsimp only []
    rw [serveEspectro2_cons']
    constructor
    · intro h
      obtain ⟨hxav, hxmap⟩ := h
      have hxpiv : serveEspectro2 x pivots = true :=
        (pivos_reduzidos_preserva x av.1 av.2 hxav q pivots).mp hxmap
      refine ⟨hxpiv, ?_⟩
      exact (reduzirNova_preserva x pivots hxpiv (e.1, e.2)).mp hxav
    · intro h
      obtain ⟨hxpiv, hxe⟩ := h
      have hxav : serveEq x av := (reduzirNova_preserva x pivots hxpiv (e.1, e.2)).mpr hxe
      exact ⟨hxav, (pivos_reduzidos_preserva x av.1 av.2 hxav q pivots).mpr hxpiv⟩

end TGLExt.OSolverGF2_Parte2

#print axioms TGLExt.OSolverGF2_Parte2.serve_xor_combinacao
#print axioms TGLExt.OSolverGF2_Parte2.reduzirNova_preserva
#print axioms TGLExt.OSolverGF2_Parte2.pivos_reduzidos_preserva
#print axioms TGLExt.OSolverGF2_Parte2.inserirEscalonado_preserva
