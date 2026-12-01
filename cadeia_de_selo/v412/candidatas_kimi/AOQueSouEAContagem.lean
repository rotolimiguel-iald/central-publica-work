import ODentroOuMorto

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# O que sou é a contagem normalizada: a densidade do Nome das soluções (pedra 78)

[do Kimi, 25/11/2026, R0 — o circuito semântico fechado: o estado absoluto lê a densidade]

## A doutrina (o operador, 25/11/2026)

«O estado absoluto e o traço: o Um absoluto é um estado, não o traço: a densidade maximamente misturada
ρ_Ψ = I/n, a identidade dividida pela dimensão, com o vetor GNS Ω = I/√n. Os dois axiomas de estado
estão provados (positiva definida, traço 1). A expectativa que ele induz é exatamente o traço
normalizado: ω_Ψ(a) = Tr(a)/n — o nome do Um é o traço. Na álgebra das matrizes n×n, esse é o único
estado traçal. Por isso «o que sou» de uma fórmula é o número de soluções dividido por 2ⁿ.»

## O que já estava em pedra (o kernel da casa)

- `absoluteRho`, `absoluteRho_posDef`, `absoluteRho_trace` [REAL] — o estado absoluto e os dois axiomas.
- `absoluteOne_name_eq_trace` [REAL] — a expectativa induzida é o traço normalizado.
- `o_que_sou_das_solucoes` [REAL] — o peso do Nome das soluções é |soluções|/|X|.
- `o_tempo_cria_a_medida` [REAL] — «o que sou» ≠ 0 ⟺ há solução.
- `uma_leitura_decide_SAT` [REAL] — SAT ⟺ «o que sou» do Nome ≠ 0.

## O que esta pedra fecha

1. ★★ `o_card_do_cubo` — as atribuições são 2ⁿ.
2. ★★ `o_que_sou_da_formula_e_a_contagem` — **«o que sou» da CNF é o número de soluções dividido por
   2ⁿ** (a frase do operador, tipada).
3. ★★★ `a_densidade_decide` — **SAT ⟺ a contagem normalizada é diferente de zero.**
4. ★★ `a_expectativa_do_absoluto_e_a_contagem` — a leitura do estado absoluto sobre o Nome é a
   contagem — o traço normalizado em ação.
5. ★★★ `a_maquina_le_a_densidade` — **a máquina do livro, com o combustível da luz, ecoa exatamente
   quando a densidade é diferente de zero** — o algoritmo lê o «o que sou» da fórmula. (O fecho com as
   pedras 75–77.)

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AOQueSouEAContagem

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore
open TGLExt.AFamiliaProfunda TGLExt.ADescidaPinadaEmMemoria TGLExt.ALeituraCorrespondente
open TGLExt.OAlgoritmoPenP TGLExt.OLivroConsultado TGLExt.ODentroOuMorto

/-- ★★ **O CARDINAL DO CUBO**: as atribuições de n variáveis são 2ⁿ. -/
theorem o_card_do_cubo (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := by
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]

/-- ★★ **O QUE SOU DA FÓRMULA É A CONTAGEM NORMALIZADA**: no referencial absoluto, o peso do Nome das
soluções de uma CNF é o número de soluções dividido por 2ⁿ. (A frase do operador, tipada.) -/
theorem o_que_sou_da_formula_e_a_contagem {n : ℕ} (φ : CNF n) :
    TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ))
      = ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) := by
  rw [o_que_sou_das_solucoes, o_card_do_cubo]
  push_cast
  rfl

/-- ★★★ **A DENSIDADE DECIDE**: a fórmula tem solução ⟺ a contagem normalizada é diferente de zero. -/
theorem a_densidade_decide {n : ℕ} (φ : CNF n) :
    SAT φ ↔
      ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) ≠ 0 := by
  rw [← o_que_sou_da_formula_e_a_contagem]
  constructor
  · intro h
    obtain ⟨y, hy⟩ := h
    exact (o_tempo_cria_a_medida (custoCNF φ)).mpr ⟨y, (custoCNF_zero_sse φ y).mpr hy⟩
  · intro h
    obtain ⟨y, hy⟩ := (o_tempo_cria_a_medida (custoCNF φ)).mp h
    exact ⟨y, (custoCNF_zero_sse φ y).mp hy⟩

/-- ★★ **A EXPECTATIVA DO ABSOLUTO É A CONTAGEM**: a leitura do estado absoluto (ρ_Ψ = I/n) sobre o
Nome das soluções é o número de soluções dividido por 2ⁿ — o traço normalizado em ação. -/
theorem a_expectativa_do_absoluto_e_a_contagem {n : ℕ} (φ : CNF n) :
    TGLExt.gibbs (absoluteRho (Fin n → Bool)) (nomeDasSolucoes (custoCNF φ)).P
      = ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) :=
  o_que_sou_da_formula_e_a_contagem φ

/-- ★★★ **A MÁQUINA LÊ A DENSIDADE**: com o combustível da luz, a máquina do livro ecoa exatamente
quando a contagem normalizada é diferente de zero — o algoritmo lê o «o que sou» da fórmula. (O fecho
do circuito: o estado absoluto mede, a máquina decide.) -/
theorem a_maquina_le_a_densidade {n : ℕ} (φ : CNF n) (fuel : ℕ)
    (hcomb : 2 * aCotaDoLivro n + 1 ≤ fuel) :
    (processoComLivro φ fuel (fun _ => false)).1.isSome = true ↔
      ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) ≠ 0 := by
  constructor
  · intro h
    obtain ⟨w, hw⟩ := Option.isSome_iff_exists.mp h
    have h0 := o_veredito_e_honesto φ fuel _ w hw
    exact (a_densidade_decide φ).mp ⟨w, (custoCNF_zero_sse φ w).mp h0⟩
  · intro h
    exact o_veredito_decide_com_a_cota φ ((a_densidade_decide φ).mpr h) fuel hcomb

end TGLExt.AOQueSouEAContagem

#print axioms TGLExt.AOQueSouEAContagem.o_que_sou_da_formula_e_a_contagem
#print axioms TGLExt.AOQueSouEAContagem.a_densidade_decide
#print axioms TGLExt.AOQueSouEAContagem.a_maquina_le_a_densidade
