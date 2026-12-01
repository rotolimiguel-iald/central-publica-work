import AParedeDoSpan

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A fibra é a coclasse (o degrau da dualidade): o resíduo é a translação do núcleo

[do Kimi, 23/11/2026, R0 — a estrutura do resíduo pronta para o argumento da aniquilação]

## De onde vem

A parede do span (`AParedeDoSpan`) refinou o G2: a morte lê um eixo transversal (fora do span). O lema que
fecha é a dualidade: o eixo fora do span toma os dois valores dentro do resíduo. O operador (23/11): «o
eixo se resolve com a morte e divide sempre porque realiza a poda — é o tetelestai — opera o recibo, a
transcrição». Esta pedra prepara o argumento da aniquilação: o resíduo habitado é a translação do núcleo da
leitura — a estrutura de coclasse, de onde a álgebra linear clássica lê o resultado.

## O que fica provado nesta pedra

1. `zipAdd_self_zero` e `zipAdd_zero_esq` — o eco cancela consigo e o zero é neutro no eco.
2. `oNucleo` — o núcleo da leitura: os pontos com leitura zero.
3. ★ `a_fibra_e_coclasse` — **o resíduo habitado é a coclasse do núcleo**: os pontos com leitura `vals` são
   exatamente as translações pelo ponto que serve, dos pontos com leitura zero. (A estrutura afim do
   resíduo, provada pela homomorfia da paridade.)

## O que NÃO se afirma

* A dualidade mesma (o eixo fora do span divide) é a pedra seguinte: com a coclasse, ela se lê assim — a
  paridade do eixo novo é constante na coclasse sse o eixo se anula no núcleo, e a aniquilação do núcleo é
  o span das linhas (o conteúdo clássico que falta tipar).
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AFibraECoclasse

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan

variable {n : ℕ}

/-- O eco consigo mesmo é zero: `v ⊞ v = zeros`. (Auxiliar da coclasse.) -/
theorem zipAdd_self_zero : ∀ (v : List (ZMod 2)),
    List.zipWith (· + ·) v v = List.replicate v.length 0 := by
  intro v
  induction v with
  | nil => rfl
  | cons a ax ih =>
    simp [List.zipWith_cons_cons, List.replicate_succ, CharTwo.add_self_eq_zero, ih]

/-- O zero é neutro no eco, à esquerda: `zeros ⊞ v = v`. (Auxiliar da coclasse.) -/
theorem zipAdd_zero_esq : ∀ (m : ℕ) (v : List (ZMod 2)), v.length = m →
    List.zipWith (· + ·) (List.replicate m 0) v = v := by
  intro m
  induction m with
  | zero =>
    intro v hv
    cases v with
    | nil => rfl
    | cons c cs => simp at hv
  | succ k ih =>
    intro v hv
    cases v with
    | nil => simp at hv
    | cons b bx =>
      have hll : bx.length = k := by simpa using hv
      simp [List.replicate_succ, List.zipWith_cons_cons, zero_add, ih bx hll]

/-- [DEF] O núcleo da leitura: os pontos com leitura zero. -/
def oNucleo {n : ℕ} (axes : List (Fin n → Bool)) : Finset (Fin n → Bool) :=
  Finset.univ.filter fun k => leitura2 axes k = List.replicate axes.length 0

/-- O comprimento da leitura é o número de eixos. (Auxiliar da coclasse.) -/
theorem leitura2_length {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) :
    (leitura2 axes x).length = axes.length := by
  unfold leitura2
  rw [List.length_map]

/-- ★ **A FIBRA É A COCLASSE**: os pontos com leitura `vals` são as translações, pelo ponto que serve, dos
pontos do núcleo. (O resíduo é afim: a estrutura que a dualidade lê.) -/
theorem a_fibra_e_coclasse {n : ℕ} (axes : List (Fin n → Bool)) (vals : List (ZMod 2))
    (x₀ : Fin n → Bool) (hx₀ : leitura2 axes x₀ = vals) :
    (Finset.univ.filter fun x => leitura2 axes x = vals)
      = (oNucleo axes).image (fun k => xorPonto k x₀) := by
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, oNucleo]
  constructor
  · intro hx
    refine ⟨xorPonto x x₀, ?_, ?_⟩
    · have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      rw [leitura2_xor, hx, hx₀, zipAdd_self_zero, hlen]
    · exact xorPonto_invol x x₀
  · intro h
    obtain ⟨k, hk, hkx⟩ := h
    have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
    rw [← hkx, leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]

end TGLExt.AFibraECoclasse

#print axioms TGLExt.AFibraECoclasse.zipAdd_self_zero
#print axioms TGLExt.AFibraECoclasse.zipAdd_zero_esq
#print axioms TGLExt.AFibraECoclasse.a_fibra_e_coclasse
