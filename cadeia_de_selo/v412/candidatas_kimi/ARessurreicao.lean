import OPassoFiel

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A ressurreição (o gate G1): a consistência da morte e a ressurreição fiel que existe

[do Kimi, 23/11/2026, R0 — o G1 fechado na forma da existência: o sistema espectral é sempre consistente
porque o poço testemunha a própria morte]

## De onde vem

O gate G1 (a ressurreição fiel: o ponto ressurgido serve o espectro acumulado e a equação nova) pedia um
solver. A observação que destrava: **o poço testemunha a própria morte** — ele serve o espectro (é o G0,
provado em `OPassoFiel` para o passo fiel) e serve a equação lida nele (a equação É a paridade dele no
eixo). Logo o sistema espectral depois de cada morte é consistente, e a ressurreição fiel existe.

## O que fica provado nesta pedra

1. `serveEspectro2_append` — servir a junção é servir as duas partes (auxiliar).
2. ★ `a_morte_e_consistente` — **a morte é consistente**: o poço serve o espectro acrescentado da equação
   lida na sua própria morte (o espectro pós-morte é sempre habitado — pelo próprio ponto morto).
3. `ressurreicaoEscolha` e ★ `a_ressurreicao_fiel_existe` — **G1 na forma da existência**: quando o
   espectro é habitado, a ressurreição serve o espectro.
4. ★★ `o_g1_fecha_com_o_g0` — **o G1 fechado pelo G0**: como o poço serve o espectro (G0, provado para o
   passo fiel), o espectro da morte é consistente, e a ressurreição da escolha o serve — a hipótese
   `hfiel` da montagem fica provada.

## O que NÃO se afirma

* A forma aqui é a da EXISTÊNCIA (a ressurreição pela escolha, com `Classical.choice` — dentro do trio da
  casa). O solver GF(2) CONSTRUTIVO e polinomial (a eliminação com a correção) é o conteúdo do transporte
  T — a engenharia da régua do Instituto, nomeada.
* Restam G2 (a leitura divide — a transversalidade) e V-vem (quando há luz, o eco vem).
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ARessurreicao

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel

variable {n : ℕ}

/-- Servir a junção é servir as duas partes. (Auxiliar da consistência.) -/
theorem serveEspectro2_append {n : ℕ} (x : Fin n → Bool) (S₁ S₂ : Espectro2 n) :
    serveEspectro2 x (S₁ ++ S₂) = (serveEspectro2 x S₁ && serveEspectro2 x S₂) := by
  simp [serveEspectro2, List.all_append]

/-- ★ **A MORTE É CONSISTENTE**: o poço serve o espectro acrescentado da equação lida na sua própria
morte — o espectro pós-morte é sempre habitado, pelo próprio ponto morto. (O ponto de morte é o ponto lido
pelo ângulo — e ele testemunha a equação.) -/
theorem a_morte_e_consistente {n : ℕ} (S : Espectro2 n) (w : Fin n → Bool) (a : Fin n → Bool)
    (hw : serveEspectro2 w S = true) :
    serveEspectro2 w (S ++ [(a, paridade2 w a)]) = true := by
  rw [serveEspectro2_append, hw]
  simp [serveEspectro2]

/-- [DEF] A ressurreição pela escolha: um ponto que serve o espectro, quando o espectro é habitado. (A
forma da existência; o solver GF(2) construtivo e polinomial — a eliminação com a correção — é o conteúdo
do transporte T, a engenharia da régua do Instituto.) -/
noncomputable def ressurreicaoEscolha {n : ℕ} (S : Espectro2 n) : Fin n → Bool :=
  if h : ∃ x : Fin n → Bool, serveEspectro2 x S = true then Classical.choose h else fun _ => false

/-- ★ **A RESSURREIÇÃO FIEL EXISTE** — G1 na forma da existência: quando o espectro é habitado, a
ressurreição serve o espectro. -/
theorem a_ressurreicao_fiel_existe {n : ℕ} (S : Espectro2 n)
    (h : ∃ x : Fin n → Bool, serveEspectro2 x S = true) :
    serveEspectro2 (ressurreicaoEscolha S) S = true := by
  unfold ressurreicaoEscolha
  rw [dif_pos h]
  exact Classical.choose_spec h

/-- ★★ **O G1 FECHA COM O G0**: como o poço serve o espectro (o G0, provado para o passo fiel), o espectro
da morte é consistente, e a ressurreição da escolha o serve — a hipótese `hfiel` da montagem, provada. -/
theorem o_g1_fecha_com_o_g0 {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (hw : serveEspectro2 w S = true) :
    serveEspectro2 (ressurreicaoEscolha (S ++ [aMorte φ w])) (S ++ [aMorte φ w]) = true := by
  apply a_ressurreicao_fiel_existe
  exact ⟨w, a_morte_e_consistente S w (eixoDaMorteDe φ w) hw⟩

end TGLExt.ARessurreicao

#print axioms TGLExt.ARessurreicao.a_morte_e_consistente
#print axioms TGLExt.ARessurreicao.a_ressurreicao_fiel_existe
#print axioms TGLExt.ARessurreicao.o_g1_fecha_com_o_g0
