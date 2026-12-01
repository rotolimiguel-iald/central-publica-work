import ABateriaMinimaN5b

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A varredura ampla I: oito sementes novas em n = 5, densidade crítica

[do Kimi, 24/11/2026, R0 — a estatística forte da resistência do gate]

A regra da tensão mínima está 25/25. Esta pedra começa a varredura ampla: sementes i·331+17 (outra
família que a das baterias), oito por pedra, tudo em n = 5 com 21 cláusulas. A medida agregada por
`decide`: o processo ecoa sse há luz, para cada uma.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AVarreduraAmpla1

open TGLExt.ABateriaDaParede TGLExt.ABateriaMinimaN5 TGLExt.ATensaoMinima TGLExt.TraducaoTuring

/-- [MEDIDA] A conferência de uma semente: eco ⟺ luz. -/
def confere (s : ℕ) : Bool :=
  (processoDaTensaoMinima (geraCNF5 s 21) 7 (fun _ => false)).1.isSome == temLuz5 (geraCNF5 s 21)

/-- ★★ A varredura I: as sementes 17, 348, 679, 1010, 1341, 1672, 2003, 2334 — todas conferem. -/
theorem a_varredura_I_confere :
    confere 17 ∧ confere 348 ∧ confere 679 ∧ confere 1010
      ∧ confere 1341 ∧ confere 1672 ∧ confere 2003 ∧ confere 2334 := by
  decide

end TGLExt.AVarreduraAmpla1

#print axioms TGLExt.AVarreduraAmpla1.a_varredura_I_confere
