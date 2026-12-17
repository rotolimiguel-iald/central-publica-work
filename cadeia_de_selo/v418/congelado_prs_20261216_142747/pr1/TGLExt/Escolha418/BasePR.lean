import TGLExt.OFechoDaJanela
import TGLExt.OTerceiroLadoNaoFecha

/-!
# O meio entre os triângulos abertos (candidato, 15/12/2026)

Um meio é uma lista `S` de letras. Ocupá-lo é escolher uma face para cada letra (`ocup S`,
`2 ^ |S|` ocupações). Ocupado o meio por `τ`, a fórmula se reduz (`reduz τ f`: saem as
cláusulas já cumpridas e as faces negadas) e as faces ocupadas ficam inscritas como cláusulas
de um lado (`comMeio τ f`).

* `no_meio_ocupado_as_leituras_coincidem`: para a palavra que concorda com `τ`, ler `f` e ler
  `reduz τ f` é o mesmo.
* `com_o_meio`: `comMeio τ f` tem Nome ⇔ `f` tem Nome que concorda com `τ`.
* `as_ocupacoes_sao_duas_a_s`: `(ocup S).length = 2 ^ S.length`.
* `a_decisao_pelo_meio`: `f` tem Nome ⇔ alguma ocupação do meio deixa fórmula com Nome.
* `★ o_meio_que_abre_os_triangulos`: se toda ocupação do meio deixa só cláusulas de até dois
  lados, então `f` não tem Nome ⇔ em cada uma das `2 ^ |S|` ocupações a cláusula vazia está
  na sucessão de largura 2 de número `|g| + (2n+1)² + 1` (`g = comMeio τ f`).

O que NÃO está aqui: que exista meio pequeno; a medida pela cauda projetada (restos distintos
no corte), que pode ser muito menor que `2 ^ |S|`. O prazo conta sucessões, não passos de
fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OMeioEntreOsTriangulos

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.ODoisLadosEmPrazo

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A palavra `w` concorda com a ocupação `τ`. -/
def concorda (w : List Bool) (τ : Cl) : Prop := ∀ p ∈ τ, w[p.1]? = some p.2

/-- A fórmula com o meio ocupado por `τ`. -/
def reduz (τ : Cl) (f : Fm) : Fm :=
  (f.filter fun C => !(C.any fun p => decide (p ∈ τ))).map fun C =>
    C.filter fun p => !decide ((p.1, !p.2) ∈ τ)

/-- A redução mais as faces ocupadas, inscritas como cláusulas de um lado. -/
def comMeio (τ : Cl) (f : Fm) : Fm := reduz τ f ++ τ.map fun p => [p]

/-- As ocupações do meio `S`. -/
def ocup : List ℕ → List Cl
  | [] => [[]]
  | i :: S => ((ocup S).map fun τ => (i, true) :: τ) ++ ((ocup S).map fun τ => (i, false) :: τ)

theorem as_ocupacoes_sao_duas_a_s : ∀ S : List ℕ, (ocup S).length = 2 ^ S.length
  | [] => rfl
  | i :: S => by
      show (((ocup S).map fun τ => (i, true) :: τ) ++
        ((ocup S).map fun τ => (i, false) :: τ)).length = 2 ^ (S.length + 1)
      rw [List.length_append, List.length_map, List.length_map, as_ocupacoes_sao_duas_a_s S,
        Nat.pow_succ]
      omega

theorem as_letras_da_ocupacao : ∀ S : List ℕ, ∀ τ ∈ ocup S, ∀ p ∈ τ, p.1 ∈ S
  | [] => by
      intro τ hτ p hp
      rw [List.mem_singleton.mp hτ] at hp
      cases hp
  | i :: S => by
      intro τ hτ p hp
      have hτ' : τ ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
          ((ocup S).map fun τ => (i, false) :: τ) := hτ
      rcases List.mem_append.mp hτ' with h | h
      · obtain ⟨τ0, h0, rfl⟩ := List.mem_map.mp h
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (as_letras_da_ocupacao S τ0 h0 p hp')
      · obtain ⟨τ0, h0, rfl⟩ := List.mem_map.mp h
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (as_letras_da_ocupacao S τ0 h0 p hp')

/-- Toda palavra longa o bastante concorda com uma ocupação. -/
theorem ha_ocupacao (w : List Bool) :
    ∀ S : List ℕ, (∀ i ∈ S, i < w.length) → ∃ τ, τ ∈ ocup S ∧ concorda w τ
  | [], _ => ⟨[], List.mem_singleton.mpr rfl, fun p hp => by cases hp⟩
  | i :: S, hS => by
      obtain ⟨τ', hτ', hc⟩ := ha_ocupacao w S (fun j hj => hS j (List.mem_cons_of_mem _ hj))
      obtain ⟨b, hb⟩ : ∃ b, w[i]? = some b :=
        ⟨_, List.getElem?_eq_getElem (hS i List.mem_cons_self)⟩
      refine ⟨(i, b) :: τ', ?_, ?_⟩
      · cases b with
        | true =>
            have h : ((i, true) :: τ') ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
                ((ocup S).map fun τ => (i, false) :: τ) :=
              List.mem_append_left _ (List.mem_map.mpr ⟨τ', hτ', rfl⟩)
            exact h
        | false =>
            have h : ((i, false) :: τ') ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
                ((ocup S).map fun τ => (i, false) :: τ) :=
              List.mem_append_right _ (List.mem_map.mpr ⟨τ', hτ', rfl⟩)
            exact h
      · intro p hp
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact hb
        · exact hc p hp'

theorem nao_as_duas_faces (w : List Bool) (i : ℕ) (b : Bool) (h1 : w[i]? = some b)
    (h2 : w[i]? = some (!b)) : False := by
  rw [h1] at h2
  have e : b = !b := Option.some.inj h2
  revert e
  cases b <;> intro e <;> cases e

/-- ★ No meio ocupado as leituras coincidem. -/
theorem no_meio_ocupado_as_leituras_coincidem (τ : Cl) (f : Fm) (w : List Bool)
    (hc : concorda w τ) :
    verificaNaFita f w = true ↔ verificaNaFita (reduz τ f) w = true := by
  constructor
  · intro h
    refine (ver_sse _ w).mpr ?_
    intro C' hC'
    obtain ⟨C, hCf, rfl⟩ := List.mem_map.mp hC'
    have hC := (List.mem_filter.mp hCf).1
    obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C ((ver_sse f w).mp h C hC)
    have hn : (q.1, !q.2) ∉ τ := fun hm =>
      nao_as_duas_faces w q.1 q.2 hqw (hc (q.1, !q.2) hm)
    refine cumpre_de_letra w _ q (List.mem_filter.mpr ⟨hq, ?_⟩) hqw
    rw [decide_eq_false hn]
    rfl
  · intro h
    refine (ver_sse f w).mpr ?_
    intro C hC
    cases hany : C.any (fun p => decide (p ∈ τ)) with
    | true =>
        obtain ⟨p, hp, hpt⟩ := List.any_eq_true.mp hany
        exact cumpre_de_letra w C p hp (hc p (of_decide_eq_true hpt))
    | false =>
        have hm : (C.filter fun p => !decide ((p.1, !p.2) ∈ τ)) ∈ reduz τ f :=
          List.mem_map.mpr ⟨C, List.mem_filter.mpr ⟨hC, by rw [hany]; rfl⟩, rfl⟩
        obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w _ ((ver_sse _ w).mp h _ hm)
        exact cumpre_de_letra w C q (List.mem_filter.mp hq).1 hqw

/-- A fórmula com o meio tem Nome ⇔ a fórmula tem Nome que concorda com o meio. -/
theorem com_o_meio (τ : Cl) (f : Fm) :
    satisfazivel (comMeio τ f) ↔ ∃ w, concorda w τ ∧ verificaNaFita f w = true := by
  constructor
  · rintro ⟨w, hw⟩
    have hall := (ver_sse _ w).mp hw
    have hc : concorda w τ := by
      intro p hp
      have hm : [p] ∈ comMeio τ f :=
        List.mem_append_right _ (List.mem_map.mpr ⟨p, hp, rfl⟩)
      obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w [p] (hall [p] hm)
      rw [List.mem_singleton.mp hq] at hqw
      exact hqw
    have hr : verificaNaFita (reduz τ f) w = true :=
      (ver_sse _ w).mpr (fun C hC => hall C (List.mem_append_left _ hC))
    exact ⟨w, hc, (no_meio_ocupado_as_leituras_coincidem τ f w hc).mpr hr⟩
  · rintro ⟨w, hc, hv⟩
    refine ⟨w, (ver_sse _ w).mpr ?_⟩
    intro C hC
    have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
    rcases List.mem_append.mp hC' with h | h
    · exact (ver_sse _ w).mp ((no_meio_ocupado_as_leituras_coincidem τ f w hc).mp hv) C h
    · obtain ⟨p, hp, rfl⟩ := List.mem_map.mp h
      exact cumpre_de_letra w [p] p List.mem_cons_self (hc p hp)

theorem a_letra_fica (w l : List Bool) (i : ℕ) (b : Bool) (h : w[i]? = some b) :
    (w ++ l)[i]? = some b := by
  have hlt : i < w.length := by
    by_contra hcn
    rw [List.getElem?_eq_none (Nat.le_of_not_lt hcn)] at h
    cases h
  rw [List.getElem?_append_left hlt]
  exact h

theorem a_palavra_alongada_ainda_le (f : Fm) (w l : List Bool)
    (h : verificaNaFita f w = true) : verificaNaFita f (w ++ l) = true := by
  refine (ver_sse f _).mpr ?_
  intro C hC
  obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C ((ver_sse f w).mp h C hC)
  exact cumpre_de_letra _ C q hq (a_letra_fica w l q.1 q.2 hqw)

/-- A decisão pelo meio. -/
theorem a_decisao_pelo_meio (n : ℕ) (S : List ℕ) (f : Fm) (hS : ∀ i ∈ S, i < n) :
    satisfazivel f ↔ ∃ τ, τ ∈ ocup S ∧ satisfazivel (comMeio τ f) := by
  constructor
  · rintro ⟨w, hw⟩
    have hw' := a_palavra_alongada_ainda_le f w (List.replicate n false) hw
    have hlen : ∀ i ∈ S, i < (w ++ List.replicate n false).length := by
      intro i hi
      have := hS i hi
      rw [List.length_append, List.length_replicate]
      omega
    obtain ⟨τ, hτ, hc⟩ := ha_ocupacao _ S hlen
    exact ⟨τ, hτ, (com_o_meio τ f).mpr ⟨_, hc, hw'⟩⟩
  · rintro ⟨τ, _, hs⟩
    obtain ⟨w, _, hv⟩ := (com_o_meio τ f).mp hs
    exact ⟨w, hv⟩

theorem as_letras_da_reducao (τ : Cl) (f : Fm) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : ∀ C ∈ reduz τ f, ∀ p ∈ C, p.1 < n := by
  intro C' hC' p hp
  obtain ⟨C, hCf, rfl⟩ := List.mem_map.mp hC'
  exact hlim C (List.mem_filter.mp hCf).1 p (List.mem_filter.mp hp).1

/-- ★ O meio que abre os triângulos. -/
theorem o_meio_que_abre_os_triangulos (n : ℕ) (S : List ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hS : ∀ i ∈ S, i < n)
    (hab : ∀ τ ∈ ocup S, ∀ C ∈ reduz τ f, C.length ≤ 2) :
    ¬ satisfazivel f ↔ ∀ τ ∈ ocup S,
      ([] : Cl) ∈ sucK 2 n ((comMeio τ f).length + (2 * n + 1) ^ 2 + 1) (comMeio τ f) := by
  have tri : ∀ τ ∈ ocup S,
      (([] : Cl) ∈ sucK 2 n ((comMeio τ f).length + (2 * n + 1) ^ 2 + 1) (comMeio τ f) ↔
        ¬ satisfazivel (comMeio τ f)) := by
    intro τ hτ
    apply o_triangulo_aberto_em_prazo_contado n (comMeio τ f)
    · intro C hC p hp
      have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
      rcases List.mem_append.mp hC' with h | h
      · exact as_letras_da_reducao τ f n hlim C h p hp
      · obtain ⟨q, hq, rfl⟩ := List.mem_map.mp h
        rw [List.mem_singleton.mp hp]
        exact hS q.1 (as_letras_da_ocupacao S τ hτ q hq)
    · intro C hC
      have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
      rcases List.mem_append.mp hC' with h | h
      · exact hab τ hτ C h
      · obtain ⟨q, _, rfl⟩ := List.mem_map.mp h
        exact Nat.le_succ 1
  have hC := a_decisao_pelo_meio n S f hS
  constructor
  · intro h τ hτ
    exact (tri τ hτ).mpr (fun hs => h (hC.mpr ⟨τ, hτ, hs⟩))
  · intro h hs
    obtain ⟨τ, hτ, hs'⟩ := hC.mp hs
    exact (tri τ hτ).mp (h τ hτ) hs'

end TGLExt.OMeioEntreOsTriangulos


/-!
# O peso e o gradiente negativo (candidato, 15/12/2026)

A morte da letra `i` (`morre i f`) tira da fórmula as cláusulas em que a letra aparece e
inscreve todas as setas entre as que a afirmam e as que a negam. O peso é contado de três
modos: `f.length` (cláusulas brutas), `peso f` (cláusulas depois de enxugar: sem
tautologia, sem repetida, sem subsumida) e `pesoL f` (lados depois de enxugar).

* `a_morte_guarda_o_sinal`: toda palavra que passa em `f` passa em `morre i f`.
* `semDescida`: 12 letras, 24 cláusulas de três lados. `sem_descida_tem_nome`: a palavra
  toda afirmada passa. `sem_descida_esta_enxuta`. `★ em_sem_descida_toda_morte_sobe_o_peso`:
  para toda letra, a morte sobe o peso nas três contagens.
* `★ ha_nome_onde_toda_morte_sobe_o_peso`: é falso que «toda morte sobe o peso» implique
  «não há Nome».

O que NÃO está aqui: a recíproca semântica da morte (reerguer a letra em `morre i f`); o
teorema da descida (relógio polinomial quando sempre há letra que não sobe o peso); família
geral em `n`. As contagens são por decisão no núcleo, sem `native_decide`. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

namespace TGLExt.OPesoEOGradienteNegativo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A morte da letra `i`. -/
def morre (i : ℕ) (f : Fm) : Fm :=
  (f.filter fun C => !(C.any fun p => p.1 == i)) ++
    (f.filter fun C => decide ((i, true) ∈ C)).flatMap fun C =>
      (f.filter fun D => decide ((i, false) ∈ D)).map fun D => resolvente i C D

/-- A morte guarda o sinal. -/
theorem a_morte_guarda_o_sinal (i : ℕ) (f : Fm) (w : List Bool)
    (h : verificaNaFita f w = true) : verificaNaFita (morre i f) w = true := by
  have hall := (ver_sse f w).mp h
  refine (ver_sse _ w).mpr ?_
  intro E hE
  have hE' : E ∈ (f.filter fun C => !(C.any fun p => p.1 == i)) ++
      (f.filter fun C => decide ((i, true) ∈ C)).flatMap (fun C =>
        (f.filter fun D => decide ((i, false) ∈ D)).map fun D => resolvente i C D) := hE
  rcases List.mem_append.mp hE' with h1 | h1
  · exact hall E (List.mem_filter.mp h1).1
  · obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp h2
    exact o_resolvente_e_consequencia w i C D (hall C (List.mem_filter.mp hC).1)
      (hall D (List.mem_filter.mp hD).1)

/-- Cláusula com as duas faces de uma letra. -/
def taut (C : Cl) : Bool := C.any fun p => decide ((p.1, !p.2) ∈ C)

/-- `C` está contida em `D`. -/
def sub (C D : Cl) : Bool := C.all fun p => decide (p ∈ D)

/-- Enxugar: sem tautologia, sem repetida, sem subsumida. -/
def enxuga (g : Fm) : Fm :=
  g.foldr (fun C acc =>
    if (taut C || acc.any fun E => sub E C) = true then acc
    else C :: acc.filter fun E => !sub C E) []

def peso (g : Fm) : ℕ := (enxuga g).length

def pesoL (g : Fm) : ℕ := ((enxuga g).map List.length).sum

/-- Doze letras, vinte e quatro cláusulas de três lados. -/
def semDescida : Fm :=
  [[(1, true), (7, true), (10, false)],
   [(5, false), (7, true), (10, false)],
   [(1, true), (5, false), (10, true)],
   [(1, false), (3, true), (4, false)],
   [(5, true), (6, true), (11, false)],
   [(4, false), (5, false), (6, true)],
   [(2, true), (4, true), (9, false)],
   [(0, true), (7, false), (10, false)],
   [(7, false), (8, true), (9, true)],
   [(8, false), (9, true), (11, false)],
   [(0, true), (1, false), (11, true)],
   [(0, false), (8, false), (11, true)],
   [(6, false), (8, true), (9, true)],
   [(4, true), (6, false), (8, false)],
   [(1, true), (2, false), (5, true)],
   [(0, false), (6, true), (7, false)],
   [(7, true), (9, false), (11, true)],
   [(4, false), (9, false), (10, true)],
   [(2, true), (6, false), (10, true)],
   [(2, false), (3, false), (8, true)],
   [(3, true), (5, true), (11, false)],
   [(0, false), (2, true), (3, false)],
   [(0, true), (2, false), (3, true)],
   [(1, false), (3, false), (4, true)]]

theorem sem_descida_tem_nome :
    verificaNaFita semDescida (List.replicate 12 true) = true := by
  decide +kernel

theorem sem_descida_esta_enxuta : enxuga semDescida = semDescida := by
  decide +kernel

/-- ★ Em `semDescida` toda morte sobe o peso, nas três contagens. -/
theorem em_sem_descida_toda_morte_sobe_o_peso :
    ∀ i, i < 12 →
      semDescida.length < (morre i semDescida).length ∧
      peso semDescida < peso (morre i semDescida) ∧
      pesoL semDescida < pesoL (morre i semDescida) := by
  decide +kernel

/-- ★ Há Nome onde toda morte sobe o peso. -/
theorem ha_nome_onde_toda_morte_sobe_o_peso :
    ¬ ∀ (n : ℕ) (f : Fm), (∀ i, i < n → peso f < peso (morre i f)) → ¬ satisfazivel f := by
  intro h
  exact h 12 semDescida (fun i hi => (em_sem_descida_toda_morte_sobe_o_peso i hi).2.1)
    ⟨List.replicate 12 true, sem_descida_tem_nome⟩

end TGLExt.OPesoEOGradienteNegativo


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

#print axioms TGLExt.OMeioEntreOsTriangulos.as_ocupacoes_sao_duas_a_s
#print axioms TGLExt.OMeioEntreOsTriangulos.as_letras_da_ocupacao
#print axioms TGLExt.OMeioEntreOsTriangulos.ha_ocupacao
#print axioms TGLExt.OMeioEntreOsTriangulos.nao_as_duas_faces
#print axioms TGLExt.OMeioEntreOsTriangulos.no_meio_ocupado_as_leituras_coincidem
#print axioms TGLExt.OMeioEntreOsTriangulos.com_o_meio
#print axioms TGLExt.OMeioEntreOsTriangulos.a_letra_fica
#print axioms TGLExt.OMeioEntreOsTriangulos.a_palavra_alongada_ainda_le
#print axioms TGLExt.OMeioEntreOsTriangulos.a_decisao_pelo_meio
#print axioms TGLExt.OMeioEntreOsTriangulos.as_letras_da_reducao
#print axioms TGLExt.OMeioEntreOsTriangulos.o_meio_que_abre_os_triangulos
#print axioms TGLExt.OPesoEOGradienteNegativo.a_morte_guarda_o_sinal
#print axioms TGLExt.OPesoEOGradienteNegativo.sem_descida_tem_nome
#print axioms TGLExt.OPesoEOGradienteNegativo.sem_descida_esta_enxuta
#print axioms TGLExt.OPesoEOGradienteNegativo.em_sem_descida_toda_morte_sobe_o_peso
#print axioms TGLExt.OPesoEOGradienteNegativo.ha_nome_onde_toda_morte_sobe_o_peso
#print axioms TGLExt.OTransporteDoDesenho.o_transporte_guarda_o_sentido
#print axioms TGLExt.OTransporteDoDesenho.chegando_ao_vazio_a_palavra_ressuscita
#print axioms TGLExt.OTransporteDoDesenho.chegando_a_vazia_nao_ha_nome
#print axioms TGLExt.OTransporteDoDesenho.do_maior_ao_menor
#print axioms TGLExt.OTransporteDoDesenho.ha_palavra_justa
#print axioms TGLExt.OTransporteDoDesenho.bool_ne
#print axioms TGLExt.OTransporteDoDesenho.a_nominacao_vai
#print axioms TGLExt.OTransporteDoDesenho.o_relogio_cabe
