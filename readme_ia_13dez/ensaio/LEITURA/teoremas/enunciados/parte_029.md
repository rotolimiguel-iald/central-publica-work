<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 29 of 138 · parte 29 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_028.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_030.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ProfileModularTransport` · v320 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileModularTransport.lean)

**def** `ChatgptAudit.Transport027.profileJ`

```lean
def profileJ (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerHilbert P ≃ₛₗᵢ[starRingEnd ℂ] TowerHilbert P :=
  (profileGNSUnitary P Q hpos).symm.trans ((towerJequiv Q).trans (profileGNSUnitary P Q hpos))
```

**theorem** `ChatgptAudit.Transport027.profile_j_apply` (proof elided · prova elidida)

```lean
theorem profile_j_apply (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) (x : TowerHilbert P) :
    profileJ P Q hpos x=profileGNSUnitary P Q hpos
      (towerJ Q ((profileGNSUnitary P Q hpos).symm x)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_j_involutive` (proof elided · prova elidida)

```lean
theorem profile_j_involutive (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert P) : profileJ P Q hpos (profileJ P Q hpos x)=x := …
```

**theorem** `ChatgptAudit.Transport027.profile_j_fixes_vector` (proof elided · prova elidida)

```lean
theorem profile_j_fixes_vector (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    profileJ P Q hpos (globalProfileVector P Q hpos)=globalProfileVector P Q hpos := …
```

**def** `ChatgptAudit.Transport027.profileHalfOperator`

```lean
def profileHalfOperator (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerHilbert P →ₗ.[ℂ] TowerHilbert P :=
  unitaryPartial (profileGNSUnitary P Q hpos) (closedModulatorCandidate Q)
```

**def** `ChatgptAudit.Transport027.profileDeltaOperator`

```lean
def profileDeltaOperator (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    TowerHilbert P →ₗ.[ℂ] TowerHilbert P :=
  unitaryPartial (profileGNSUnitary P Q hpos) (towerDeltaClosed Q)
```

**theorem** `ChatgptAudit.Transport027.profile_half_domain` (proof elided · prova elidida)

```lean
theorem profile_half_domain (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    (profileHalfOperator P Q hpos).domain=profileTomitaDomain P Q hpos := …
```

**theorem** `ChatgptAudit.Transport027.profile_js_equals_half` (proof elided · prova elidida)

```lean
theorem profile_js_equals_half (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : profileTomitaDomain P Q hpos) :
    profileJ P Q hpos (profileTomita P Q hpos x)=profileHalfOperator P Q hpos x := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_polar` (proof elided · prova elidida)

```lean
theorem profile_tomita_polar (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : profileTomitaDomain P Q hpos) :
    profileTomita P Q hpos x=profileJ P Q hpos (profileHalfOperator P Q hpos x) := …
```

**theorem** `ChatgptAudit.Transport027.profile_half_selfadjoint` (proof elided · prova elidida)

```lean
theorem profile_half_selfadjoint (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    IsSelfAdjoint (profileHalfOperator P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_half_positive` (proof elided · prova elidida)

```lean
theorem profile_half_positive (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : (profileHalfOperator P Q hpos).domain) :
    0≤(inner ℂ (x : TowerHilbert P) (profileHalfOperator P Q hpos x)).re := …
```

**theorem** `ChatgptAudit.Transport027.profile_half_closed` (proof elided · prova elidida)

```lean
theorem profile_half_closed (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    (profileHalfOperator P Q hpos).IsClosed := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_selfadjoint` (proof elided · prova elidida)

```lean
theorem profile_delta_selfadjoint (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    IsSelfAdjoint (profileDeltaOperator P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_positive` (proof elided · prova elidida)

```lean
theorem profile_delta_positive (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : (profileDeltaOperator P Q hpos).domain) :
    0≤(inner ℂ (x : TowerHilbert P) (profileDeltaOperator P Q hpos x)).re := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_closed` (proof elided · prova elidida)

```lean
theorem profile_delta_closed (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    (profileDeltaOperator P Q hpos).IsClosed := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_domain_dense` (proof elided · prova elidida)

```lean
theorem profile_delta_domain_dense (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Dense ((profileDeltaOperator P Q hpos).domain : Set (TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_domain_iff` (proof elided · prova elidida)

```lean
theorem profile_delta_domain_iff (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert P) :
    x∈(profileDeltaOperator P Q hpos).domain ↔
      ∃ hx : x∈(profileHalfOperator P Q hpos).domain,
        profileHalfOperator P Q hpos ⟨x,hx⟩∈(profileHalfOperator P Q hpos).domain := …
```

**def** `ChatgptAudit.Transport027.profileSquareInput`

```lean
def profileSquareInput (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : (profileDeltaOperator P Q hpos).domain) : (profileHalfOperator P Q hpos).domain :=
  ⟨x,((profile_delta_domain_iff P Q hpos (x : TowerHilbert P)).mp x.property).choose⟩
```

**def** `ChatgptAudit.Transport027.profileSquareMid`

```lean
def profileSquareMid (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : (profileDeltaOperator P Q hpos).domain) : (profileHalfOperator P Q hpos).domain :=
  ⟨profileHalfOperator P Q hpos (profileSquareInput P Q hpos x),
    ((profile_delta_domain_iff P Q hpos (x : TowerHilbert P)).mp x.property).choose_spec⟩
```

**theorem** `ChatgptAudit.Transport027.profile_delta_is_square` (proof elided · prova elidida)

```lean
theorem profile_delta_is_square (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : (profileDeltaOperator P Q hpos).domain) :
    profileDeltaOperator P Q hpos x=profileHalfOperator P Q hpos (profileSquareMid P Q hpos x) := …
```

**theorem** `ChatgptAudit.Transport027.profile_local_mem_half` (proof elided · prova elidida)

```lean
theorem profile_local_mem_half (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P a (globalProfileVector P Q hpos)∈(profileHalfOperator P Q hpos).domain := …
```

**theorem** `ChatgptAudit.Transport027.profile_half_local` (proof elided · prova elidida)

```lean
theorem profile_half_local (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileHalfOperator P Q hpos
      ⟨towerPi P a (globalProfileVector P Q hpos),profile_local_mem_half P Q hpos N a⟩=
        towerPi P (towerDeltaHalfLevel Q N a) (globalProfileVector P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_local_mem_delta` (proof elided · prova elidida)

```lean
theorem profile_local_mem_delta (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P a (globalProfileVector P Q hpos)∈(profileDeltaOperator P Q hpos).domain := …
```

**theorem** `ChatgptAudit.Transport027.profile_delta_local` (proof elided · prova elidida)

```lean
theorem profile_delta_local (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileDeltaOperator P Q hpos
      ⟨towerPi P a (globalProfileVector P Q hpos),profile_local_mem_delta P Q hpos N a⟩=
        towerPi P (towerDeltaLevel Q N a) (globalProfileVector P Q hpos) := …
```

### `TGLExt.ProfileOverlapFactorization` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileOverlapFactorization.lean)

**def** `ChatgptAudit.Profile026.siteAffinity`

```lean
def siteAffinity (P Q : SiteProfile) (n : ℕ) : ℝ :=
  diagonalAffinity (siteW (P.w n)) (siteW (Q.w n))
```

**def** `ChatgptAudit.Profile026.profileAffinity`

```lean
def profileAffinity (P Q : SiteProfile) (N : ℕ) : ℝ :=
  diagonalAffinity (towerW P N) (towerW Q N)
```

**theorem** `ChatgptAudit.Profile026.site_affinity_positive` (proof elided · prova elidida)

```lean
theorem site_affinity_positive (P Q : SiteProfile) (n : ℕ) : 0<siteAffinity P Q n := …
```

**theorem** `ChatgptAudit.Profile026.site_affinity_le_one` (proof elided · prova elidida)

```lean
theorem site_affinity_le_one (P Q : SiteProfile) (n : ℕ) : siteAffinity P Q n≤1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_positive` (proof elided · prova elidida)

```lean
theorem profile_affinity_positive (P Q : SiteProfile) (N : ℕ) : 0<profileAffinity P Q N := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_le_one` (proof elided · prova elidida)

```lean
theorem profile_affinity_le_one (P Q : SiteProfile) (N : ℕ) : profileAffinity P Q N≤1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_succ` (proof elided · prova elidida)

```lean
theorem profile_affinity_succ (P Q : SiteProfile) (N : ℕ) :
    profileAffinity P Q (N+1)=profileAffinity P Q N*siteAffinity P Q (N+1) := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_product` (proof elided · prova elidida)

```lean
theorem profile_affinity_product (P Q : SiteProfile) (N : ℕ) :
    profileAffinity P Q N=∏ n ∈ Finset.range (N+1), siteAffinity P Q n := …
```

**theorem** `ChatgptAudit.Profile026.relative_trace` (proof elided · prova elidida)

```lean
theorem relative_trace {ι : Type} [Fintype ι] [DecidableEq ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0≤q i) :
    (∑ i, (p i:ℂ)*(relativeFilter p q) i i)=(diagonalAffinity p q:ℂ) := …
```

**theorem** `ChatgptAudit.Profile026.profile_filter_step` (proof elided · prova elidida)

```lean
theorem profile_filter_step (P Q : SiteProfile) (N : ℕ) :
    relativeFilter (towerW P (N+1)) (towerW Q (N+1))=
      (relativeFilter (towerW P N) (towerW Q N)) ⊗ₖ
        (relativeFilter (siteW (P.w (N+1))) (siteW (Q.w (N+1)))) := …
```

**theorem** `ChatgptAudit.Profile026.profile_trace_step` (proof elided · prova elidida)

```lean
theorem profile_trace_step (P Q : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P (N+1) (towerStep a*relativeFilter (towerW P (N+1)) (towerW Q (N+1)))=
      tState P N (a*relativeFilter (towerW P N) (towerW Q N))*(siteAffinity P Q (N+1):ℂ) := …
```

**theorem** `ChatgptAudit.Profile026.profile_trace_push` (proof elided · prova elidida)

```lean
theorem profile_trace_push (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N)
    (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    tState P N (tPush hLN a*relativeFilter (towerW P N) (towerW Q N))=
      tState P L (a*relativeFilter (towerW P L) (towerW Q L))*
        ((profileAffinity P Q N/profileAffinity P Q L:ℝ):ℂ) := …
```

**theorem** `ChatgptAudit.Profile026.profile_filter_square_state` (proof elided · prova elidida)

```lean
theorem profile_filter_square_state (P Q : SiteProfile) (N : ℕ) :
    tState P N (relativeFilter (towerW P N) (towerW Q N)*
      relativeFilter (towerW P N) (towerW Q N))=1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_vectors_overlap` (proof elided · prova elidida)

```lean
theorem profile_vectors_overlap (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N) :
    inner ℂ (profileVector P Q L) (profileVector P Q N)=
      ((profileAffinity P Q N/profileAffinity P Q L:ℝ):ℂ) := …
```

**theorem** `ChatgptAudit.Profile026.profile_vectors_distance` (proof elided · prova elidida)

```lean
theorem profile_vectors_distance (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N) :
    ‖profileVector P Q L-profileVector P Q N‖^2=
      2-2*(profileAffinity P Q N/profileAffinity P Q L) := …
```

**theorem** `ChatgptAudit.Profile026.profile_inverse_overlap` (proof elided · prova elidida)

```lean
theorem profile_inverse_overlap (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N) :
    inner ℂ (hOmega P)
      (towerPi P (relativeFilter (towerW Q L) (towerW P L)) (profileVector P Q N))=
        ((profileAffinity P Q N/profileAffinity P Q L:ℝ):ℂ) := …
```

### `TGLExt.ProfileTomitaTransport` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileTomitaTransport.lean)

**def** `ChatgptAudit.Transport027.profilePairHomeomorph`

```lean
def profilePairHomeomorph (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    (TowerHilbert Q×TowerHilbert Q) ≃ₜ (TowerHilbert P×TowerHilbert P) :=
  (profileGNSUnitary P Q hpos).toHomeomorph.prodCongr (profileGNSUnitary P Q hpos).toHomeomorph
```

**def** `ChatgptAudit.Transport027.profileTomitaGraph`

```lean
def profileTomitaGraph (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Set (TowerHilbert P×TowerHilbert P) :=
  {p | ∃ A : TowerHilbert P →L[ℂ] TowerHilbert P,
    A∈theFactorObject P ∧
      p=(A (globalProfileVector P Q hpos),(star A) (globalProfileVector P Q hpos))}
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_graph_image` (proof elided · prova elidida)

```lean
theorem profile_tomita_graph_image (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    profilePairHomeomorph P Q hpos '' tomitaGraph Q=profileTomitaGraph P Q hpos := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_closed_graph_image` (proof elided · prova elidida)

```lean
theorem profile_tomita_closed_graph_image (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    profilePairHomeomorph P Q hpos '' closure (tomitaGraph Q)=closure (profileTomitaGraph P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_closed_graph_iff` (proof elided · prova elidida)

```lean
theorem profile_tomita_closed_graph_iff (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x y : TowerHilbert P) :
    (x,y)∈closure (profileTomitaGraph P Q hpos) ↔
      ((profileGNSUnitary P Q hpos).symm x,(profileGNSUnitary P Q hpos).symm y)∈closure (tomitaGraph Q) := …
```

**def** `ChatgptAudit.Transport027.profileTomitaDomain`

```lean
def profileTomitaDomain (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Submodule ℂ (TowerHilbert P) :=
  unitaryPartialDomain (profileGNSUnitary P Q hpos) (closedModulatorCandidate Q)
```

**def** `ChatgptAudit.Transport027.profileTomita`

```lean
def profileTomita (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    profileTomitaDomain P Q hpos →ₛₗ[starRingEnd ℂ] TowerHilbert P :=
  (profileGNSUnitary P Q hpos).toLinearEquiv.toLinearMap.comp
    ((closedTomita Q).comp
      (unitaryPartialInput (profileGNSUnitary P Q hpos) (closedModulatorCandidate Q)))
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_apply` (proof elided · prova elidida)

```lean
theorem profile_tomita_apply (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : profileTomitaDomain P Q hpos) :
    profileTomita P Q hpos x=profileGNSUnitary P Q hpos
      (closedTomita Q (unitaryPartialInput (profileGNSUnitary P Q hpos) (closedModulatorCandidate Q) x)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_graph` (proof elided · prova elidida)

```lean
theorem profile_tomita_graph (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : profileTomitaDomain P Q hpos) :
    ((x : TowerHilbert P),profileTomita P Q hpos x)∈closure (profileTomitaGraph P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_domain_iff` (proof elided · prova elidida)

```lean
theorem profile_tomita_domain_iff (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x : TowerHilbert P) :
    x∈profileTomitaDomain P Q hpos ↔ ∃ y, (x,y)∈closure (profileTomitaGraph P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_graph_single_valued` (proof elided · prova elidida)

```lean
theorem profile_tomita_graph_single_valued (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (x y z : TowerHilbert P)
    (hy : (x,y)∈closure (profileTomitaGraph P Q hpos))
    (hz : (x,z)∈closure (profileTomitaGraph P Q hpos)) : y=z := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_closed_graph_eq` (proof elided · prova elidida)

```lean
theorem profile_tomita_closed_graph_eq (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    range (fun x : profileTomitaDomain P Q hpos =>
      ((x : TowerHilbert P),profileTomita P Q hpos x))=closure (profileTomitaGraph P Q hpos) := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_is_closed` (proof elided · prova elidida)

```lean
theorem profile_tomita_is_closed (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    IsClosed (range (fun x : profileTomitaDomain P Q hpos =>
      ((x : TowerHilbert P),profileTomita P Q hpos x))) := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_domain_dense` (proof elided · prova elidida)

```lean
theorem profile_tomita_domain_dense (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q) :
    Dense (profileTomitaDomain P Q hpos : Set (TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_vector_mem_tomita` (proof elided · prova elidida)

```lean
theorem profile_factor_vector_mem_tomita (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P) :
    A (globalProfileVector P Q hpos)∈profileTomitaDomain P Q hpos := …
```

**theorem** `ChatgptAudit.Transport027.profile_tomita_extends_star` (proof elided · prova elidida)

```lean
theorem profile_tomita_extends_star (P Q : SiteProfile) (hpos : 0<profileAffinityLimit P Q)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P) :
    profileTomita P Q hpos ⟨A (globalProfileVector P Q hpos),profile_factor_vector_mem_tomita P Q hpos A hA⟩=
      (star A) (globalProfileVector P Q hpos) := …
```

### `TGLExt.ProfileTransportControls` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProfileTransportControls.lean)

**theorem** `ChatgptAudit.Transport027.relative_filter_same` (proof elided · prova elidida)

```lean
theorem relative_filter_same {ι : Type} [DecidableEq ι] (p : ι → ℝ) (hp : ∀ i, 0<p i) :
    relativeFilter p p=1 := …
```

**theorem** `ChatgptAudit.Transport027.profile_vectors_same` (proof elided · prova elidida)

```lean
theorem profile_vectors_same (P : SiteProfile) (N : ℕ) :
    profileVector P P N=hOmega P := …
```

**theorem** `ChatgptAudit.Transport027.global_profile_vector_same` (proof elided · prova elidida)

```lean
theorem global_profile_vector_same (P : SiteProfile) (hpos : 0<profileAffinityLimit P P) :
    globalProfileVector P P hpos=hOmega P := …
```

**theorem** `ChatgptAudit.Transport027.profile_unitary_self` (proof elided · prova elidida)

```lean
theorem profile_unitary_self (P : SiteProfile) (hpos : 0<profileAffinityLimit P P)
    (x : TowerHilbert P) : profileGNSUnitary P P hpos x=x := …
```

**theorem** `ChatgptAudit.Transport027.profile_unitary_self_symm` (proof elided · prova elidida)

```lean
theorem profile_unitary_self_symm (P : SiteProfile) (hpos : 0<profileAffinityLimit P P)
    (x : TowerHilbert P) : (profileGNSUnitary P P hpos).symm x=x := …
```

**theorem** `ChatgptAudit.Transport027.profile_factor_conjugation_self` (proof elided · prova elidida)

```lean
theorem profile_factor_conjugation_self (P : SiteProfile) (hpos : 0<profileAffinityLimit P P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) : profileFactorConjugation P P hpos A=A := …
```

**theorem** `ChatgptAudit.Transport027.profile_j_self` (proof elided · prova elidida)

```lean
theorem profile_j_self (P : SiteProfile) (hpos : 0<profileAffinityLimit P P)
    (x : TowerHilbert P) : profileJ P P hpos x=towerJ P x := …
```

**theorem** `ChatgptAudit.Transport027.profile_flow_self` (proof elided · prova elidida)

```lean
theorem profile_flow_self (P : SiteProfile) (hpos : 0<profileAffinityLimit P P)
    (t : ℝ) (x : TowerHilbert P) : profileModularFlow P P hpos t x=modularFlow P t x := …
```

**theorem** `ChatgptAudit.Transport027.gradual_profile_vector_ne_reference` (proof elided · prova elidida)

```lean
theorem gradual_profile_vector_ne_reference :
    globalProfileVector thirdThermalReference gradualProfile gradual_profile_affinity_positive≠hOmega thirdThermalReference := …
```

**theorem** `ChatgptAudit.Transport027.old_modular_orbit_ne_gradual` (proof elided · prova elidida)

```lean
theorem old_modular_orbit_ne_gradual (t : ℝ) :
    modularFlow thirdThermalReference t (hOmega thirdThermalReference)≠
      globalProfileVector thirdThermalReference gradualProfile gradual_profile_affinity_positive := …
```

**theorem** `ChatgptAudit.Transport027.gradual_first_eigenvalue` (proof elided · prova elidida)

```lean
theorem gradual_first_eigenvalue :
    localEigenvalue gradualProfile 0 (0 : Fin 2) 1=5/7 := …
```

**theorem** `ChatgptAudit.Transport027.reference_first_eigenvalue` (proof elided · prova elidida)

```lean
theorem reference_first_eigenvalue :
    localEigenvalue thirdThermalReference 0 (0 : Fin 2) 1=1/2 := …
```

**theorem** `ChatgptAudit.Transport027.gradual_eigenvalue_differs` (proof elided · prova elidida)

```lean
theorem gradual_eigenvalue_differs :
    localEigenvalue gradualProfile 0 (0 : Fin 2) 1≠
      localEigenvalue thirdThermalReference 0 (0 : Fin 2) 1 := …
```

**theorem** `ChatgptAudit.Transport027.gradual_transported_delta_value` (proof elided · prova elidida)

```lean
theorem gradual_transported_delta_value :
    profileDeltaOperator thirdThermalReference gradualProfile gradual_profile_affinity_positive
      ⟨profileEigenvector thirdThermalReference gradualProfile gradual_profile_affinity_positive 0 0 1,
        profile_eigenvector_mem_delta _ _ _ 0 0 1⟩=
      (5/7 : ℂ) • profileEigenvector thirdThermalReference gradualProfile gradual_profile_affinity_positive 0 0 1 := …
```

**theorem** `ChatgptAudit.Transport027.gradual_transported_flow_value` (proof elided · prova elidida)

```lean
theorem gradual_transported_flow_value (t : ℝ) :
    profileModularFlow thirdThermalReference gradualProfile gradual_profile_affinity_positive t
      (profileEigenvector thirdThermalReference gradualProfile gradual_profile_affinity_positive 0 0 1)=
      modularPhase t (Real.log (5/7)) •
        profileEigenvector thirdThermalReference gradualProfile gradual_profile_affinity_positive 0 0 1 := …
```

### `TGLExt.QuadraticGibbsCurve` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuadraticGibbsCurve.lean)

**theorem** `ChatgptAudit.Thermal024.quadratic_reparameterization_limit` (proof elided · prova elidida)

```lean
theorem quadratic_reparameterization_limit (f : ℝ → ℝ) (derivative frequency : ℝ)
    (hf : HasDerivAt f derivative 0) :
    Tendsto (fun t => (f ((frequency*t)^2)-f 0)/t^2) (𝓝[<] 0) (𝓝 (frequency^2*derivative)) := …
```

**theorem** `ChatgptAudit.Thermal024.quadratic_parameter_derivative` (proof elided · prova elidida)

```lean
theorem quadratic_parameter_derivative (frequency t : ℝ) :
    HasDerivAt (fun s : ℝ => (frequency*s)^2) (2*frequency^2*t) t := …
```

**def** `ChatgptAudit.Thermal024.quadraticGibbsWeights`

```lean
def quadraticGibbsWeights (p : ι → ℝ) (frequency t : ℝ) : ι → ℝ :=
  gibbsWeights p ((frequency*t)^2)
```

**def** `ChatgptAudit.Thermal024.quadraticGibbsTangent`

```lean
def quadraticGibbsTangent (p : ι → ℝ) (frequency t : ℝ) (i : ι) : ℝ :=
  gibbsTangent p ((frequency*t)^2) i*(2*frequency^2*t)
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_derivative` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_derivative (p : ι → ℝ) (hp : ∀ i, 0<p i) (frequency t : ℝ) (i : ι) :
    HasDerivAt (fun s => quadraticGibbsWeights p frequency s i) (quadraticGibbsTangent p frequency t i) t := …
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_tangent_continuous` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_tangent_continuous (p : ι → ℝ) (hp : ∀ i, 0<p i) (frequency : ℝ) (i : ι) :
    Continuous (fun t => quadraticGibbsTangent p frequency t i) := …
```

**def** `ChatgptAudit.Thermal024.quadraticGibbsCurve`

```lean
def quadraticGibbsCurve (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (frequency : ℝ) :
    DiagonalStateCurve p where
  weights := quadraticGibbsWeights p frequency
  tangent := quadraticGibbsTangent p frequency
  at_zero := by
    intro i
    simpa only [quadraticGibbsWeights,mul_zero,zero_pow (by decide : 2≠0)] using gibbs_weights_zero p hs i
  trace_one := fun t => gibbs_weights_normalized p hp ((frequency*t)^2)
  derivative_zero := quadratic_gibbs_derivative p hp frequency 0
  derivative_past := by
    filter_upwards [] with t
    exact quadratic_gibbs_derivative p hp frequency t
  tangent_continuous := fun i => (quadratic_gibbs_tangent_continuous p hp frequency i).continuousAt
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_positive` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (frequency t : ℝ) (i : ι) :
    0<quadraticGibbsWeights p frequency t i := …
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_tangent_zero` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_tangent_zero (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (frequency : ℝ) :
    (quadraticGibbsCurve p hp hs frequency).tangent 0=0 := …
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_relative_entropy_zero` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_relative_entropy_zero (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (frequency : ℝ) :
    Tendsto (fun t => diagonalRelativeEntropy (quadraticGibbsWeights p frequency t) p/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_modular_limit` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_modular_limit (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (frequency : ℝ) :
    Tendsto (fun t => modularIncrement p (quadraticGibbsWeights p frequency t)/t^2)
      (𝓝[<] 0) (𝓝 (-frequency^2*modularVariance p)) := …
```

**theorem** `ChatgptAudit.Thermal024.quadratic_gibbs_entropy_limit` (proof elided · prova elidida)

```lean
theorem quadratic_gibbs_entropy_limit (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) (frequency : ℝ) :
    Tendsto (fun t => (finiteEntropy (quadraticGibbsWeights p frequency t)-finiteEntropy p)/t^2)
      (𝓝[<] 0) (𝓝 (-frequency^2*modularVariance p)) := …
```

### `TGLExt.QuadraticStateResponse` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QuadraticStateResponse.lean)

**def** `ChatgptAudit.Micro021.affineStateCurve`

```lean
def affineStateCurve (p q : ι → ℝ) (hs : ∑ i, p i=1) (hq : ∑ i, q i=0) :
    DiagonalStateCurve p where
  weights := fun t i => p i+t*q i
  tangent := fun _ => q
  at_zero := by intro i; simp
  trace_one := by
    intro t
    simp only [Finset.sum_add_distrib,←Finset.mul_sum,hq,mul_zero,add_zero,hs]
  derivative_zero := by
    intro i
    simpa using ((hasDerivAt_id (0:ℝ)).mul_const (q i)).const_add (p i)
  derivative_past := by
    filter_upwards [] with t
    intro i
    simpa using ((hasDerivAt_id t).mul_const (q i)).const_add (p i)
  tangent_continuous := fun _ => continuousAt_const
```

**def** `ChatgptAudit.Micro021.quadraticStateCurve`

```lean
def quadraticStateCurve (p q : ι → ℝ) (hs : ∑ i, p i=1) (hq : ∑ i, q i=0) :
    DiagonalStateCurve p where
  weights := fun t i => p i+t^2*q i
  tangent := fun t i => 2*t*q i
  at_zero := by intro i; simp
  trace_one := by
    intro t
    simp only [Finset.sum_add_distrib,←Finset.mul_sum,hq,mul_zero,add_zero,hs]
  derivative_zero := by
    intro i
    simpa using (((hasDerivAt_id (0:ℝ)).pow 2).mul_const (q i)).const_add (p i)
  derivative_past := by
    filter_upwards [] with t
    intro i
    simpa using (((hasDerivAt_id t).pow 2).mul_const (q i)).const_add (p i)
  tangent_continuous := by
    intro i
    fun_prop
```

**theorem** `ChatgptAudit.Micro021.modular_increment_affine` (proof elided · prova elidida)

```lean
theorem modular_increment_affine (p q : ι → ℝ) (t : ℝ) :
    modularIncrement p (fun i => p i+t*q i)=t*(∑ i, q i*(-Real.log (p i))) := …
```

**theorem** `ChatgptAudit.Micro021.modular_increment_quadratic` (proof elided · prova elidida)

```lean
theorem modular_increment_quadratic (p q : ι → ℝ) (t : ℝ) :
    modularIncrement p (fun i => p i+t^2*q i)=t^2*(∑ i, q i*(-Real.log (p i))) := …
```

**theorem** `ChatgptAudit.Micro021.affine_relative_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem affine_relative_entropy_quadratic_limit (p q : ι → ℝ)
    (hs : ∑ i, p i=1) (hq : ∑ i, q i=0) (hp : ∀ i, 0<p i) :
    Tendsto (fun t => diagonalRelativeEntropy ((affineStateCurve p q hs hq).weights t) p/t^2)
      (𝓝[<] 0) (𝓝 (diagonalFisher p q/2)) := …
```

**theorem** `ChatgptAudit.Micro021.quadratic_relative_entropy_zero` (proof elided · prova elidida)

```lean
theorem quadratic_relative_entropy_zero (p q : ι → ℝ)
    (hs : ∑ i, p i=1) (hq : ∑ i, q i=0) (hp : ∀ i, 0<p i) :
    Tendsto (fun t => diagonalRelativeEntropy ((quadraticStateCurve p q hs hq).weights t) p/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Micro021.quadratic_modular_limit` (proof elided · prova elidida)

```lean
theorem quadratic_modular_limit (p q : ι → ℝ) (hs : ∑ i, p i=1) (hq : ∑ i, q i=0) :
    Tendsto (fun t => modularIncrement p ((quadraticStateCurve p q hs hq).weights t)/t^2)
      (𝓝[<] 0) (𝓝 (∑ i, q i*(-Real.log (p i)))) := …
```

**theorem** `ChatgptAudit.Micro021.quadratic_entropy_limit` (proof elided · prova elidida)

```lean
theorem quadratic_entropy_limit (p q : ι → ℝ) (hs : ∑ i, p i=1) (hq : ∑ i, q i=0)
    (hp : ∀ i, 0<p i) :
    Tendsto (fun t => (finiteEntropy ((quadraticStateCurve p q hs hq).weights t)-finiteEntropy p)/t^2)
      (𝓝[<] 0) (𝓝 (∑ i, q i*(-Real.log (p i)))) := …
```

### `TGLExt.RelativeEntropyFisherLimit` · v320 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeEntropyFisherLimit.lean)

**theorem** `ChatgptAudit.Micro021.state_log_ratio_slope` (proof elided · prova elidida)

```lean
theorem state_log_ratio_slope (hp : ∀ i, 0<p i) (i : ι) :
    Tendsto (fun t => (Real.log (X.weights t i)-Real.log (p i))/t)
      (𝓝[<] 0) (𝓝 (X.tangent 0 i/p i)) := …
```

**theorem** `ChatgptAudit.Micro021.relative_entropy_rate_slope` (proof elided · prova elidida)

```lean
theorem relative_entropy_rate_slope (hp : ∀ i, 0<p i) :
    Tendsto (fun t => relativeEntropyRate X t/t) (𝓝[<] 0)
      (𝓝 (diagonalFisher p (X.tangent 0))) := …
```

**theorem** `ChatgptAudit.Micro021.relative_entropy_curve_quadratic_limit` (proof elided · prova elidida)

```lean
theorem relative_entropy_curve_quadratic_limit (hp : ∀ i, 0<p i) :
    Tendsto (fun t => diagonalRelativeEntropy (X.weights t) p/t^2)
      (𝓝[<] 0) (𝓝 (diagonalFisher p (X.tangent 0)/2)) := …
```

**theorem** `ChatgptAudit.Micro021.relative_entropy_quadratic_zero_iff` (proof elided · prova elidida)

```lean
theorem relative_entropy_quadratic_zero_iff (hp : ∀ i, 0<p i) :
    Tendsto (fun t => diagonalRelativeEntropy (X.weights t) p/t^2)
      (𝓝[<] 0) (𝓝 0) ↔ X.tangent 0=0 := …
```

**theorem** `ChatgptAudit.Micro021.relative_entropy_first_order_zero` (proof elided · prova elidida)

```lean
theorem relative_entropy_first_order_zero (hp : ∀ i, 0<p i) :
    Tendsto (fun t => diagonalRelativeEntropy (X.weights t) p/t) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.RelativeEntropyGravityControls` · v320 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeEntropyGravityControls.lean)

**def** `ChatgptAudit.Micro021.halfWeights`

```lean
def halfWeights (_i : Fin 2) : ℝ := 1/2
```

**def** `ChatgptAudit.Micro021.signedResponse`

```lean
def signedResponse : Fin 2 → ℝ := ![1,-1]
```

**def** `ChatgptAudit.Micro021.thirdWeights`

```lean
def thirdWeights : Fin 2 → ℝ := ![1/3,2/3]
```

**theorem** `ChatgptAudit.Micro021.half_weights_positive` (proof elided · prova elidida)

```lean
theorem half_weights_positive : ∀ i, 0<halfWeights i := …
```

**theorem** `ChatgptAudit.Micro021.half_weights_normalized` (proof elided · prova elidida)

```lean
theorem half_weights_normalized : ∑ i, halfWeights i=1 := …
```

**theorem** `ChatgptAudit.Micro021.signed_response_trace_zero` (proof elided · prova elidida)

```lean
theorem signed_response_trace_zero : ∑ i, signedResponse i=0 := …
```

**theorem** `ChatgptAudit.Micro021.half_response_fisher` (proof elided · prova elidida)

```lean
theorem half_response_fisher : diagonalFisher halfWeights signedResponse=4 := …
```

**def** `ChatgptAudit.Micro021.halfAffine`

```lean
def halfAffine := affineStateCurve halfWeights signedResponse half_weights_normalized signed_response_trace_zero
```

**def** `ChatgptAudit.Micro021.halfQuadratic`

```lean
def halfQuadratic := quadraticStateCurve halfWeights signedResponse half_weights_normalized signed_response_trace_zero
```

**theorem** `ChatgptAudit.Micro021.half_affine_entropy_derivative` (proof elided · prova elidida)

```lean
theorem half_affine_entropy_derivative :
    HasDerivAt (fun t => finiteEntropy (halfAffine.weights t)) 0 0 := …
```

**theorem** `ChatgptAudit.Micro021.half_affine_relative_coefficient` (proof elided · prova elidida)

```lean
theorem half_affine_relative_coefficient :
    Tendsto (fun t => diagonalRelativeEntropy (halfAffine.weights t) halfWeights/t^2)
      (𝓝[<] 0) (𝓝 2) := …
```

**theorem** `ChatgptAudit.Micro021.first_order_does_not_imply_second_order` (proof elided · prova elidida)

```lean
theorem first_order_does_not_imply_second_order :
    HasDerivAt (fun t => finiteEntropy (halfAffine.weights t)) 0 0 ∧
    Tendsto (fun t => diagonalRelativeEntropy (halfAffine.weights t) halfWeights/t) (𝓝[<] 0) (𝓝 0) ∧
    ¬ Tendsto (fun t => diagonalRelativeEntropy (halfAffine.weights t) halfWeights/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Micro021.quadratic_response_is_not_frozen` (proof elided · prova elidida)

```lean
theorem quadratic_response_is_not_frozen (t : ℝ) (ht : t≠0) :
    halfQuadratic.weights t≠halfWeights := …
```

**theorem** `ChatgptAudit.Micro021.half_quadratic_relative_zero` (proof elided · prova elidida)

```lean
theorem half_quadratic_relative_zero :
    Tendsto (fun t => diagonalRelativeEntropy (halfQuadratic.weights t) halfWeights/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Micro021.third_weights_positive` (proof elided · prova elidida)

```lean
theorem third_weights_positive : ∀ i, 0<thirdWeights i := …
```

**theorem** `ChatgptAudit.Micro021.third_weights_normalized` (proof elided · prova elidida)

```lean
theorem third_weights_normalized : ∑ i, thirdWeights i=1 := …
```

**theorem** `ChatgptAudit.Micro021.third_modular_response` (proof elided · prova elidida)

```lean
theorem third_modular_response :
    (∑ i, signedResponse i*(-Real.log (thirdWeights i)))=Real.log 2 := …
```

**def** `ChatgptAudit.Micro021.thirdQuadratic`

```lean
def thirdQuadratic := quadraticStateCurve thirdWeights signedResponse
  third_weights_normalized signed_response_trace_zero
```

**theorem** `ChatgptAudit.Micro021.nontracial_quadratic_response` (proof elided · prova elidida)

```lean
theorem nontracial_quadratic_response :
    Tendsto (fun t => (finiteEntropy (thirdQuadratic.weights t)-finiteEntropy thirdWeights)/t^2)
      (𝓝[<] 0) (𝓝 (Real.log 2)) ∧
    Tendsto (fun t => modularIncrement thirdWeights (thirdQuadratic.weights t)/t^2)
      (𝓝[<] 0) (𝓝 (Real.log 2)) ∧
    Tendsto (fun t => diagonalRelativeEntropy (thirdQuadratic.weights t) thirdWeights/t^2)
      (𝓝[<] 0) (𝓝 0) ∧ 0<Real.log 2 := …
```

**theorem** `ChatgptAudit.Micro021.state_curve_purification_near` (proof elided · prova elidida)

```lean
theorem state_curve_purification_near {ι : Type} [Fintype ι] [DecidableEq ι]
    {p : ι → ℝ} (X : DiagonalStateCurve p) (hp : ∀ i, 0<p i) :
    ∀ᶠ t in 𝓝 (0:ℝ),
      (pureCutDensity (X.weights t)).PosSemidef ∧
      Matrix.trace (pureCutDensity (X.weights t))=1 ∧
      pureCutDensity (X.weights t)*pureCutDensity (X.weights t)=pureCutDensity (X.weights t) ∧
      partialTraceRight (pureCutDensity (X.weights t))=
        Matrix.diagonal (fun i => (X.weights t i:ℂ)) := …
```

**theorem** `ChatgptAudit.Micro021.tower_quadratic_relative_zero` (proof elided · prova elidida)

```lean
theorem tower_quadratic_relative_zero (P : SiteProfile) (N : ℕ)
    (q : chainIdx N → ℝ) (hq : ∑ i, q i=0) :
    Tendsto (fun t => diagonalRelativeEntropy
      ((quadraticStateCurve (towerW P N) q (towerW_sum P N) hq).weights t) (towerW P N)/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Micro021.half_modular_response_zero` (proof elided · prova elidida)

```lean
theorem half_modular_response_zero :
    (∑ i, signedResponse i*(-Real.log (halfWeights i)))=0 := …
```

**def** `ChatgptAudit.Micro021.flatVacuumMatching`

```lean
def flatVacuumMatching : QuadraticScreenMatching (Fin 2) flatConstructedScreen (fun _ => 0)
    1 (2*Real.pi) isOpen_univ (frame_metric_smooth univ flatSolder flat_solder_smooth)
    (fun _ _ => differentiableOn_const _) where …
```

**theorem** `ChatgptAudit.Micro021.flat_nonzero_matter_has_no_quadratic_matching` (proof elided · prova elidida)

```lean
theorem flat_nonzero_matter_has_no_quadratic_matching (ι : Type) [Fintype ι] :
    ¬ Nonempty (QuadraticScreenMatching ι flatConstructedScreen controlMatter 1 (2*Real.pi)
      isOpen_univ (frame_metric_smooth univ flatSolder flat_solder_smooth) control_matter_differentiable) := …
```

**theorem** `ChatgptAudit.Micro021.modular_increment_is_generator_trace` (proof elided · prova elidida)

```lean
theorem modular_increment_is_generator_trace {ι : Type} [Fintype ι] [DecidableEq ι]
    (p r : ι → ℝ) :
    (modularIncrement p r : ℂ)=Matrix.trace
      (Matrix.diagonal (fun i => ((r i-p i : ℝ):ℂ))*diagonalModularGenerator p) := …
```

### `TGLExt.RelativeEntropyProductBounds` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeEntropyProductBounds.lean)

**theorem** `ChatgptAudit.Response028.relative_atom_lower` (proof elided · prova elidida)

```lean
theorem relative_atom_lower (p q : ℝ) (hp : 0<p) (hq : 0<q) :
    q-p≤q*(Real.log q-Real.log p) := …
```

**theorem** `ChatgptAudit.Response028.relative_atom_upper` (proof elided · prova elidida)

```lean
theorem relative_atom_upper (p q : ℝ) (hp : 0<p) (hq : 0<q) :
    q*(Real.log q-Real.log p)≤(q-p)+(q-p)^2/p := …
```

**theorem** `ChatgptAudit.Response028.diagonal_relative_nonnegative` (proof elided · prova elidida)

```lean
theorem diagonal_relative_nonnegative (p q : ι → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i)
    (sp : ∑ i, p i=1) (sq : ∑ i, q i=1) :
    0≤diagonalRelativeEntropy q p := …
```

**theorem** `ChatgptAudit.Response028.diagonal_relative_upper` (proof elided · prova elidida)

```lean
theorem diagonal_relative_upper (p q : ι → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i)
    (sp : ∑ i, p i=1) (sq : ∑ i, q i=1) :
    diagonalRelativeEntropy q p≤∑ i, (q i-p i)^2/p i := …
```

**def** `ChatgptAudit.Response028.referenceEnergy`

```lean
def referenceEnergy (p r : ι → ℝ) : ℝ := ∑ i, r i*(-Real.log (p i))
```

**theorem** `ChatgptAudit.Response028.modular_increment_energy` (proof elided · prova elidida)

```lean
theorem modular_increment_energy (p r : ι → ℝ) :
    modularIncrement p r=referenceEnergy p r-finiteEntropy p := …
```

**theorem** `ChatgptAudit.Response028.reference_energy_product` (proof elided · prova elidida)

```lean
theorem reference_energy_product (p r : ι → ℝ) (q s : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j)
    (sr : ∑ i, r i=1) (ss : ∑ j, s j=1) :
    referenceEnergy (productWeights p q) (productWeights r s)=
      referenceEnergy p r+referenceEnergy q s := …
```

**theorem** `ChatgptAudit.Response028.modular_increment_product` (proof elided · prova elidida)

```lean
theorem modular_increment_product (p r : ι → ℝ) (q s : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j)
    (sp : ∑ i, p i=1) (sq : ∑ j, q j=1)
    (sr : ∑ i, r i=1) (ss : ∑ j, s j=1) :
    modularIncrement (productWeights p q) (productWeights r s)=
      modularIncrement p r+modularIncrement q s := …
```

**theorem** `ChatgptAudit.Response028.relative_entropy_product` (proof elided · prova elidida)

```lean
theorem relative_entropy_product (p r : ι → ℝ) (q s : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ j, 0<q j)
    (sp : ∑ i, p i=1) (sq : ∑ j, q j=1)
    (sr : ∑ i, r i=1) (ss : ∑ j, s j=1) :
    diagonalRelativeEntropy (productWeights r s) (productWeights p q)=
      diagonalRelativeEntropy r p+diagonalRelativeEntropy s q := …
```

**theorem** `ChatgptAudit.Response028.third_binary_modular_increment` (proof elided · prova elidida)

```lean
theorem third_binary_modular_increment (q : ℝ) :
    modularIncrement (siteW (1/3)) (siteW q)=(q-1/3)*Real.log 2 := …
```

**theorem** `ChatgptAudit.Response028.third_binary_relative_bound` (proof elided · prova elidida)

```lean
theorem third_binary_relative_bound (q : ℝ) (hq0 : 0<q) (hq1 : q<1) :
    0≤diagonalRelativeEntropy (siteW q) (siteW (1/3)) ∧
      diagonalRelativeEntropy (siteW q) (siteW (1/3))≤(9/2)*(q-1/3)^2 := …
```

### `TGLExt.RelativeProfilePreparation` · v320 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelativeProfilePreparation.lean)

**def** `ChatgptAudit.Profile026.relativeFilter`

```lean
def relativeFilter {ι : Type} [DecidableEq ι] (p q : ι → ℝ) : Matrix ι ι ℂ :=
  Matrix.diagonal (fun i => (Real.sqrt (q i/p i) : ℂ))
```

**def** `ChatgptAudit.Profile026.profileVector`

```lean
def profileVector (P Q : SiteProfile) (N : ℕ) : TowerHilbert P :=
  towerPi P (relativeFilter (towerW P N) (towerW Q N)) (hOmega P)
```

**def** `ChatgptAudit.Profile026.profileState`

```lean
def profileState (P Q : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) : ℂ :=
  inner ℂ (profileVector P Q N) (A (profileVector P Q N))
```

**theorem** `ChatgptAudit.Profile026.relative_filter_self_adjoint` (proof elided · prova elidida)

```lean
theorem relative_filter_self_adjoint {ι : Type} [DecidableEq ι] (p q : ι → ℝ) :
    (relativeFilter p q)ᴴ=relativeFilter p q := …
```

**theorem** `ChatgptAudit.Profile026.relative_weighted_square` (proof elided · prova elidida)

```lean
theorem relative_weighted_square (p q : ℝ) (hp : 0<p) (hq : 0≤q) :
    p*(Real.sqrt (q/p))^2=q := …
```

**theorem** `ChatgptAudit.Profile026.relative_amplitude_product` (proof elided · prova elidida)

```lean
theorem relative_amplitude_product (p q r z : ℝ) (hp : 0<p) (hq : 0≤q) :
    Real.sqrt ((q*z)/(p*r))=Real.sqrt (q/p)*Real.sqrt (z/r) := …
```

**theorem** `ChatgptAudit.Profile026.relative_filter_product` (proof elided · prova elidida)

```lean
theorem relative_filter_product {ι κ : Type} [DecidableEq ι] [DecidableEq κ]
    (p q : ι → ℝ) (r z : κ → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0≤q i) :
    relativeFilter (productWeights p r) (productWeights q z)=
      (relativeFilter p q) ⊗ₖ (relativeFilter r z) := …
```

**theorem** `ChatgptAudit.Profile026.relative_filter_local_state` (proof elided · prova elidida)

```lean
theorem relative_filter_local_state {ι : Type} [Fintype ι] [DecidableEq ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0≤q i) (a : Matrix ι ι ℂ) :
    (∑ i, (p i:ℂ)*((relativeFilter p q)ᴴ*a*relativeFilter p q) i i)=
      ∑ i, (q i:ℂ)*a i i := …
```

**theorem** `ChatgptAudit.Profile026.profile_state_local` (proof elided · prova elidida)

```lean
theorem profile_state_local (P Q : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileState P Q N (towerPi P a)=tState Q N a := …
```

**theorem** `ChatgptAudit.Profile026.profile_state_one` (proof elided · prova elidida)

```lean
theorem profile_state_one (P Q : SiteProfile) (N : ℕ) : profileState P Q N 1=1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_vector_norm` (proof elided · prova elidida)

```lean
theorem profile_vector_norm (P Q : SiteProfile) (N : ℕ) : ‖profileVector P Q N‖=1 := …
```

**theorem** `ChatgptAudit.Profile026.profile_state_marginal` (proof elided · prova elidida)

```lean
theorem profile_state_marginal (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N)
    (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    profileState P Q N (towerPi P a)=tState Q L a := …
```

**theorem** `ChatgptAudit.Profile026.profile_omega_overlap` (proof elided · prova elidida)

```lean
theorem profile_omega_overlap (P Q : SiteProfile) (N : ℕ) :
    inner ℂ (hOmega P) (profileVector P Q N)=
      (diagonalAffinity (towerW P N) (towerW Q N):ℂ) := …
```

**theorem** `ChatgptAudit.Profile026.relative_filter_reverse` (proof elided · prova elidida)

```lean
theorem relative_filter_reverse {ι : Type} [Fintype ι] [DecidableEq ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i) :
    relativeFilter p q*relativeFilter q p=1 := …
```

**theorem** `ChatgptAudit.Profile026.relative_filter_positive` (proof elided · prova elidida)

```lean
theorem relative_filter_positive {ι : Type} [Fintype ι] [DecidableEq ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i) :
    (relativeFilter p q).PosDef := …
```

### `TGLExt.ScalarStressConservation` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScalarStressConservation.lean)

**def** `ChatgptAudit.Coherent023.ClosedCovectorOn`

```lean
def ClosedCovectorOn (U : Set Coordinate4) (w : CovectorField4) : Prop :=
  ∀ x∈U, ∀ i j, coordinatePartial (fun y => w y j) x i=coordinatePartial (fun y => w y i) x j
```

**def** `ChatgptAudit.Coherent023.CovectorWaveOn`

```lean
def CovectorWaveOn (U : Set Coordinate4) (gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) : Prop := ∀ x∈U, covectorDivergence gInv Gamma w x=0
```

**def** `ChatgptAudit.Coherent023.potentialCovector`

```lean
def potentialCovector (potential : Coordinate4 → ℝ) : CovectorField4 :=
  fun x i => coordinatePartial potential x i
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_divergence_point` (proof elided · prova elidida)

```lean
theorem covector_stress_divergence_point (g gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) (coupling : ℝ) (x : Coordinate4)
    (hg : ∀ i j, DifferentiableAt ℝ (fun y => g y i j) x)
    (hgi : ∀ i j, DifferentiableAt ℝ (fun y => gInv y i j) x)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x)
    (hl : gInv x*g x=1) (hs : (gInv x)ᵀ=gInv x)
    (hm : ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (Gamma x) i=0)
    (hd : ∀ i, tensorFieldJet gInv x i= -Gamma x i*gInv x-gInv x*(Gamma x i)ᵀ) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (covectorStressField g gInv w coupling) x j=
      coupling*(covectorDivergence gInv Gamma w x*w x j+
        ∑ i, ∑ k, gInv x i k*w x k*(covectorDerivative Gamma w x i j-covectorDerivative Gamma w x j i)) := …
```

**theorem** `ChatgptAudit.Coherent023.covector_derivative_symmetric` (proof elided · prova elidida)

```lean
theorem covector_derivative_symmetric (Gamma : ConnectionField4) (w : CovectorField4) (x : Coordinate4)
    (hclosed : ∀ i j, coordinatePartial (fun y => w y j) x i=coordinatePartial (fun y => w y i) x j)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) (i j : Fin 4) :
    covectorDerivative Gamma w x i j=covectorDerivative Gamma w x j i := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_divergence_closed` (proof elided · prova elidida)

```lean
theorem covector_stress_divergence_closed (g gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) (coupling : ℝ) (x : Coordinate4)
    (hg : ∀ i j, DifferentiableAt ℝ (fun y => g y i j) x)
    (hgi : ∀ i j, DifferentiableAt ℝ (fun y => gInv y i j) x)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x)
    (hl : gInv x*g x=1) (hs : (gInv x)ᵀ=gInv x)
    (hm : ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (Gamma x) i=0)
    (hd : ∀ i, tensorFieldJet gInv x i= -Gamma x i*gInv x-gInv x*(Gamma x i)ᵀ)
    (hW : ∀ i j, covectorDerivative Gamma w x i j=covectorDerivative Gamma w x j i) (j : Fin 4) :
    tensorFieldDivergence gInv Gamma (covectorStressField g gInv w coupling) x j=
      coupling*(covectorDivergence gInv Gamma w x*w x j) := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_conservation_iff_wave_at` (proof elided · prova elidida)

```lean
theorem covector_stress_conservation_iff_wave_at (g gInv : TensorField4) (Gamma : ConnectionField4)
    (w : CovectorField4) (coupling : ℝ) (x : Coordinate4)
    (hg : ∀ i j, DifferentiableAt ℝ (fun y => g y i j) x)
    (hgi : ∀ i j, DifferentiableAt ℝ (fun y => gInv y i j) x)
    (hw : ∀ j, DifferentiableAt ℝ (fun y => w y j) x)
    (hl : gInv x*g x=1) (hs : (gInv x)ᵀ=gInv x)
    (hm : ∀ i, covariantTensorJet (g x) (tensorFieldJet g x) (Gamma x) i=0)
    (hd : ∀ i, tensorFieldJet gInv x i= -Gamma x i*gInv x-gInv x*(Gamma x i)ᵀ)
    (hW : ∀ i j, covectorDerivative Gamma w x i j=covectorDerivative Gamma w x j i)
    (hc : coupling≠0) (hw0 : w x≠0) :
    (∀ j, tensorFieldDivergence gInv Gamma (covectorStressField g gInv w coupling) x j=0) ↔
      covectorDivergence gInv Gamma w x=0 := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_conserved_on` (proof elided · prova elidida)

```lean
theorem covector_stress_conserved_on (U : Set Coordinate4) (hU : IsOpen U)
    (g gInv : TensorField4) (Gamma : ConnectionField4) (w : CovectorField4) (coupling : ℝ)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv) (hw : SmoothVectorOn U w)
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (hl : ∀ x∈U, gInv x*g x=1) (hr : ∀ x∈U, g x*gInv x=1)
    (ht : ∀ x∈U, ∀ i j k, Gamma x i k j=Gamma x j k i)
    (hclosed : ClosedCovectorOn U w) (hwave : CovectorWaveOn U gInv Gamma w) :
    ∀ x∈U, ∀ j, tensorFieldDivergence gInv Gamma (covectorStressField g gInv w coupling) x j=0 := …
```

**theorem** `ChatgptAudit.Coherent023.potential_covector_smooth` (proof elided · prova elidida)

```lean
theorem potential_covector_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (potential : Coordinate4 → ℝ) (hp : ContDiffOn ℝ ∞ potential U) :
    SmoothVectorOn U (potentialCovector potential) := …
```

**theorem** `ChatgptAudit.Coherent023.potential_covector_closed` (proof elided · prova elidida)

```lean
theorem potential_covector_closed (U : Set Coordinate4) (hU : IsOpen U)
    (potential : Coordinate4 → ℝ) (hp : ContDiffOn ℝ ∞ potential U) :
    ClosedCovectorOn U (potentialCovector potential) := …
```

### `TGLExt.SchmidtCutPurification` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SchmidtCutPurification.lean)

**def** `ChatgptAudit.schmidtAmplitude`

```lean
def schmidtAmplitude (p : ι → ℝ) : ι × ι → ℂ :=
  fun x => if x.1=x.2 then (Real.sqrt (p x.1) : ℂ) else 0
```

**def** `ChatgptAudit.pureCutDensity`

```lean
def pureCutDensity (p : ι → ℝ) : Matrix (ι × ι) (ι × ι) ℂ :=
  Matrix.vecMulVec (schmidtAmplitude p) (star (schmidtAmplitude p))
```

**def** `ChatgptAudit.partialTraceRight`

```lean
def partialTraceRight (rho : Matrix (ι × ι) (ι × ι) ℂ) : Matrix ι ι ℂ :=
  fun i k => ∑ j, rho (i,j) (k,j)
```

**def** `ChatgptAudit.partialTraceLeft`

```lean
def partialTraceLeft (rho : Matrix (ι × ι) (ι × ι) ℂ) : Matrix ι ι ℂ :=
  fun j l => ∑ i, rho (i,j) (i,l)
```

**theorem** `ChatgptAudit.sqrt_weight_product` (proof elided · prova elidida)

```lean
theorem sqrt_weight_product (x : ℝ) (hx : 0≤x) :
    (Real.sqrt x : ℂ)*star (Real.sqrt x : ℂ)=(x:ℂ) := …
```

**theorem** `ChatgptAudit.schmidt_amplitude_norm` (proof elided · prova elidida)

```lean
theorem schmidt_amplitude_norm (p : ι → ℝ) (hp : ∀ i, 0≤p i) (i j : ι) :
    schmidtAmplitude p (i,j)*star (schmidtAmplitude p (i,j))=
      if i=j then (p i:ℂ) else 0 := …
```

**theorem** `ChatgptAudit.schmidt_amplitude_normalized` (proof elided · prova elidida)

```lean
theorem schmidt_amplitude_normalized (p : ι → ℝ) (hp : ∀ i, 0≤p i) (hs : ∑ i, p i=1) :
    ∑ x, schmidtAmplitude p x*star (schmidtAmplitude p x)=1 := …
```

**theorem** `ChatgptAudit.pure_cut_positive` (proof elided · prova elidida)

```lean
theorem pure_cut_positive (p : ι → ℝ) : (pureCutDensity p).PosSemidef := …
```

**theorem** `ChatgptAudit.pure_cut_trace_one` (proof elided · prova elidida)

```lean
theorem pure_cut_trace_one (p : ι → ℝ) (hp : ∀ i, 0≤p i) (hs : ∑ i, p i=1) :
    Matrix.trace (pureCutDensity p)=1 := …
```

**theorem** `ChatgptAudit.pure_cut_idempotent` (proof elided · prova elidida)

```lean
theorem pure_cut_idempotent (p : ι → ℝ) (hp : ∀ i, 0≤p i) (hs : ∑ i, p i=1) :
    pureCutDensity p*pureCutDensity p=pureCutDensity p := …
```

**theorem** `ChatgptAudit.pure_cut_right_reduction` (proof elided · prova elidida)

```lean
theorem pure_cut_right_reduction (p : ι → ℝ) (hp : ∀ i, 0≤p i) :
    partialTraceRight (pureCutDensity p)=Matrix.diagonal (fun i => (p i:ℂ)) := …
```

**theorem** `ChatgptAudit.pure_cut_left_reduction` (proof elided · prova elidida)

```lean
theorem pure_cut_left_reduction (p : ι → ℝ) (hp : ∀ i, 0≤p i) :
    partialTraceLeft (pureCutDensity p)=Matrix.diagonal (fun i => (p i:ℂ)) := …
```

**theorem** `ChatgptAudit.trace_partial_right` (proof elided · prova elidida)

```lean
theorem trace_partial_right (rho : Matrix (ι × ι) (ι × ι) ℂ) (a : Matrix ι ι ℂ) :
    Matrix.trace (rho*(a ⊗ₖ (1:Matrix ι ι ℂ)))=Matrix.trace (partialTraceRight rho*a) := …
```

**theorem** `ChatgptAudit.pure_cut_left_expectation` (proof elided · prova elidida)

```lean
theorem pure_cut_left_expectation (p : ι → ℝ) (hp : ∀ i, 0≤p i) (a : Matrix ι ι ℂ) :
    Matrix.trace (pureCutDensity p*(a ⊗ₖ (1:Matrix ι ι ℂ)))=∑ i, (p i:ℂ)*a i i := …
```

**theorem** `ChatgptAudit.pure_cut_off_diagonal_zero` (proof elided · prova elidida)

```lean
theorem pure_cut_off_diagonal_zero (p : ι → ℝ) (i j : ι) (hij : i≠j) :
    pureCutDensity p (i,j) (i,j)=0 := …
```

**theorem** `ChatgptAudit.pure_cut_annihilated_projection` (proof elided · prova elidida)

```lean
theorem pure_cut_annihilated_projection (p : ι → ℝ) (i j : ι) (hij : i≠j) :
    (Matrix.single (i,j) (i,j) (1:ℂ) : Matrix (ι × ι) (ι × ι) ℂ)≠0 ∧
    Matrix.trace (pureCutDensity p*Matrix.single (i,j) (i,j) 1)=0 := …
```

### `TGLExt.Screen013Constructed` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Screen013Constructed.lean)

**structure** `ChatgptAudit.Screen013.NormalizedScreenAt`

```lean
structure NormalizedScreenAt (g B : Tensor4) (v : Coordinate4) where
  vectors : ScreenVectors
  certificate : NullScreenAt g B v vectors
  gram : screenGram g vectors=-1
```

**theorem** `ChatgptAudit.Screen013.normalized_frame_screen_gram` (proof elided · prova elidida)

```lean
theorem normalized_frame_screen_gram (g : Tensor4) (v : Coordinate4)
    (F : NormalizedNullFrame g v) : screenGram g (screenColumns F.frame)=-1 := …
```

**theorem** `ChatgptAudit.Screen013.negative_identity_screen_area` (proof elided · prova elidida)

```lean
theorem negative_identity_screen_area : screenArea (-1)=1 := …
```

**def** `ChatgptAudit.Screen013.assembleNormalizedScreen`

```lean
def assembleNormalizedScreen (g B : Tensor4) (v : Coordinate4)
    (F : NormalizedNullFrame g v) (hn : (F.frameᵀ*g*B*F.frame) 0 1=0) :
    NormalizedScreenAt g B v where
  vectors := screenColumns F.frame
  certificate := {
    frame := F.frame
    inverse := F.inverse
    metric := -1
    right_inverse := F.right_inverse
    gram := F.gram
    first_column := F.first_column
    columns := rfl
    first_screen_negative := by norm_num
    determinant_positive := by norm_num [Matrix.det_fin_two]
    preserves_null_pairing := hn }
  gram := normalized_frame_screen_gram g v F
```

**def** `ChatgptAudit.Screen013.solderedScreenAtPoint`

```lean
def solderedScreenAtPoint (U : Set Coordinate4) (hU : IsOpen U)
    (E D : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U (frameMetricField E) Gamma)
    (x : Coordinate4) (hx : x∈U)
    (hED : E x*D x=1) (hDE : D x*E x=1)
    (hg : ∀ a b, DifferentiableAt ℝ (fun y => frameMetricField E y a b) x)
    (hV : ∀ a, DifferentiableAt ℝ (fun y => V y a) x)
    (hv : V x≠0) (hn : ∀ y∈U, tensorQuad (frameMetricField E y) (V y)=0) :
    NormalizedScreenAt (frameMetricField E x) (covariantVectorGradient Gamma V x) (V x) := by
  let F := solderedNullFrame (E x) (D x) hED hDE (V x) hv (hn x hx)
  exact assembleNormalizedScreen _ _ _ F
    (null_field_preserves_frame_pairing U hU (frameMetricField E) Gamma V hm x hx
      (frame_metric_symmetric E x) hg hV hn F.frame F.first_column)
```

**def** `ChatgptAudit.Screen013.leviCivitaScreenAtPoint`

```lean
def leviCivitaScreenAtPoint (U : Set Coordinate4) (hU : IsOpen U)
    (E D : TensorField4) (V : VectorField4)
    (hED : ∀ y∈U, E y*D y=1) (hDE : ∀ y∈U, D y*E y=1)
    (hE : SmoothMatrixOn U E) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (hv : V x≠0)
    (hn : ∀ y∈U, tensorQuad (frameMetricField E y) (V y)=0) :
    NormalizedScreenAt (frameMetricField E x)
      (covariantVectorGradient (frameLeviCivita E D) V x) (V x) := …
```

**theorem** `ChatgptAudit.Screen013.normalized_screen_at_point_area` (proof elided · prova elidida)

```lean
theorem normalized_screen_at_point_area (g B : Tensor4) (v : Coordinate4)
    (S : NormalizedScreenAt g B v) : screenArea (screenGram g S.vectors)=1 := …
```

**theorem** `ChatgptAudit.Screen013.levi_civita_null_screen_exists` (proof elided · prova elidida)

```lean
theorem levi_civita_null_screen_exists (U : Set Coordinate4) (hU : IsOpen U)
    (E D : TensorField4) (V : VectorField4)
    (hED : ∀ y∈U, E y*D y=1) (hDE : ∀ y∈U, D y*E y=1)
    (hE : SmoothMatrixOn U E) (hV : SmoothVectorOn U V)
    (x : Coordinate4) (hx : x∈U) (hv : V x≠0)
    (hn : ∀ y∈U, tensorQuad (frameMetricField E y) (V y)=0) :
    ∃ S : ScreenVectors, Nonempty (NullScreenAt (frameMetricField E x)
      (covariantVectorGradient (frameLeviCivita E D) V x) (V x) S) ∧
      screenGram (frameMetricField E x) S=-1 ∧ screenArea (screenGram (frameMetricField E x) S)=1 := …
```

### `TGLExt.Screen013Controls` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Screen013Controls.lean)

**theorem** `ChatgptAudit.Screen013.zero_direction_has_no_null_screen` (proof elided · prova elidida)

```lean
theorem zero_direction_has_no_null_screen (g B : Tensor4) (S : ScreenVectors) :
    ¬ Nonempty (NullScreenAt g B 0 S) := …
```

**def** `ChatgptAudit.Screen013.offAxisNullVector`

```lean
def offAxisNullVector : Coordinate4 := ![5,3,4,0]
```

**theorem** `ChatgptAudit.Screen013.off_axis_vector_nonzero` (proof elided · prova elidida)

```lean
theorem off_axis_vector_nonzero : offAxisNullVector≠0 := …
```

**theorem** `ChatgptAudit.Screen013.off_axis_vector_null` (proof elided · prova elidida)

```lean
theorem off_axis_vector_null : tensorQuad eta4 offAxisNullVector=0 := …
```

**def** `ChatgptAudit.Screen013.offAxisNullFrame`

```lean
def offAxisNullFrame : NormalizedNullFrame eta4 offAxisNullVector :=
  flatNullFrame offAxisNullVector off_axis_vector_nonzero off_axis_vector_null
```

**theorem** `ChatgptAudit.Screen013.off_axis_frame_verified` (proof elided · prova elidida)

```lean
theorem off_axis_frame_verified :
    offAxisNullFrame.frame*offAxisNullFrame.inverse=1 ∧
    offAxisNullFrame.frameᵀ*eta4*offAxisNullFrame.frame=nullScreenGram (-1) ∧
    (∀ a, offAxisNullFrame.frame a 0=offAxisNullVector a) := …
```

**theorem** `ChatgptAudit.Screen013.normalized_family_area_constant` (proof elided · prova elidida)

```lean
theorem normalized_family_area_constant (g : ℝ → Tensor4) (S : ℝ → ScreenVectors)
    (hn : ∀ t, screenGram (g t) (S t)=-1) :
    (fun t => screenArea (screenGram (g t) (S t)))=(fun _ => (1:ℝ)) := …
```

**theorem** `ChatgptAudit.Screen013.normalized_family_expansion_obstruction` (proof elided · prova elidida)

```lean
theorem normalized_family_expansion_obstruction (g : ℝ → Tensor4)
    (S : ℝ → ScreenVectors) (theta t : ℝ)
    (hn : ∀ s, screenGram (g s) (S s)=-1)
    (hr : HasDerivAt (fun s => screenArea (screenGram (g s) (S s)))
      (theta*screenArea (screenGram (g t) (S t))) t) : theta=0 := …
```

### `TGLExt.Screen013NullFrame` · v320 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Screen013NullFrame.lean)

**def** `ChatgptAudit.Screen013.spacetimeLift`

```lean
def spacetimeLift (t : ℝ) (u : SpatialVector) : Coordinate4 := ![t,u 0,u 1,u 2]
```

**theorem** `ChatgptAudit.Screen013.minkowski_pair_lift` (proof elided · prova elidida)

```lean
theorem minkowski_pair_lift (t s : ℝ) (u w : SpatialVector) :
    tensorPair eta4 (spacetimeLift t u) (spacetimeLift s w)=t*s-inner ℝ u w := …
```

**def** `ChatgptAudit.Screen013.nullFrameMatrix`

```lean
def nullFrameMatrix (t : ℝ) (u : SpatialVector) (S : SpatialScreenBasis u) : Tensor4 :=
  fun a => ![(spacetimeLift t (t • u)) a,
    (spacetimeLift (-(2*t)⁻¹) ((2*t)⁻¹ • u)) a,
    (spacetimeLift 0 S.first) a,(spacetimeLift 0 S.second) a]
```

**theorem** `ChatgptAudit.Screen013.null_frame_matrix_gram` (proof elided · prova elidida)

```lean
theorem null_frame_matrix_gram (t : ℝ) (ht : t≠0) (u : SpatialVector)
    (hu : inner ℝ u u=1) (S : SpatialScreenBasis u) :
    (nullFrameMatrix t u S)ᵀ*eta4*nullFrameMatrix t u S=nullScreenGram (-1) := …
```

**theorem** `ChatgptAudit.Screen013.normalized_null_gram_squared` (proof elided · prova elidida)

```lean
theorem normalized_null_gram_squared :
    nullScreenGram (-1)*nullScreenGram (-1)=(1:Tensor4) := …
```

**structure** `ChatgptAudit.Screen013.NormalizedNullFrame`

```lean
structure NormalizedNullFrame (g : Tensor4) (v : Coordinate4) where
  frame : Tensor4
  inverse : Tensor4
  right_inverse : frame*inverse=1
  gram : frameᵀ*g*frame=nullScreenGram (-1)
  first_column : ∀ a, frame a 0=v a
```

**def** `ChatgptAudit.Screen013.flatNullFrame`

```lean
def flatNullFrame (v : Coordinate4) (hv : v≠0) (hn : tensorQuad eta4 v=0) :
    NormalizedNullFrame eta4 v := …
```

**theorem** `ChatgptAudit.Screen013.invertible_solder_nonzero` (proof elided · prova elidida)

```lean
theorem invertible_solder_nonzero (E D : Tensor4) (hDE : D*E=1)
    (v : Coordinate4) (hv : v≠0) : E.mulVec v≠0 := …
```

**def** `ChatgptAudit.Screen013.solderedNullFrame`

```lean
def solderedNullFrame (E D : Tensor4) (hED : E*D=1) (hDE : D*E=1)
    (v : Coordinate4) (hv : v≠0) (hn : tensorQuad (Eᵀ*eta4*E) v=0) :
    NormalizedNullFrame (Eᵀ*eta4*E) v := …
```

### `TGLExt.ScreenAreaCalculus` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenAreaCalculus.lean)

**abbrev** `ChatgptAudit.ScreenMatrix`

```lean
abbrev ScreenMatrix := Matrix (Fin 2) (Fin 2) ℝ
```

**abbrev** `ChatgptAudit.ScreenVectors`

```lean
abbrev ScreenVectors := Matrix (Fin 4) (Fin 2) ℝ
```

**def** `ChatgptAudit.HasMatrixDerivAt`

```lean
def HasMatrixDerivAt {m n : Type} (A : ℝ → Matrix m n ℝ)
    (dA : Matrix m n ℝ) (t : ℝ) : Prop :=
  ∀ i j, HasDerivAt (fun s => A s i j) (dA i j) t
```

**def** `ChatgptAudit.screenGram`

```lean
def screenGram (g : Tensor4) (S : ScreenVectors) : ScreenMatrix := Sᵀ*g*S
```

**def** `ChatgptAudit.screenArea`

```lean
def screenArea (h : ScreenMatrix) : ℝ := Real.sqrt h.det
```

**def** `ChatgptAudit.detTangent2`

```lean
def detTangent2 (h dh : ScreenMatrix) : ℝ :=
  dh 0 0*h 1 1+h 0 0*dh 1 1-(dh 0 1*h 1 0+h 0 1*dh 1 0)
```

**theorem** `ChatgptAudit.matrix_curve_deriv_transpose` (proof elided · prova elidida)

```lean
theorem matrix_curve_deriv_transpose {m n : Type}
    (A : ℝ → Matrix m n ℝ) (dA : Matrix m n ℝ) (t : ℝ)
    (hA : HasMatrixDerivAt A dA t) :
    HasMatrixDerivAt (fun s => (A s)ᵀ) dAᵀ t := …
```

**theorem** `ChatgptAudit.matrix_curve_deriv_mul` (proof elided · prova elidida)

```lean
theorem matrix_curve_deriv_mul {m n l : Type} [Fintype n]
    (A : ℝ → Matrix m n ℝ) (B : ℝ → Matrix n l ℝ)
    (dA : Matrix m n ℝ) (dB : Matrix n l ℝ) (t : ℝ)
    (hA : HasMatrixDerivAt A dA t) (hB : HasMatrixDerivAt B dB t) :
    HasMatrixDerivAt (fun s => A s*B s) (dA*B t+A t*dB) t := …
```

**theorem** `ChatgptAudit.screen_gram_derivative` (proof elided · prova elidida)

```lean
theorem screen_gram_derivative (g : ℝ → Tensor4) (S : ℝ → ScreenVectors)
    (dg : Tensor4) (dS : ScreenVectors) (t : ℝ)
    (hg : HasMatrixDerivAt g dg t) (hS : HasMatrixDerivAt S dS t) :
    HasMatrixDerivAt (fun s => screenGram (g s) (S s))
      ((dSᵀ*g t+(S t)ᵀ*dg)*S t+((S t)ᵀ*g t)*dS) t := …
```

**theorem** `ChatgptAudit.determinant_curve_derivative` (proof elided · prova elidida)

```lean
theorem determinant_curve_derivative (h : ℝ → ScreenMatrix) (dh : ScreenMatrix) (t : ℝ)
    (hh : HasMatrixDerivAt h dh t) :
    HasDerivAt (fun s => (h s).det) (detTangent2 (h t) dh) t := …
```

**theorem** `ChatgptAudit.determinant_congruence_tangent` (proof elided · prova elidida)

```lean
theorem determinant_congruence_tangent (h b : ScreenMatrix) :
    detTangent2 h (bᵀ*h+h*b)=2*Matrix.trace b*h.det := …
```

**theorem** `ChatgptAudit.screen_area_positive` (proof elided · prova elidida)

```lean
theorem screen_area_positive (h : ScreenMatrix) (hp : 0<h.det) : 0<screenArea h := …
```

**theorem** `ChatgptAudit.screen_area_squared` (proof elided · prova elidida)

```lean
theorem screen_area_squared (h : ScreenMatrix) (hp : 0≤h.det) :
    (screenArea h)^2=h.det := …
```

**theorem** `ChatgptAudit.screen_area_derivative` (proof elided · prova elidida)

```lean
theorem screen_area_derivative (h : ℝ → ScreenMatrix) (b : ScreenMatrix) (t : ℝ)
    (hp : 0<(h t).det)
    (hh : HasMatrixDerivAt h (bᵀ*h t+h t*b) t) :
    HasDerivAt (fun s => screenArea (h s)) (Matrix.trace b*screenArea (h t)) t := …
```

### `TGLExt.ScreenClausiusCoefficient` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenClausiusCoefficient.lean)

**def** `ChatgptAudit.Flow020.clausiusCoefficient`

```lean
def clausiusCoefficient (rate eta ricci matter : ℝ) : ℝ :=
  rate/2*(eta*ricci/(2*Real.pi)-matter)
```

**theorem** `ChatgptAudit.Flow020.residual_quadratic_coefficient` (proof elided · prova elidida)

```lean
theorem residual_quadratic_coefficient (rate eta ricci matter : ℝ) (area heat : ℝ → ℝ)
    (hA : Tendsto (fun t => (area t-area 0)/t^2) (𝓝[<] 0) (𝓝 (-ricci/2)))
    (hQ : Tendsto (fun t => heat t/t^2) (𝓝[<] 0) (𝓝 (-rate*matter/2))) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0)
      (𝓝 (clausiusCoefficient rate eta ricci matter)) := …
```

**theorem** `ChatgptAudit.Flow020.clausius_coefficient_zero_iff` (proof elided · prova elidida)

```lean
theorem clausius_coefficient_zero_iff (rate eta ricci matter : ℝ)
    (hrate : rate≠0) (heta : eta≠0) :
    clausiusCoefficient rate eta ricci matter=0 ↔ ricci=(2*Real.pi/eta)*matter := …
```

**theorem** `ChatgptAudit.Flow020.past_zero_limit_iff` (proof elided · prova elidida)

```lean
theorem past_zero_limit_iff (f : ℝ → ℝ) (c : ℝ)
    (hf : Tendsto f (𝓝[<] 0) (𝓝 c)) :
    Tendsto f (𝓝[<] 0) (𝓝 0) ↔ c=0 := …
```

**theorem** `ChatgptAudit.Flow020.screen_clausius_coefficient` (proof elided · prova elidida)

```lean
theorem screen_clausius_coefficient (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (ht : ∀ i j a, Gamma p i a j=Gamma p j a i)
    (E : PastContinuousExtension (screenHeatFlux P T rate)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta
        (inducedArea g P.curve P.screen.vectors) (pastIntegral E) t/t^2)
      (𝓝[<] 0)
      (𝓝 (clausiusCoefficient rate eta (tensorQuad (coordinateRicci Gamma p) v) (tensorQuad (T p) v))) := …
```

**theorem** `ChatgptAudit.Flow020.screen_clausius_iff_null_balance` (proof elided · prova elidida)

```lean
theorem screen_clausius_iff_null_balance (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (ht : ∀ i j a, Gamma p i a j=Gamma p j a i)
    (hrate : rate≠0) (heta : eta≠0)
    (E : PastContinuousExtension (screenHeatFlux P T rate)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta
        (inducedArea g P.curve P.screen.vectors) (pastIntegral E) t/t^2) (𝓝[<] 0) (𝓝 0) ↔
      tensorQuad (coordinateRicci Gamma p) v=(2*Real.pi/eta)*tensorQuad (T p) v := …
```

**theorem** `ChatgptAudit.Flow020.constructed_clausius_iff_null_balance` (proof elided · prova elidida)

```lean
theorem constructed_clausius_iff_null_balance (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hG : SmoothConnectionOn U Gamma)
    (hT : ∀ a b, DifferentiableOn ℝ (fun y => T y a b) U)
    (ht : ∀ i j a, Gamma p i a j=Gamma p j a i)
    (hrate : rate≠0) (heta : eta≠0) :
    Tendsto (fun t => horizonBalancePrimitive rate eta
        (inducedArea g P.curve P.screen.vectors) (constructedHeat P T rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) ↔
      tensorQuad (coordinateRicci Gamma p) v=(2*Real.pi/eta)*tensorQuad (T p) v := …
```

### `TGLExt.ScreenEntropyObstruction` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenEntropyObstruction.lean)

**theorem** `ChatgptAudit.equal_past_entropy_area_derivatives` (proof elided · prova elidida)

```lean
theorem equal_past_entropy_area_derivatives (entropy area : ℝ → ℝ) (eta t ds da : ℝ)
    (hs : HasDerivAt entropy ds t) (ha : HasDerivAt area da t)
    (h0 : entropy t=eta*area t)
    (he : ∀ᶠ s in 𝓝[<] t, entropy s=eta*area s) : ds=eta*da := …
```

**theorem** `ChatgptAudit.constant_entropy_forces_zero_area_rate` (proof elided · prova elidida)

```lean
theorem constant_entropy_forces_zero_area_rate (entropy eta : ℝ) (area : ℝ → ℝ)
    (t da : ℝ) (heta : eta≠0) (ha : HasDerivAt area da t)
    (h0 : entropy=eta*area t)
    (he : ∀ᶠ s in 𝓝[<] t, entropy=eta*area s) : da=0 := …
```

**theorem** `ChatgptAudit.constant_entropy_forces_zero_expansion` (proof elided · prova elidida)

```lean
theorem constant_entropy_forces_zero_expansion (entropy eta theta : ℝ)
    (area : ℝ → ℝ) (t : ℝ) (heta : eta≠0) (harea : area t≠0)
    (ha : HasDerivAt area (theta*area t) t)
    (h0 : entropy=eta*area t)
    (he : ∀ᶠ s in 𝓝[<] t, entropy=eta*area s) : theta=0 := …
```

**theorem** `ChatgptAudit.fixed_tower_entropy_forces_zero_expansion` (proof elided · prova elidida)

```lean
theorem fixed_tower_entropy_forces_zero_expansion (P : SiteProfile) (N : ℕ)
    (eta theta : ℝ) (area : ℝ → ℝ) (t : ℝ) (heta : eta≠0) (harea : area t≠0)
    (ha : HasDerivAt area (theta*area t) t)
    (h0 : reducedDiagonalEntropy (towerCutDensity P N)=eta*area t)
    (he : ∀ᶠ s in 𝓝[<] t, reducedDiagonalEntropy (towerCutDensity P N)=eta*area s) : theta=0 := …
```

**theorem** `ChatgptAudit.finite_entropy_area_rate_constraint` (proof elided · prova elidida)

```lean
theorem finite_entropy_area_rate_constraint {ι : Type} [Fintype ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∑ i, q i=0)
    (eta theta : ℝ) (area : ℝ → ℝ)
    (ha : HasDerivAt area (theta*area 0) 0)
    (h0 : finiteEntropy p=eta*area 0)
    (he : ∀ᶠ s in 𝓝[<] (0:ℝ), finiteEntropy (fun i => p i+s*q i)=eta*area s) :
    (∑ i, q i*(-Real.log (p i)))=eta*theta*area 0 := …
```

**theorem** `ChatgptAudit.geometric_expansion_excludes_frozen_tower_entropy` (proof elided · prova elidida)

```lean
theorem geometric_expansion_excludes_frozen_tower_entropy (P : SiteProfile) (N : ℕ)
    (g : ℝ → Tensor4) (S : ℝ → ScreenVectors) (D B F L : Tensor4)
    (h : ScreenMatrix) (t eta : ℝ) (heta : eta≠0) (htrace : Matrix.trace B≠0)
    (hFD : F*D=1) (hgram : Fᵀ*g t*F=nullScreenGram h)
    (hcols : S t=screenColumns F) (hp : 0<h.det)
    (hk : ∀ a, (B*F) a 0=0) (hn : (Fᵀ*g t*B*F) 0 1=0)
    (hg : HasMatrixDerivAt g (Lᵀ*g t+g t*L) t)
    (hS : HasMatrixDerivAt S ((B-L)*S t) t) :
    ¬ (reducedDiagonalEntropy (towerCutDensity P N)=eta*screenArea (screenGram (g t) (S t)) ∧
      ∀ᶠ s in 𝓝[<] t, reducedDiagonalEntropy (towerCutDensity P N)=
        eta*screenArea (screenGram (g s) (S s))) := …
```

### `TGLExt.ScreenFrameCompletion` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScreenFrameCompletion.lean)

**def** `ChatgptAudit.Screen014.rawScreenGram`

```lean
def rawScreenGram (a b c : ℝ) (h : ScreenMatrix) : Tensor4 :=
  !![0,-1,0,0; -1,a,b,c; 0,b,h 0 0,h 0 1; 0,c,h 1 0,h 1 1]
```

**def** `ChatgptAudit.Screen014.completionQ0`

```lean
def completionQ0 (b c : ℝ) (h : ScreenMatrix) : ℝ := (h 1 1*b-h 0 1*c)/h.det
```

**def** `ChatgptAudit.Screen014.completionQ1`

```lean
def completionQ1 (b c : ℝ) (h : ScreenMatrix) : ℝ := (h 0 0*c-h 1 0*b)/h.det
```

**def** `ChatgptAudit.Screen014.nullCompletion`

```lean
def nullCompletion (a b c : ℝ) (h : ScreenMatrix) : Tensor4 :=
  !![1,(a-b*completionQ0 b c h-c*completionQ1 b c h)/2,0,0;
     0,1,0,0; 0,-completionQ0 b c h,1,0; 0,-completionQ1 b c h,0,1]
```

**theorem** `ChatgptAudit.Screen014.raw_gram_shape` (proof elided · prova elidida)

```lean
theorem raw_gram_shape (G : Tensor4) (hs : Gᵀ=G)
    (h00 : G 0 0=0) (h01 : G 0 1= -1) (h02 : G 0 2=0) (h03 : G 0 3=0) :
    G=rawScreenGram (G 1 1) (G 1 2) (G 1 3) (screenBlock G) := …
```

**def** `ChatgptAudit.Screen014.coefficientCompletion`

```lean
def coefficientCompletion (a b c p q : ℝ) : Tensor4 :=
  !![1,(a-b*p-c*q)/2,0,0; 0,1,0,0; 0,-p,1,0; 0,-q,0,1]
```

**theorem** `ChatgptAudit.Screen014.completion_coefficients_solve` (proof elided · prova elidida)

```lean
theorem completion_coefficients_solve (b c : ℝ) (h : ScreenMatrix) (hd : h.det≠0) :
    h 0 0*completionQ0 b c h+h 0 1*completionQ1 b c h=b ∧
    h 1 0*completionQ0 b c h+h 1 1*completionQ1 b c h=c := …
```

**theorem** `ChatgptAudit.Screen014.completed_gram_coefficients` (proof elided · prova elidida)

```lean
theorem completed_gram_coefficients (a b c p q : ℝ) (h : ScreenMatrix)
    (hs : hᵀ=h) (hp : h 0 0*p+h 0 1*q=b) (hq : h 1 0*p+h 1 1*q=c) :
    (coefficientCompletion a b c p q)ᵀ*rawScreenGram a b c h*
      coefficientCompletion a b c p q=nullScreenGram h := …
```

**theorem** `ChatgptAudit.Screen014.completed_gram` (proof elided · prova elidida)

```lean
theorem completed_gram (a b c : ℝ) (h : ScreenMatrix) (hs : hᵀ=h) (hd : h.det≠0) :
    (nullCompletion a b c h)ᵀ*rawScreenGram a b c h*nullCompletion a b c h=nullScreenGram h := …
```

**theorem** `ChatgptAudit.Screen014.completion_first_column` (proof elided · prova elidida)

```lean
theorem completion_first_column (F : Tensor4) (a b c : ℝ) (h : ScreenMatrix) :
    ∀ i, (F*nullCompletion a b c h) i 0=F i 0 := …
```

**theorem** `ChatgptAudit.Screen014.completion_keeps_screen` (proof elided · prova elidida)

```lean
theorem completion_keeps_screen (F : Tensor4) (a b c : ℝ) (h : ScreenMatrix) :
    screenColumns (F*nullCompletion a b c h)=screenColumns F := …
```

**theorem** `ChatgptAudit.Screen014.null_screen_gram_determinant` (proof elided · prova elidida)

```lean
theorem null_screen_gram_determinant (h : ScreenMatrix) :
    (nullScreenGram h).det= -h.det := …
```

**theorem** `ChatgptAudit.Screen014.frame_det_nonzero_from_null_gram` (proof elided · prova elidida)

```lean
theorem frame_det_nonzero_from_null_gram (g F : Tensor4) (h : ScreenMatrix)
    (hgram : Fᵀ*g*F=nullScreenGram h) (hd : h.det≠0) : F.det≠0 := …
```

**def** `ChatgptAudit.Screen014.completedNullScreen`

```lean
def completedNullScreen (g B : Tensor4) (v : Coordinate4) (F : Tensor4)
    (a b c : ℝ) (h : ScreenMatrix)
    (hs : hᵀ=h) (hgram : Fᵀ*g*F=rawScreenGram a b c h)
    (hf : ∀ i, F i 0=v i) (hnegative : h 0 0 < 0) (hd : 0 < h.det)
    (hpair : ∀ w, tensorPair g v (B.mulVec w)=0) :
    NullScreenAt g B v (screenColumns F) := …
```

