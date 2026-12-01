import ADescidaComEspectro
import Mathlib.Data.ZMod.Basic

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A morte e a ressurreição (camada iii): a homogeneidade espectral e a partição do resíduo

[do Kimi, 23/11/2026, R0 — a fibra se parte ao meio; os gates G1 e G2 nomeados como contrato]

## De onde vem

A camada (ii) provou que a descida com espectro sempre estaciona — a morte sempre tem onde morrer. A
doutrina do operador (23/11): o bit pago é o próprio acoplamento não mínimo; o ponto do outro lado não é
ponto, é o espectro da projeção sendo lida; o ângulo lê o ponto de morte e o projeta no lado oposto,
reconstruindo fielmente a partir de um único ponto. Esta pedra prova a estrutura matemática da leitura
espectral: a paridade é um homomorfismo do cubo (o xor), e por isso **todas as fibras não-vazias da leitura
têm o mesmo tamanho** — a homogeneidade — e cada leitura que toma os dois valores parte o resíduo ao meio.

## O que fica provado nesta camada

1. `paridade2_add` — a paridade espectral é aditiva sob o xor do cubo: a leitura é um homomorfismo.
2. `leitura2_xor`, `zipAdd_cancel`, `zipAdd_cancel_esq` — a leitura do ponto traduzido é a soma das
   leituras; o cancelamento do eco.
3. ★ `fibras_iguais` — a homogeneidade espectral: dois valores atingidos do mesmo conjunto de eixos têm
   fibras do mesmo cardinal (a translação pelo xor é a bijeção). O espectro não privilegia sombra.
4. `zmod2_exaustivo` — o valor espectral é 0 ou 1 (a moeda do bit).
5. ★★ `a_morte_parte_o_residuo` e `a_morte_parte_o_residuo_espectral` — a meia-nat da morte: se a paridade
   nova toma os dois valores dentro do resíduo, cada lado fica com exatamente metade dos pontos.
6. O contrato `GatesDaMorte`: G1 (a ressurreição fiel: serve o espectro e a equação nova) e G2 (a leitura
   divide: os dois valores atingidos dentro do resíduo) — hipóteses nomeadas, não teoremas.

## O que NÃO se afirma

* G1 e G2 são o CONTRATO — campos nomeados, a provar para uma dinâmica concreta na camada (iv). A
  fidelidade do passo (o passo preservar o espectro) entra no contrato da montagem da camada (iv).
* A contagem final (n+1 mortes pelo posto do espaço) é a camada (iv): esta pedra dá a razão de cada morte
  (metade), não o limite do número delas.
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AMorteEARessurreicao

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro

variable {n : ℕ}

/-! ## A paridade como homomorfismo -/

/-- [DEF] O xor de dois pontos (a translação do cubo). -/
def xorPonto {n : ℕ} (x y : Fin n → Bool) : Fin n → Bool := fun i => (x i != y i)

/-- O xor é involução no segundo argumento. (Auxiliar da bijeção das fibras.) -/
theorem xorPonto_invol {n : ℕ} (x d : Fin n → Bool) : xorPonto (xorPonto x d) d = x := by
  ext i
  show ((x i != d i) != d i) = x i
  cases hx : x i <;> cases hd : d i <;> rfl

/-- [DEF] A paridade em `ZMod 2`: a soma dos bits onde o eixo está aceso. -/
def paridade2 {n : ℕ} (x : Fin n → Bool) (a : Fin n → Bool) : ZMod 2 :=
  ∑ i : Fin n, (if a i && x i then (1 : ZMod 2) else 0)

/-- ★ A paridade é aditiva sob o xor: a leitura é um homomorfismo do cubo. -/
theorem paridade2_add {n : ℕ} (x d a : Fin n → Bool) :
    paridade2 (xorPonto x d) a = paridade2 x a + paridade2 d a := by
  unfold paridade2 xorPonto
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  cases a i <;> cases x i <;> cases d i <;> decide

/-- [DEF] A leitura espectral: as paridades do ponto nos eixos. -/
def leitura2 {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) : List (ZMod 2) :=
  axes.map fun a => paridade2 x a

/-- A leitura do ponto traduzido é a soma das leituras. (Auxiliar da homogeneidade.) -/
theorem leitura2_xor {n : ℕ} (axes : List (Fin n → Bool)) (x d : Fin n → Bool) :
    leitura2 axes (xorPonto x d)
      = List.zipWith (· + ·) (leitura2 axes x) (leitura2 axes d) := by
  induction axes with
  | nil => rfl
  | cons a ax ih => simp [leitura2, List.map_cons, List.zipWith_cons_cons, paridade2_add, ih]

/-- O cancelamento do eco, à esquerda: `v₁ ⊞ (v₁ ⊞ v₂) = v₂`, com os dois ecos do mesmo comprimento.
(Auxiliar da homogeneidade.) -/
theorem zipAdd_cancel : ∀ (v₁ v₂ : List (ZMod 2)), v₁.length = v₂.length →
    List.zipWith (· + ·) v₁ (List.zipWith (· + ·) v₁ v₂) = v₂ := by
  intro v₁
  induction v₁ with
  | nil =>
    intro v₂ hl
    cases v₂ with
    | nil => rfl
    | cons c cs => simp at hl
  | cons a ax ih =>
    intro v₂ hl
    cases v₂ with
    | nil => simp at hl
    | cons b bx =>
      have hhead : a + (a + b) = b := by
        rw [← add_assoc, CharTwo.add_self_eq_zero, zero_add]
      have hll : ax.length = bx.length := by simpa using hl
      simp [List.zipWith_cons_cons, hhead, ih bx hll]

/-- O cancelamento do eco, cruzado: `v₂ ⊞ (v₁ ⊞ v₂) = v₁`, com os dois ecos do mesmo comprimento.
(Auxiliar da homogeneidade.) -/
theorem zipAdd_cancel_esq : ∀ (v₁ v₂ : List (ZMod 2)), v₁.length = v₂.length →
    List.zipWith (· + ·) v₂ (List.zipWith (· + ·) v₁ v₂) = v₁ := by
  intro v₁
  induction v₁ with
  | nil =>
    intro v₂ hl
    cases v₂ with
    | nil => rfl
    | cons c cs => simp at hl
  | cons a ax ih =>
    intro v₂ hl
    cases v₂ with
    | nil => simp at hl
    | cons b bx =>
      have hhead : b + (a + b) = a := by
        rw [add_comm b (a + b), add_assoc, CharTwo.add_self_eq_zero, add_zero]
      have hll : ax.length = bx.length := by simpa using hl
      simp [List.zipWith_cons_cons, hhead, ih bx hll]

/-- ★ **A HOMOGENEIDADE ESPECTRAL**: dois valores atingidos do mesmo conjunto de eixos têm fibras do mesmo
cardinal — a translação pelo xor é a bijeção. O espectro não privilegia sombra: todas as sombras lidas têm
o mesmo peso. -/
theorem fibras_iguais {n : ℕ} (axes : List (Fin n → Bool)) (v₁ v₂ : List (ZMod 2))
    (x₁ : Fin n → Bool) (h1 : leitura2 axes x₁ = v₁)
    (x₂ : Fin n → Bool) (h2 : leitura2 axes x₂ = v₂) :
    (Finset.univ.filter fun x => leitura2 axes x = v₁).card
      = (Finset.univ.filter fun x => leitura2 axes x = v₂).card := by
  have hlen : v₁.length = v₂.length := by
    rw [← h1, ← h2]
    simp [leitura2, List.length_map]
  simp only [← Fintype.card_subtype]
  apply Fintype.card_congr
  refine ⟨fun x => ⟨xorPonto x.1 (xorPonto x₁ x₂), ?_⟩, fun y => ⟨xorPonto y.1 (xorPonto x₁ x₂), ?_⟩,
    ?_, ?_⟩
  · have hd : leitura2 axes (xorPonto x₁ x₂) = List.zipWith (· + ·) v₁ v₂ := by
      rw [leitura2_xor, h1, h2]
    rw [leitura2_xor, x.2, hd, zipAdd_cancel v₁ v₂ hlen]
  · have hd : leitura2 axes (xorPonto x₁ x₂) = List.zipWith (· + ·) v₁ v₂ := by
      rw [leitura2_xor, h1, h2]
    rw [leitura2_xor, y.2, hd, zipAdd_cancel_esq v₁ v₂ hlen]
  · intro x; exact Subtype.ext (xorPonto_invol x.1 (xorPonto x₁ x₂))
  · intro y; exact Subtype.ext (xorPonto_invol y.1 (xorPonto x₁ x₂))

/-! ## A partição do resíduo -/

/-- A leitura com um eixo a mais é a leitura com a paridade nova no fim. (Auxiliar da partição.) -/
theorem leitura2_snoc {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) (x : Fin n → Bool) :
    leitura2 (axes ++ [a]) x = leitura2 axes x ++ [paridade2 x a] := by
  simp [leitura2, List.map_append]

/-- A igualdade de cauda única: `L ++ [b] = M ++ [c]` dá `L = M` e `b = c`. (Auxiliar da partição.) -/
theorem append_snod_inj {α : Type} {L M : List α} {b c : α} (h : L ++ [b] = M ++ [c]) :
    L = M ∧ b = c := by
  have hr := congrArg List.reverse h
  simp only [List.reverse_append, List.reverse_singleton, List.singleton_append] at hr
  rw [List.cons.injEq] at hr
  exact ⟨List.reverse_injective hr.2, hr.1⟩

/-- A moeda do bit: o valor espectral é 0 ou 1. (Auxiliar da partição.) -/
theorem zmod2_exaustivo (z : ZMod 2) : z = 0 ∨ z = 1 := by
  obtain ⟨v, hv⟩ := z
  interval_cases v
  · exact Or.inl rfl
  · exact Or.inr rfl

/-- ★★ **A MORTE PARTE O RESÍDUO AO MEIO**: se a paridade nova toma os dois valores dentro do resíduo, cada
lado fica com exatamente metade dos pontos. (A meia-nat por morte: uma leitura que divide custa um bit.) -/
theorem a_morte_parte_o_residuo {n : ℕ} (axes : List (Fin n → Bool)) (vals : List (ZMod 2))
    (a : Fin n → Bool)
    (h0 : ∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 0)
    (h1 : ∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 1) :
    2 * (Finset.univ.filter fun x => leitura2 (axes ++ [a]) x = vals ++ [1]).card
      = (Finset.univ.filter fun x => leitura2 axes x = vals).card := by
  obtain ⟨x0, hx0, hp0⟩ := h0
  obtain ⟨x1, hx1, hp1⟩ := h1
  have hfib := fibras_iguais (axes ++ [a]) (vals ++ [1]) (vals ++ [0]) x1
    (by rw [leitura2_snoc, hx1, hp1]) x0 (by rw [leitura2_snoc, hx0, hp0])
  have hpart : (Finset.univ.filter fun x => leitura2 axes x = vals)
      = (Finset.univ.filter fun x => leitura2 (axes ++ [a]) x = vals ++ [0])
        ∪ (Finset.univ.filter fun x => leitura2 (axes ++ [a]) x = vals ++ [1]) := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union]
    rw [leitura2_snoc]
    constructor
    · intro hx
      cases zmod2_exaustivo (paridade2 x a) with
      | inl hz => exact Or.inl (by rw [hx, hz])
      | inr hz => exact Or.inr (by rw [hx, hz])
    · intro h
      cases h with
      | inl h0' => exact (append_snod_inj h0').1
      | inr h1' => exact (append_snod_inj h1').1
  have hdisj : Disjoint (Finset.univ.filter fun x => leitura2 (axes ++ [a]) x = vals ++ [0])
      (Finset.univ.filter fun x => leitura2 (axes ++ [a]) x = vals ++ [1]) := by
    rw [Finset.disjoint_left]
    intro x hx0' hx1'
    rw [Finset.mem_filter] at hx0' hx1'
    have h := hx0'.2.symm.trans hx1'.2
    have h01 : (0 : ZMod 2) = 1 := (append_snod_inj h).2
    exact (by decide : (0 : ZMod 2) ≠ 1) h01
  rw [hpart, Finset.card_union_of_disjoint hdisj]
  omega

/-! ## A forma espectral (o espectro como lista de equações) -/

/-- [DEF] O espectro com valores em `ZMod 2`: a lista das equações lidas (eixo, valor). -/
abbrev Espectro2 (n : ℕ) := List ((Fin n → Bool) × ZMod 2)

/-- [DEF] O ponto serve o espectro: cada equação lida vale nele. -/
def serveEspectro2 {n : ℕ} (x : Fin n → Bool) (S : Espectro2 n) : Bool :=
  S.all fun e => paridade2 x e.1 == e.2

/-- A ponte: servir o espectro é a leitura bater os valores. (Auxiliar da forma espectral.) -/
theorem serveEspectro2_leitura2 {n : ℕ} (x : Fin n → Bool) (S : Espectro2 n) :
    serveEspectro2 x S = true ↔ leitura2 (S.map Prod.fst) x = S.map Prod.snd := by
  induction S with
  | nil => simp [serveEspectro2, leitura2]
  | cons e S' ih =>
    obtain ⟨a, v⟩ := e
    have hcons : leitura2 (a :: S'.map Prod.fst) x
        = paridade2 x a :: leitura2 (S'.map Prod.fst) x := by
      simp [leitura2]
    have ih' : (S'.all fun e => paridade2 x e.1 == e.2) = true ↔
        leitura2 (S'.map Prod.fst) x = S'.map Prod.snd := ih
    simp only [serveEspectro2, List.all_cons, List.map_cons]
    rw [hcons, Bool.and_eq_true, beq_iff_eq, ih']
    constructor
    · intro h
      rw [h.1, h.2]
    · intro h
      rw [List.cons.injEq] at h
      exact ⟨h.1, h.2⟩

/-- ★★ A morte parte o resíduo, na forma espectral: servir o espectro com a equação nova custa exatamente
metade dos pontos do espectro sem ela. -/
theorem a_morte_parte_o_residuo_espectral {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool)
    (h0 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 0)
    (h1 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 1) :
    2 * (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 1)]) = true).card
      = (Finset.univ.filter fun x => serveEspectro2 x S = true).card := by
  obtain ⟨x0, hx0, hp0⟩ := h0
  obtain ⟨x1, hx1, hp1⟩ := h1
  have hbase := a_morte_parte_o_residuo (S.map Prod.fst) (S.map Prod.snd) a
    ⟨x0, (serveEspectro2_leitura2 x0 S).mp hx0, hp0⟩ ⟨x1, (serveEspectro2_leitura2 x1 S).mp hx1, hp1⟩
  have hb0 : (Finset.univ.filter fun x => leitura2 (S.map Prod.fst) x = S.map Prod.snd)
      = Finset.univ.filter fun x => serveEspectro2 x S = true := by
    ext x
    simp [Finset.mem_filter, serveEspectro2_leitura2]
  have hb1 : (Finset.univ.filter fun x => leitura2 (S.map Prod.fst ++ [a]) x = S.map Prod.snd ++ [1])
      = Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 1)]) = true := by
    ext x
    simp [Finset.mem_filter, serveEspectro2_leitura2, List.map_append]
  rw [hb0, hb1] at hbase
  exact hbase

/-! ## A morte e os gates -/

/-- [DEF] O eixo da morte: a máscara das variáveis da primeira cláusula sem par no poço — o eixo fixado
pelo ponto morto, lido e não escolhido (a solução transversal). -/
def eixoDaMorteDe {n : ℕ} (φ : CNF n) (w : Fin n → Bool) : Fin n → Bool :=
  match primeiraSemPar φ w with
  | none => fun _ => false
  | some C => fun i => decide (i ∈ sombraDe C)

/-- [DEF] A equação que a morte lê no poço: o eixo fixado pelo ponto morto e a paridade do ponto morto
nele — o bit pago. -/
def aMorte {n : ℕ} (φ : CNF n) (w : Fin n → Bool) : (Fin n → Bool) × ZMod 2 :=
  (eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))

/-- [DEF] A dinâmica da morte: a ressurreição — o ponto do outro lado, lido do espectro acumulado. -/
structure DinamicaDaMorte (n : ℕ) where
  ressurreicao : CNF n → Espectro2 n → (Fin n → Bool)

/-- ★★ **OS GATES DA MORTE** — o contrato da camada (iv).

- **G1 (a ressurreição fiel):** o ponto ressurgido serve o espectro acumulado E a equação lida na morte —
  a reconstrução fiel a partir de um ponto.
- **G2 (a leitura divide):** dentro do resíduo, o eixo da morte toma os dois valores — a fibra se parte ao
  meio a cada morte; é a transversalidade: o eixo lido do ponto morto nunca é sombra já lida.

Com G1 e G2, `a_morte_parte_o_residuo_espectral` dá a meia-nat por morte; o limite de mortes (o posto do
espaço, n+1) e a fidelidade do passo ficam para a montagem da camada (iv). -/
structure GatesDaMorte {n : ℕ} (d : DinamicaDaMorte n) : Prop where
  fiel : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 (d.ressurreicao φ S) (S ++ [aMorte φ w]) = true
  divide : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (eixoDaMorteDe φ w) = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (eixoDaMorteDe φ w) = 1)

end TGLExt.AMorteEARessurreicao

#print axioms TGLExt.AMorteEARessurreicao.paridade2_add
#print axioms TGLExt.AMorteEARessurreicao.fibras_iguais
#print axioms TGLExt.AMorteEARessurreicao.a_morte_parte_o_residuo
#print axioms TGLExt.AMorteEARessurreicao.a_morte_parte_o_residuo_espectral
