import ODentroOuMorto

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A completude da poda: o morto fica morto, a luz nunca se perde

[do Kimi, 26/11/2026, R0 — a doutrina do operador tipada: «a descida não para sozinha; o poço cria zeros
falsos; a descida para no TETELESTAI, porque os operadores de Lindblad evoluem nos saltos e a poda
acontece onde o sinal é suficiente para a reconstrução»]

## A doença, medida primeiro (a sonda antes da pedra)

No laço com poda da pedra `APodaFechaOContorno`, o ramo `none` do `oMelhorDe` na revisão — a entrada do
topo com as portas esgotadas — devolvia o processo ao espectro S' **sem a entrada**: o nó reabria, as
portas limpas eram recomputadas frescas, a mesma porta era escolhida de novo e a mesma subárvore morta
era revisitada para sempre. O laço CICLAVA: o combustível acabava sem eco e sem silêncio — a fome que se
disfarça de ausência da luz.

A testemunha medida (a sonda 3 desta série, o detector de repetição de estado, 26/11):

  phiCicloDaPoda = (¬x₀∨x₁) ∧ (x₀∨x₃) ∧ (x₀∨x₁∨¬x₃) ∧ (x₀∨¬x₁∨¬x₂∨x₃) ∧ (x₀∨¬x₁) ∧ (¬x₀∨¬x₁) ∧ (¬x₀∨¬x₁)

insatisfazível (a força bruta mediu), e o laço velho repete o estado já no oitavo passo — nunca chega ao
silêncio honesto. As baterias anteriores não a pegaram porque os geradores raramente produzem a
configuração (o nó de porta única com a subárvore morta não-condenada). Era exatamente o aviso da
gerência sobre a pedra 50: as dezesseis fórmulas são amostra, não prova.

## O remédio (a doutrina)

«Os mortos ficam mortos»: a revisão definitiva (`revisar`) caminha a pilha SALTANDO as entradas
esgotadas — a entrada esgotada é a poda consumada, o nó podado nunca reabre — até a primeira entrada com
portas. Nenhuma porta em toda a pilha: o silêncio honesto, o campo inteiro varrido. Com o reparo, cada
passo do laço visita um nó novo ou consome uma porta ainda não tentada: a exploração é a varredura
completa da árvore, sem repetição.

## O que fica provado nesta pedra

1. `revisar`, `lacoComPodaDefinitiva`, `processoComPodaDefinitivo` — a poda definitiva, construída.
2. `revisar_some`, `revisar_none` — a anatomia da revisão: ela acha a primeira entrada viva consumindo
   uma porta, ou atesta a pilha toda morta.
3. ★★ `o_eco_da_poda_definitiva_e_fiel` — o eco só sai do custo zero (nunca inventa luz).
4. ★★★ `a_luz_nunca_cala_a_poda` — **o motor da completude**: com o invariante (a luz no espectro
   corrente ou no ramo de uma porta viva da pilha), o laço ou ecoa, ou chega ao terminal (que o
   bootstrap mata), ou desce ao fundo do combustível COM A LUZ INTACTA.
5. ★★★ `a_completude_da_poda` — **SAT ⟹ o silêncio é sempre fome de combustível, com a luz intacta**:
   a poda definitiva nunca perde a luz.
6. As medidas: a doença (`a_medida_o_ciclo_e_real`), a cura (`a_medida_a_poda_definitiva_cala`), os três
   muros e a sanidade (`a_medida_a_poda_definitiva_atravessa_os_muros`).

## O que NÃO se afirma (o gate nomeado, da casa)

* A cota: o combustível suficiente é o tamanho da árvore de revisões — finita, porque com o reparo cada
  passo visita um nó novo e a porta registrada é sempre eixo novo (a profundidade ≤ n). A contagem
  explícita da cota é a FASE B, nomeada. O pior caso segue exponencial: a pergunta de Clay não se move
  nesta pedra — o que se fecha aqui é a COMPLETUDE DO CONTORNO (a luz nunca se perde), não a da contagem.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ACompletudeDaPoda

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
open TGLExt.OAlgoritmoPenP TGLExt.OLivroConsultado TGLExt.ODentroOuMorto

/-! ## A testemunha do ciclo -/

/-- [DEF] A fórmula medida pela sonda 3 (26/11/2026): insatisfatível, e o laço velho repete o estado no
oitavo passo — o nó esgotado reabre e a mesma subárvore morta é revisitada para sempre. -/
def phiCicloDaPoda : CNF 4 :=
  [ [⟨⟨0, by decide⟩, false⟩, ⟨⟨1, by decide⟩, true⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨3, by decide⟩, true⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨1, by decide⟩, true⟩, ⟨⟨3, by decide⟩, false⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨1, by decide⟩, false⟩, ⟨⟨2, by decide⟩, false⟩, ⟨⟨3, by decide⟩, true⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨1, by decide⟩, false⟩],
    [⟨⟨0, by decide⟩, false⟩, ⟨⟨1, by decide⟩, false⟩],
    [⟨⟨0, by decide⟩, false⟩, ⟨⟨1, by decide⟩, false⟩] ]

/-! ## O detector da doença (a repetição do estado) -/

/-- [DEF] O conteúdo do espectro na variável (o ponto da doutrina é o conteúdo, não a ordem). -/
def conteudoDePoda {n : ℕ} (S : Espectro2 n) (j : Fin n) : Option (ZMod 2) :=
  (S.find? (fun e => e.1 j)).map Prod.snd

/-- [DEF] O mesmo ponto da poda: os dois espectros fixam o mesmo conteúdo. -/
def mesmoPontoPoda {n : ℕ} (S₁ S₂ : Espectro2 n) : Bool :=
  (List.finRange n).all (fun j => decide (conteudoDePoda S₁ j = conteudoDePoda S₂ j))

/-- [DEF] A mesma lista de portas. -/
def mesmasPortasPoda {n : ℕ} : List (Literal n) → List (Literal n) → Bool
  | [], [] => true
  | a :: as, b :: bs => mesmaLiteral a b && mesmasPortasPoda as bs
  | _, _ => false

/-- [DEF] A mesma pilha (por conteúdo e portas). -/
def mesmaPilhaPoda {n : ℕ} : List (Espectro2 n × List (Literal n)) →
    List (Espectro2 n × List (Literal n)) → Bool
  | [], [] => true
  | (S₁, D₁) :: p₁, (S₂, D₂) :: p₂ => mesmoPontoPoda S₁ S₂ && mesmasPortasPoda D₁ D₂ && mesmaPilhaPoda p₁ p₂
  | _, _ => false

/-- [DEF] O mesmo estado do laço: o espectro corrente e a pilha. -/
def mesmoEstadoPoda {n : ℕ}
    (e₁ e₂ : Espectro2 n × List (Espectro2 n × List (Literal n))) : Bool :=
  mesmoPontoPoda e₁.1 e₂.1 && mesmaPilhaPoda e₁.2 e₂.2

/-- [DEF] O laço VELHO com detecção: devolve `true` se o estado (espectro, pilha) se repete — o ciclo. -/
def lacoVelhoComDeteccao {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      List (Espectro2 n × List (Espectro2 n × List (Literal n))) → Bool
  | 0, _, _, _, _ => false
  | fuel + 1, S, x, pilha, vistos =>
    if vistos.any (fun e => mesmoEstadoPoda e (S, pilha)) then true
    else
      let vistos' := (S, pilha) :: vistos
      let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
      if custoCNF φ w = 0 then false
      else
        match primeiraSemPar φ w with
        | none => false
        | some C =>
          match limpasDe φ S C with
          | [] =>
            match pilha with
            | [] => false
            | (S', restantes) :: pilha' =>
              match oMelhorDe φ S' restantes with
              | some r =>
                lacoVelhoComDeteccao φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                  (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)]))
                  ((S', restantes.filter (fun q => !mesmaLiteral q r)) :: pilha') vistos'
              | none =>
                lacoVelhoComDeteccao φ fuel S' (ressurreicaoConstrutiva S') pilha' vistos'
          | limpas =>
            match oMelhorDe φ S limpas with
            | some l =>
              lacoVelhoComDeteccao φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
                (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
                ((S, limpas.filter (fun q => !mesmaLiteral q l)) :: pilha) vistos'
            | none => false

/-- [DEF] O detector do ciclo do processo velho. -/
def detectaCicloPoda {n : ℕ} (φ : CNF n) (fuel : ℕ) : Bool :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoVelhoComDeteccao φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []

/-- ★★ **A MEDIDA DA DOENÇA**: o laço velho CICLA na testemunha — o estado se repete já no décimo
segundo passo: o nó esgotado reabre, e o silêncio honesto nunca chega (a fome se disfarça de ausência
da luz). -/
theorem a_medida_o_ciclo_e_real : detectaCicloPoda phiCicloDaPoda 12 = true := by
  decide

/-! ## A revisão definitiva: o morto fica morto -/

/-- [DEF] **A REVISÃO DEFINITIVA**: caminha a pilha saltando as entradas esgotadas (a poda consumada — o
nó podado nunca reabre) até a primeira entrada com portas; devolve o espectro, a melhor porta e a pilha
com a porta consumida. Nenhuma porta em toda a pilha: `none`, o silêncio honesto. -/
def revisar {n : ℕ} (φ : CNF n) : List (Espectro2 n × List (Literal n)) →
    Option (Espectro2 n × Literal n × List (Espectro2 n × List (Literal n)))
  | [] => none
  | (S', []) :: pilha' => revisar φ pilha'
  | (S', r₀ :: restantes) :: pilha' =>
    match oMelhorDe φ S' (r₀ :: restantes) with
    | some r => some (S', r, (S', (r₀ :: restantes).filter (fun q => !mesmaLiteral q r)) :: pilha')
    | none => revisar φ pilha'

/-- [DEF] **O LAÇO COM A PODA DEFINITIVA**: a morte registra a melhor porta limpa e empilha o ponto de
escolha; o detector do retorno-silêncio dispara a revisão definitiva (o morto fica morto); a pilha toda
morta é o silêncio honesto. -/
def lacoComPodaDefinitiva {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x, _ => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x, pilha =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      match primeiraSemPar φ w with
      | none => (none, S)
      | some C =>
        match limpasDe φ S C with
        | [] =>
          match revisar φ pilha with
          | none => (none, S)
          | some (S', r, pilha') =>
            lacoComPodaDefinitiva φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
              (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])) pilha'
        | l₀ :: ls =>
          match oMelhorDe φ S (l₀ :: ls) with
          | some l =>
            lacoComPodaDefinitiva φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
              (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
              ((S, (l₀ :: ls).filter (fun q => !mesmaLiteral q l)) :: pilha)
          | none => (none, S)

/-- [DEF] O processo com a poda definitiva: o campo fala o fecho; o laço corre da pilha vazia. -/
def processoComPodaDefinitivo {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPodaDefinitiva φ fuel S₀ (ressurreicaoConstrutiva S₀) []

/-- ★ **A ANATOMIA DA REVISÃO**: achar é achar a primeira entrada viva, consumindo-lhe uma porta —
antes dela, só entradas mortas (que ficam mortas). -/
theorem revisar_some {n : ℕ} (φ : CNF n) :
    ∀ (pilha : List (Espectro2 n × List (Literal n))) (S' : Espectro2 n) (r : Literal n)
      (pilha' : List (Espectro2 n × List (Literal n))),
      revisar φ pilha = some (S', r, pilha') →
      ∃ (antes depois : List (Espectro2 n × List (Literal n))) (restantes : List (Literal n)),
        pilha = antes ++ (S', restantes) :: depois ∧
        (∀ e ∈ antes, e.2 = []) ∧
        r ∈ restantes ∧
        pilha' = (S', restantes.filter (fun q => !mesmaLiteral q r)) :: depois := by
  intro pilha
  induction pilha with
  | nil => intro S' r pilha' h; simp [revisar] at h
  | cons e p ih =>
    intro S' r pilha' h
    obtain ⟨S₁, D₁⟩ := e
    cases D₁ with
    | nil =>
      have h2 : revisar φ ((S₁, []) :: p) = revisar φ p := rfl
      rw [h2] at h
      obtain ⟨antes, depois, restantes, heq, hantes, hr, hq⟩ := ih S' r pilha' h
      refine ⟨(S₁, []) :: antes, depois, restantes, ?_, ?_, hr, hq⟩
      · rw [List.cons_append, heq]
      · intro e₁ he₁
        rw [List.mem_cons] at he₁
        cases he₁ with
        | inl hh => rw [hh]
        | inr hh => exact hantes e₁ hh
    | cons r₀ rest =>
      have h2 : revisar φ ((S₁, r₀ :: rest) :: p) =
          (match oMelhorDe φ S₁ (r₀ :: rest) with
          | some r₁ => some (S₁, r₁, (S₁, (r₀ :: rest).filter (fun q => !mesmaLiteral q r₁)) :: p)
          | none => revisar φ p) := rfl
      rw [h2] at h
      split at h
      · rename_i r₁ h1
        have h3 := Option.some.inj h
        rw [Prod.mk.injEq, Prod.mk.injEq] at h3
        obtain ⟨hS, hr₁, hp⟩ := h3
        refine ⟨[], p, r₀ :: rest, ?_, ?_, ?_, ?_⟩
        · rw [List.nil_append, hS]
        · intro e₁ he₁
          exact absurd he₁ List.not_mem_nil
        · rw [← hr₁]
          exact o_melhor_de_mem φ S₁ _ _ h1
        · rw [← hp, hS, hr₁]
      · rename_i hm
        exfalso
        have hnn := o_melhor_de_nao_vazio φ S₁ (r₀ :: rest) (List.cons_ne_nil _ _)
        rw [hm] at hnn
        simp at hnn

/-- ★ **A REVISÃO VAZIA É A PILHA MORTA**: a revisão não acha porta se e só se toda entrada está
esgotada. -/
theorem revisar_none {n : ℕ} (φ : CNF n) :
    ∀ (pilha : List (Espectro2 n × List (Literal n))),
      revisar φ pilha = none → ∀ e ∈ pilha, e.2 = [] := by
  intro pilha
  induction pilha with
  | nil => intro h e he; exact absurd he List.not_mem_nil
  | cons e p ih =>
    intro h e₁ he₁
    obtain ⟨S₁, D₁⟩ := e
    cases D₁ with
    | nil =>
      have h2 : revisar φ ((S₁, []) :: p) = revisar φ p := rfl
      rw [h2] at h
      rw [List.mem_cons] at he₁
      cases he₁ with
      | inl hh => rw [hh]
      | inr hh => exact ih h e₁ hh
    | cons r₀ rest =>
      have h2 : revisar φ ((S₁, r₀ :: rest) :: p) =
          (match oMelhorDe φ S₁ (r₀ :: rest) with
          | some r₁ => some (S₁, r₁, (S₁, (r₀ :: rest).filter (fun q => !mesmaLiteral q r₁)) :: p)
          | none => revisar φ p) := rfl
      rw [h2] at h
      split at h
      · simp at h
      · rename_i hm
        exfalso
        have hnn := o_melhor_de_nao_vazio φ S₁ (r₀ :: rest) (List.cons_ne_nil _ _)
        rw [hm] at hnn
        simp at hnn

/-- ★★ **O ECO DA PODA DEFINITIVA É FIEL**: o laço só responde com ponto de custo zero — nunca inventa
luz, revise o que revisar. -/
theorem o_eco_da_poda_definitiva_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (S' : Espectro2 n),
      lacoComPodaDefinitiva φ fuel S x pilha = (some w, S') → custoCNF φ w = 0 := by
  intro fuel
  induction fuel with
  | zero =>
    intro S x w pilha S' h
    unfold lacoComPodaDefinitiva at h
    rw [Prod.mk.injEq] at h
    obtain ⟨h1, -⟩ := h
    split at h1
    · rename_i hcond
      have hw := Option.some.inj h1
      subst hw
      exact hcond
    · simp at h1
  | succ f ih =>
    intro S x w pilha S' h
    unfold lacoComPodaDefinitiva at h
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
          · exact ih _ _ _ _ _ h
        · split at h
          · exact ih _ _ _ _ _ h
          · simp at h

/-! ## O invariante: a luz na casa da poda -/

/-- [DEF] **O ESTADO DA LUZ COM A PODA** — o invariante da completude: a luz serve o espectro corrente
OU o ramo de alguma porta viva da pilha; o ponto servo fiel; a casa corrente e as casas da pilha
habitadas; as portas da pilha retornáveis (o eixo novo existe). -/
structure EstadoDaLuzComPoda {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) : Prop where
  luz : (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) ∨
    (∃ e : Espectro2 n × List (Literal n), e ∈ pilha ∧ ∃ r : Literal n, r ∈ e.2 ∧
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
        serveEspectro2 y (e.1 ++ [(mascaraDeLiteral r, valorDeLiteral r)]) = true)
  pocoServe : serveEspectro2 x S = true
  habitada : ∃ z : Fin n → Bool, serveEspectro2 z S = true
  pilhaHabitada : ∀ e : Espectro2 n × List (Literal n), e ∈ pilha →
    ∃ z : Fin n → Bool, serveEspectro2 z e.1 = true
  portasLimpas : ∀ e : Espectro2 n × List (Literal n), e ∈ pilha → ∀ r ∈ e.2,
    retornoUtil e.1 r = true

/-- ★ **O ESTADO INICIAL TEM LUZ**: com a luz na fórmula, o estado inicial (o fecho do campo, a pilha
vazia) satisfaz o invariante. -/
theorem o_estado_inicial_tem_luz_poda {n : ℕ} (φ : CNF n) (hSAT : SAT φ) :
    EstadoDaLuzComPoda φ (fechoDoCampo φ (n + 2) [])
      (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) [])) [] := by
  obtain ⟨y, hy⟩ := hSAT
  have hy0 : custoCNF φ y = 0 := (custoCNF_zero_sse φ y).mpr hy
  have h0 : serveEspectro2 y ([] : Espectro2 n) = true := by unfold serveEspectro2; simp
  have hyfecho : serveEspectro2 y (fechoDoCampo φ (n + 2) []) = true :=
    o_fecho_e_gratuito φ y hy0 (n + 2) [] h0
  exact ⟨Or.inl ⟨y, hy0, hyfecho⟩, o_solver_serve _ ⟨y, hyfecho⟩, ⟨y, hyfecho⟩,
    fun e he => absurd he List.not_mem_nil, fun e he r hr => absurd he List.not_mem_nil⟩

/-- ★★★ **A LUZ NUNCA CALA A PODA** — o motor da completude: com o invariante, o laço definitivo ou
ecoa, ou chega ao terminal (o detector disparado com a pilha toda morta — que o bootstrap mata na
pedra seguinte), ou desce ao fundo do combustível COM A LUZ INTACTA no estado. -/
theorem a_luz_nunca_cala_a_poda {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (res : Option (Fin n → Bool)) (S' : Espectro2 n),
      EstadoDaLuzComPoda φ S x pilha →
      lacoComPodaDefinitiva φ fuel S x pilha = (res, S') →
      res.isSome = true ∨
      (∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n)))
        (C : Clausula n),
        EstadoDaLuzComPoda φ S₀ x₀ pilha₀ ∧ C ∈ φ ∧
        satisfeita C (descerGenerico passoFiel φ S₀ φ.length ([], x₀)).2 = false ∧
        limpasDe φ S₀ C = [] ∧ revisar φ pilha₀ = none) ∨
      (∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n))),
        EstadoDaLuzComPoda φ S₀ x₀ pilha₀ ∧
        lacoComPodaDefinitiva φ 0 S₀ x₀ pilha₀ = (none, S')) := by
  intro fuel
  induction fuel with
  | zero =>
    intro S x pilha res S' hI h
    unfold lacoComPodaDefinitiva at h
    split at h
    · rename_i hc
      rw [Prod.mk.injEq] at h
      obtain ⟨h1, -⟩ := h
      left
      rw [← h1]
      rfl
    · rename_i hc
      rw [Prod.mk.injEq] at h
      obtain ⟨-, h2⟩ := h
      right
      right
      refine ⟨S, x, pilha, hI, ?_⟩
      unfold lacoComPodaDefinitiva
      rw [if_neg hc, ← h2]
  | succ f ih =>
    intro S x pilha res S' hI h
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
          · -- ★ O TERMINAL — com o invariante (o bootstrap mata na pedra seguinte)
            rename_i hrev
            right
            left
            obtain ⟨hCφ, hCfalha⟩ := a_primeira_sem_par_mem φ _ C hC
            exact ⟨S, x, pilha, C, hI, hCφ, hCfalha, hlimp, hrev⟩
          · -- a revisão achou a primeira entrada viva: a manutenção
            rename_i S₁ r pilha₁ hrev
            obtain ⟨antes, depois, restantes, heq, hantes, hr, hq⟩ := revisar_some φ _ _ _ _ hrev
            have hentrada : (S₁, restantes) ∈ pilha := by
              rw [heq]
              exact List.mem_append_right _ (List.mem_cons_self)
            have hret : retornoUtil S₁ r = true := hI.portasLimpas _ hentrada r hr
            have hhab₁ : ∃ z : Fin n → Bool, serveEspectro2 z S₁ = true :=
              hI.pilhaHabitada _ hentrada
            have hhab : ∃ z : Fin n → Bool,
                serveEspectro2 z (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)]) = true :=
              a_porta_limpa_mantem_a_casa S₁ r hhab₁ hret
            have hI' : EstadoDaLuzComPoda φ (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                (ressurreicaoConstrutiva (S₁ ++ [(mascaraDeLiteral r, valorDeLiteral r)])) pilha₁ := by
              refine ⟨?_, o_solver_serve _ hhab, hhab, ?_, ?_⟩
              · -- a luz: no espectro novo ou numa porta viva da pilha nova
                cases hI.luz with
                | inl hluz =>
                  -- a luz no espectro corrente com o detector disparado: contradição (o bootstrap)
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
                    -- a entrada morta não tem porta — a luz não mora nela
                    exfalso
                    have hvazio := hantes e hantes_mem
                    rw [hvazio] at hr₀
                    exact List.not_mem_nil hr₀
                  | inr hresto =>
                    cases hresto with
                    | inl hhead =>
                      -- a entrada viva é a da luz
                      have heq2 : e = (S₁, restantes) := hhead
                      cases hms : mesmaLiteral r₀ r with
                      | true =>
                        -- a porta da luz é a porta escolhida: a luz no espectro novo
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
                        -- a porta da luz sobrevive ao filtro: a luz na pilha nova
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
                      -- a luz numa entrada mais funda: preservada
                      right
                      exact ⟨e, by rw [hq]; exact List.mem_cons_of_mem _ hdepois, r₀, hr₀, y, hy0,
                        hyserve⟩
              · -- a pilha nova: a cabeça herdada, a cauda dentro da velha
                intro e he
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
              · -- as portas da pilha nova: limpas
                intro e he r₁ hr₁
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
            have hih := ih _ _ _ _ _ hI' h
            cases hih with
            | inl heco => exact Or.inl heco
            | inr hrest =>
              cases hrest with
              | inl hterm => exact Or.inr (Or.inl hterm)
              | inr hbot => exact Or.inr (Or.inr hbot)
        · -- a morte com registro: a manutenção no empilhar
          rename_i l₀ ls hlimp
          split at h
          · rename_i l hl
            have hlmem : l ∈ limpasDe φ S C := by
              have h := o_melhor_de_mem φ S _ _ hl
              rwa [← hlimp] at h
            have hret : retornoUtil S l = true := retornoUtil_das_limpas φ S C l hlmem
            have hhab : ∃ z : Fin n → Bool,
                serveEspectro2 z (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true :=
              a_porta_limpa_mantem_a_casa S l hI.habitada hret
            have hI' : EstadoDaLuzComPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
                (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
                ((S, (l₀ :: ls).filter (fun q => !mesmaLiteral q l)) :: pilha) := by
              refine ⟨?_, o_solver_serve _ hhab, hhab, ?_, ?_⟩
              · -- a luz: no espectro novo ou na porta viva do novo topo
                cases hI.luz with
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
            have hih := ih _ _ _ _ _ hI' h
            cases hih with
            | inl heco => exact Or.inl heco
            | inr hrest =>
              cases hrest with
              | inl hterm => exact Or.inr (Or.inl hterm)
              | inr hbot => exact Or.inr (Or.inr hbot)
          · rename_i hm
            exfalso
            have hnn := o_melhor_de_nao_vazio φ S (l₀ :: ls) (List.cons_ne_nil _ _)
            rw [hm] at hnn
            simp at hnn

/-- ★★ **O TERMINAL DA PODA É IMPOSSÍVEL COM A LUZ**: o detector disparado com a revisão vazia
contradiz o invariante — a luz no espectro exige porta limpa (o bootstrap), e a luz na pilha é porta
viva que a revisão acharia. -/
theorem o_terminal_da_poda_impossivel {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) (C : Clausula n)
    (hI : EstadoDaLuzComPoda φ S x pilha) (hCφ : C ∈ φ)
    (hfalha : satisfeita C (descerGenerico passoFiel φ S φ.length ([], x)).2 = false)
    (hlimp : limpasDe φ S C = []) (hrev : revisar φ pilha = none) : False := by
  have hpoco := o_poco_fiel_serve φ S x hI.pocoServe
  cases hI.luz with
  | inl hluz =>
    exact a_luz_exige_limpa φ S _ C hpoco hfalha hCφ hluz hlimp
  | inr hna =>
    obtain ⟨e, he, r, hr, -⟩ := hna
    have hvazio := revisar_none φ pilha hrev e he
    rw [hvazio] at hr
    exact List.not_mem_nil hr

/-- ★★★ **A COMPLETUDE DA PODA**: com a luz na fórmula, o silêncio do processo com a poda definitiva é
SEMPRE a fome de combustível — e a luz está intacta no estado do fundo. A poda definitiva nunca perde a
luz; o terminal (o silêncio honesto da pilha morta) é impossível enquanto há luz. A cota do combustível
suficiente — o tamanho da árvore de revisões — é o gate nomeado da FASE B. -/
theorem a_completude_da_poda {n : ℕ} (φ : CNF n) (hSAT : SAT φ) (fuel : ℕ) (x : Fin n → Bool) :
    (processoComPodaDefinitivo φ fuel x).1 = none →
    ∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n))),
      EstadoDaLuzComPoda φ S₀ x₀ pilha₀ ∧
      lacoComPodaDefinitiva φ 0 S₀ x₀ pilha₀ = (none, (processoComPodaDefinitivo φ fuel x).2) := by
  intro h
  generalize hp : processoComPodaDefinitivo φ fuel x = R
  obtain ⟨res, S'⟩ := R
  rw [hp] at h
  cases res with
  | some w => simp at h
  | none =>
    unfold processoComPodaDefinitivo at hp
    dsimp only [] at hp
    have hI := o_estado_inicial_tem_luz_poda φ hSAT
    have hmain := a_luz_nunca_cala_a_poda φ fuel _ _ [] _ _ hI hp
    cases hmain with
    | inl heco => simp at heco
    | inr hrest =>
      cases hrest with
      | inl hterm =>
        obtain ⟨S₀, x₀, pilha₀, C, hI₀, hCφ, hfalha, hlimp, hrev⟩ := hterm
        exact (o_terminal_da_poda_impossivel φ S₀ x₀ pilha₀ C hI₀ hCφ hfalha hlimp hrev).elim
      | inr hbot =>
        obtain ⟨S₀, x₀, pilha₀, hI₀, h0⟩ := hbot
        exact ⟨S₀, x₀, pilha₀, hI₀, h0⟩

/-! ## As medidas da cura -/

/-- ★★ **A CURA MEDIDA NA TESTEMUNHA**: a poda definitiva CALA na testemunha do ciclo — o silêncio
honesto chega (a pilha esgota de verdade: com o reparo, cada passo visita nó novo ou consome porta não
tentada). Onde o laço velho girava para sempre, a poda definitiva decide. -/
theorem a_medida_a_poda_definitiva_cala :
    (processoComPodaDefinitivo phiCicloDaPoda 12 (fun _ => false)).1 = none := by
  decide

/-- ★★ **A PODA DEFINITIVA ATRAVESSA OS MUROS E A SANIDADE**: a armadilha do empate, o contraexemplo
da gerência, a parede da paridade par, a fofa e a cadeia ecoam; a insatisfazível pequena cala. -/
theorem a_medida_a_poda_definitiva_atravessa_os_muros :
    (processoComPodaDefinitivo phiTrap 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCE 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa2 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCadeia 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1
        = none := by
  decide

end TGLExt.ACompletudeDaPoda

#print axioms TGLExt.ACompletudeDaPoda.a_luz_nunca_cala_a_poda
#print axioms TGLExt.ACompletudeDaPoda.a_completude_da_poda
#print axioms TGLExt.ACompletudeDaPoda.a_medida_o_ciclo_e_real
#print axioms TGLExt.ACompletudeDaPoda.a_medida_a_poda_definitiva_cala
#print axioms TGLExt.ACompletudeDaPoda.a_medida_a_poda_definitiva_atravessa_os_muros
