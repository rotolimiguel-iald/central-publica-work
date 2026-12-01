import ATensaoMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A completude da tensão mínima: o mínimo preserva a luz (a pedra da cura geral)

[do Kimi, 26/11/2026, R0 — a montagem do laço mínimo com a hipótese da preservação nomeada]

## De onde vem

A tensão mínima (a pedra anterior) atravessou o contraexemplo da gerência: a regra nova — a literal
do retorno de tensão MÍNIMA entre as limpas — responde com a própria luz onde a regra da primeira
limpa calava. O que faltava era a completude geral: o mínimo ser sempre da luz.

A doutrina do operador nomeia a propriedade: **«o mínimo preserva a luz» é o estado funcional de
energia mínima — o funcional do amor — a permanência em registro.** O custo do retorno é o funcional
de energia do estado após a escolha; o mínimo é o estado que não deixa a identidade morrer.

## O que fica provado nesta pedra

1. ★ `lacoDaTensaoMinima_passo_completo` — a tricotomia do laço mínimo (o passo completo).
2. ★★ `o_processo_da_tensao_minima_ecoa` — **a montagem do laço mínimo**: sob a hipótese da
   preservação pelo mínimo, com luz servida e o combustível cobrindo o posto, o laço responde com
   eco.

## A hipótese nomeada (o conteúdo da próxima volta)

`oMinimoPreservaALuz`: havendo luz servida e a cláusula morta com uma limpa, a literal do retorno
mínimo existe e preserva alguma luz. A forma exata está abaixo, no `abbrev` — é o ponto onde a
matemática nova mora.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ACompletudeDaTensaoMinima

open TGLExt TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima

/-- [DEF] **A hipótese da preservação pelo mínimo**: havendo luz servida e a cláusula morta com uma
limpa, a literal do retorno mínimo existe e preserva alguma luz. A forma exata do «o mínimo preserva
a luz» — o funcional do amor, a permanência em registro. -/
abbrev oMinimoPreservaALuz (n : ℕ) (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n),
    serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ →
    (∃ l ∈ C, retornoUtil S l = true ∧ condenadaNoCampo φ S l = false) →
    (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
    ∃ l : Literal n, literalDoRetornoMinimo φ S C = some l ∧
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
        serveEspectro2 y (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true

/-- ★ **O MÍNIMO É LIMPO**: a literal do retorno mínimo é retornável e não condenada — vem da
filtrada das limpas. (Auxiliar da montagem.) -/
theorem o_minimo_e_limpo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) (l : Literal n)
    (hmin : literalDoRetornoMinimo φ S C = some l) :
    retornoUtil S l = true ∧ condenadaNoCampo φ S l = false := by
  unfold literalDoRetornoMinimo at hmin
  -- o invariante do foldl: o resultado está na lista processada ou é o acumulador
  have hinv : ∀ (L : Clausula n) (acc : Option (Literal n)),
      ∀ m, (L.foldl (fun acc l => match acc with
          | none => some l
          | some m => if custoDoRetorno φ S l < custoDoRetorno φ S m then some l else some m)
        acc) = some m → m ∈ L ∨ acc = some m := by
    intro L
    induction L with
    | nil =>
      intro acc m hm
      exact Or.inr hm
    | cons a as ih =>
      intro acc m hm
      rw [List.foldl_cons] at hm
      cases acc with
      | none =>
        exact (ih (some a) m hm).elim (fun h => Or.inl (List.mem_cons_of_mem a h))
          (fun h => Or.inl (by
            rw [Option.some.injEq] at h
            rw [← h]
            exact List.mem_cons_self))
      | some m₀ =>
        dsimp only [] at hm
        by_cases hlt : custoDoRetorno φ S a < custoDoRetorno φ S m₀
        · rw [if_pos hlt] at hm
          exact (ih (some a) m hm).elim (fun h => Or.inl (List.mem_cons_of_mem a h))
            (fun h => Or.inl (by
              rw [Option.some.injEq] at h
              rw [← h]
              exact List.mem_cons_self))
        · rw [if_neg hlt] at hm
          exact (ih (some m₀) m hm).elim (fun h => Or.inl (List.mem_cons_of_mem a h))
            (fun h => Or.inr (by rw [Option.some.injEq] at h; rw [h]))
  have hfil : l ∈ C.filter (fun l => retornoUtil S l && !condenadaNoCampo φ S l) ∨
      (none : Option (Literal n)) = some l :=
    hinv _ none l hmin
  rcases hfil with hfil | hvazio
  · rw [List.mem_filter] at hfil
    obtain ⟨_, hlimpa⟩ := hfil
    rw [Bool.and_eq_true] at hlimpa
    obtain ⟨hret, hcond⟩ := hlimpa
    cases hcc : condenadaNoCampo φ S l with
    | false => exact ⟨hret, rfl⟩
    | true => simp [hcc] at hcond
  · simp at hvazio

/-- ★ **A TRICOTOMIA DO LAÇO MÍNIMO**: o passo completo — ou o poço é a luz, ou não há cláusula morta,
ou o laço continua com a literal do mínimo registrada. -/
theorem lacoDaTensaoMinima_passo_completo {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n)
    (x : Fin n → Bool) :
    (∃ w : Fin n → Bool, custoCNF φ w = 0 ∧ lacoDaTensaoMinima φ (fuel + 1) S x = (some w, S)) ∨
    (lacoDaTensaoMinima φ (fuel + 1) S x = (none, S)) ∨
    (∃ (l : Literal n) (C : Clausula n),
      primeiraSemPar φ (descerGenerico passoFiel φ S φ.length ([], x)).2 = some C ∧
      literalDoRetornoMinimo φ S C = some l ∧
      lacoDaTensaoMinima φ (fuel + 1) S x =
        lacoDaTensaoMinima φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
          (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))) := by
  rw [lacoDaTensaoMinima.eq_2]
  dsimp only []
  split
  · rename_i hcond
    left
    exact ⟨_, hcond, rfl⟩
  · split
    · right; left; rfl
    · split
      · right; left; rfl
      · rename_i C hC x2 l hl
        right; right
        exact ⟨l, C, hC, hl, by simp_all⟩

/-- ★★ **A MONTAGEM DO LAÇO MÍNIMO** — a completude condicional: sob a preservação pelo mínimo, com
luz servida e o combustível cobrindo o posto, o laço responde com eco. -/
theorem o_processo_da_tensao_minima_ecoa {n : ℕ} (φ : CNF n)
    (hmin : oMinimoPreservaALuz n φ) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      serveEspectro2 x S = true →
      (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
      (oEscalonado S).length + fuel ≥ n + 1 →
      (lacoDaTensaoMinima φ fuel S x).1.isSome = true := by
  intro fuel
  induction fuel with
  | zero =>
    intro S x hx hluz hcomb
    have h := oEscalonado_length_le S
    omega
  | succ f ih =>
    intro S x hx hluz hcomb
    rw [lacoDaTensaoMinima.eq_2]
    dsimp only []
    set w := (descerGenerico passoFiel φ S φ.length ([], x)).2 with hw
    have hpoco : serveEspectro2 w S = true := o_poco_fiel_serve φ S x hx
    cases hc0 : custoCNF φ w with
    | zero =>
      rfl
    | succ c =>
      rw [if_neg (by simp [hc0])]
      -- a cláusula morta existe (o custo é positivo)
      have hpos : 0 < custoCNF φ w := by rw [hc0]; exact Nat.zero_lt_succ c
      unfold custoCNF at hpos
      rw [List.countP_pos_iff] at hpos
      obtain ⟨C₀, hC₀φ, hC₀sat⟩ := hpos
      cases hP : primeiraSemPar φ w with
      | none =>
        unfold primeiraSemPar at hP
        rw [List.find?_eq_none] at hP
        exact absurd hC₀sat (hP C₀ hC₀φ)
      | some C =>
        dsimp only []
        -- os fatos da cláusula morta
        have hfalha : satisfeita C w = false := by
          unfold primeiraSemPar at hP
          have h2 := encontra_satisfaz _ _ _ hP
          cases hs : satisfeita C w with
          | false => rfl
          | true => simp [hs] at h2
        have hCφ : C ∈ φ := by
          unfold primeiraSemPar at hP
          exact (encontra_mem _ _ _ hP).1
        -- a limpa existe (a luz está servida)
        obtain ⟨l₀, hl₀C, hret₀, hcond₀⟩ := o_retorno_limpo_existe φ S w C hCφ hpoco hfalha hluz
        -- o mínimo existe e preserva a luz (a hipótese da tensão mínima)
        obtain ⟨l, hlmin, y', hy'0, hy'Sl⟩ := hmin S w C hpoco hfalha hCφ
          ⟨l₀, hl₀C, hret₀, hcond₀⟩ hluz
        rw [hlmin]
        dsimp only []
        -- a luz preservada no espectro acrescentado
        have hluz' : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
            serveEspectro2 y (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true :=
          ⟨y', hy'0, hy'Sl⟩
        -- a preservação pelo poço ressurreto e a contagem
        have hconsS' : ∃ z : Fin n → Bool, serveEspectro2 z
            (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true := ⟨y', hy'Sl⟩
        have hx' : serveEspectro2 (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
            (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true :=
          o_solver_serve _ ⟨y', hy'Sl⟩
        -- o posto cresce um (o registro da literal de retorno)
        have hcount : (oEscalonado (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])).length + f
            ≥ n + 1 := by
          have hpasso := oEscalonado_cresce_um_com_retorno S l (o_minimo_e_limpo φ S C l hlmin).1
          omega
        exact ih _ _ hx' hluz' hcount

end TGLExt.ACompletudeDaTensaoMinima

#print axioms TGLExt.ACompletudeDaTensaoMinima.lacoDaTensaoMinima_passo_completo
#print axioms TGLExt.ACompletudeDaTensaoMinima.o_processo_da_tensao_minima_ecoa
