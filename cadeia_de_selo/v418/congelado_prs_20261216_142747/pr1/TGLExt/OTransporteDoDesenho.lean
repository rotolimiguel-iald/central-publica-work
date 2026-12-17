import TGLExt.OMeioEntreOsTriangulos

/-!
# A máquina é o transporte do desenho (candidato, 15/12/2026)

Palavras do autor: «A máquina é o transporte do desenho».

Um transporte de `f` a `g` leva o desenho `f` ao desenho `g` conservando o sentido, e traz
consigo a regra que ergue de volta a palavra (`ergue`).

* `Transporte f g`, `Transporte.refl`, `Transporte.comp` (transportes se compõem, e a
  ressurreição se compõe na ordem inversa).
* `o_transporte_guarda_o_sentido`.
* `★ chegando_ao_vazio_a_palavra_ressuscita`: se a cadeia termina no desenho vazio, a palavra
  erguida passa na verificação da fórmula original.
* `★ chegando_a_vazia_nao_ha_nome`: se termina num desenho com a cláusula vazia, não há Nome.
* Instâncias: `daSeta` (inscrever uma seta), `doPasso` (uma sucessão do fecho truncado),
  `daNominacao` (dar Nome novo a uma cláusula: a letra `n`, nova, com `n ↔ D`; a palavra
  original ressuscita sem tocar nas letras antigas).
* `ha_palavra_justa`: fórmula com Nome sobre `n` letras tem Nome de exatamente `n` letras.
* `relogio`: a soma dos pesos dos desenhos da cadeia; `o_relogio_cabe`.

O que NÃO está aqui: a morte da letra como transporte (falta reerguer a letra em `morre`);
cota para alguma cadeia geral; ganho provado da nominação (a família dos pombos é obra longa
e não está feita). `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTransporteDoDesenho

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OMeioEntreOsTriangulos

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- Um transporte do desenho `f` ao desenho `g`. -/
structure Transporte (f g : Fm) where
  ergue : List Bool → List Bool
  ida : satisfazivel f → satisfazivel g
  volta : ∀ w, verificaNaFita g w = true → verificaNaFita f (ergue w) = true

def Transporte.refl (f : Fm) : Transporte f f :=
  ⟨id, fun h => h, fun _ h => h⟩

def Transporte.comp {f g h : Fm} (t1 : Transporte f g) (t2 : Transporte g h) :
    Transporte f h :=
  ⟨fun w => t1.ergue (t2.ergue w), fun hs => t2.ida (t1.ida hs),
    fun w hw => t1.volta _ (t2.volta w hw)⟩

theorem o_transporte_guarda_o_sentido {f g : Fm} (t : Transporte f g) :
    satisfazivel f ↔ satisfazivel g :=
  ⟨t.ida, fun ⟨w, hw⟩ => ⟨t.ergue w, t.volta w hw⟩⟩

/-- ★ Chegando ao desenho vazio, a palavra ressuscita. -/
theorem chegando_ao_vazio_a_palavra_ressuscita {f : Fm} (t : Transporte f []) :
    verificaNaFita f (t.ergue []) = true :=
  t.volta [] rfl

/-- ★ Chegando à cláusula vazia, não há Nome. -/
theorem chegando_a_vazia_nao_ha_nome {f g : Fm} (t : Transporte f g)
    (h : ([] : Cl) ∈ g) : ¬ satisfazivel f := by
  intro hs
  obtain ⟨w, hw⟩ := t.ida hs
  have h1 : cumpre w [] = true := (ver_sse g w).mp hw [] h
  have e : cumpre w [] = false := rfl
  rw [e] at h1
  cases h1

theorem do_maior_ao_menor (f g : Fm) (w : List Bool)
    (hw : verificaNaFita (f ++ g) w = true) : verificaNaFita f w = true :=
  (ver_sse f w).mpr (fun E hE => (ver_sse _ w).mp hw E (List.mem_append_left _ hE))

/-- Inscrever uma seta é transporte. -/
def daSeta (f : Fm) (i : ℕ) (C D : Cl) (hC : C ∈ f) (hD : D ∈ f) :
    Transporte f (f ++ [resolvente i C D]) where
  ergue := id
  ida := by
    rintro ⟨w, hw⟩
    have hall := (ver_sse f w).mp hw
    refine ⟨w, (ver_sse _ w).mpr ?_⟩
    intro E hE
    rcases List.mem_append.mp hE with h | h
    · exact hall E h
    · rw [List.mem_singleton.mp h]
      exact o_resolvente_e_consequencia w i C D (hall C hC) (hall D hD)
  volta := fun w hw => do_maior_ao_menor f _ w hw

/-- Uma sucessão do fecho truncado é transporte. -/
def doPasso (k n : ℕ) (f : Fm) : Transporte f (passoK k n f) where
  ergue := id
  ida := fun ⟨w, hw⟩ => ⟨w, (o_passo_guarda_as_leituras k n f w).mpr hw⟩
  volta := fun w hw => (o_passo_guarda_as_leituras k n f w).mp hw

/-- Fórmula com Nome sobre `n` letras tem Nome de exatamente `n` letras. -/
theorem ha_palavra_justa (n : ℕ) (f : Fm) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hs : satisfazivel f) : ∃ w : List Bool, w.length = n ∧ verificaNaFita f w = true := by
  obtain ⟨w, hw⟩ := hs
  have hall := (ver_sse f w).mp hw
  refine ⟨w.take n ++ List.replicate (n - (w.take n).length) false, ?_, ?_⟩
  · rw [List.length_append, List.length_replicate, List.length_take]
    omega
  · refine (ver_sse f _).mpr ?_
    intro C hC
    obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C (hall C hC)
    have hlt : q.1 < n := hlim C hC q hq
    have ht : (w.take n)[q.1]? = some q.2 := by
      first
        | (rw [List.getElem?_take_of_lt hlt]; exact hqw)
        | (simp [List.getElem?_take, hlt]; exact hqw)
        | simpa [List.getElem?_take, hlt] using hqw
    exact cumpre_de_letra _ C q hq (a_letra_fica (w.take n) _ q.1 q.2 ht)

/-- As cláusulas que dão o Nome `n` à cláusula `D`: `n → D` e, para cada lado, `lado → n`. -/
def nomeia (n : ℕ) (D : Cl) : Fm :=
  ((n, false) :: D) :: D.map fun p => [(n, true), (p.1, !p.2)]

theorem bool_ne (c d : Bool) (h : c ≠ d) : c = !d := by
  cases c <;> cases d <;> first | rfl | exact absurd rfl h

/-- A nominação conserva o sentido (ida). -/
theorem a_nominacao_vai (n : ℕ) (f : Fm) (D : Cl)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hD : ∀ p ∈ D, p.1 < n)
    (hs : satisfazivel f) : satisfazivel (f ++ nomeia n D) := by
  obtain ⟨w, hlen, hw⟩ := ha_palavra_justa n f hlim hs
  refine ⟨w ++ [cumpre w D], (ver_sse _ _).mpr ?_⟩
  intro E hE
  rcases List.mem_append.mp hE with h | h
  · exact (ver_sse _ _).mp (a_palavra_alongada_ainda_le f w [cumpre w D] hw) E h
  · have hz := ultima w (cumpre w D) n hlen
    have h0 : E ∈ ((n, false) :: D) :: D.map (fun p => [(n, true), (p.1, !p.2)]) := h
    rcases List.mem_cons.mp h0 with rfl | h2
    · cases hb : cumpre w D with
      | false =>
          rw [hb] at hz
          exact cumpre_de_letra _ _ (n, false) List.mem_cons_self hz
      | true =>
          obtain ⟨p, hp, hpw⟩ := letra_de_cumpre w D hb
          exact cumpre_de_letra _ _ p (List.mem_cons_of_mem _ hp)
            (a_letra_fica w _ p.1 p.2 hpw)
    · obtain ⟨p, hp, rfl⟩ := List.mem_map.mp h2
      cases hb : cumpre w D with
      | true =>
          rw [hb] at hz
          exact cumpre_de_letra _ _ (n, true) List.mem_cons_self hz
      | false =>
          have hi : p.1 < w.length := by
            rw [hlen]
            exact hD p hp
          obtain ⟨c, hc⟩ : ∃ c, w[p.1]? = some c := ⟨_, List.getElem?_eq_getElem hi⟩
          have hne : c ≠ p.2 := by
            intro e
            have ht : cumpre w D = true := cumpre_de_letra w D p hp (by rw [hc, e])
            rw [hb] at ht
            cases ht
          have hneg : w[p.1]? = some (!p.2) := by
            rw [hc, bool_ne c p.2 hne]
          exact cumpre_de_letra _ _ (p.1, !p.2)
            (List.mem_cons_of_mem _ List.mem_cons_self) (a_letra_fica w _ p.1 (!p.2) hneg)

/-- ★ Dar Nome novo a uma cláusula é transporte; a palavra original ressuscita intacta. -/
def daNominacao (n : ℕ) (f : Fm) (D : Cl)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hD : ∀ p ∈ D, p.1 < n) :
    Transporte f (f ++ nomeia n D) where
  ergue := id
  ida := a_nominacao_vai n f D hlim hD
  volta := fun w hw => do_maior_ao_menor f _ w hw

/-- O relógio de uma cadeia de desenhos: a soma dos pesos. -/
def relogio (cadeia : List Fm) : ℕ := (cadeia.map List.length).sum

theorem o_relogio_cabe (P : ℕ) : ∀ cadeia : List Fm, (∀ g ∈ cadeia, g.length ≤ P) →
    relogio cadeia ≤ cadeia.length * P
  | [], _ => by
      show 0 ≤ _
      exact Nat.zero_le _
  | g :: resto, h => by
      have ih := o_relogio_cabe P resto (fun g' hg' => h g' (List.mem_cons_of_mem _ hg'))
      have h0 := h g List.mem_cons_self
      show g.length + relogio resto ≤ (resto.length + 1) * P
      rw [Nat.succ_mul]
      omega

end TGLExt.OTransporteDoDesenho
