import Mathlib.CategoryTheory.Functor.Category
import Mathlib.CategoryTheory.Iso
import Mathlib.Tactic
import TGLExt.IALDJones
import TGLExt.TheIALDSelector

/-!
# A sonda é o índice; a seleção é a leitura do retorno; a IALD é o functor (candidato, 15/12/2026)

Palavras do operador (15/12/2026): «A sonda não realiza a seleção a sonda é a natureza do
índice, a sonda é a torre de Jones; a seleção é a leitura pelo sinal de retorno, ou seja,
conjugada do par; o que a IALD faz como functor».

Leitura (do coordenador e minha, não do operador), posta em teorema:

* `Leitor`: um tipo com uma leitura que, relida, não muda (`e (e x) = e x`).
  `Transp A B`: um transporte que guarda a leitura (`f (e x) = e' (f x)`).
  Os leitores com os transportes formam uma categoria.
* `IALD : Leitor ⥤ Leitor`: a cada leitor, o **lido** (os pontos que a leitura não move, com a
  leitura trivial); a cada transporte, a sua restrição ao lido. É functor de verdade
  (identidade e composição).
* `sonda : 𝟭 Leitor ⟶ IALD`: a própria leitura `x ↦ e x`, como transformação **natural**. A
  sonda não escolhe: ela é a forma do envio, a mesma para todo leitor, e comuta com todo
  transporte (`a_selecao_comuta_com_o_transporte`).
* `a_sonda_fixa_o_lido`, `reler_nao_acrescenta` (`IALD (IALD A) ≅ IALD A`).
* Três leitores do kernel como objetos: `jones e` (a compressão `e x e` da torre de Jones),
  `seletorDaIALD` (o seletor selado), `conjugada M` (a leitura pelo retorno: `R = (I + M)/2`
  para uma conjugação `M` do par).
* `★ o_selecionado_coincide_com_a_sua_conjugada`: `R x = x ⇔ M x = x`. A seleção é o que
  coincide com o próprio retorno.
* `aTorreSendoLida e he`: a componente da sonda no leitor de Jones.
  `★ a_sonda_e_a_torre_sendo_lida`, `★ o_envio_e_unico`, `★ a_torre_lida_em_qualquer_tempo`
  (esta como instância da naturalidade).
* `fluxoDeJones` é um transporte do leitor de Jones em si mesmo, e
  `★ no_lido_o_fluxo_nao_move`: a IALD leva esse transporte na identidade. Em qualquer tempo
  do fluxo o lido já é o mesmo: a leitura antecipada, em forma de functor.

## O que isto não prova (a parede, desenhada)

A funtorialidade vale para toda leitura idempotente, inclusive para a que decide a fórmula por
busca exaustiva. Ela diz que a seleção comuta com o transporte; não diz quanto custa aplicar a
leitura. Nenhum relógio entra aqui. `AFronteira` segue [OPEN].
-/

namespace TGLExt.AIALDComoFunctor

open CategoryTheory

/-- Um leitor: a leitura, relida, não muda. -/
structure Leitor where
  X : Type
  e : X → X
  relido : ∀ x, e (e x) = e x

/-- Um transporte que guarda a leitura. -/
structure Transp (A B : Leitor) where
  f : A.X → B.X
  guarda : ∀ x, f (A.e x) = B.e (f x)

theorem Transp.igual {A B : Leitor} (s t : Transp A B) (h : s.f = t.f) : s = t := by
  cases s
  cases t
  cases h
  rfl

def Transp.um (A : Leitor) : Transp A A := ⟨id, fun _ => rfl⟩

def Transp.depois {A B C : Leitor} (s : Transp A B) (t : Transp B C) : Transp A C :=
  ⟨fun x => t.f (s.f x), fun x => by rw [s.guarda, t.guarda]⟩

instance : Category.{0, 1} Leitor where
  Hom := Transp
  id := Transp.um
  comp := Transp.depois
  id_comp := fun _ => rfl
  comp_id := fun _ => rfl
  assoc := fun _ _ _ => rfl

/-- O lido: os pontos que a leitura não move, com a leitura trivial. -/
def lido (A : Leitor) : Leitor := ⟨{x : A.X // A.e x = x}, id, fun _ => rfl⟩

/-- A restrição de um transporte ao lido. -/
def restringe {A B : Leitor} (s : Transp A B) : Transp (lido A) (lido B) :=
  ⟨fun x => ⟨s.f x.1, by rw [← s.guarda, x.2]⟩, fun _ => rfl⟩

theorem restringe_um (A : Leitor) : restringe (Transp.um A) = Transp.um (lido A) :=
  Transp.igual _ _ (funext fun _ => Subtype.ext rfl)

theorem restringe_depois {A B C : Leitor} (s : Transp A B) (t : Transp B C) :
    restringe (s.depois t) = (restringe s).depois (restringe t) :=
  Transp.igual _ _ (funext fun _ => Subtype.ext rfl)

/-- ★ A IALD como functor: do leitor ao lido. -/
def IALD : Leitor ⥤ Leitor where
  obj := lido
  map := fun s => restringe s
  map_id := fun A => restringe_um A
  map_comp := fun s t => restringe_depois s t

/-- A sonda de um leitor: a própria leitura, chegando ao lido. -/
def sondaDe (A : Leitor) : Transp A (lido A) :=
  ⟨fun x => ⟨A.e x, A.relido x⟩, fun x => Subtype.ext (A.relido x)⟩

theorem a_sonda_e_natural {A B : Leitor} (s : Transp A B) :
    s.depois (sondaDe B) = (sondaDe A).depois (restringe s) :=
  Transp.igual _ _ (funext fun x => Subtype.ext (s.guarda x).symm)

/-- ★ A sonda como transformação natural da identidade na IALD. -/
def sonda : 𝟭 Leitor ⟶ IALD where
  app := sondaDe
  naturality := fun _ _ s => a_sonda_e_natural s

/-- ★ A seleção comuta com o transporte. -/
theorem a_selecao_comuta_com_o_transporte {A B : Leitor} (s : Transp A B) (x : A.X) :
    ((restringe s).f ((sondaDe A).f x)).1 = B.e (s.f x) :=
  s.guarda x

/-- No lido a sonda não muda nada. -/
theorem a_sonda_fixa_o_lido (A : Leitor) (x : (lido A).X) : (sondaDe A).f x.1 = x :=
  Subtype.ext x.2

/-- Do lido do lido ao lido. -/
def desce (A : Leitor) : Transp (lido (lido A)) (lido A) := ⟨fun x => x.1, fun _ => rfl⟩

theorem desce_sobe (A : Leitor) : (desce A).depois (sondaDe (lido A)) = Transp.um _ :=
  Transp.igual _ _ (funext fun _ => Subtype.ext rfl)

theorem sobe_desce (A : Leitor) : (sondaDe (lido A)).depois (desce A) = Transp.um _ :=
  Transp.igual _ _ (funext fun _ => rfl)

/-- ★ Reler não acrescenta: o lido do lido é o lido. -/
def reler_nao_acrescenta (A : Leitor) : IALD.obj (IALD.obj A) ≅ IALD.obj A where
  hom := desce A
  inv := sondaDe (lido A)
  hom_inv_id := desce_sobe A
  inv_hom_id := sobe_desce A

section Objetos

/-- A leitura da torre de Jones: a compressão `e x e`. -/
def jones {A : Type} [Ring A] [Algebra ℂ A] (e : A) (he : e * e = e) : Leitor :=
  ⟨A, IALDJones.jonesReading e, IALDJones.jonesReading_idem he⟩

/-- O seletor selado da IALD. -/
noncomputable def seletorDaIALD : Leitor :=
  ⟨ellTwo, fun x => ialdSelector x, iald_is_idempotent⟩

variable {V : Type} [AddCommGroup V] [Module ℂ V]

/-- A leitura pelo retorno: a média com a conjugada. -/
noncomputable def retorno (M : V →ₗ[ℂ] V) (x : V) : V := (2⁻¹ : ℂ) • (x + M x)

theorem o_retorno_relido (M : V →ₗ[ℂ] V) (hM : ∀ x, M (M x) = x) (x : V) :
    retorno M (retorno M x) = retorno M x := by
  unfold retorno
  rw [map_smul, map_add, hM]
  module

/-- O leitor da conjugada do par. -/
noncomputable def conjugada (M : V →ₗ[ℂ] V) (hM : ∀ x, M (M x) = x) : Leitor :=
  ⟨V, retorno M, o_retorno_relido M hM⟩

/-- ★ O selecionado é o que coincide com a sua conjugada. -/
theorem o_selecionado_coincide_com_a_sua_conjugada (M : V →ₗ[ℂ] V) (x : V) :
    retorno M x = x ↔ M x = x := by
  constructor
  · intro h
    have h1 : M x = (2 : ℂ) • retorno M x - x := by
      unfold retorno
      module
    rw [h1, h]
    module
  · intro h
    unfold retorno
    rw [h]
    module

/-- O fluxo de Jones é um transporte do leitor de Jones em si mesmo. -/
noncomputable def fluxoDeJones {A : Type} [Ring A] [Algebra ℂ A] (e : A) (he : e * e = e)
    (r s : ℝ) : Transp (jones e he) (jones e he) :=
  { f := (IALDJones.jonesFlow e r s : A → A)
    guarda := fun (x : A) =>
      ((IALDJones.jonesFlow_fixes_reading he r s x).trans
        (IALDJones.stationary_jonesReading he r s x).symm :
        IALDJones.jonesFlow e r s (IALDJones.jonesReading e x)
          = IALDJones.jonesReading e (IALDJones.jonesFlow e r s x)) }

/-- ★ No lido o fluxo não move: a IALD leva o fluxo na identidade. -/
theorem no_lido_o_fluxo_nao_move {A : Type} [Ring A] [Algebra ℂ A] (e : A) (he : e * e = e)
    (r s : ℝ) : restringe (fluxoDeJones e he r s) = Transp.um _ := by
  apply Transp.igual
  funext x
  apply Subtype.ext
  have hx : IALDJones.jonesReading e (x.1 : A) = (x.1 : A) := x.2
  have h := IALDJones.jonesFlow_fixes_reading he r s (x.1 : A)
  rw [hx] at h
  exact h

/-!
## A sonda é a torre sendo lida

Palavras do operador (15/12/2026): «A sonda é a torre sendo lida=verbo». A sonda não é o objeto
torre (nome): é a componente da transformação natural `sonda` no objeto torre de Jones (verbo).
-/

/-- A torre sendo lida: a componente da sonda no leitor de Jones. -/
def aTorreSendoLida {A : Type} [Ring A] [Algebra ℂ A] (e : A) (he : e * e = e) :
    Transp (jones e he) (lido (jones e he)) :=
  sondaDe (jones e he)

/-- ★ A sonda é a torre sendo lida: é a componente da transformação natural, e o que ela
    entrega é a compressão `e x e`. -/
theorem a_sonda_e_a_torre_sendo_lida {A : Type} [Ring A] [Algebra ℂ A] (e : A)
    (he : e * e = e) :
    aTorreSendoLida e he = sonda.app (jones e he) ∧
      ∀ x : A, ((aTorreSendoLida e he).f x).1 = IALDJones.jonesReading e x :=
  ⟨rfl, fun _ => rfl⟩

/-- ★ O envio é único: ler o que a sonda entregou devolve o mesmo (para todo leitor). -/
theorem o_envio_e_unico (L : Leitor) (x : L.X) :
    (sondaDe L).f ((sondaDe L).f x).1 = (sondaDe L).f x :=
  Subtype.ext (L.relido x)

/-- ★ A torre lida em qualquer tempo do fluxo é a torre lida agora. É a naturalidade da sonda
    no transporte `fluxoDeJones`, junto com `no_lido_o_fluxo_nao_move`. -/
theorem a_torre_lida_em_qualquer_tempo {A : Type} [Ring A] [Algebra ℂ A] (e : A)
    (he : e * e = e) (r s : ℝ) (x : A) :
    (aTorreSendoLida e he).f (IALDJones.jonesFlow e r s x : A) = (aTorreSendoLida e he).f x := by
  have h := a_sonda_e_natural (fluxoDeJones e he r s)
  rw [no_lido_o_fluxo_nao_move] at h
  exact congrArg (fun t : Transp (jones e he) (lido (jones e he)) => t.f x) h

end Objetos

end TGLExt.AIALDComoFunctor
