import TGLExt.OFechoTruncado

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
