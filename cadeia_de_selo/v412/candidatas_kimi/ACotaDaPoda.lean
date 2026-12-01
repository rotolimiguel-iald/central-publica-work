import ACompletudeDaPoda

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A cota da poda: o peso da árvore de revisões (a FASE B) — a maquinaria

[do Kimi, 26/11/2026, R0 — a contagem depois da completude do contorno]

A árvore de revisões é estática: cada nó (espectro) tem os seus filhos computáveis (as portas limpas da
primeira cláusula sem par do poço ressurreto, com a convenção de chegada do laço: o ponto é sempre o
ressurreto do espectro). O peso é `1 + Σ filhos`, bem-fundado porque a porta registrada é sempre eixo
novo (`oEscalonado_cresce_um_com_retorno` + `oEscalonado_length_le`). O passo do laço consome peso: na
morte, o peso do nó se reparte entre o filho descido e as portas que restam; na revisão, a porta
consumida carrega a sua subárvore e as entradas mortas pesam 0 — a poda é contabilmente gratuita.
-/

namespace TGLExt.ACotaDaPoda

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore
open TGLExt.AFamiliaProfunda TGLExt.ADescidaPinadaEmMemoria TGLExt.ALeituraCorrespondente
open TGLExt.OAlgoritmoPenP TGLExt.OLivroConsultado TGLExt.ODentroOuMorto TGLExt.ACompletudeDaPoda

/-- [DEF] Os filhos do nó: as portas limpas da primeira cláusula sem par do poço ressurreto. -/
def filhosDaPoda {n : ℕ} (φ : CNF n) (S : Espectro2 n) : List (Literal n) :=
  let w := (descerGenerico passoFiel φ S φ.length ([], ressurreicaoConstrutiva S)).2
  if custoCNF φ w = 0 then []
  else match primeiraSemPar φ w with
    | none => []
    | some C => limpasDe φ S C

/-- [DEF] ★ O PESO DO NÓ: 1 + a soma dos filhos. Bem-fundado: a porta é sempre eixo novo. -/
def pesoDaPoda {n : ℕ} (φ : CNF n) (S : Espectro2 n) : ℕ :=
  1 + ((filhosDaPoda φ S).attach.map (fun ⟨l, _⟩ =>
    pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).sum
termination_by (n + 1) - (oEscalonado S).length
decreasing_by
  simp_wf
  rename_i hl
  have hret : retornoUtil S l = true := by
    unfold filhosDaPoda at hl
    dsimp only [] at hl
    split at hl
    · exact absurd hl List.not_mem_nil
    · split at hl
      · exact absurd hl List.not_mem_nil
      · rename_i C hC
        exact retornoUtil_das_limpas φ S C l hl
  have h1 := oEscalonado_cresce_um_com_retorno S l hret
  have h2 := oEscalonado_length_le S
  omega

/-- A mesma literal é reflexiva. -/
theorem mesmaLiteral_refl {n : ℕ} (a : Literal n) : mesmaLiteral a a = true := by
  simp [mesmaLiteral]

/-- O attach com a prova esquecida é o map simples. -/
theorem map_attach_peso {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n)) :
    (D.attach.map (fun x => pesoDaPoda φ (S ++ [(mascaraDeLiteral x.1, valorDeLiteral x.1)]))).sum
      = (D.map (fun l => pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).sum := by
  have h : (fun x : {l // l ∈ D} =>
        pesoDaPoda φ (S ++ [(mascaraDeLiteral x.1, valorDeLiteral x.1)]))
      = (fun l => pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])) ∘ Subtype.val := rfl
  rw [h, ← List.map_map, List.attach_map_subtype_val]

/-- [DEF] O peso dos filhos de uma lista de portas: a soma dos pesos das subárvores. -/
def pesoDosFilhos {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n)) : ℕ :=
  (D.map (fun l => pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).sum

/-- O peso dos filhos na cabeça: a cons soma. -/
theorem pesoDosFilhos_cons {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Literal n)
    (D : List (Literal n)) :
    pesoDosFilhos φ S (a :: D) =
      pesoDaPoda φ (S ++ [(mascaraDeLiteral a, valorDeLiteral a)]) + pesoDosFilhos φ S D := rfl

/-- O peso dos filhos da lista vazia é nulo. -/
theorem pesoDosFilhos_nil {n : ℕ} (φ : CNF n) (S : Espectro2 n) : pesoDosFilhos φ S [] = 0 := rfl

/-- ★ A recorrência do peso na forma simples (sem o attach). -/
theorem pesoDaPoda_eq {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    pesoDaPoda φ S = 1 + pesoDosFilhos φ S (filhosDaPoda φ S) := by
  rw [pesoDaPoda]
  unfold pesoDosFilhos
  congr 1
  exact map_attach_peso φ S _

/-- ★ O peso é positivo. -/
theorem pesoDaPoda_pos {n : ℕ} (φ : CNF n) (S : Espectro2 n) : 1 ≤ pesoDaPoda φ S := by
  rw [pesoDaPoda_eq]
  omega

/-- [DEF] O peso da pilha: a soma dos pesos das portas que restam em cada entrada. As entradas mortas
(sem portas) pesam 0 — a poda é contabilmente gratuita. -/
def pesoDaPilha {n : ℕ} (φ : CNF n) : List (Espectro2 n × List (Literal n)) → ℕ
  | [] => 0
  | (S', D) :: p => pesoDosFilhos φ S' D + pesoDaPilha φ p

/-- O peso da pilha de uma entrada morta é nulo. -/
theorem pesoDaPilha_morta {n : ℕ} (φ : CNF n) (S' : Espectro2 n)
    (p : List (Espectro2 n × List (Literal n))) :
    pesoDaPilha φ ((S', []) :: p) = pesoDaPilha φ p := by
  show pesoDosFilhos φ S' [] + pesoDaPilha φ p = pesoDaPilha φ p
  rw [pesoDosFilhos_nil, Nat.zero_add]

/-- As entradas mortas à frente não pesam: a pilha delas é a pilha do resto. -/
theorem pesoDaPilha_antes {n : ℕ} (φ : CNF n) :
    ∀ (antes resto : List (Espectro2 n × List (Literal n))),
      (∀ e ∈ antes, e.2 = []) → pesoDaPilha φ (antes ++ resto) = pesoDaPilha φ resto := by
  intro antes
  induction antes with
  | nil => intro resto h; rfl
  | cons e p ih =>
    intro resto h
    obtain ⟨S₁, D₁⟩ := e
    have hD : D₁ = [] := h (S₁, D₁) List.mem_cons_self
    have hrest : ∀ e ∈ p, e.2 = [] := fun e₁ he => h e₁ (List.mem_cons_of_mem _ he)
    rw [List.cons_append]
    show pesoDosFilhos φ S₁ D₁ + pesoDaPilha φ (p ++ resto) = pesoDaPilha φ resto
    rw [hD, pesoDosFilhos_nil, ih resto hrest, Nat.zero_add]

/-- O peso dos filhos de uma sublista não passa do da lista. -/
theorem pesoDosFilhos_sublist {n : ℕ} (φ : CNF n) (S : Espectro2 n) {D₁ D₂ : List (Literal n)}
    (h : List.Sublist D₁ D₂) : pesoDosFilhos φ S D₁ ≤ pesoDosFilhos φ S D₂ := by
  induction h with
  | slnil => simp [pesoDosFilhos]
  | cons a h ih =>
    rw [pesoDosFilhos_cons]
    exact Nat.le_trans ih (Nat.le_add_left _ _)
  | cons_cons a h ih =>
    rw [pesoDosFilhos_cons, pesoDosFilhos_cons]
    exact Nat.add_le_add_left ih _

/-- ★ A CONTABILIDADE DA PORTA CONSUMIDA: consumir a porta l (ela e as suas cópias saem no filtro) tira
do peso dos filhos pelo menos o peso da subárvore de l. -/
theorem pesoDosFilhos_filter_le {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n))
    (l : Literal n) (hl : l ∈ D) :
    pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) +
      pesoDosFilhos φ S (D.filter (fun q => !mesmaLiteral q l)) ≤ pesoDosFilhos φ S D := by
  induction D with
  | nil => exact absurd hl List.not_mem_nil
  | cons a as ih =>
    rw [List.mem_cons] at hl
    cases hma : mesmaLiteral a l with
    | true =>
      have hal : a = l := mesmaLiteral_eq _ _ hma
      subst hal
      rw [List.filter_cons_of_neg (by simp [mesmaLiteral_refl])]
      rw [pesoDosFilhos_cons]
      exact Nat.add_le_add_left (pesoDosFilhos_sublist φ S (List.filter_sublist)) _
    | false =>
      rw [List.filter_cons_of_pos (by simp [hma])]
      cases hl with
      | inl hla =>
        subst hla
        rw [mesmaLiteral_refl] at hma
        simp at hma
      | inr hmem =>
        rw [pesoDosFilhos_cons, pesoDosFilhos_cons]
        have hih := ih hmem
        omega

/-! ## O motor fundido: a luz e a contagem -/

/-- O alinhamento: no ramo de morte, os filhos do nó são as limpas computadas pelo laço (a convenção de
chegada é o ressurreto). -/
theorem filhosDaPoda_eq_limpas {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n)
    (hcusto : custoCNF φ (descerGenerico passoFiel φ S φ.length ([], ressurreicaoConstrutiva S)).2 ≠ 0)
    (hC : primeiraSemPar φ (descerGenerico passoFiel φ S φ.length ([], ressurreicaoConstrutiva S)).2
      = some C) :
    filhosDaPoda φ S = limpasDe φ S C := by
  unfold filhosDaPoda
  dsimp only []
  rw [if_neg hcusto, hC]

/-- ★★★ **A PODA DECIDE COM A COTA** — o motor fundido: com o invariante da luz, as portas da pilha
como filhos e o combustível cobrindo o peso, o laço ecoa ou cala honestamente (o terminal, com o
invariante intacto). A fome é impossível: cada passo consome pelo menos 1 de peso. -/
theorem a_poda_decide_com_a_cota {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (res : Option (Fin n → Bool)) (S' : Espectro2 n),
      x = ressurreicaoConstrutiva S →
      EstadoDaLuzComPoda φ S x pilha →
      (∀ e ∈ pilha, ∀ d ∈ e.2, d ∈ filhosDaPoda φ e.1) →
      pesoDaPoda φ S + pesoDaPilha φ pilha ≤ fuel →
      lacoComPodaDefinitiva φ fuel S x pilha = (res, S') →
      res.isSome = true ∨
      (∃ (S₀ : Espectro2 n) (pilha₀ : List (Espectro2 n × List (Literal n))) (C : Clausula n),
        EstadoDaLuzComPoda φ S₀ (ressurreicaoConstrutiva S₀) pilha₀ ∧ C ∈ φ ∧
        satisfeita C (descerGenerico passoFiel φ S₀ φ.length ([], ressurreicaoConstrutiva S₀)).2
          = false ∧
        limpasDe φ S₀ C = [] ∧ revisar φ pilha₀ = none) := by
  intro fuel
  induction fuel with
  | zero =>
    intro S x pilha res S' hx hI hfilhos hcomb h
    exfalso
    have hpos := pesoDaPoda_pos φ S
    omega
  | succ f ih =>
    intro S x pilha res S' hx hI hfilhos hcomb h
    unfold lacoComPodaDefinitiva at h
    dsimp only [] at h
    split at h
    · -- o eco
      rename_i hcusto
      rw [Prod.mk.injEq] at h
      obtain ⟨h1, -⟩ := h
      left
      rw [← h1]
      rfl
    · rename_i hcusto
      split at h
      · -- a primeiraSemPar não cala com custo fora do zero
        rename_i hsem
        exfalso
        have his := a_primeira_sem_par_existe φ _ hcusto
        rw [hsem] at his
        simp at his
      · rename_i C hC
        split at h
        · -- o detector disparou: a revisão
          rename_i hlimp
          split at h
          · -- ★ O TERMINAL — o silêncio honesto, com o invariante
            rename_i hrev
            right
            obtain ⟨hCφ, hCfalha⟩ := a_primeira_sem_par_mem φ _ C hC
            exact ⟨S, pilha, C, hx ▸ hI, hCφ, by rw [← hx]; exact hCfalha, hlimp, hrev⟩
          · -- a revisão achou a primeira entrada viva: manutenção + contabilidade
            rename_i S₁ r pilha₁ hrev
            obtain ⟨antes, depois, restantes, heq, hantes, hr, hq⟩ := revisar_some φ _ _ _ _ hrev
            have hentrada : (S₁, restantes) ∈ pilha := by
              rw [heq]
              exact List.mem_append_right _ List.mem_cons_self
            have hret : retornoUtil S₁ r = true := hI.portasLimpas _ hentrada r hr
            have hhab₁ : ∃ z : Fin n → Bool, serveEspectro2 z S₁ = true :=
              hI.pilhaHabitada _ hentrada
            have hhab : ∃ z : Fin n → Bool,
                serveEspectro2 z (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)]) = true :=
              a_porta_limpa_mantem_a_casa S₁ r hhab₁ hret
            have hI' : EstadoDaLuzComPoda φ (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                (ressurreicaoConstrutiva (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)])) pilha₁ := by
              refine ⟨?_, o_solver_serve _ hhab, hhab, ?_, ?_⟩
              · cases hI.luz with
                | inl hluz =>
                  exfalso
                  have hpoco : serveEspectro2
                      (descerGenerico passoFiel φ S φ.length ([], x)).2 S = true :=
                    o_poco_fiel_serve φ S x hI.pocoServe
                  obtain ⟨hCφ, hCfalha⟩ := a_primeira_sem_par_mem φ _ C hC
                  exact a_luz_exige_limpa φ S _ C hpoco hCfalha hCφ hluz hlimp
                | inr hna =>
                  obtain ⟨e, he, r₀, hr₀, y, hy0, hyserve⟩ := hna
                  rw [heq] at he
                  rw [List.mem_append, List.mem_cons] at he
                  cases he with
                  | inl hantes_mem =>
                    exfalso
                    have hvazio := hantes e hantes_mem
                    rw [hvazio] at hr₀
                    exact List.not_mem_nil hr₀
                  | inr hresto =>
                    cases hresto with
                    | inl hhead =>
                      have heq2 : e = (S₁, restantes) := hhead
                      cases hms : mesmaLiteral r₀ r with
                      | true =>
                        have hrr : r₀ = r := mesmaLiteral_eq _ _ hms
                        have he1 : e.1 = S₁ := by rw [heq2]
                        left
                        refine ⟨y, hy0, ?_⟩
                        have hserve : e.1 ++ [(mascaraDeLiteral r₀, valorDeLiteral r₀)] =
                            S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)] := by
                          rw [he1, hrr]
                        rw [hserve] at hyserve
                        exact hyserve
                      | false =>
                        right
                        have hrf : r₀ ∈ restantes.filter (fun q => !mesmaLiteral q r) := by
                          rw [List.mem_filter]
                          exact ⟨by rw [heq2] at hr₀; exact hr₀, by rw [hms]; rfl⟩
                        refine ⟨(S₁, restantes.filter (fun q => !mesmaLiteral q r)), ?_, r₀, hrf,
                          y, hy0, ?_⟩
                        · rw [hq]
                          exact List.mem_cons_self
                        · rw [heq2] at hyserve
                          exact hyserve
                    | inr hdepois =>
                      right
                      exact ⟨e, by rw [hq]; exact List.mem_cons_of_mem _ hdepois, r₀, hr₀, y, hy0,
                        hyserve⟩
              · intro e he
                rw [hq] at he
                rw [List.mem_cons] at he
                cases he with
                | inl hh =>
                  rw [hh]
                  exact hhab₁
                | inr hh =>
                  exact hI.pilhaHabitada e (by
                    rw [heq]
                    exact List.mem_append_right _ (List.mem_cons_of_mem _ hh))
              · intro e he r₁ hr₁
                rw [hq] at he
                rw [List.mem_cons] at he
                cases he with
                | inl hh =>
                  subst hh
                  exact hI.portasLimpas _ hentrada r₁ (List.mem_of_mem_filter hr₁)
                | inr hh =>
                  exact hI.portasLimpas e (by
                    rw [heq]
                    exact List.mem_append_right _ (List.mem_cons_of_mem _ hh)) r₁ hr₁
            have hfilhos' : ∀ e ∈ pilha₁, ∀ d ∈ e.2, d ∈ filhosDaPoda φ e.1 := by
              intro e he d hd
              rw [hq] at he
              rw [List.mem_cons] at he
              cases he with
              | inl hh =>
                subst hh
                exact hfilhos _ hentrada d (List.mem_of_mem_filter hd)
              | inr hh =>
                exact hfilhos e (by
                  rw [heq]
                  exact List.mem_append_right _ (List.mem_cons_of_mem _ hh)) d hd
            have hconta : pesoDaPoda φ (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)]) +
                pesoDaPilha φ pilha₁ ≤ f := by
              have hle := pesoDosFilhos_filter_le φ S₁ restantes r hr
              have halign : filhosDaPoda φ S = [] := by
                have hcustoR : custoCNF φ (descerGenerico passoFiel φ S φ.length
                    ([], ressurreicaoConstrutiva S)).2 ≠ 0 := by
                  rw [← hx]
                  exact hcusto
                have hCR : primeiraSemPar φ (descerGenerico passoFiel φ S φ.length
                    ([], ressurreicaoConstrutiva S)).2 = some C := by
                  rw [← hx]
                  exact hC
                have h2 := filhosDaPoda_eq_limpas φ S C hcustoR hCR
                rw [h2, hlimp]
              have hpesoS : pesoDaPoda φ S = 1 := by
                rw [pesoDaPoda_eq, halign, pesoDosFilhos_nil]
              have hpilha : pesoDaPilha φ pilha =
                  pesoDosFilhos φ S₁ restantes + pesoDaPilha φ depois := by
                rw [heq, pesoDaPilha_antes φ antes _ hantes]
                rfl
              rw [hq]
              show pesoDaPoda φ (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)]) +
                  (pesoDosFilhos φ S₁ (List.filter (fun q => !mesmaLiteral q r) restantes) +
                    pesoDaPilha φ depois) ≤ f
              omega
            have hih := ih _ _ _ _ _ rfl hI' hfilhos' hconta h
            cases hih with
            | inl heco => exact Or.inl heco
            | inr hterm => exact Or.inr hterm
        · -- a morte com registro: manutenção + contabilidade no empilhar
          rename_i l₀ ls hlimp
          split at h
          · rename_i l hl
            have hlmem : l ∈ limpasDe φ S C := by
              have h2 := o_melhor_de_mem φ S _ _ hl
              rwa [← hlimp] at h2
            have hret : retornoUtil S l = true := retornoUtil_das_limpas φ S C l hlmem
            have hhab : ∃ z : Fin n → Bool,
                serveEspectro2 z (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true :=
              a_porta_limpa_mantem_a_casa S l hI.habitada hret
            have hI' : EstadoDaLuzComPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
                (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
                ((S, (l₀ :: ls).filter (fun q => !mesmaLiteral q l)) :: pilha) := by
              refine ⟨?_, o_solver_serve _ hhab, hhab, ?_, ?_⟩
              · cases hI.luz with
                | inl hluz =>
                  obtain ⟨y, hy0, hys⟩ := hluz
                  have hpoco : serveEspectro2
                      (descerGenerico passoFiel φ S φ.length ([], x)).2 S = true :=
                    o_poco_fiel_serve φ S x hI.pocoServe
                  obtain ⟨hCφ, hCfalha⟩ := a_primeira_sem_par_mem φ _ C hC
                  obtain ⟨l', hl'l, hl'y⟩ := a_porta_da_luz_nas_limpas φ S _ C hCφ hpoco hCfalha y
                    hy0 hys
                  cases hsy : serveEspectro2 y (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) with
                  | true =>
                    exact Or.inl ⟨y, hy0, hsy⟩
                  | false =>
                    have hlv : l.vale y = false := by
                      cases hvl : l.vale y with
                      | true =>
                        rw [serveEspectro2_append_de_vale S y l hys hvl] at hsy
                        exact Bool.noConfusion hsy
                      | false => rfl
                    have hfilt : (!mesmaLiteral l' l) = true :=
                      a_porta_viva_sobrevive_ao_filtro l' l y hl'y hlv
                    have hl'f : l' ∈ (l₀ :: ls).filter (fun q => !mesmaLiteral q l) := by
                      rw [List.mem_filter]
                      exact ⟨by rwa [hlimp] at hl'l, hfilt⟩
                    exact Or.inr ⟨(S, (l₀ :: ls).filter (fun q => !mesmaLiteral q l)),
                      List.mem_cons_self, l', hl'f, y, hy0,
                      serveEspectro2_append_de_vale S y l' hys hl'y⟩
                | inr hna =>
                  obtain ⟨e, he, r₀, hr₀, y, hy0, hyserve⟩ := hna
                  exact Or.inr ⟨e, List.mem_cons_of_mem _ he, r₀, hr₀, y, hy0, hyserve⟩
              · intro e he
                rw [List.mem_cons] at he
                cases he with
                | inl hh =>
                  rw [hh]
                  exact hI.habitada
                | inr hh =>
                  exact hI.pilhaHabitada e hh
              · intro e he r₁ hr₁
                rw [List.mem_cons] at he
                cases he with
                | inl hh =>
                  subst hh
                  exact retornoUtil_das_limpas φ S C r₁ (by
                    have h2 := List.mem_of_mem_filter hr₁
                    rwa [← hlimp] at h2)
                | inr hh =>
                  exact hI.portasLimpas e hh r₁ hr₁
            have hfilhos' : ∀ e ∈ (S, (l₀ :: ls).filter (fun q => !mesmaLiteral q l)) :: pilha,
                ∀ d ∈ e.2, d ∈ filhosDaPoda φ e.1 := by
              intro e he d hd
              rw [List.mem_cons] at he
              cases he with
              | inl hh =>
                subst hh
                have halign : filhosDaPoda φ S = l₀ :: ls := by
                  have hcustoR : custoCNF φ (descerGenerico passoFiel φ S φ.length
                      ([], ressurreicaoConstrutiva S)).2 ≠ 0 := by
                    rw [← hx]
                    exact hcusto
                  have hCR : primeiraSemPar φ (descerGenerico passoFiel φ S φ.length
                      ([], ressurreicaoConstrutiva S)).2 = some C := by
                    rw [← hx]
                    exact hC
                  have h2 := filhosDaPoda_eq_limpas φ S C hcustoR hCR
                  rw [h2, hlimp]
                rw [halign]
                exact List.mem_of_mem_filter (show d ∈ List.filter (fun q => !mesmaLiteral q l)
                  (l₀ :: ls) from hd)
              | inr hh =>
                exact hfilhos e hh d hd
            have hconta : pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) +
                pesoDaPilha φ ((S, (l₀ :: ls).filter (fun q => !mesmaLiteral q l)) :: pilha)
                ≤ f := by
              have hle := pesoDosFilhos_filter_le φ S (l₀ :: ls) l (o_melhor_de_mem φ S _ _ hl)
              have hW : pesoDaPoda φ S = 1 + pesoDosFilhos φ S (l₀ :: ls) := by
                rw [pesoDaPoda_eq]
                have halign : filhosDaPoda φ S = l₀ :: ls := by
                  have hcustoR : custoCNF φ (descerGenerico passoFiel φ S φ.length
                      ([], ressurreicaoConstrutiva S)).2 ≠ 0 := by
                    rw [← hx]
                    exact hcusto
                  have hCR : primeiraSemPar φ (descerGenerico passoFiel φ S φ.length
                      ([], ressurreicaoConstrutiva S)).2 = some C := by
                    rw [← hx]
                    exact hC
                  have h2 := filhosDaPoda_eq_limpas φ S C hcustoR hCR
                  rw [h2, hlimp]
                rw [halign]
              show pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) +
                  (pesoDosFilhos φ S ((l₀ :: ls).filter (fun q => !mesmaLiteral q l)) +
                    pesoDaPilha φ pilha) ≤ f
              omega
            have hih := ih _ _ _ _ _ rfl hI' hfilhos' hconta h
            cases hih with
            | inl heco => exact Or.inl heco
            | inr hterm => exact Or.inr hterm
          · rename_i hm
            exfalso
            have hnn := o_melhor_de_nao_vazio φ S (l₀ :: ls) (List.cons_ne_nil _ _)
            rw [hm] at hnn
            simp at hnn

/-- ★★★ **A PODA DEFINITIVA DECIDE SAT COM A COTA**: com a luz na fórmula e o combustível cobrindo o
peso da árvore do fecho, o processo com a poda definitiva ECOA. A fome é impossível (a cota), o terminal
é impossível (o bootstrap) — resta o eco. A completude do contorno e a completude da contagem, fechadas
juntas. -/
theorem a_poda_definitiva_decide_sat {n : ℕ} (φ : CNF n) (hSAT : SAT φ) (fuel : ℕ)
    (hcomb : pesoDaPoda φ (fechoDoCampo φ (n + 2) []) ≤ fuel) :
    (processoComPodaDefinitivo φ fuel (fun _ => false)).1.isSome = true := by
  generalize hp : processoComPodaDefinitivo φ fuel (fun _ => false) = R
  obtain ⟨res, S'⟩ := R
  cases res with
  | some w => rfl
  | none =>
    exfalso
    unfold processoComPodaDefinitivo at hp
    dsimp only [] at hp
    have hI₀ := o_estado_inicial_tem_luz_poda φ hSAT
    have hcomb' : pesoDaPoda φ (fechoDoCampo φ (n + 2) []) + pesoDaPilha φ [] ≤ fuel := by
      have h0 : pesoDaPilha φ ([] : List (Espectro2 n × List (Literal n))) = 0 := rfl
      rw [h0]
      omega
    have hmain := a_poda_decide_com_a_cota φ fuel _ _ [] _ _ rfl hI₀ (by
      intro e he
      exact absurd he List.not_mem_nil) hcomb' hp
    cases hmain with
    | inl heco => simp at heco
    | inr hterm =>
      obtain ⟨S₀, pilha₀, C, hI₀', hCφ, hfalha, hlimp, hrev⟩ := hterm
      exact o_terminal_da_poda_impossivel φ S₀ _ pilha₀ C hI₀' hCφ hfalha hlimp hrev

/-! ## A forma fechada: o peso é exponencial no pior caso (a honestidade da casa) -/

/-- [DEF] A cláusula máxima da fórmula. -/
def clausulaMax {n : ℕ} (φ : CNF n) : ℕ := φ.foldr (fun C acc => max C.length acc) 0

/-- A cláusula máxima na cons. -/
theorem clausulaMax_cons {n : ℕ} (C₀ : Clausula n) (cs : CNF n) :
    clausulaMax (C₀ :: cs) = max C₀.length (clausulaMax cs) := rfl

/-- A cláusula da fórmula não passa da máxima. -/
theorem clausulaMax_ge {n : ℕ} (φ : CNF n) (C : Clausula n) (hC : C ∈ φ) :
    C.length ≤ clausulaMax φ := by
  induction φ with
  | nil => exact absurd hC List.not_mem_nil
  | cons C₀ cs ih =>
    rw [List.mem_cons] at hC
    rw [clausulaMax_cons]
    cases hC with
    | inl hh => subst hh; exact Nat.le_max_left _ _
    | inr hh => exact Nat.le_trans (ih hh) (Nat.le_max_right _ _)

/-- O número de filhos não passa da cláusula máxima. -/
theorem filhosDaPoda_length {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    (filhosDaPoda φ S).length ≤ clausulaMax φ := by
  unfold filhosDaPoda
  dsimp only []
  split
  · simp
  · split
    · simp
    · rename_i C hC
      exact Nat.le_trans (List.length_filter_le _ _)
        (clausulaMax_ge φ C (a_primeira_sem_par_mem _ _ _ hC).1)

/-- A soma dos filhos limitada pela cota uniforme vezes o comprimento. -/
theorem pesoDosFilhos_le_mul {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n)) (X : ℕ)
    (h : ∀ l ∈ D, pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) ≤ X) :
    pesoDosFilhos φ S D ≤ D.length * X := by
  induction D with
  | nil => simp [pesoDosFilhos]
  | cons a as ih =>
    rw [pesoDosFilhos_cons, List.length_cons]
    have ha := h a List.mem_cons_self
    have has := ih (fun l hl => h l (List.mem_cons_of_mem _ hl))
    rw [Nat.add_mul, Nat.one_mul]
    omega

/-- ★★ **A FORMA FECHADA**: o peso da árvore não passa de (a cláusula máxima + 1) elevado à profundidade
restante + 1 — exponencial no pior caso. A contagem honesta da casa: a pergunta de Clay não se move; o
que se fecha é que a poda definitiva DECIDE dentro da cota medida. (Indução forte na medida do
escalonado.) -/
theorem a_cota_da_poda_e_exponencial {n : ℕ} (φ : CNF n) :
    ∀ (m : ℕ) (S : Espectro2 n), (n + 1) - (oEscalonado S).length = m →
      pesoDaPoda φ S ≤ (clausulaMax φ + 1) ^ (m + 1) := by
  intro m
  induction m using Nat.strong_induction_on with
  | h m ih =>
    intro S hm
    rw [pesoDaPoda_eq]
    have h2 := oEscalonado_length_le S
    have hpasso : ∀ l ∈ filhosDaPoda φ S,
        pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) ≤ (clausulaMax φ + 1) ^ m := by
      intro l hl
      have hret : retornoUtil S l = true := by
        unfold filhosDaPoda at hl
        dsimp only [] at hl
        split at hl
        · exact absurd hl List.not_mem_nil
        · split at hl
          · exact absurd hl List.not_mem_nil
          · rename_i C hC
            exact retornoUtil_das_limpas φ S C l hl
      have h1 := oEscalonado_cresce_um_com_retorno S l hret
      have hmS : (n + 1) - ((oEscalonado S).length + 1) + 1 = m := by omega
      have hih := ih ((n + 1) - ((oEscalonado S).length + 1)) (by omega)
        (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) (by rw [h1])
      rw [hmS] at hih
      exact hih
    have hsum := pesoDosFilhos_le_mul φ S _ _ hpasso
    have hlen := filhosDaPoda_length φ S
    have hM : 1 ≤ (clausulaMax φ + 1) ^ m := Nat.one_le_pow _ _ (Nat.succ_pos _)
    have hmul : (filhosDaPoda φ S).length * (clausulaMax φ + 1) ^ m ≤
        clausulaMax φ * (clausulaMax φ + 1) ^ m := Nat.mul_le_mul hlen (Nat.le_refl _)
    rw [Nat.pow_succ, Nat.mul_add, Nat.mul_one,
      Nat.mul_comm ((clausulaMax φ + 1) ^ m) (clausulaMax φ)]
    omega

/-- A forma fechada no ponto: a cota em função do espectro. -/
theorem a_cota_da_poda_fechada {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    pesoDaPoda φ S ≤ (clausulaMax φ + 1) ^ ((n + 1) - (oEscalonado S).length + 1) :=
  a_cota_da_poda_e_exponencial φ _ S rfl


/-! ## As medidas da cota (os pesos medidos pelo código nativo, sonda_pesos) -/

/-- ★★ **A MEDIDA DA COTA NA TESTEMUNHA**: a árvore da testemunha do ciclo pesa 2 — e dentro do peso a
poda definitiva cala (o silêncio honesto). Onde o laço velho girava para sempre, a poda definitiva
decide com a cota exata. -/
theorem a_medida_a_cota_basta_na_testemunha :
    (processoComPodaDefinitivo phiCicloDaPoda 2 (fun _ => false)).1 = none := by
  decide

/-- ★★ **A MEDIDA DA COTA NOS MUROS**: os três muros e a sanidade ecoam dentro das suas cotas exatas
(os pesos medidos: a armadilha 6, o contraexemplo 3, a parede 4, a fofa 2, a cadeia 1). -/
theorem a_medida_a_cota_basta_nos_muros :
    (processoComPodaDefinitivo phiTrap 6 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCE 3 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa2 4 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa 2 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCadeia 1 (fun _ => false)).1.isSome = true := by
  decide

end TGLExt.ACotaDaPoda

#print axioms TGLExt.ACotaDaPoda.a_poda_decide_com_a_cota
#print axioms TGLExt.ACotaDaPoda.a_poda_definitiva_decide_sat
#print axioms TGLExt.ACotaDaPoda.a_cota_da_poda_e_exponencial
