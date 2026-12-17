import TGLExt.OPrazoDoFecho

/-!
# O terceiro lado não fecha na largura três (candidato, 15/12/2026)

A parede em forma de teorema. O tetraedro de carga ímpar (seis letras, dezesseis cláusulas
de três lados; exemplo da oficina local `FechoPR1_v418_14dez`, módulo `Tetra`, de onde vêm
`vertex`, `tetra`, `checkBit` e a prova de `tetra_unsat`) não tem Nome, e a sucessão de
largura três, com a seta do `OFechoTruncado` no estado atual (só entre cláusula que afirma e
cláusula que nega a letra, no último posto das duas), nunca inscreve a cláusula vazia.

* `tetra_sem_nome`: `¬ satisfazivel (tetra true)`.
* `cerca`: 55 cláusulas. `a_cerca_guarda_a_entrada`, `a_cerca_e_fechada` (toda seta de largura
  ≤ 3 entre cláusulas da cerca está na cerca), `a_vazia_nao_esta_na_cerca`: por decisão no
  núcleo, sem `native_decide`.
* `a_sucessao_fica_na_cerca`: toda sucessão de largura três do tetraedro fica na cerca.
* `★ o_terceiro_lado_nao_fecha_na_largura_tres`: não há Nome e, para todo `t`,
  `[] ∉ sucK 3 6 t (tetra true)`.
* `na_largura_tres_a_reciproca_falha`: a recíproca de `o_fecho_truncado_e_correto` é falsa
  para `k = 3`.

O que NÃO está aqui: cota inferior para larguras maiores ou para outra regra (a regra de
paridade lê este mesmo exemplo numa rodada); nada sobre toda máquina. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

namespace TGLExt.OTerceiroLadoNaoFecha

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPrazoDoFecho

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- Um vértice: proíbe as quatro palavras de paridade errada. -/
def vertex (p : Bool) (i j k : ℕ) : Fm :=
  [[(i, true), (j, true), (k, p)], [(i, true), (j, false), (k, !p)],
   [(i, false), (j, true), (k, !p)], [(i, false), (j, false), (k, p)]]

/-- O tetraedro: seis arestas (letras), quatro vértices (equações de paridade). -/
def tetra (p : Bool) : Fm :=
  vertex p 0 1 2 ++ vertex false 0 3 4 ++ vertex false 1 3 5 ++ vertex false 2 4 5

def checkBit (s : Bool) (x y z : Option Bool) : Bool :=
  let row := fun (a b c : Bool) =>
    ((x == some a) || ((y == some b) || ((z == some c) || false)))
  row true true s && (row true false (!s) && (row false true (!s) &&
    (row false false s && true)))

theorem vertex_read (w : List Bool) (s : Bool) (i j k : ℕ) :
    verificaNaFita (vertex s i j k) w = checkBit s w[i]? w[j]? w[k]? := by
  rfl

theorem parity_bit : ∀ (s : Bool) (x y z : Option Bool), checkBit s x y z = true →
    ((x.getD false ^^ y.getD false) ^^ z.getD false) = s := by decide

theorem incompatible : ∀ a b c d e f : Bool,
    ((a ^^ b) ^^ c) = true → ((a ^^ d) ^^ e) = false →
    ((b ^^ d) ^^ f) = false → ((c ^^ e) ^^ f) = false → False := by decide

/-- O tetraedro de carga ímpar não tem Nome. -/
theorem tetra_sem_nome : ¬ satisfazivel (tetra true) := by
  rintro ⟨w, hw⟩
  unfold tetra verificaNaFita at hw
  simp only [List.all_append, Bool.and_eq_true] at hw
  obtain ⟨⟨⟨ha, hb⟩, hc⟩, hd⟩ := hw
  have rule (p : Bool) (i j k : ℕ) (h : verificaNaFita (vertex p i j k) w = true) :
      ((w[i]?.getD false ^^ w[j]?.getD false) ^^ w[k]?.getD false) = p :=
    parity_bit _ _ _ _ ((vertex_read _ _ _ _ _).symm.trans h)
  exact incompatible _ _ _ _ _ _ (rule true 0 1 2 ha) (rule false 0 3 4 hb)
    (rule false 1 3 5 hc) (rule false 2 4 5 hd)

/-- A cerca: a entrada e as 39 setas de largura ≤ 3 que a sucessão chega a inscrever. -/
def cerca : Fm :=
  tetra true ++
  [[(1, true), (0, true), (1, false)],
   [(0, true), (0, false), (1, true)],
   [(0, false), (0, true), (1, false)],
   [(1, false), (0, false), (1, true)],
   [(3, false), (0, true), (3, true)],
   [(0, true), (0, false), (3, false)],
   [(0, false), (0, true), (3, true)],
   [(3, true), (0, false), (3, false)],
   [(3, false), (1, true), (3, true)],
   [(1, true), (1, false), (3, false)],
   [(1, false), (1, true), (3, true)],
   [(3, true), (1, false), (3, false)],
   [(4, false), (2, true), (4, true)],
   [(2, true), (2, false), (4, false)],
   [(2, false), (2, true), (4, true)],
   [(4, true), (2, false), (4, false)],
   [(1, false), (1, true), (0, true)],
   [(1, false), (0, false), (0, true)],
   [(0, false), (1, true), (0, true)],
   [(0, false), (0, true)],
   [(3, false), (0, true), (0, false)],
   [(0, true), (0, false)],
   [(0, true), (3, true), (0, false)],
   [(3, false), (3, true), (0, false)],
   [(3, false), (1, true), (1, false)],
   [(1, true), (1, false)],
   [(1, true), (3, true), (1, false)],
   [(3, false), (3, true), (1, false)],
   [(4, false), (2, true), (2, false)],
   [(2, true), (2, false)],
   [(2, true), (4, true), (2, false)],
   [(4, false), (4, true), (2, false)],
   [(0, true), (1, false), (1, true)],
   [(1, false), (0, true), (1, true)],
   [(0, false), (0, true), (1, true)],
   [(1, false), (1, true)],
   [(2, false), (0, true), (1, false)],
   [(2, false), (0, false), (1, true)],
   [(2, false), (2, true)]]

theorem a_cerca_guarda_a_entrada : ∀ C ∈ tetra true, C ∈ cerca := by
  intro C hC
  exact List.mem_append_left _ hC

theorem a_cerca_e_fechada :
    ∀ E ∈ (resolventes 6 cerca).filter (fun C => decide (C.length ≤ 3)), E ∈ cerca := by
  decide +kernel

theorem a_vazia_nao_esta_na_cerca : ([] : Cl) ∉ cerca := by
  decide +kernel

/-- Toda sucessão de largura três do tetraedro fica na cerca. -/
theorem a_sucessao_fica_na_cerca : ∀ t : ℕ, ∀ E ∈ sucK 3 6 t (tetra true), E ∈ cerca
  | 0 => a_cerca_guarda_a_entrada
  | t + 1 => by
      intro E hE
      have ih := a_sucessao_fica_na_cerca t
      have hE' : E ∈ sucK 3 6 t (tetra true) ++
          (resolventes 6 (sucK 3 6 t (tetra true))).filter
            (fun C => decide (C.length ≤ 3)) := hE
      rcases List.mem_append.mp hE' with h1 | h1
      · exact ih E h1
      · have h2 := List.mem_filter.mp h1
        obtain ⟨i, hi, C, hC, hCi, hCl, D, hD, hDi, hDl, e⟩ :=
          mem_res_n 6 (sucK 3 6 t (tetra true)) E h2.1
        have hm : resolvente i C D ∈ resolventes 6 cerca :=
          mem_resolventes_intro 6 cerca i hi C D (ih C hC) (ih D hD) hCi hDi hCl hDl
        rw [← e] at hm
        exact a_cerca_e_fechada E (List.mem_filter.mpr ⟨hm, h2.2⟩)

/-- ★ O terceiro lado não fecha na largura três. -/
theorem o_terceiro_lado_nao_fecha_na_largura_tres :
    ¬ satisfazivel (tetra true) ∧ ∀ t : ℕ, ([] : Cl) ∉ sucK 3 6 t (tetra true) :=
  ⟨tetra_sem_nome, fun t h => a_vazia_nao_esta_na_cerca (a_sucessao_fica_na_cerca t [] h)⟩

/-- A recíproca de `o_fecho_truncado_e_correto` é falsa na largura três. -/
theorem na_largura_tres_a_reciproca_falha :
    ¬ ∀ (n : ℕ) (f : Fm), ¬ satisfazivel f → ∃ t : ℕ, ([] : Cl) ∈ sucK 3 n t f := by
  intro h
  obtain ⟨t, ht⟩ := h 6 (tetra true) tetra_sem_nome
  exact o_terceiro_lado_nao_fecha_na_largura_tres.2 t ht

end TGLExt.OTerceiroLadoNaoFecha
