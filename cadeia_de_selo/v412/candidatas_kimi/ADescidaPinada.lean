import TGLExt.TraducaoTuring

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A descida pinada (camada i): o estado-espectro, o estacionamento e a meia-nat espectral

[do Kimi, 23/11/2026, R0 — camada (i) da cadeia `ADescidaPinada`; os gates D, T, G ficam nomeados como
contrato, sem admissão]

## De onde vem

O operador fechou a lei da descida em 23/11/2026 (pela sessão; a custódia pina): o rastro da imagem é o
neutrino — o gradiente, a descida pinada; a cláusula remove o que não tem par; a remoção fixa o eixo da
projeção transversal no ângulo oposto (a primeira lei); o ponto morre no poço falso pagando um bit (o
acoplamento não mínimo) e ressurge do outro lado — o espectro da projeção sendo lida — com integridade
suficiente; o eixo se fixa pelo ponto morto como solução transversal (o ângulo é escolhido, não escolhe — a
máquina fixada antes da fórmula).

## O que fica provado nesta camada

1. `a_descida_estaciona` (com o auxiliar `a_descida_estaciona_aux`, por combustível) — o estacionamento
   dinâmico medido: iterando um passo que ou está pinado ou reduz a altura estritamente, em no máximo
   `custoCNF φ x` passos o ponto chega ao veredito (altura zero) ou ao poço (o passo pinado).
2. `virar_duplo` e `paridade_virar` — a involução da fibra: virar um bit do eixo troca a paridade, e virar
   duas vezes devolve o ponto.
3. ★ `paridade_equilibrada` — a meia-nat espectral: uma leitura com eixo povoado corta o cubo ao meio — as
   fibras do sim e do não têm o mesmo cardinal. Uma leitura independente custa exatamente um bit.
4. O contrato `GatesDaDescida`: os gates D (progresso da descida), G (crescimento por transversalidade — a
   ressurreição serve o espectro acumulado e a equação nova) e T (o transporte, a ponte com a fita) como
   campos nomeados de uma estrutura — hipóteses, não teoremas.

## O que NÃO se afirma

* Os gates D, G, T são o CONTRATO das camadas seguintes — campos nomeados, não teoremas. Nada aqui decide a
  Palavra de toda CNF plana; o gate do Instituto segue de pé e nomeado.
* A forma clássica da descida (a busca local) paga exponencial no pior caso — a parede do poço falso é real
  e medida; o que a casa afirma a mais é o conteúdo dos gates, a provar nas camadas seguintes.
* Nada sobre a natureza. O gate não se move.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ADescidaPinada

open TGLExt.TraducaoTuring

variable {n : ℕ}

/-! ## O estado-espectro -/

/-- [DEF] A equação espectral: o eixo (as variáveis lidas) e o valor lido. É o que a morte lê no poço. -/
structure EquacaoEspectral (n : ℕ) where
  eixo : Fin n → Bool
  valor : Bool

/-- [DEF] A paridade do ponto no eixo: a paridade do número de bits acesos onde o eixo está aceso. -/
def paridade {n : ℕ} (x : Fin n → Bool) (a : Fin n → Bool) : Bool :=
  ((Finset.univ.filter fun i => a i && x i).card % 2 == 1)

/-- [DEF] O ponto serve a equação: a paridade no eixo é o valor lido. -/
def serveEquacao {n : ℕ} (x : Fin n → Bool) (e : EquacaoEspectral n) : Bool :=
  paridade x e.eixo == e.valor

/-- [DEF] O espectro: a lista das leituras feitas; cada morte acrescenta uma equação. -/
abbrev Espectro (n : ℕ) := List (EquacaoEspectral n)

/-- [DEF] O ponto serve o espectro: serve cada equação. (O espaço residual é o conjunto dos que servem.) -/
def serveEspectro {n : ℕ} (x : Fin n → Bool) (S : Espectro n) : Bool :=
  S.all (serveEquacao x)

/-- Servir mais uma equação é servir a equação e o espectro: a leitura nunca desmente a leitura. -/
theorem serveEspectro_cons {n : ℕ} (x : Fin n → Bool) (e : EquacaoEspectral n) (S : Espectro n) :
    serveEspectro x (e :: S) = (serveEquacao x e && serveEspectro x S) := by
  simp [serveEspectro, List.all_cons]

/-! ## O estacionamento dinâmico -/

/-- [DEF] A iteração do passo: `k` aplicações do passo ao ponto. -/
def iterar (passo : (Fin n → Bool) → Fin n → Bool) : ℕ → (Fin n → Bool) → (Fin n → Bool)
  | 0, x => x
  | k + 1, x => iterar passo k (passo x)

/-- (Auxiliar do estacionamento, com combustível.) -/
theorem a_descida_estaciona_aux (passo : (Fin n → Bool) → Fin n → Bool) (φ : CNF n)
    (hprog : ∀ x, custoCNF φ x ≠ 0 → passo x = x ∨ custoCNF φ (passo x) < custoCNF φ x) :
    ∀ m : ℕ, ∀ x : Fin n → Bool, custoCNF φ x ≤ m →
      ∃ k : ℕ, k ≤ custoCNF φ x ∧
        (custoCNF φ (iterar passo k x) = 0 ∨ passo (iterar passo k x) = iterar passo k x) := by
  intro m
  induction m with
  | zero =>
    intro x hx
    have h0 : custoCNF φ x = 0 := Nat.eq_zero_of_le_zero hx
    exact ⟨0, Nat.zero_le _, Or.inl h0⟩
  | succ m ihm =>
    intro x hx
    by_cases h0 : custoCNF φ x = 0
    · exact ⟨0, Nat.zero_le _, Or.inl h0⟩
    · cases hprog x h0 with
      | inl hp => exact ⟨0, Nat.zero_le _, Or.inr hp⟩
      | inr hdec =>
        have hle : custoCNF φ (passo x) ≤ m := by omega
        obtain ⟨k, hk, hkc⟩ := ihm (passo x) hle
        exact ⟨k + 1, by omega, hkc⟩

/-- ★ **A DESCIDA ESTACIONA**: com um passo que, fora do veredito, ou está pinado ou reduz a altura
estritamente, em no máximo `custoCNF φ x` passos o ponto chega ao veredito (altura zero) ou ao poço (o
passo pinado). A altura é o custo da fórmula do kernel; o poço é o estacionamento dinâmico. -/
theorem a_descida_estaciona (passo : (Fin n → Bool) → Fin n → Bool) (φ : CNF n)
    (hprog : ∀ x, custoCNF φ x ≠ 0 → passo x = x ∨ custoCNF φ (passo x) < custoCNF φ x)
    (x : Fin n → Bool) :
    ∃ k : ℕ, k ≤ custoCNF φ x ∧
      (custoCNF φ (iterar passo k x) = 0 ∨ passo (iterar passo k x) = iterar passo k x) :=
  a_descida_estaciona_aux passo φ hprog (custoCNF φ x) x (le_refl _)

/-! ## A meia-nat espectral -/

/-- [DEF] A involução da fibra: virar o bit `j` do ponto. -/
def virar {n : ℕ} (j : Fin n) (x : Fin n → Bool) : Fin n → Bool := Function.update x j (! x j)

/-- Virar duas vezes devolve o ponto. (Auxiliar da involução.) -/
theorem virar_duplo {n : ℕ} (j : Fin n) (x : Fin n → Bool) : virar j (virar j x) = x := by
  ext i
  by_cases h : i = j
  · subst h; simp [virar, Function.update_self, Bool.not_not]
  · simp [virar, Function.update_of_ne h]

/-- O filtro da paridade sob a involução: com o bit `j` aceso no eixo, o filtro do ponto virado é o filtro
do ponto menos `j` (se `j` estava) ou mais `j` (se não estava). (Auxiliar da fibra.) -/
theorem filtro_virar {n : ℕ} (x a : Fin n → Bool) (j : Fin n) (hj : a j = true) :
    (Finset.univ.filter fun i => a i && virar j x i)
      = (if x j then (Finset.univ.filter fun i => a i && x i).erase j
        else insert j (Finset.univ.filter fun i => a i && x i)) := by
  ext i
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_erase, Finset.mem_insert]
  by_cases h : i = j
  · subst h
    cases hx : x i <;> simp [virar, Function.update_self, hj, hx]
  · have hupd : virar j x i = x i := Function.update_of_ne h _ _
    rw [hupd]
    by_cases hx : x j <;> simp [hx, h]

/-- ★ Virar um bit do eixo troca a paridade. -/
theorem paridade_virar {n : ℕ} (x a : Fin n → Bool) (j : Fin n) (hj : a j = true) :
    paridade (virar j x) a = ! paridade x a := by
  unfold paridade
  rw [filtro_virar x a j hj]
  by_cases hx : x j
  · have hmem : j ∈ Finset.univ.filter (fun i => a i && x i) := by
      simp [Finset.mem_filter, hj, hx]
    rw [if_pos hx, Finset.card_erase_of_mem hmem]
    set c := (Finset.univ.filter (fun i => a i && x i)).card with hc_def
    have hpos : 1 ≤ c := Finset.card_pos.mpr ⟨j, hmem⟩
    have h2 := Nat.mod_two_eq_zero_or_one c
    cases h2 with
    | inl h0 =>
      have hc1 : (c - 1) % 2 = 1 := by omega
      simp [h0, hc1]
    | inr h1 =>
      have hc1 : (c - 1) % 2 = 0 := by omega
      simp [h1, hc1]
  · have hnmem : j ∉ Finset.univ.filter (fun i => a i && x i) := by
      simp [Finset.mem_filter, hx]
    rw [if_neg (by simp [hx]), Finset.card_insert_of_notMem hnmem]
    set c := (Finset.univ.filter (fun i => a i && x i)).card with hc_def
    have h2 := Nat.mod_two_eq_zero_or_one c
    cases h2 with
    | inl h0 =>
      have hc1 : (c + 1) % 2 = 1 := by omega
      simp [h0, hc1]
    | inr h1 =>
      have hc1 : (c + 1) % 2 = 0 := by omega
      simp [h1, hc1]

/-- ★★ **A MEIA-NAT ESPECTRAL**: uma leitura com eixo povoado corta o cubo ao meio — as fibras do sim e do
não têm o mesmo cardinal (a involução de virar um bit do eixo é a bijeção). Uma leitura independente custa
exatamente um bit: metade do espaço residual. -/
theorem paridade_equilibrada {n : ℕ} (a : Fin n → Bool) (j : Fin n) (hj : a j = true) :
    Fintype.card {x : Fin n → Bool // paridade x a = true}
      = Fintype.card {x : Fin n → Bool // paridade x a = false} := by
  apply Fintype.card_congr
  refine ⟨fun x => ⟨virar j x.1, ?_⟩, fun y => ⟨virar j y.1, ?_⟩, ?_, ?_⟩
  · rw [paridade_virar x.1 a j hj]; simp [x.2]
  · rw [paridade_virar y.1 a j hj]; simp [y.2]
  · intro x; exact Subtype.ext (virar_duplo j x.1)
  · intro y; exact Subtype.ext (virar_duplo j y.1)

/-! ## O contrato dos gates -/

/-- [DEF] A dinâmica da descida: o passo (a remoção do que não tem par), o eixo da morte (a solução
transversal no poço — lido do ponto morto, não escolhido) e a ressurreição (o ponto do outro lado, lido do
espectro acumulado). -/
structure DinamicaDaDescida (n : ℕ) where
  passo : CNF n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro n → (Fin n → Bool)

/-- [DEF] O poço é o estacionamento dinâmico: o passo pinado não move o ponto. -/
def estaPinado {n : ℕ} (d : DinamicaDaDescida n) (φ : CNF n) (x : Fin n → Bool) : Prop :=
  d.passo φ x = x

/-- ★★ **OS GATES DA DESCIDA** — o contrato das camadas seguintes. Nenhum campo está admitido: são as
hipóteses nomeadas sob as quais a cota polinomial cai; prová-las para uma dinâmica concreta é o conteúdo
das pedras seguintes.

- **D (progresso):** fora do veredito, o passo ou está pinado ou reduz a altura estritamente.
- **G (crescimento por transversalidade):** a morte no poço lê a equação (o eixo lido do ponto morto, a
  paridade lida ali), e a ressurreição serve o espectro acumulado E a equação nova — o eixo novo é
  transversal ao já lido, portanto nenhuma sombra se lê duas vezes.
- **T (transporte):** o custo de computar o passo, o eixo e a ressurreição na fita — a ponte com a régua
  do Instituto, nomeada aqui como parâmetro e tipada na camada (iii) com o vocabulário da ponte TM2. -/
structure GatesDaDescida {n : ℕ} (d : DinamicaDaDescida n) (T : Prop) : Prop where
  progresso : ∀ (φ : CNF n) (x : Fin n → Bool),
    custoCNF φ x ≠ 0 → estaPinado d φ x ∨ custoCNF φ (d.passo φ x) < custoCNF φ x
  crescimento : ∀ (φ : CNF n) (S : Espectro n) (x : Fin n → Bool),
    estaPinado d φ x → custoCNF φ x ≠ 0 →
    serveEspectro (d.ressurreicao φ S)
      (S ++ [⟨d.eixoDaMorte φ x, paridade x (d.eixoDaMorte φ x)⟩]) = true
  transporte : T

end TGLExt.ADescidaPinada

#print axioms TGLExt.ADescidaPinada.a_descida_estaciona
#print axioms TGLExt.ADescidaPinada.paridade_virar
#print axioms TGLExt.ADescidaPinada.paridade_equilibrada
