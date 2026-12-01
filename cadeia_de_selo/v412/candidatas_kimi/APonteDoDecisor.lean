import AContagemDaTensaoMinima
import APonteAoTM2

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A ponte do decisor: o processo da tensão mínima e o alvo do fechamento computacional

[do Kimi, 24/11/2026, R0 — a correspondência entre a máquina da casa e o alvo da gerência]

## De onde vem

A gerência fixou o alvo certo (`AAlvoDoFechamentoComputacional`, v415): a máquina TM2 que recebe SÓ a
fórmula na fita — sem testemunha — e devolve em tempo polinomial se ela é satisfazível. Esta pedra prova
a correspondência de DECISÃO: o processo da tensão mínima da casa responde exatamente o problema da fita.
O que falta para fechar o alvo fica nomeado ao fim: a simulação TM2 do processo (os passos são contados e
limitados — pedras 49/55/57 —; a simulação formal é o trabalho que resta) e o gate.

## O que fica provado nesta pedra

1. `satNaFitaLocal` [DEF] — a fórmula da fita é satisfazível (a forma do alvo).
2. ★ `satNaFitaLocal_da_casa` — a fórmula escrita na fita é satisfazível se e somente se `SAT φ` (a
   ponte dos dois lados, re-provada nesta oficina).
3. ★★ `o_processo_e_o_alvo_se_correspondem` — **sob o gate, o processo da tensão mínima ecoa se e somente
   se a fórmula da fita é satisfazível**: a máquina da casa decide o problema do alvo.

## O que NÃO se afirma

* O gate (a escolha da literal limpa preservar a luz) segue nomeado — o conteúdo residual.
* A simulação TM2 do processo (o algoritmo GF(2)+campo rodando na máquina padrão em tempo polinomial) é
  trabalho nomeado, não feito aqui.
* Nada sobre a natureza.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.APonteDoDecisor

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.APonteAoTM2

/-- [DEF] A fórmula da fita é satisfazível (a forma do alvo da gerência). -/
def satNaFitaLocal (φf : List (List (ℕ × Bool))) : Prop :=
  ∃ bits : List Bool, verificaNaFita φf bits = true

/-- ★ **A FÓRMULA DA FITA É A DA CASA**: a escrita na fita é satisfazível se e somente se `SAT φ`. -/
theorem satNaFitaLocal_da_casa {n : ℕ} (φ : CNF n) :
    satNaFitaLocal (aFormulaNaFita φ) ↔ SAT φ := by
  constructor
  · rintro ⟨bits, hb⟩
    -- a testemunha da casa: o bit i lido da fita (fora: falso)
    refine ⟨fun i => (bits[(i : ℕ)]?).getD false, ?_⟩
    intro C hC
    unfold verificaNaFita aFormulaNaFita at hb
    rw [List.all_eq_true] at hb
    have hc := hb _ (List.mem_map.mpr ⟨C, hC, rfl⟩)
    rw [List.any_map, List.any_eq_true] at hc
    obtain ⟨l, hl, hle⟩ := hc
    unfold satisfeita
    rw [List.any_eq_true]
    refine ⟨l, hl, ?_⟩
    -- o bit da fita bate: a literal vale na testemunha da casa
    have hbit : bits[(l.var : ℕ)]? = some l.pos := by
      have h2 := hle
      simp only [Function.comp_apply, beq_iff_eq] at h2
      exact h2
    unfold Literal.vale
    simp [hbit]
  · rintro ⟨x, hx⟩
    refine ⟨aAtribuicaoNaFita x, ?_⟩
    rw [a_verificacao_na_fita_e_a_da_casa]
    exact decide_eq_true ((custo_zero_sse_toda_satisfeita φ x).mpr hx)

/-- ★★ **O PROCESSO E O ALVO SE CORRESPONDEM**: sob o gate, o processo da tensão mínima ecoa se e somente
se a fórmula da fita é satisfazível. A máquina da casa decide o problema do alvo. -/
theorem o_processo_e_o_alvo_se_correspondem {n : ℕ} (φ : CNF n)
    (hgate : ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
      serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
      retornoUtil S l = true → condenadaNoCampo φ S l = false →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
        serveEq y (mascaraDeLiteral l, valorDeLiteral l)) :
    ((processoDaTensaoMinima φ (n + 1) (fun _ => false)).1.isSome = true)
      ↔ satNaFitaLocal (aFormulaNaFita φ) := by
  constructor
  · intro h
    -- o eco é a luz: SAT φ
    rw [Option.isSome_iff_exists] at h
    obtain ⟨w, hw⟩ := h
    -- o processo é o laço: a fidelidade dá custo zero
    unfold processoDaTensaoMinima at hw
    dsimp only [] at hw
    have hpar : lacoDaTensaoMinima φ (n + 1) (fechoDoCampo φ (n + 2) [])
        (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) []))
        = (some w, (lacoDaTensaoMinima φ (n + 1) (fechoDoCampo φ (n + 2) [])
          (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) []))).2) := by
      rw [← hw]
    have hw0 := o_eco_da_tensao_minima_e_fiel φ (n + 1) _ _ w _ hpar
    exact (satNaFitaLocal_da_casa φ).mpr ⟨w, (custoCNF_zero_sse φ w).mp hw0⟩
  · intro h
    -- a fita satisfazível é a luz da casa; a montagem dá o eco
    have hSAT := (satNaFitaLocal_da_casa φ).mp h
    obtain ⟨x, hx⟩ := hSAT
    have hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 :=
      ⟨x, (custoCNF_zero_sse φ x).mpr hx⟩
    exact o_processo_minimo_completo_ecoa φ hgate hluz

end TGLExt.APonteDoDecisor

#print axioms TGLExt.APonteDoDecisor.satNaFitaLocal_da_casa
#print axioms TGLExt.APonteDoDecisor.o_processo_e_o_alvo_se_correspondem
