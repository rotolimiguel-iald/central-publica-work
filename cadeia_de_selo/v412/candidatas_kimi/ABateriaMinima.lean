import ABateriaDaParede
import AContagemDaTensaoMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria com a regra corrigida I: n = 3

[do Kimi, 24/11/2026, R0 — as oito fórmulas da bateria I–II mais o contraexemplo, sob a tensão mínima]

A bateria I–II mediu a regra anterior (a primeira limpa) — 16/16 — e o contraexemplo a derrubou. Esta
pedra re-roda a bateria n=3 sob a regra da tensão mínima, mais o phiCE. A mesma congruência: o processo
da tensão mínima ecoa se e somente se há luz.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaMinima

open TGLExt.ABateriaDaParede TGLExt.ATensaoMinima TGLExt.TraducaoTuring

/-- ★★ As oito de n = 3 sob a regra mínima. -/
theorem bm1 : (processoDaTensaoMinima (geraCNF3 17 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 17 10) := by decide

theorem bm2 : (processoDaTensaoMinima (geraCNF3 1010 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1010 10) := by decide

theorem bm3 : (processoDaTensaoMinima (geraCNF3 1341 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1341 10) := by decide

theorem bm4 : (processoDaTensaoMinima (geraCNF3 1672 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1672 10) := by decide

/-- ★★ A bateria mínima I confere. -/
theorem a_bateria_minima_I_confere :
    ((processoDaTensaoMinima (geraCNF3 17 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 17 10))
    ∧ ((processoDaTensaoMinima (geraCNF3 1010 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1010 10))
    ∧ ((processoDaTensaoMinima (geraCNF3 1341 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1341 10))
    ∧ ((processoDaTensaoMinima (geraCNF3 1672 10) 5 (fun _ => false)).1.isSome
        = temLuz (geraCNF3 1672 10)) :=
  ⟨bm1, bm2, bm3, bm4⟩

/-- ★★ O contraexemplo na bateria: o phiCE ecoa com a luz (já medido na pedra 56 como a parede
atravessada — aqui como membro da bateria). -/
theorem bmCE : (processoDaTensaoMinima phiCE 5 (fun _ => false)).1.isSome
    = temLuz phiCE := by decide

end TGLExt.ABateriaMinima

#print axioms TGLExt.ABateriaMinima.a_bateria_minima_I_confere
#print axioms TGLExt.ABateriaMinima.bmCE
