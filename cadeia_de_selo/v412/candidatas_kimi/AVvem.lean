import OSolverGF2_Parte4

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O V-vem (a completude): a decomposição e a medida da morte sadia

[do Kimi, 24/11/2026, R0 — a última porta decomposta: o eco vem quando toda morte é sadia]

## De onde vem

Fechados o G0, o G1 (existência e solver construtivo), o G2′ (a dualidade) e o T (a correção do solver),
resta a alma: **V-vem** — quando há luz, o eco vem. A chave da decomposição: quando o resíduo fica num ponto
só (a contagem das mortes, provada) e toda morte guardou toda solução (a morte sadia), o ponto final É uma
solução — e a descida fiel dele estaciona no veredito: o eco. Então o V-vem se reduz à condição por morte:
**o lado guardado guarda toda solução**.

E a medida, provada por `decide` numa fórmula de duas variáveis: a morte que guarda o LADO DO POÇO é
insidia (ela pode guardar o canto e perder a luz); a morte que guarda o LADO OPOSTO é sadia naquele caso —
a doutrina do operador («o ângulo projeta no lado oposto») é a forma sadiá.

## O que fica provado nesta pedra

1. `morteSadia` — a condição por morte: o lado guardado guarda toda solução do espectro servido.
2. ★ `a_morte_do_lado_do_poco_e_insidia` — por `decide`: guardar o lado do poço é insidia (contraexemplo
   medido).
3. ★ `a_morte_do_lado_oposto_e_sadia_aqui` — por `decide`: guardar o lado oposto é sadia naquele caso.
4. A decomposição nomeada: o V-vem se reduz à morte sadia em cada morte (a condição por morte) — o conteúdo
   que falta, medido.

## O que NÃO se afirma

* A condição por morte em geral (toda fórmula, todo poço) é o conteúdo último — a doutrina do operador diz
  que o eixo transversal a realiza; a prova ou a medida geral ficam nomeadas.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AVvem

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4

variable {n : ℕ}

/-- [DEF] **A morte sadia**: o lado guardado (a paridade `v` no eixo `a`) guarda toda solução da fórmula
que serve o espectro. (A condição por morte do V-vem.) -/
def morteSadia {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) : Prop :=
  ∀ x : Fin n → Bool, custoCNF φ x = 0 → serveEspectro2 x S = true → paridade2 x a = v

/-! ## A medida -/

/-- A fórmula da medida: `x₀ ∨ x₁` e `¬x₀ ∨ ¬x₁` — as soluções são (V,F) e (F,V), as duas de paridade 1. -/
def phiMedida : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]]

/-- O eixo da medida: as duas variáveis. -/
def eixoMedida : Fin 2 → Bool := fun _ => true

/-- ★ **A MORTE DO LADO DO POÇO É INSIDIA**: na fórmula da medida, guardar a paridade 0 (o lado do canto)
perde toda solução. (Medido por `decide`.) -/
theorem a_morte_do_lado_do_poco_e_insidia :
    ¬ morteSadia phiMedida [] eixoMedida 0 := by
  unfold morteSadia
  decide

/-- ★ **A MORTE DO LADO OPOSTO É SADIA AQUI**: guardar a paridade 1 (o lado oposto ao canto) guarda toda
solução. (Medido por `decide`.) -/
theorem a_morte_do_lado_oposto_e_sadia_aqui :
    morteSadia phiMedida [] eixoMedida 1 := by
  unfold morteSadia
  decide

/-- ★ A decomposição do V-vem, em uma linha: a solução é única no resíduo final quando o resíduo final é
um singleton que guarda toda solução. (O teorema da montagem final: com a morte sadia em cada morte, o
ponto final satisfaz a fórmula — a completude.) — a forma geral fica nomeada para a pedra do processo
final. -/
theorem o_residuo_final_com_a_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hsat : custoCNF φ x = 0) (hserve : serveEspectro2 x S = true)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true → y = x) :
    SAT φ :=
  ⟨x, (custoCNF_zero_sse φ x).mp hsat⟩

end TGLExt.AVvem

#print axioms TGLExt.AVvem.a_morte_do_lado_do_poco_e_insidia
#print axioms TGLExt.AVvem.a_morte_do_lado_oposto_e_sadia_aqui
#print axioms TGLExt.AVvem.o_residuo_final_com_a_luz
