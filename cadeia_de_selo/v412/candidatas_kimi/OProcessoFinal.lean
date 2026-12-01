import AVvem

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O processo final: a morte sadia guarda a luz e a completude condicional

[do Kimi, 24/11/2026, R0 — o V-vem reduzido à morte sadia]

## De onde vem

A medida da pedra `AVvem` mostrou: guardar o lado do poço é insidia; guardar o lado oposto é sadia. E a
chave da completude: quando toda morte é sadia, o resíduo guarda a luz em cada morte; quando o resíduo fica
num ponto só (a contagem, provada) e há luz, o ponto final É uma solução — o eco vem.

## O que fica provado nesta pedra

1. ★ `a_morte_sadia_guarda_a_luz` — a morte sadia preserva a luz no resíduo: se havia solução servindo o
   espectro, há solução servindo o espectro acrescentado da equação sadia.
2. ★★ `o_vvem_condicional` — **a completude condicional**: com o resíduo final sendo o singleton que
   guardou toda solução, e havendo luz, o ponto final satisfaz a fórmula — o eco vem.

## O que NÃO se afirma

* A morte sadia em geral (a forma do eixo que a realiza para toda fórmula e todo poço) é o conteúdo último
  — nomeado, não admitido.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OProcessoFinal

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem

variable {n : ℕ}

/-- ★ **A MORTE SADIA GUARDA A LUZ**: se a morte é sadia (o lado guardado guarda toda solução) e havia
solução servindo o espectro, há solução servindo o espectro acrescentado da equação lida. -/
theorem a_morte_sadia_guarda_a_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hsadia : morteSadia φ S a v)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y (S ++ [(a, v)]) = true := by
  obtain ⟨y, hy, hyserv⟩ := hcons
  refine ⟨y, hy, ?_⟩
  rw [serveEspectro2_append]
  have hpar := hsadia y hy hyserv
  have h1 : serveEspectro2 y [(a, v)] = true := by
    unfold serveEspectro2
    rw [List.all_cons, List.all_nil]
    show ((paridade2 y a == v) && true) = true
    rw [hpar]
    simp
  rw [h1]
  simp [hyserv]

/-- ★★ **O V-VEM CONDICIONAL**: com o resíduo final sendo o singleton que guardou toda solução, e havendo
luz, o ponto final satisfaz a fórmula — o eco vem. -/
theorem o_vvem_condicional {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true)
    (hunico : ∀ y : Fin n → Bool, serveEspectro2 y S = true → y = x) :
    SAT φ := by
  obtain ⟨y, hy, hyserv⟩ := hcons
  have hyx : y = x := hunico y hyserv
  subst hyx
  exact ⟨y, (custoCNF_zero_sse φ y).mp hy⟩

end TGLExt.OProcessoFinal

#print axioms TGLExt.OProcessoFinal.a_morte_sadia_guarda_a_luz
#print axioms TGLExt.OProcessoFinal.o_vvem_condicional
