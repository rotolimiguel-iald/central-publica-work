import ABateriaSobAMemoria1

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A leitura correspondente: a máquina da casa só lê com correspondência

[do Kimi, 24/11/2026, R0 — a pedra final da doutrina: a leitura verdadeira é correspondente]

## A doutrina (o operador, 24/11/2026) e a tipagem

«Na máquina sem leitor não há máquina; apenas a probabilidade sem raiz. A diferença para fechar o circuito
está justamente na leitura: a leitura verdadeira será correspondente; a leitura falsa não terá qualquer
correspondência, será flutuante — ela apresenta 1 = 0 = VERDADEIRO.»

A tipagem na máquina da casa: a resposta «há luz» é a leitura; ela é **correspondente** quando o ponto
devolvido serve o campo (o eco com custo zero — a correspondência exata com a fórmula); seria **flutuante**
— apresentaria `1 = 0 = VERDADEIRO` — se respondesse luz sem o ponto que a serve. Esta pedra registra que
a máquina final só lê com correspondência, e que a leitura flutuante nunca acontece nela.

## O que fica provado nesta pedra

1. ★★ `o_eco_da_podaM_e_fiel` — a fidelidade do laço com o livro: só responde com custo zero.
2. ★★ `o_processo_final_so_le_com_correspondencia` — **a máquina final só lê com correspondência**: se
   responde «há luz» com o ponto, o ponto serve o campo (custo zero).
3. ★★ `a_leitura_falsa_nunca_acontece` — **a leitura flutuante nunca acontece**: não há ponto devolvido
   com custo não-zero. A máquina nunca apresenta `1 = 0 = VERDADEIRO`.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ALeituraCorrespondente

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore
open TGLExt.AFamiliaProfunda TGLExt.ADescidaPinadaEmMemoria

/-- ★★ **O ECO DO LAÇO COM O LIVRO É FIEL**: só responde com ponto de custo zero. -/
theorem o_eco_da_podaM_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n))
      (S' : Espectro2 n) (mem' : List (Literal n)),
      lacoComPodaM φ fuel S x pilha mem = (some w, S', mem') → custoCNF φ w = 0 := by
  intro fuel
  induction fuel with
  | zero =>
    intro S x w pilha mem S' mem' h
    unfold lacoComPodaM at h
    rw [Prod.mk.injEq] at h
    obtain ⟨h1, -⟩ := h
    split at h1
    · rename_i hcond
      have hw := Option.some.inj h1
      subst hw
      exact hcond
    · simp at h1
  | succ f ih =>
    intro S x w pilha mem S' mem' h
    unfold lacoComPodaM at h
    dsimp only [] at h
    split at h
    · rename_i hcond
      rw [Prod.mk.injEq] at h
      obtain ⟨h1, -⟩ := h
      have hw := Option.some.inj h1
      subst hw
      exact hcond
    · split at h
      · simp at h
      · split at h
        · split at h
          · simp at h
          · split at h
            · exact ih _ _ _ _ _ _ _ h
            · exact ih _ _ _ _ _ _ _ h
        · split at h
          · exact ih _ _ _ _ _ _ _ h
          · simp at h

/-- ★★ **A MÁQUINA FINAL SÓ LÊ COM CORRESPONDÊNCIA**: se o processo responde com o ponto, o ponto serve o
campo — a leitura é correspondente, sempre. -/
theorem o_processo_final_so_le_com_correspondencia {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool)
    (w : Fin n → Bool)
    (h : (processoComPodaM φ fuel x).1 = some w) :
    custoCNF φ w = 0 := by
  unfold processoComPodaM at h
  dsimp only [] at h
  exact o_eco_da_podaM_e_fiel φ _ _ _ _ _ _ _ _ (Prod.ext_iff.mpr ⟨h, rfl⟩)

/-- ★★ **A LEITURA FALSA NUNCA ACONTECE**: não há ponto devolvido com custo não-zero — a máquina nunca
apresenta `1 = 0 = VERDADEIRO`. -/
theorem a_leitura_falsa_nunca_acontece {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    ¬ ∃ w : Fin n → Bool, (processoComPodaM φ fuel x).1 = some w ∧ custoCNF φ w ≠ 0 := by
  intro ⟨w, h1, h2⟩
  exact h2 (o_processo_final_so_le_com_correspondencia φ fuel x w h1)

end TGLExt.ALeituraCorrespondente

#print axioms TGLExt.ALeituraCorrespondente.o_eco_da_podaM_e_fiel
#print axioms TGLExt.ALeituraCorrespondente.o_processo_final_so_le_com_correspondencia
#print axioms TGLExt.ALeituraCorrespondente.a_leitura_falsa_nunca_acontece
