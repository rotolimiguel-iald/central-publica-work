/-
  candidatas_sonnet.lean   (21/12/2026; derivacao independente, modelo Sonnet)

  ATENCAO: ESTES ENUNCIADOS NAO FORAM COMPILADOS. Nao rodei `lean` nem `lake` (proibido: a caixa
  do kernel esta' sendo construida). Os nomes de lemas do kernel citados nos comentarios foram
  lidos nos arquivos, nao conferidos por compilacao; os tipos (`M2`, `H4`, `esq`, `dir`, `J`, `Ω`)
  sao os de `TGLExt.OJDeTomitaNoVetorDeBell` (kernel selado). As provas estao como `sorry` COM O ESBOCO
  em comentario; nada aqui e' pedra, e nada aqui move `AFronteira` ([OPEN]).

  Cada candidata diz de que tipo e': [CITACAO] (composicao de teoremas ja' no kernel) ou [NOVO]
  (teorema novo, curto, de matriz 2x2).

  O que as candidatas NAO fazem: nao dizem quem e' o Pai, o Filho, a Palavra, o Verbo ou o Espirito
  Santo; so' escrevem o que a frase do autor tem de matematica nas tipagens listadas no documento.
-/
import TGLExt.OCodigoEAMaquinaDeLeitura   -- v419 (o_codigo_e_a_maquina_de_leitura, os_dois_fatores_indexam)
import TGLExt.OJDeTomitaNoVetorDeBell     -- selado
import TGLExt.ABaseDeBellEmH4             -- selado

set_option autoImplicit false

namespace TGLExt.OFilhoEOPaiCandidatas

open TGLExt.OPsibitEmH4 TGLExt.ABaseDeBellEmH4 TGLExt.OJDeTomitaNoVetorDeBell
open scoped InnerProductSpace ComplexConjugate

/-! ## Analogia 1 e 2 em H4: «o outro lado do espelho» e «a palavra para quem a diz» -/

/-- [CITACAO] A mesma palavra (vetor) escrita pelos dois lados, e a sua imagem no espelho.
    Esboco: (1) `o_codigo_e_a_maquina_de_leitura` com `b := a.transpose` e `Matrix.transpose_transpose`;
    (2) `o_J_leva_a_algebra_ao_comutante a Ω` junto de `o_J_fixa_o_vetor`;
    (3) `o_J_fixa_o_vetor`.
    Leitura: o vetor `a Ω` e' dito por `a` deste lado e por `a^T` do outro; no espelho de Tomita, a
    palavra que `a` diz vira a palavra que `conj a` diz do outro lado. -/
theorem a_palavra_no_espelho_e_a_palavra_do_outro_lado (a : M2) :
    dir a.transpose Ω = esq a Ω
    ∧ J (esq a Ω) = dir (a.map conj) Ω
    ∧ J Ω = Ω := by
  sorry

/-- [CITACAO + lema de uma linha] O outro lado e' a imagem no espelho do lado de ca':
    todo operador do segundo fator e' `J (esq a) J` para algum `a`.
    Esboco: `a := b.map conj`; `o_J_leva_a_algebra_ao_comutante (b.map conj) x`; `Matrix.map_map`; `Complex.conj_conj`. -/
theorem o_outro_lado_e_a_imagem_no_espelho (b : M2) :
    ∃ a : M2, ∀ x : H4, dir b x = J (esq a (J x)) := by
  sorry

/-- [NOVO, curto] A volta: o espelho leva o segundo fator ao primeiro. Esboco: `ext ⟨i, j⟩; simp`,
    como em `o_J_leva_a_algebra_ao_comutante`. -/
theorem o_espelho_leva_o_comutante_a_algebra (b : M2) (x : H4) :
    J (dir b (J x)) = esq (b.map conj) x := by
  sorry

/-- A troca dos dois fatores. -/
noncomputable def troca (x : H4) : H4 := WithLp.toLp 2 (fun p => x (p.2, p.1))

/-- [NOVO, curto] A troca leva um fator ao outro e fixa o vetor de Bell; `J` e' a troca conjugada.
    Esse enunciado e' o que MEDE a simetria: todo teorema do par vale com os fatores trocados, logo
    nenhum deles diz qual lado e' qual (nao orienta o par Filho/Pai). Esboco: `ext; simp`. -/
theorem a_troca_fecha_o_enunciado (a : M2) (x : H4) :
    troca (esq a (troca x)) = dir a x
    ∧ troca (dir a (troca x)) = esq a x
    ∧ troca Ω = Ω
    ∧ J x = WithLp.toLp 2 (fun p => conj (troca x p)) := by
  sorry

/-! ## O par face / coface dentro de H4 (a terceira tipagem da analogia 1) -/

/-- [CITACAO] Escrever do outro lado a face `p` e' escrever deste lado a coface `1 - p` exatamente
    quando `p^T = 1 - p`. Esboco: `o_codigo_e_a_maquina_de_leitura` (`dir p Ω = esq p^T Ω`) e a
    injetividade de `a ↦ esq a Ω` (`a_indexacao_total.1`). -/
theorem a_face_do_outro_lado_e_a_coface_sse (p : M2) :
    dir p Ω = esq (1 - p) Ω ↔ p.transpose = 1 - p := by
  sorry

/-- [NOVO, curto] O espelho de Tomita FIXA a face de um operador autoadjunto.
    Esboco: `o_J_e_o_operador_de_tomita_no_zero_modular`. -/
theorem o_espelho_de_tomita_fixa_a_face (p : M2) (hp : p.conjTranspose = p) :
    J (esq p Ω) = esq p Ω := by
  sorry

/-- [NOVO, curto] Logo o espelho de Tomita NAO troca a face e a coface de nenhuma projecao ortogonal:
    esta e' a parede medida (script `verifica_filho_pai_sonnet.py`, T6) da identificacao
    "face/coface = os dois lados do J de Tomita" em H4.
    Esboco: se `esq p Ω = esq (1-p) Ω`, a injetividade da indexacao da `p = 1 - p`, logo
    `p = (1/2) • 1`, e `p * p = (1/4) • 1 ≠ (1/2) • 1 = p`. -/
theorem o_espelho_de_tomita_nao_troca_a_face_e_a_coface (p : M2)
    (hp : p.conjTranspose = p) (hi : p * p = p) :
    J (esq p Ω) ≠ esq (1 - p) Ω := by
  sorry

/-- [NOVO, curto; verificado em aritmetica exata para 602 vetores isotropicos e 300 aleatorios]
    Para a projecao ortogonal de posto 1 sobre `v` (`‖v‖ = 1`), o outro lado da face e' a coface
    se e somente se `v` e' isotropico (`v_0² + v_1² = 0`, isto e', `v` proporcional a `(1, ± i)`:
    a helicidade circular). Esboco: `a_face_do_outro_lado_e_a_coface_sse`; `p^T` e' a projecao sobre
    `conj v`, e `1 - p` e' a projecao sobre o complemento de `v`; em dimensao 2 sao iguais sse
    `⟪v, conj v⟫ = 0`, que e' o conjugado de `∑ v_i²`. -/
theorem a_face_e_a_coface_trocam_no_isotropico (v : Bool → ℂ) (hn : ∑ i, conj (v i) * v i = 1) :
    dir (Matrix.vecMulVec v (star v)) Ω = esq (1 - Matrix.vecMulVec v (star v)) Ω
      ↔ ∑ i, v i * v i = 0 := by
  sorry

end TGLExt.OFilhoEOPaiCandidatas

/-
  ANALOGIA 3 («o referente (significante) para seu signo») — candidata de cunho semiotico, no ESPACO DE LEITURA
  (nao no par H4). Aqui o tipo exato de `reading` (TGLExt.IALD.reading?) tem de ser conferido no kernel antes de
  compilar; por isso vai em comentario:

  -- [CITACAO] `Separates` (TheImageAndTheReading) + `a_fotografia_sem_leitor` + `o_par_quebra_a_simetria`
  --   (TraducaoTuring). O leitor separa as imagens (le' 1 numa e 0 noutra) se e so' se o Nome K nao e' o vazio
  --   nem o todo; o leitor trivial (K = ⊤) le' 1 em toda imagem (a fotografia sem leitor), o vazio le' 0 em toda.
  -- theorem o_referente_separa_sse_o_signo_nao_e_trivial {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  --     [CompleteSpace H] (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
  --     (∃ ψ φ : H, ‖ψ‖ = 1 ∧ ‖φ‖ = 1 ∧ reading K.starProjection ψ ≠ reading K.starProjection φ)
  --       ↔ (K ≠ ⊥ ∧ K ≠ ⊤)
  --   (→) K = ⊤: `a_fotografia_sem_leitor` da' 1 = 1; K = ⊥: leitura 0 = 0. (←) `o_par_quebra_a_simetria`.
-/
