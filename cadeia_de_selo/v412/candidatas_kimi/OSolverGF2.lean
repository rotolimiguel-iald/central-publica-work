import ADualidade

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O solver GF(2) (o transporte T, parte 1): a forma escalonada e o ponto construído

[do Kimi, 23/11/2026, R0 — a ressurreição construtiva: o ponto é COMPUTADO, não escolhido]

## De onde vem

O gate G1 fechou na forma da existência (`ARessurreicao`, pela escolha clássica). O transporte T pede a
ressurreição construtiva: o solver GF(2) computado. Esta pedra tipa a eliminação na forma Gauss–Jordan
sobre o cubo: cada equação inserida é reduzida contra os pivôs (mata os bits de pivô dela) e, sobrando,
vira pivô e reduz os outros — a forma isolada de onde o ponto se lê direto (o bit de cada pivô é o valor da
sua equação; os demais bits, falso).

## O que fica provado nesta pedra

1. `paridade2_symm` e `paridade2_mask_xor` — a paridade é simétrica e aditiva também na máscara (o xor de
   máscaras soma as paridades).
2. `bitPivo`, `bitPivo_spec`, `bitPivo_none_spec` — o bit de pivô (o primeiro bit aceso) e as suas
   especificações.
3. `reduzirNova`, `inserirEscalonado`, `oEscalonado`, `pontoConstruido` — a eliminação e a leitura direta.

## O que NÃO se afirma

* A correção completa (o ponto construído serve o espectro original) é a parte 2: a cadeia de preservação
  (cada redução preserva o servir, nas duas direções) e o teorema da forma isolada. Nomeada, não admitida.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OSolverGF2

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade

variable {n : ℕ}

/-! ## A paridade na máscara -/

/-- A paridade é simétrica. (Auxiliar do solver.) -/
theorem paridade2_symm {n : ℕ} (x a : Fin n → Bool) : paridade2 x a = paridade2 a x := by
  unfold paridade2
  apply Finset.sum_congr rfl
  intro i _
  cases a i <;> cases x i <;> decide

/-- ★ A paridade é aditiva na máscara: o xor de máscaras soma as paridades. (Auxiliar do solver — a
correção da redução.) -/
theorem paridade2_mask_xor {n : ℕ} (x a b : Fin n → Bool) :
    paridade2 x (xorPonto a b) = paridade2 x a + paridade2 x b := by
  rw [paridade2_symm (x := x) (a := xorPonto a b), paridade2_add a b x, paridade2_symm (x := x) (a := a),
    paridade2_symm (x := x) (a := b)]

/-! ## O bit de pivô -/

/-- [DEF] O bit de pivô: o menor bit aceso da máscara (o mínimo do conjunto dos bits acesos). -/
def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  if h : ((Finset.univ : Finset (Fin n)).filter fun i => a i = true).Nonempty then
    some (((Finset.univ : Finset (Fin n)).filter fun i => a i = true).min' h)
  else none

/-- O bit de pivô está aceso na máscara. (Auxiliar do solver.) -/
theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true := by
  unfold bitPivo at h
  split at h
  · rename_i hne
    have h2 := Option.some.inj h
    have hmem : ((Finset.univ : Finset (Fin n)).filter fun k => a k = true).min' hne ∈
        (Finset.univ : Finset (Fin n)).filter (fun k => a k = true) := Finset.min'_mem _ _
    rw [h2] at hmem
    rw [Finset.mem_filter] at hmem
    exact hmem.2
  · simp at h

/-- ★ O bit de pivô é o MENOR aceso: todo bit aceso fica nele ou além. (Auxiliar do invariante.) -/
theorem bitPivo_minimal {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    ∀ j : Fin n, a j = true → i ≤ j := by
  unfold bitPivo at h
  split at h
  · rename_i hne
    have h2 := Option.some.inj h
    intro j hj
    have hmem : j ∈ (Finset.univ : Finset (Fin n)).filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ j, hj⟩
    have hle : ((Finset.univ : Finset (Fin n)).filter (fun k => a k = true)).min' hne ≤ j :=
      Finset.min'_le _ _ hmem
    rw [h2] at hle
    exact hle
  · simp at h

/-- Sem bit de pivô, a máscara é a zero. (Auxiliar do solver.) -/
theorem bitPivo_none_spec {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    ∀ i : Fin n, a i = false := by
  intro i
  unfold bitPivo at h
  split at h
  · simp at h
  · rename_i hne
    by_contra hc
    have hbit : a i = true := by
      cases ha : a i with
      | false => exact absurd ha hc
      | true => rfl
    have hmem : i ∈ (Finset.univ : Finset (Fin n)).filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ i, hbit⟩
    exact hne ⟨i, hmem⟩

/-! ## A eliminação -/

/-- [DEF] Reduzir a equação nova contra os pivôs: mata os bits de pivô dela. -/
def reduzirNova {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (pivots : Espectro2 n) :
    (Fin n → Bool) × ZMod 2 :=
  pivots.foldl (fun av p =>
    match bitPivo p.1 with
    | none => av
    | some i => if av.1 i then (xorPonto av.1 p.1, av.2 + p.2) else av) (a, v)

/-- [DEF] Inserir uma equação no escalonado: reduz a nova; sobrando, ela é o novo pivô e reduz os outros
(mata o bit dela neles). -/
def inserirEscalonado {n : ℕ} (e : (Fin n → Bool) × ZMod 2) (pivots : Espectro2 n) : Espectro2 n :=
  let (a, v) := reduzirNova e.1 e.2 pivots
  match bitPivo a with
  | none => pivots
  | some q => (a, v) :: pivots.map (fun p => if p.1 q then (xorPonto p.1 a, p.2 + v) else p)

/-- [DEF] O escalonado do espectro: a eliminação inteira, equação por equação. -/
def oEscalonado {n : ℕ} (S : Espectro2 n) : Espectro2 n :=
  S.foldl (fun ps e => inserirEscalonado e ps) []

/-- [DEF] O ponto construído: o bit de cada pivô é o valor da sua equação; os demais bits, falso. -/
def pontoConstruido {n : ℕ} (pivots : Espectro2 n) : Fin n → Bool :=
  fun j => match pivots.find? (fun p => decide (bitPivo p.1 = some j)) with
    | none => false
    | some p => decide (p.2 = 1)

/-- [DEF] A ressurreição construtiva: o ponto construído do escalonado do espectro. -/
def ressurreicaoConstrutiva {n : ℕ} (S : Espectro2 n) : Fin n → Bool :=
  pontoConstruido (oEscalonado S)

end TGLExt.OSolverGF2

#print axioms TGLExt.OSolverGF2.paridade2_symm
#print axioms TGLExt.OSolverGF2.paridade2_mask_xor
#print axioms TGLExt.OSolverGF2.bitPivo_spec
