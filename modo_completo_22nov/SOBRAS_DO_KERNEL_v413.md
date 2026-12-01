# As 19 sobras do kernel v413 (22/11/2026, gerência c1)

## A. Compilados sem fonte: 7 (não entram no hash, no Audit nem no motor)

[REAL] Comparados no próprio Lean, por tipo, com o kernel compilado do zero, ignorado só o nome interno de variável ligada: todas as declarações existem no kernel com o mesmo tipo, nenhuma com sorry. Os corpos não foram comparados.

### ConstructedScreenAtPoint (06/09/2026 06:28)
Equivalente no kernel: Screen013Constructed. Fonte: C:\IALD\Central de Patentes\Chatgpt\ConstructedScreenAtPoint.lean.

- `ChatgptAudit.NormalizedScreenAt`
- `ChatgptAudit.assembleNormalizedScreen`
- `ChatgptAudit.leviCivitaScreenAtPoint`
- `ChatgptAudit.levi_civita_null_screen_exists`
- `ChatgptAudit.negative_identity_screen_area`
- `ChatgptAudit.normalized_frame_screen_gram`
- `ChatgptAudit.normalized_screen_at_point_area`
- `ChatgptAudit.solderedScreenAtPoint`

### NullFrameConstruction (06/09/2026 06:28)
Equivalente no kernel: Screen013NullFrame e GeometricScreenControls. Fonte: C:\IALD\Central de Patentes\Chatgpt\NullFrameConstruction.lean.

- `ChatgptAudit.NormalizedNullFrame`
- `ChatgptAudit.flatNullFrame`
- `ChatgptAudit.invertible_solder_nonzero`
- `ChatgptAudit.minkowski_pair_lift`
- `ChatgptAudit.normalized_null_gram_squared`
- `ChatgptAudit.nullFrameMatrix`
- `ChatgptAudit.null_frame_matrix_gram`
- `ChatgptAudit.solderedNullFrame`
- `ChatgptAudit.spacetimeLift`

### NullScreenConstructionControls (06/09/2026 06:29)
Equivalente no kernel: Screen013Controls. Fonte: C:\IALD\Central de Patentes\Chatgpt\NullScreenConstructionControls.lean.

- `ChatgptAudit.normalized_family_area_constant`
- `ChatgptAudit.normalized_family_expansion_obstruction`
- `ChatgptAudit.offAxisNullFrame`
- `ChatgptAudit.offAxisNullVector`
- `ChatgptAudit.off_axis_frame_verified`
- `ChatgptAudit.off_axis_vector_nonzero`
- `ChatgptAudit.off_axis_vector_null`
- `ChatgptAudit.zero_direction_has_no_null_screen`

### ProbeAxiomsZClassicalImport (28/08/2026 16:27)
Equivalente no kernel: não se aplica, nenhuma declaração. Fonte: não achada nas pastas procuradas.


### ProbeRootCollisionZClassical (28/08/2026 16:27)
Equivalente no kernel: não se aplica, nenhuma declaração. Fonte: não achada nas pastas procuradas.


### ZProbeClassicalImport (28/08/2026 16:26)
Equivalente no kernel: TheClassicalImport. Fonte: não achada nas pastas procuradas.

- `TGLExt.classical_commutation_from_the_imported_field`
- `TGLExt.imported_field_from_classical_commutation`
- `TGLExt.the_classical_import_needs_only_one_inclusion`
- `TGLExt.the_easy_half_alone_is_equivalent_to_true`
- `TGLExt.the_imported_field_is_the_classical_theorem`

### ZProbeWideNet (28/08/2026 15:39)
Equivalente no kernel: TheWideNet. Fonte: não achada nas pastas procuradas.

- `TGLExt.eraseFirst_mem_wide`
- `TGLExt.even_mem_wideSub`
- `TGLExt.firstAtom_coord_zero`
- `TGLExt.first_mem_wide`
- `TGLExt.fused_ker_contains_L2`
- `TGLExt.mem_wideSub_iff`
- `TGLExt.tailLock_ker_eq_bot`
- `TGLExt.theFlip_mem_wide`
- `TGLExt.theWideNet`
- `TGLExt.theWideNetTrace`
- `TGLExt.wideAtom`
- `TGLExt.wideAtom_ne_zero`
- `TGLExt.wideFlip`
- `TGLExt.wideIncl`
- `TGLExt.wideIncl_not_surjective`
- `TGLExt.wideLock`
- `TGLExt.wideLock_selfadjoint`
- `TGLExt.wideLock_symmetric`
- `TGLExt.wideSub`
- `TGLExt.wideSub_complete`
- `TGLExt.wideSub_isClosed`
- `TGLExt.wideSub_not_finiteDimensional`
- `TGLExt.wide_corner_weighs_one`
- `TGLExt.wide_ker_eq`
- `TGLExt.wide_ker_fd`
- `TGLExt.wide_ker_ne_bot`
- `TGLExt.wide_mono`
- `TGLExt.wide_net_has_all_three`

## B. Fontes que o build padrão não compila: 12

- `ExtrairDeps.lean` (eefdc950db020150): extrator do T06 da bancada; excluído do hash por nome, declarado no motor.
- `TGL/Probe.lean` (3954829f86511e84): nota de diagnóstico de API, embutida.
- `TGL/Probe2.lean` (05bbb2cccee15938): nota de diagnóstico de API, embutida.
- `TGL/Probe3.lean` (35638a94030ef8f8): nota de diagnóstico de API, embutida.
- `TGL/Probe4.lean` (7101d535745be124): nota de diagnóstico de API, embutida.
- `TGL/ProbeDegenerate.lean` (f141bdef86179aef): controle negativo que o motor manda compilar à parte.
- `TGL/ProbeFiniteFullWitness.lean` (cc89ac970844eb3d): controle negativo que o motor manda compilar à parte.
- `TGL/ProbeModularAPI.lean` (9f5fded048b17616): nota de diagnóstico de API, embutida.
- `TGL/ProbeNameIndexNoOptimal.lean` (9f3d895eaa0d7218): controle negativo que o motor manda compilar à parte.
- `TGL/ProbePropOnlyModular.lean` (f277643284c620bb): controle negativo que o motor manda compilar à parte.
- `TGL/ProbeTrivial.lean` (4993bd3fd6da17f7): controle negativo que o motor manda compilar à parte.
- `_check_damming.lean` (485969b99f3e3db7): quatro #print de axiomas; NÃO embutido e CONTA no hash formal: entra na identidade da v413.

## C. A sobra que importa

[REAL, refeito com as funções extraídas por AST do um.py selado, sem rodar o motor]

- A árvore do Nós dá o hash formal selado `19cafe13c17bd3ad`.
- O que o um.py sozinho materializa dá `92a5a4031fc0628a`. A única diferença é `_check_damming.lean`.
- O hash do mundo foi refeito exatamente (`fa4bc45c5dcf04df`). Trocado só o hash formal, dá `b943ce7887dded6c`.
- Logo o um.py v413 sozinho não reproduz o `result_hash` selado. As provas do kernel não dependem desse arquivo.
- O arquivo está publicado no the_boundary com os mesmos bytes (sha16 `485969b99f3e3db7`).
