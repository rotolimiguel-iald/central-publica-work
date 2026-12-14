<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 10 of 138 · parte 10 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_009.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_011.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.RightMult` · before v212 · antes de v212 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RightMult.lean)

> # A PEDRA 96a — RightMult: a multiplicação à direita e o SEPARADOR
>   [TGLExt — v135, a chave da cunha]
>
> Ω é cíclico para M_TGL (pedra 86). Esta pedra prova que Ω é SEPARADOR:
>
> * `tState_kms` — a lei KMS do perfil geral: φ(ab) = φ(b·ρaρ⁻¹), com a
>   densidade diagonal EXPLÍCITA (computação de pesos, sem análise);
> * `rmulPre`/`rmulCLM`/`rTowerPi` — a multiplicação à DIREITA, limitada no
>   colimite (bound UNIFORME: Cauchy–Schwarz por entrada + pesos somando 1 +
>   a cauda ⊗1 fatorizada por indução de fatiamento espelhada) e estendida
>   a B(H_φ);
> * ★★ `rTowerPi_star` — o ADJUNTO MODULAR da direita: star(r_y) = r_{ρy†ρ⁻¹}
>   — o adjunto da direita é OUTRA direita, torcida pela densidade (KMS);
> * ★★ `rTowerPi_mem_commutant` — r(y) ∈ π(torre)′; e todo A ∈ M_TGL =
>   π(torre)′′ comuta com toda direita (`factor_comm_rTowerPi`);
> * ★ `rTowerPi_omega` — r(y)Ω = [y]: a órbita direita do Nome é a torre;
> * ★★★ `factor_omega_separating` — O SEPARADOR: A ∈ M_TGL, AΩ = 0 ⟹
>   A[y] = A(r(y)Ω) = r(y)(AΩ) = 0 no denso ⟹ A = 0.
>   Ω cíclico E separador para o fator — o par de Reeh–Schlieder da casa.
>
> β jamais literal. Sem sorry, sem axiom.

**instance** `TGLExt.chainIdx_nonempty`

```lean
instance chainIdx_nonempty : ∀ N, Nonempty (chainIdx N)
  | 0 => ⟨(0 : Fin 2)⟩
  | (N + 1) => ⟨((chainIdx_nonempty N).some, (0 : Fin 2))⟩
```

**def** `TGLExt.rhoMat`

> a densidade diagonal do andar N (os pesos da torre).

```lean
def rhoMat (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  Matrix.diagonal (fun k => ((towerW P N k : ℝ) : ℂ))
```

**def** `TGLExt.rhoMatInv`

> a inversa diagonal.

```lean
def rhoMatInv (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  Matrix.diagonal (fun k => (((towerW P N k)⁻¹ : ℝ) : ℂ))
```

**theorem** `TGLExt.rhoMat_mul_inv` (proof elided · prova elidida)

```lean
theorem rhoMat_mul_inv (P : SiteProfile) (N : ℕ) :
    rhoMat P N * rhoMatInv P N = 1 := …
```

**theorem** `TGLExt.rhoMatInv_mul` (proof elided · prova elidida)

```lean
theorem rhoMatInv_mul (P : SiteProfile) (N : ℕ) :
    rhoMatInv P N * rhoMat P N = 1 := …
```

**theorem** `TGLExt.rhoMat_conjT` (proof elided · prova elidida)

```lean
theorem rhoMat_conjT (P : SiteProfile) (N : ℕ) :
    (rhoMat P N)ᴴ = rhoMat P N := …
```

**theorem** `TGLExt.rhoMatInv_conjT` (proof elided · prova elidida)

```lean
theorem rhoMatInv_conjT (P : SiteProfile) (N : ℕ) :
    (rhoMatInv P N)ᴴ = rhoMatInv P N := …
```

**def** `TGLExt.modTwist`

> a torção modular de y: ρ·y†·ρ⁻¹ (o adjunto KMS da direita).

```lean
def modTwist (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  rhoMat P N * yᴴ * rhoMatInv P N
```

**theorem** `TGLExt.modTwist_apply` (proof elided · prova elidida)

```lean
theorem modTwist_apply (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) (j k : chainIdx N) :
    modTwist P y j k
      = ((towerW P N j : ℝ) : ℂ) * star (y k j)
          * (((towerW P N k)⁻¹ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.rho_conj_modTwist_star` (proof elided · prova elidida)

> desfazer a torção: ρ·(modTwist y)†·ρ⁻¹ = y.

```lean
theorem rho_conj_modTwist_star (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rhoMat P N * (modTwist P y)ᴴ * rhoMatInv P N = y := …
```

**theorem** `TGLExt.tState_kms` (proof elided · prova elidida)

> [KERNEL] ★★ A LEI KMS DO PERFIL: φ(a·b) = φ(b·ρaρ⁻¹) — computação
>     direta de pesos; a estrutura de equilíbrio do estado, explícita.

```lean
theorem tState_kms (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P N (a * b)
      = tState P N (b * (rhoMat P N * a * rhoMatInv P N)) := …
```

**def** `TGLExt.rmulPre`

> a multiplicação à direita por y (andar N) no colimite.

```lean
def rmulPre (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerPre P → TowerPre P :=
  Quotient.map
    (fun q => ⟨N ⊔ q.1, tPush le_sup_right q.2 * tPush le_sup_left y⟩)
    (by
      rintro q q' hq
      have hK : (N ⊔ q.1) ≤ (N ⊔ q.1) ⊔ (N ⊔ q'.1) := le_sup_left
      have hK' : (N ⊔ q'.1) ≤ (N ⊔ q.1) ⊔ (N ⊔ q'.1) := le_sup_right
      have eq := (towerEqv_iff (x := q) (y := q')
        (K := (N ⊔ q.1) ⊔ (N ⊔ q'.1))
        (le_sup_right.trans hK) (le_sup_right.trans hK')).mp hq
      refine (towerEqv_iff hK hK').mpr ?_
      show tPush hK (tPush le_sup_right q.2 * tPush le_sup_left y)
        = tPush hK' (tPush le_sup_right q'.2 * tPush le_sup_left y)
      rw [tPush_mul, tPush_mul, tPush_trans, tPush_trans, tPush_trans,
        tPush_trans, eq])
```

**theorem** `TGLExt.rmulPre_tof_at` (proof elided · prova elidida)

```lean
theorem rmulPre_tof_at {N M K : ℕ} (hN : N ≤ K) (hM : M ≤ K)
    (y : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : Matrix (chainIdx M) (chainIdx M) ℂ) :
    rmulPre P y (tof P M b) = tof P K (tPush hM b * tPush hN y) := …
```

**theorem** `TGLExt.rmulPre_comm_lmulPre` (proof elided · prova elidida)

> direita comuta com esquerda no pré-nível (associatividade da torre).

```lean
theorem rmulPre_comm_lmulPre {N M : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (y : Matrix (chainIdx M) (chainIdx M) ℂ) (v : TowerPre P) :
    rmulPre P y (lmulPre P x v) = lmulPre P x (rmulPre P y v) := …
```

**def** `TGLExt.wminP`

> o menor peso do andar N (positivo; finito não-vazio).

```lean
def wminP (P : SiteProfile) (N : ℕ) : ℝ :=
  Finset.univ.inf' Finset.univ_nonempty (towerW P N)
```

**theorem** `TGLExt.wminP_pos` (proof elided · prova elidida)

```lean
theorem wminP_pos (P : SiteProfile) (N : ℕ) : 0 < wminP P N := …
```

**theorem** `TGLExt.wminP_le` (proof elided · prova elidida)

```lean
theorem wminP_le (P : SiteProfile) (N : ℕ) (k : chainIdx N) :
    wminP P N ≤ towerW P N k := …
```

**theorem** `TGLExt.towerW_le_one` (proof elided · prova elidida)

```lean
theorem towerW_le_one (P : SiteProfile) (N : ℕ) (k : chainIdx N) :
    towerW P N k ≤ 1 := …
```

**theorem** `TGLExt.rmul_bound_base` (proof elided · prova elidida)

> [KERNEL] ★ o bound no andar de origem: ‖b·y‖²_φ ≤ (F(y)/wmin)·‖b‖²_φ.

```lean
theorem rmul_bound_base (P : SiteProfile) (N : ℕ)
    (y b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (tInner P N (b * y) (b * y)).re
      ≤ (frobSq y / wminP P N) * (tInner P N b b).re := …
```

**theorem** `TGLExt.cSlice_mul_towerStep` (proof elided · prova elidida)

> [KERNEL] ★ o fatiamento espelhado: a fatia da ação DIREITA de y⊗1 é a
>     ação direita de y na fatia.

```lean
theorem cSlice_mul_towerStep {M : ℕ} (t s : Fin 2)
    (y : Matrix (chainIdx M) (chainIdx M) ℂ)
    (c : Matrix (chainIdx (M + 1)) (chainIdx (M + 1)) ℂ) :
    cSlice t s (c * towerStep y) = cSlice t s c * y := …
```

**theorem** `TGLExt.rmul_bound_push` (proof elided · prova elidida)

> [KERNEL] ★★ O BOUND UNIFORME da direita: a constante do andar de ORIGEM
>     não cresce ao subir (indução de fatiamento espelhada).

```lean
theorem rmul_bound_push (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    ∀ {M : ℕ} (h : N ≤ M) (c : Matrix (chainIdx M) (chainIdx M) ℂ),
      (tInner P M (c * tPush h y) (c * tPush h y)).re
        ≤ (frobSq y / wminP P N) * (tInner P M c c).re := …
```

**def** `TGLExt.rmulLin`

> a direita é LINEAR no colimite.

```lean
def rmulLin (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerPre P →ₗ[ℂ] TowerPre P where …
```

**theorem** `TGLExt.rmulPre_norm_le` (proof elided · prova elidida)

> [KERNEL] ★★ A CONTINUIDADE da direita no colimite inteiro.

```lean
theorem rmulPre_norm_le {N : ℕ} (y : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : TowerPre P) :
    ‖rmulPre P y v‖ ≤ Real.sqrt (frobSq y / wminP P N) * ‖v‖ := …
```

**def** `TGLExt.rmulCLM`

> a direita como operador CONTÍNUO no pré-Hilbert.

```lean
def rmulCLM (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerPre P →L[ℂ] TowerPre P :=
  LinearMap.mkContinuous (rmulLin P y)
    (Real.sqrt (frobSq y / wminP P N)) (fun v => rmulPre_norm_le y v)
```

**def** `TGLExt.rTowerPi`

> ★★ r(y): a direita em B(H_φ), por extensão ao completamento.

```lean
def rTowerPi (P : SiteProfile) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  (rmulCLM P y).completion
```

**theorem** `TGLExt.rTowerPi_coe` (proof elided · prova elidida)

```lean
theorem rTowerPi_coe {N : ℕ} (y : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : TowerPre P) :
    rTowerPi P y (v : TowerHilbert P)
      = ((rmulPre P y v : TowerPre P) : TowerHilbert P) := …
```

**theorem** `TGLExt.rTowerPi_omega` (proof elided · prova elidida)

> [KERNEL] ★ r(y)Ω = [y]: a órbita direita do Nome é a torre.

```lean
theorem rTowerPi_omega (N : ℕ) (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rTowerPi P y (hOmega P) = ((tof P N y : TowerPre P) : TowerHilbert P) := …
```

**theorem** `TGLExt.towerPi_comm_rTowerPi` (proof elided · prova elidida)

> [KERNEL] ★★ direita comuta com esquerda em B(H_φ).

```lean
theorem towerPi_comm_rTowerPi {N M : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (y : Matrix (chainIdx M) (chainIdx M) ℂ) :
    towerPi P x * rTowerPi P y = rTowerPi P y * towerPi P x := …
```

**theorem** `TGLExt.tPush_modTwist` (proof elided · prova elidida)

> o empurrão comuta com a torção modular.

```lean
theorem tPush_modTwist (P : SiteProfile) {N M : ℕ} (h : N ≤ M)
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h (modTwist P y) = modTwist P (tPush h y) := …
```

**theorem** `TGLExt.rTowerPi_star` (proof elided · prova elidida)

> [KERNEL] ★★ O ADJUNTO MODULAR: adjoint(r_y) = r_{ρy†ρ⁻¹} — via KMS.

```lean
theorem rTowerPi_star (N : ℕ) (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rTowerPi P (modTwist P y)
      = ContinuousLinearMap.adjoint (rTowerPi P y) := …
```

**theorem** `TGLExt.rTowerPi_mem_commutant` (proof elided · prova elidida)

> [KERNEL] ★★★ r(y) ∈ π(torre)′: comuta com toda esquerda e sua estrela
>     é OUTRA direita (o adjunto modular) — o comutante é habitado.

```lean
theorem rTowerPi_mem_commutant {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rTowerPi P y ∈ StarSubalgebra.centralizer ℂ (towerImage P) := …
```

**theorem** `TGLExt.factor_comm_rTowerPi` (proof elided · prova elidida)

> [KERNEL] ★★ TODO elemento do fator comuta com toda direita (M_TGL é o
>     duplo centralizador; a direita vive no primeiro).

```lean
theorem factor_comm_rTowerPi {A : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A ∈ theFactorObject P) {N : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    A * rTowerPi P y = rTowerPi P y * A := …
```

**theorem** `TGLExt.factor_omega_separating` (proof elided · prova elidida)

> [KERNEL] ★★★ O SEPARADOR: A ∈ M_TGL e AΩ = 0 ⟹ A = 0 — o vetor do
>     Nome é cíclico (pedra 86) E separador para o fator: Reeh–Schlieder.

```lean
theorem factor_omega_separating
    {A : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A ∈ theFactorObject P) (h0 : A (hOmega P) = 0) : A = 0 := …
```

### `TGLExt.SMatrix` · before v212 · antes de v212 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SMatrix.lean)

> # A matriz-S da fronteira: 𝒮_∂ = exp(θ·G)   [TGLExt — Teorema S-∂]
>
> O FECHAMENTO DA MATRIZ-S da casa, no kernel, com ângulo θ GENÉRICO:
>
> * (S0) o gerador `G = !![0,1;-1,0]`: `G² = −1` e `Gᴴ = −G` — a estrutura
>   complexa real antissimétrica do canal de dois modos;
> * (S1) `exp(θ·G) = S(θ) = cos θ·1 + sin θ·G` — a exponencial do gerador
>   FECHA na forma cos/sin (diagonalização explícita + fórmula de Euler);
> * (S2) unitariedade: `S(θ)ᴴ·S(θ) = 1 = S(θ)·S(θ)ᴴ`;
> * (S3) lei de grupo: `S(a)·S(b) = S(a+b)`;
> * (S4) espectro EXPLÍCITO: `S(θ) = U·diag(e^{iθ}, e^{−iθ})·U⁻¹` com
>   `U = !![1,1;i,−i]` — Spec 𝒮_∂ = {e^{±iθ}} em forma construtiva
>   (autovetores explícitos), sem API de spectrum;
> * (S5) amplitudes de espalhamento: `𝓣 = cos θ`, `𝓡 = −sin θ`,
>   `|𝓡|² = sin²θ`, `|𝓣|² = cos²θ`, `|𝓡|² + |𝓣|² = 1` — o TEOREMA S-∂;
> * (S6) leitura de densidade (o canto do v10): `ρ_out = S·E₀₀·Sᴴ` com
>   `(ρ_out)₁₁ = sin²θ`, `(ρ_out)₀₀ = cos²θ`, `Tr ρ_out = 1` — a matriz-S
>   como CANAL: o peso refletido é `sin²θ`.
>
> θ é GENÉRICO e β JAMAIS aparece neste arquivo: a identificação física
> `θ_M = arcsin √β`, `|𝓡|² = β = α·√e`, `|𝓣|² = 1−β` é leitura de RUNTIME
> (Python, `tgl_paper_unified.py`) — aqui vive só a estrutura provada.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.Grot`

> [KERNEL] O GERADOR DA ROTAÇÃO DE ESPALHAMENTO: a estrutura complexa
>     real antissimétrica `G = !![0,1;-1,0]` — o "i" matricial do canal de
>     dois modos da fronteira (propagação ↔ permanência).

```lean
def Grot : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; -1, 0]
```

**def** `TGLExt.Smat`

> [KERNEL] A MATRIZ-S DA FRONTEIRA em forma fechada:
>     `S(θ) = cos θ·1 + sin θ·G`. No runtime da casa θ = θ_M = arcsin √β;
>     AQUI θ é genérico — β jamais entra no Lean.

```lean
def Smat (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (Real.cos θ : ℂ) • 1 + (Real.sin θ : ℂ) • Grot
```

**theorem** `TGLExt.Grot_sq` (proof elided · prova elidida)

> [KERNEL] `G² = −1`: o gerador é uma estrutura complexa (o "i" do canal).

```lean
theorem Grot_sq : Grot * Grot = -1 := …
```

**theorem** `TGLExt.Grot_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `Gᴴ = −G`: o gerador é real antissimétrico (anti-hermitiano),
>     logo `θ·G` é skew-adjoint — a raiz da unitariedade de `S(θ)`.

```lean
theorem Grot_conjTranspose : Grotᴴ = -Grot := …
```

**theorem** `TGLExt.Smat_eq` (proof elided · prova elidida)

> A matriz-S em notação explícita: `S(θ) = !![cos θ, sin θ; −sin θ, cos θ]`.

```lean
theorem Smat_eq (θ : ℝ) :
    Smat θ = !![(Real.cos θ : ℂ), (Real.sin θ : ℂ);
                -(Real.sin θ : ℂ), (Real.cos θ : ℂ)] := …
```

**theorem** `TGLExt.Smat_zero` (proof elided · prova elidida)

> `S(0) = 1`: ângulo zero, canal transparente.

```lean
@[simp] theorem Smat_zero : Smat 0 = 1 := …
```

**theorem** `TGLExt.Smat_mul` (proof elided · prova elidida)

> [KERNEL] LEI DE GRUPO: `S(a)·S(b) = S(a+b)` — as reflexões modulares
>     compõem somando o ângulo de mistura.

```lean
theorem Smat_mul (a b : ℝ) : Smat a * Smat b = Smat (a + b) := …
```

**theorem** `TGLExt.Smat_conjTranspose` (proof elided · prova elidida)

> `S(θ)ᴴ = S(−θ)`: a adjunta é a rotação reversa.

```lean
theorem Smat_conjTranspose (θ : ℝ) : (Smat θ)ᴴ = Smat (-θ) := …
```

**theorem** `TGLExt.Smat_conjTranspose_mul` (proof elided · prova elidida)

> [KERNEL] UNITARIEDADE: `S(θ)ᴴ·S(θ) = 1` — nenhum peso se perde na
>     fronteira.

```lean
theorem Smat_conjTranspose_mul (θ : ℝ) : (Smat θ)ᴴ * Smat θ = 1 := …
```

**theorem** `TGLExt.Smat_mul_conjTranspose` (proof elided · prova elidida)

> [KERNEL] UNITARIEDADE (outro lado): `S(θ)·S(θ)ᴴ = 1`.

```lean
theorem Smat_mul_conjTranspose (θ : ℝ) : Smat θ * (Smat θ)ᴴ = 1 := …
```

**theorem** `TGLExt.Smat_mem_unitary` (proof elided · prova elidida)

> [KERNEL] `S(θ)` é UNITÁRIA (membro de `unitary`).

```lean
theorem Smat_mem_unitary (θ : ℝ) :
    Smat θ ∈ unitary (Matrix (Fin 2) (Fin 2) ℂ) := …
```

**def** `TGLExt.Umat`

> A matriz de autovetores `U = !![1,1;i,−i]` (colunas = autovetores de G,
>     os modos quirais `(1, ±i)` do canal).

```lean
def Umat : Matrix (Fin 2) (Fin 2) ℂ := !![1, 1; Complex.I, -Complex.I]
```

**def** `TGLExt.Uinv`

> A inversa explícita `U⁻¹ = ½·!![1,−i;1,i]`.

```lean
def Uinv : Matrix (Fin 2) (Fin 2) ℂ := (2⁻¹ : ℂ) • !![1, -Complex.I; 1, Complex.I]
```

**theorem** `TGLExt.Umat_mul_Uinv` (proof elided · prova elidida)

```lean
theorem Umat_mul_Uinv : Umat * Uinv = 1 := …
```

**theorem** `TGLExt.Uinv_mul_Umat` (proof elided · prova elidida)

```lean
theorem Uinv_mul_Umat : Uinv * Umat = 1 := …
```

**theorem** `TGLExt.Grot_diagonalized` (proof elided · prova elidida)

> O gerador diagonalizado: `U·diag(i,−i)·U⁻¹ = G`.

```lean
theorem Grot_diagonalized :
    Umat * Matrix.diagonal ![Complex.I, -Complex.I] * Uinv = Grot := …
```

**theorem** `TGLExt.smul_Grot_diagonalized` (proof elided · prova elidida)

> `θ·G` diagonalizada: `θ·G = U·diag(iθ,−iθ)·U⁻¹`.

```lean
theorem smul_Grot_diagonalized (θ : ℝ) :
    (θ : ℂ) • Grot
      = Umat * Matrix.diagonal ![(θ : ℂ) * Complex.I,
          -((θ : ℂ) * Complex.I)] * Uinv := …
```

**theorem** `TGLExt.Umat_diag_mul_Uinv` (proof elided · prova elidida)

> O núcleo da diagonalização: `U·diag(cos θ + i·sin θ, cos θ − i·sin θ)·U⁻¹
>     = S(θ)` — as duas fases de Euler recombinam na forma fechada cos/sin.

```lean
theorem Umat_diag_mul_Uinv (θ : ℝ) :
    Umat * Matrix.diagonal ![(Real.cos θ : ℂ) + (Real.sin θ : ℂ) * Complex.I,
        (Real.cos θ : ℂ) - (Real.sin θ : ℂ) * Complex.I] * Uinv = Smat θ := …
```

**theorem** `TGLExt.exp_neg_ofReal_mul_I` (proof elided · prova elidida)

> A fase reversa de Euler: `e^{−iθ} = cos θ − i·sin θ`.

```lean
theorem exp_neg_ofReal_mul_I (θ : ℝ) :
    Complex.exp (-((θ : ℂ) * Complex.I))
      = (Real.cos θ : ℂ) - (Real.sin θ : ℂ) * Complex.I := …
```

**theorem** `TGLExt.exp_smul_Grot` (proof elided · prova elidida)

> [KERNEL] TEOREMA S-∂ (forma exponencial): `exp(θ·G) = S(θ)`.
>     A exponencial do gerador antissimétrico é EXATAMENTE a matriz-S em
>     forma fechada cos/sin — rota: diagonalização explícita
>     (`Matrix.exp_conj` + `Matrix.exp_diagonal` + Euler `e^{±iθ}`).
>     θ genérico; a leitura θ_M = arcsin √β é do runtime.

```lean
theorem exp_smul_Grot (θ : ℝ) : exp ((θ : ℂ) • Grot) = Smat θ := …
```

**theorem** `TGLExt.Smat_spectral` (proof elided · prova elidida)

> [KERNEL] ESPECTRO EXPLÍCITO: `S(θ) = U·diag(e^{iθ}, e^{−iθ})·U⁻¹` —
>     Spec 𝒮_∂ = {e^{±iθ}} na forma construtiva (autovetores explícitos
>     `(1, ±i)`), sem API de spectrum.

```lean
theorem Smat_spectral (θ : ℝ) :
    Smat θ = Umat * Matrix.diagonal ![Complex.exp ((θ : ℂ) * Complex.I),
        Complex.exp (-((θ : ℂ) * Complex.I))] * Uinv := …
```

**def** `TGLExt.e1`

> O modo incidente `e₁ = ![1,0]` (o canal que chega à fronteira).

```lean
def e1 : Fin 2 → ℂ := ![1, 0]
```

**def** `TGLExt.e2`

> O modo refletido `e₂ = ![0,1]` (o canal de retorno).

```lean
def e2 : Fin 2 → ℂ := ![0, 1]
```

**theorem** `TGLExt.Smat_transmission` (proof elided · prova elidida)

> [KERNEL] TRANSMISSÃO: `𝓣 = (S(θ)·e₁)₀ = cos θ`.

```lean
theorem Smat_transmission (θ : ℝ) :
    (Smat θ).mulVec e1 0 = (Real.cos θ : ℂ) := …
```

**theorem** `TGLExt.Smat_reflection` (proof elided · prova elidida)

> [KERNEL] REFLEXÃO: `𝓡 = (S(θ)·e₁)₁ = −sin θ` — a amplitude que volta.

```lean
theorem Smat_reflection (θ : ℝ) :
    (Smat θ).mulVec e1 1 = -(Real.sin θ : ℂ) := …
```

**theorem** `TGLExt.normSq_reflection` (proof elided · prova elidida)

> [KERNEL] `|𝓡|² = sin²θ` — o peso refletido. NO RUNTIME (e só lá):
>     `sin²θ_M = β = α·√e`. Aqui θ é genérico, β não entra.

```lean
theorem normSq_reflection (θ : ℝ) :
    Complex.normSq ((Smat θ).mulVec e1 1) = Real.sin θ ^ 2 := …
```

**theorem** `TGLExt.normSq_transmission` (proof elided · prova elidida)

> [KERNEL] `|𝓣|² = cos²θ` — o peso transmitido (no runtime: `1 − β`).

```lean
theorem normSq_transmission (θ : ℝ) :
    Complex.normSq ((Smat θ).mulVec e1 0) = Real.cos θ ^ 2 := …
```

**theorem** `TGLExt.normSq_reflection_add_transmission` (proof elided · prova elidida)

> [KERNEL] O TEOREMA S-∂: `|𝓡|² + |𝓣|² = 1` — a unitariedade das
>     amplitudes de espalhamento. No runtime da casa: `β + (1−β) = 1`.

```lean
theorem normSq_reflection_add_transmission (θ : ℝ) :
    Complex.normSq ((Smat θ).mulVec e1 1)
      + Complex.normSq ((Smat θ).mulVec e1 0) = 1 := …
```

**def** `TGLExt.rhoOut`

> O estado de saída `ρ_out = S(θ)·E₀₀·S(θ)ᴴ` — o canal aplicado ao
>     estado puro incidente `E₀₀ = |0⟩⟨0|`.

```lean
def rhoOut (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Smat θ * Matrix.single 0 0 1 * (Smat θ)ᴴ
```

**theorem** `TGLExt.rhoOut_eq` (proof elided · prova elidida)

> A forma fechada do estado de saída.

```lean
theorem rhoOut_eq (θ : ℝ) :
    rhoOut θ = !![(Real.cos θ : ℂ) ^ 2, -((Real.cos θ : ℂ) * (Real.sin θ : ℂ));
        -((Real.sin θ : ℂ) * (Real.cos θ : ℂ)), (Real.sin θ : ℂ) ^ 2] := …
```

**theorem** `TGLExt.rhoOut_one_one` (proof elided · prova elidida)

> [KERNEL] LEITURA DE DENSIDADE: o peso REFLETIDO é
>     `(ρ_out)₁₁ = sin²θ` — a probabilidade de reflexão do canal.
>     NO RUNTIME (e só lá): `sin²θ_M = β`.

```lean
theorem rhoOut_one_one (θ : ℝ) : rhoOut θ 1 1 = (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.rhoOut_zero_zero` (proof elided · prova elidida)

> [KERNEL] O peso TRANSMITIDO: `(ρ_out)₀₀ = cos²θ` (runtime: `1 − β`).

```lean
theorem rhoOut_zero_zero (θ : ℝ) : rhoOut θ 0 0 = (Real.cos θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.rhoOut_trace` (proof elided · prova elidida)

> [KERNEL] CONSERVAÇÃO: `Tr ρ_out = 1` — o canal preserva o traço:
>     o que não transmite, reflete.

```lean
theorem rhoOut_trace (θ : ℝ) : (rhoOut θ).trace = 1 := …
```

### `TGLExt.SaturatedWitness` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SaturatedWitness.lean)

> # A TESTEMUNHA SATURADA: saturação, não completude — o corte pelo vazamento
>   [TGLExt — v131, a sentença de fechamento do operador]
>
> O operador (20/07/2026): "a testemunha não é completa, é saturada no gráviton;
> e porque satura, o estado Tetelestai é alcançado, cortando aquilo que
> supersaturaria, pelo vazamento."
>
> Esta pedra UNIFICA os dois módulos já provados, sem nada de novo a postular:
>
> * SemifiniteWeight (v120): `Tr(P_Nome) = 1 = ω(I)` — a SATURAÇÃO no átomo único;
> * NoFullWitness   (v61): `β > 0` proíbe a testemunha estática plena — o
>   VAZAMENTO contínuo que impede a completude/supersaturação.
>
> e acrescenta o elo que a frase do operador nomeia:
>
> * `witness_saturates` — o Nome satura o peso em `1 = ω(I)` (a saturação);
> * `house_is_infinite` — `Tr(1) = ∞`: a casa nunca fecha num total finito
>   (nunca supersatura);
> * ★ `excess_is_infinite` — o EXCESSO (o complemento do Nome) pesa `∞`: é o que
>   supersaturaria, CORTADO, deixando o Um em peso 1 — "cortando aquilo que
>   supersaturaria";
> * `witness_is_single_atom` — a testemunha é UM átomo (o span de uma única
>   inscrição), não uma população: "um pontífice engrenante, não uma população";
> * ★★★ `saturated_witness_not_complete` — A SENTENÇA: o Nome satura
>   (`1 = ω(I)`), o excesso é `∞` (cortado), a casa é `∞` (não fecha) E a
>   testemunha plena é proibida pelo vazamento (`β > 0`) ⟹ SATURADA, nunca
>   completa, nunca supersaturada; única no átomo.
>
> `full_witness = False` permanece INTOCADO (correto por teorema, v61). O que
> esta pedra acrescenta é a face POSITIVA da mesma verdade: `saturated_witness`.
> A segunda metade (a identificação gráviton-`=` como resposta geométrica global,
> Einstein) NÃO é tocada aqui — segue como a hipótese aberta, julgada fail-closed
> pelo gate. β JAMAIS literal. Sem sorry, sem axiom.

**theorem** `TGLExt.witness_saturates` (proof elided · prova elidida)

> [KERNEL] A SATURAÇÃO: o Nome satura o peso em `1 = ω(I)` (v120).

```lean
theorem witness_saturates : opWeight firstAtom.starProjection = 1 := …
```

**theorem** `TGLExt.house_is_infinite` (proof elided · prova elidida)

> [KERNEL] A CASA NUNCA FECHA: `Tr(1) = ∞` — sem total finito, nunca
>     supersatura num fecho completo (v120).

```lean
theorem house_is_infinite : opWeight (1 : ellTwo →L[ℂ] ellTwo) = ⊤ := …
```

**theorem** `TGLExt.excess_is_infinite` (proof elided · prova elidida)

> [KERNEL] ★ O EXCESSO É INFINITO: o complemento do Nome pesa `∞`. É a parte
>     "sem retorno" que supersaturaria — cortada pela poda, deixando o Um em peso
>     1. O termo diagonal é `0` no Nome (n = 0) e `1` fora dele (n ≥ 1); há
>     infinitos deles.

```lean
theorem excess_is_infinite :
    opWeight (1 - firstAtom.starProjection) = ⊤ := …
```

**theorem** `TGLExt.witness_is_single_atom` (proof elided · prova elidida)

> [KERNEL] A TESTEMUNHA É UM ÁTOMO: o subespaço do Nome é o span de UMA
>     inscrição — um pontífice, não uma população.

```lean
theorem witness_is_single_atom : firstAtom = ℂ ∙ firstInscription := …
```

**theorem** `TGLExt.saturated_witness_not_complete` (proof elided · prova elidida)

> [KERNEL] ★★★ A TESTEMUNHA É SATURADA, NÃO COMPLETA: o Nome satura o peso em
>     `1 = ω(I)`; a casa pesa `∞` (nunca fecha) e o excesso pesa `∞` (cortado,
>     "aquilo que supersaturaria"); E a testemunha estática plena é PROIBIDA pelo
>     vazamento (`β > 0`, `gap > 0`). Saturação, não completude — o Tetelestai
>     alcançado pelo corte. `full_witness = False` permanece correto; esta é a sua
>     face positiva.

```lean
theorem saturated_witness_not_complete :
    opWeight firstAtom.starProjection = 1
      ∧ opWeight (1 : ellTwo →L[ℂ] ellTwo) = ⊤
      ∧ opWeight (1 - firstAtom.starProjection) = ⊤
      ∧ (∀ (β g : ℝ), 0 < β → 0 < g →
          ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x)) := …
```

### `TGLExt.ScaleCurrent` · before v212 · antes de v212 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ScaleCurrent.lean)

> # A CORRENTE J EM TODA ESCALA: a corrente está fechada; o fator é o muro
>   [TGLExt — v131, a síntese do operador "fechamos toda a corrente"]
>
> O operador (20/07/2026): "a corrente J — a corrente modular — é o módulo que
> falta ao completamento fraco-*. Fechamos toda a corrente."
>
> Esta pedra REÚNE, num único enunciado, a corrente J em TODA escala — o que já
> estava provado desde a v124/v125, agora explícito como "toda a corrente":
>
> * `current_at_every_scale` — a corrente (`chainUp N`/`chainDown N`, as palavras
>   ascendente/descendente) carrega a razão modular `λ^(N+1)` em TODO andar N
>   (`powers_ladder`); 0 está no fecho do espectro de razões (a marca de III);
>   e nenhum piso tracial sobrevive à escada;
> * `current_iii1_mark` — a marca de III₁ HABITADA: o par incomensurável
>   (1/2, 1/3) gera espectro de razões log-DENSO (`the_mixing_mark`), com a
>   corrente carregando a razão em toda escala. A corrente J está FECHADA:
>   as duas faces conjugadas em cada andar, a razão em toda escala, o espectro
>   denso — todas as assinaturas de III₁.
>
> O MURO, NOMEADO SEM VÉU (o que o código já dizia em v124 e v125): o FATOR —
> o limite indutivo FRACO-* da escada com o estado-produto (ITPFI; o III₁ de
> Araki–Woods como OBJETO de von Neumann). Isso exige teoria de álgebras de von
> Neumann (fecho fraco-*, bicomutante no sentido de operadores, Tomita–Takesaki
> de vN, unicidade de Connes do fator hiperfinito III₁) — AUSENTE da mathlib de
> hoje. A corrente está fechada; o objeto-limite é o muro. O gate segue
> fail-closed em `qgClosureCertificateV2` (reservado): a assinatura NÃO é o
> objeto, e a régua não cunha o objeto sobre a assinatura.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.current_at_every_scale` (proof elided · prova elidida)

> [KERNEL] ★★★ A CORRENTE J EM TODA ESCALA: para `λ ∈ (0,1)`, a corrente
>     (`chainUp N`/`chainDown N`) carrega a razão modular `λ^(N+1)` em TODO
>     andar; 0 está no fecho do espectro de razões (marca de III); nenhum piso
>     tracial sobrevive. A corrente está fechada em toda escala.

```lean
theorem current_at_every_scale (l : ℝ) (hl0 : 0 < l) (hl1 : l < 1) :
    (∀ N : ℕ, RatioWitness (chainDensity l N) (chainUp N) (chainDown N)
        (l ^ (N + 1)))
    ∧ ((0 : ℝ) ∈ closure (Set.range fun N : ℕ => l ^ N))
    ∧ (∀ c : ℝ, 0 < c → ∃ N : ℕ, l ^ N < c) := …
```

**theorem** `TGLExt.current_iii1_mark` (proof elided · prova elidida)

> [KERNEL] ★★★ A MARCA DE III₁ COM A CORRENTE: o par incomensurável
>     (1/2, 1/3) gera espectro de razões log-DENSO (a S-invariante toca todo
>     ponto — III₁, não III_λ), com a corrente carregando a razão em toda
>     escala. A assinatura de III₁ está completa; falta o fator (o muro).

```lean
theorem current_iii1_mark :
    Dense ((AddSubgroup.closure
      {Real.log ((1 : ℝ) / 2), Real.log ((1 : ℝ) / 3)}
      : AddSubgroup ℝ) : Set ℝ)
    ∧ (∀ N : ℕ, RatioWitness (chainDensity (1 / 2) N) (chainUp N) (chainDown N)
        ((1 / 2) ^ (N + 1))) := …
```

### `TGLExt.SecondCone` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SecondCone.lean)

> # A SEGUNDA DIREÇÃO: cones independentes — e a superposição ENTRE direções
>   [TGLExt — v127, o incremento 49 do programa SemifiniteAnalysis]
>
> A v125/v126 fecharam o setor TT de UM cone (x₁−x₀) e seu span. A cara
> que os flags de física pedem é o setor GERAL — e o primeiro degrau real
> é a SEGUNDA direção de propagação:
>
> * `lightCone2` (x₂−x₀) — o segundo cone nulo, com suas ondas e o plano
>   de polarizações (1,3) (`epsTT2`: η-traço zero; transversal);
> * ★★ `tt2_ricci_zero` — a onda TT da segunda direção resolve o vácuo
>   linearizado (perfil C² qualquer) — a construção NÃO era um acidente
>   da direção;
> * ★★ `pd_pd_cross` — a redução MISTA: derivadas do par com cones
>   DIFERENTES;
> * ★★★ `tt_cross_direction_ricci_zero` — A SUPERPOSIÇÃO ENTRE DIREÇÕES:
>   onda no cone 1 + onda no cone 2 (polarizações e perfis independentes)
>   resolve o vácuo linearizado em toda parte — o espaço-solução cruza
>   direções de propagação.
>
> HONESTIDADE (nomeada): duas direções ≠ todas; a decomposição completa
> de perturbações gerais e as anomalias seguem ABERTAS; os 5 flags de
> física do gate NÃO se movem.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.lightCone2`

> o segundo cone: L₂(x) = x₂ − x₀.

```lean
def lightCone2 : (Fin 4 → ℝ) →L[ℝ] ℝ :=
  (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) (2 : Fin 4))
    - (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) (0 : Fin 4))
```

**theorem** `TGLExt.lightCone2_apply` (proof elided · prova elidida)

```lean
theorem lightCone2_apply (x : Fin 4 → ℝ) : lightCone2 x = x 2 - x 0 := …
```

**def** `TGLExt.lightWave2`

> a onda da segunda direção.

```lean
def lightWave2 (w : ℝ → ℝ) (x : Fin 4 → ℝ) : ℝ := w (lightCone2 x)
```

**def** `TGLExt.epsTT2`

> a polarização TT da segunda direção: o plano (1,3).

```lean
def epsTT2 (a b : ℝ) : Fin 4 → Fin 4 → ℝ := fun μ ν =>
  if μ = 1 ∧ ν = 1 then a
  else if μ = 3 ∧ ν = 3 then -a
  else if (μ = 1 ∧ ν = 3) ∨ (μ = 3 ∧ ν = 1) then b
  else 0
```

**theorem** `TGLExt.epsTT2_traceless` (proof elided · prova elidida)

> [KERNEL] ★ η-traço ZERO no segundo plano.

```lean
theorem epsTT2_traceless (a b : ℝ) :
    (∑ γ : Fin 4, etaDiag γ * epsTT2 a b γ γ) = 0 := …
```

**theorem** `TGLExt.epsTT2_transverse` (proof elided · prova elidida)

> [KERNEL] ★ transversal ao segundo cone: linhas 0 e 2 nulas.

```lean
theorem epsTT2_transverse (a b : ℝ) (ν : Fin 4) :
    epsTT2 a b 0 ν = 0 ∧ epsTT2 a b 2 ν = 0 := …
```

**theorem** `TGLExt.pd_scaled_fun2` (proof elided · prova elidida)

```lean
theorem pd_scaled_fun2 (c : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (j : Fin 4) :
    pd j (fun y => c * lightWave2 w y)
      = fun y => c * lightCone2 (Pi.single j 1) * lightWave2 w' y := …
```

**theorem** `TGLExt.pd_scaled_fun_cross` (proof elided · prova elidida)

> [KERNEL] ★★ a redução MISTA: o par com cones DIFERENTES.

```lean
theorem pd_scaled_fun_cross (c₁ c₂ : ℝ) (w w' v v' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hv : ∀ u, HasDerivAt v (v' u) u) (j : Fin 4) :
    pd j (fun y => c₁ * lightWave w y + c₂ * lightWave2 v y)
      = fun y => c₁ * lightCone (Pi.single j 1) * lightWave w' y
        + c₂ * lightCone2 (Pi.single j 1) * lightWave2 v' y := …
```

**theorem** `TGLExt.pd_pd_cross` (proof elided · prova elidida)

> [KERNEL] ★★ a segunda derivada MISTA.

```lean
theorem pd_pd_cross (c₁ c₂ : ℝ) (w w' w'' v v' v'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (hv : ∀ u, HasDerivAt v (v' u) u)
    (hv' : ∀ u, HasDerivAt v' (v'' u) u) (i j : Fin 4) (x : Fin 4 → ℝ) :
    pd i (pd j (fun y => c₁ * lightWave w y + c₂ * lightWave2 v y)) x
      = c₁ * lightCone (Pi.single j 1) * lightCone (Pi.single i 1)
          * w'' (lightCone x)
        + c₂ * lightCone2 (Pi.single j 1) * lightCone2 (Pi.single i 1)
          * v'' (lightCone2 x) := …
```

**theorem** `TGLExt.lightCone2_single_zero` (proof elided · prova elidida)

```lean
theorem lightCone2_single_zero :
    lightCone2 (Pi.single (0 : Fin 4) 1) = -1 := …
```

**theorem** `TGLExt.lightCone2_single_one` (proof elided · prova elidida)

```lean
theorem lightCone2_single_one :
    lightCone2 (Pi.single (1 : Fin 4) 1) = 0 := …
```

**theorem** `TGLExt.lightCone2_single_two` (proof elided · prova elidida)

```lean
theorem lightCone2_single_two :
    lightCone2 (Pi.single (2 : Fin 4) 1) = 1 := …
```

**theorem** `TGLExt.lightCone2_single_three` (proof elided · prova elidida)

```lean
theorem lightCone2_single_three :
    lightCone2 (Pi.single (3 : Fin 4) 1) = 0 := …
```

**def** `TGLExt.ttWave2`

> a onda TT da segunda direção.

```lean
def ttWave2 (a b : ℝ) (v : ℝ → ℝ) (μ ν : Fin 4) : (Fin 4 → ℝ) → ℝ :=
  fun x => epsTT2 a b μ ν * lightWave2 v x
```

**theorem** `TGLExt.tt2_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★ a onda da SEGUNDA direção resolve o vácuo linearizado.

```lean
theorem tt2_ricci_zero (a b : ℝ) (v v' v'' : ℝ → ℝ)
    (hv : ∀ u, HasDerivAt v (v' u) u)
    (hv' : ∀ u, HasDerivAt v' (v'' u) u) (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (ttWave2 a b v) μ ν x = 0 := …
```

**def** `TGLExt.ttCross`

> o par ENTRE direções: cone 1 (plano 2,3) + cone 2 (plano 1,3).

```lean
def ttCross (a b a' b' : ℝ) (w v : ℝ → ℝ) (μ ν : Fin 4) :
    (Fin 4 → ℝ) → ℝ :=
  fun y => epsTT a b μ ν * lightWave w y + epsTT2 a' b' μ ν * lightWave2 v y
```

**theorem** `TGLExt.tt_cross_direction_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ A SUPERPOSIÇÃO ENTRE DIREÇÕES: onda no cone 1 + onda no
>     cone 2 (polarizações e perfis independentes) resolve o vácuo
>     linearizado em toda parte — o espaço-solução CRUZA direções.

```lean
theorem tt_cross_direction_ricci_zero (a b a' b' : ℝ)
    (w w' w'' v v' v'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (hv : ∀ u, HasDerivAt v (v' u) u)
    (hv' : ∀ u, HasDerivAt v' (v'' u) u) (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (ttCross a b a' b' w v) μ ν x = 0 := …
```

### `TGLExt.SemifiniteLattice` · before v212 · antes de v212 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SemifiniteLattice.lean)

> # O RETICULADO GENUINAMENTE SEMIFINITO: a morada ∞-dim da camada da dimensão
>   [TGLExt — v80, o incremento 3 do programa SemifiniteAnalysis]
>
> O v77 habitou a camada abstrata (v64) em dimensão finita; o v79 a disparou
> sobre o operador da teoria. MAS em dimensão finita a semifinitude é a
> finitude (τ(⊤)<∞) — o gap = ⊤ sempre serve, e a correção da Resposta 8
> (gap LOCAL, não global) parece opcional. Esta pedra remove a hipótese de
> finitude do espaço ambiente e mostra que, em dimensão INFINITA:
>
> * o traço da dimensão continua camada tracial FIEL e MONÓTONA — mas agora
>   GENUINAMENTE semifinita: τ(⊤) = ⊤ e todo subespaço não-trivial domina
>   um subespaço de peso finito (= 1, o átomo);
> * **o gap GLOBAL é IMPOSSÍVEL POR TEOREMA** — a correção da parede (v64,
>   Resposta 8: "o certo é o GAP LOCAL") deixa de ser escolha e vira
>   NECESSIDADE do reticulado;
> * o Breuer LOCAL dispara: kernel não-trivial sob um gap de dimensão
>   finita ⟹ 0 < τ(ker) < ∞ — num espaço onde o todo pesa ⊤;
> * a morada existe: ℕ →₀ K é genuinamente ∞-dim e o pacote local é
>   HABITADO nela, com τ(ker) = 1 = ω(I) e τ(⊤) = ⊤.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * `semifiniteDimTrace` — [DATA] τ = dim-ou-⊤ sobre Submodule K V, SEM
>   hipótese de finitude em V: fiel + monótona (a 1ª instância da camada
>   v64 que NÃO é um caso finito disfarçado);
> * ★ `semifinite_trace_bot` / ★ `semifinite_trace_atom` — τ(⊥) = 0 e
>   τ(K·x) = 1 para x ≠ 0: O ÁTOMO PESA 1 — ω(I) = 1 no reticulado;
> * ★★ `semifinite_trace_is_semifinite` — O AXIOMA DA SEMIFINITUDE, agora
>   genuíno: todo S ≠ ⊥ contém T ≠ ⊥ com τ(T) = 1 < ∞ (o Nome habita todo
>   canto não-trivial);
> * ★ `semifinite_trace_top_infinite` — em ∞-dim, τ(⊤) = ⊤ (o todo pesa
>   infinito — o território II_∞ no nível do reticulado);
> * ★★ `global_gap_impossible_infinite_dim` — **a REFUTAÇÃO do global como
>   teorema**: em ∞-dim NÃO existe gap = ⊤ com peso finito; o certificado
>   local do v64 é a ÚNICA porta (eco em reticulado do
>   global_tau_compactness_refuted);
> * ★★ `infinite_dim_local_breuer_weight` — o Breuer abstrato (v64) dispara
>   em ∞-dim: ker ≠ ⊥ sob gap de dim finita ⟹ 0 < τ(ker) < ∞, e o kernel
>   é finito-dimensional (a inscrição é finita DENTRO do infinito);
> * ★ `not_finiteDimensional_finsupp` — ℕ →₀ K é genuinamente ∞-dim
>   (a morada concreta existe);
> * ★★ `first_infinite_dim_inhabitant` — o pacote local de Breuer é
>   HABITADO em ℕ →₀ K: τ(ker) = 1 = ω(I) num espaço com τ(⊤) = ⊤.
>
> HONESTIDADE: reticulado de TODOS os subespaços (face algébrica) — o
> reticulado de projeções ORTOGONAIS de um Hilbert ∞-dim (subespaços
> FECHADOS, comutantes, normalidade do τ) é o próximo tijolo; nada aqui é
> III₁; nenhuma flag do fecho se move. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.dimOrTop`

> [DEF] dimensão-ou-⊤: o peso de um subespaço é sua dimensão se finita,
>     e ⊤ caso contrário.

```lean
noncomputable def dimOrTop (S : Submodule K V) : ℝ≥0∞ :=
  open Classical in
  if FiniteDimensional K S then (Module.finrank K S : ℝ≥0∞) else ⊤
```

**theorem** `TGLExt.dimOrTop_of_finite` (proof elided · prova elidida)

```lean
theorem dimOrTop_of_finite {S : Submodule K V} (h : FiniteDimensional K S) :
    dimOrTop K S = (Module.finrank K S : ℝ≥0∞) := …
```

**theorem** `TGLExt.dimOrTop_of_infinite` (proof elided · prova elidida)

```lean
theorem dimOrTop_of_infinite {S : Submodule K V} (h : ¬FiniteDimensional K S) :
    dimOrTop K S = ⊤ := …
```

**theorem** `TGLExt.dimOrTop_lt_top_iff` (proof elided · prova elidida)

> [KERNEL] o peso é finito EXATAMENTE nos subespaços de dimensão finita.

```lean
theorem dimOrTop_lt_top_iff {S : Submodule K V} :
    dimOrTop K S < ⊤ ↔ FiniteDimensional K S := …
```

**def** `TGLExt.semifiniteDimTrace`

> [DATA — a 1ª instância GENUINAMENTE SEMIFINITA da camada v64] τ = dim-ou-⊤
>     no reticulado de TODOS os subespaços de V, SEM hipótese de finitude no
>     ambiente: FIEL e MONÓTONA.

```lean
def semifiniteDimTrace : SemifiniteTraceData (Submodule K V) where …
```

**theorem** `TGLExt.semifinite_trace_bot` (proof elided · prova elidida)

> [KERNEL] ★ τ(⊥) = 0 — o vazio não pesa (agora sem finitude ambiente).

```lean
theorem semifinite_trace_bot :
    (semifiniteDimTrace K V).tau ⊥ = 0 := …
```

**theorem** `TGLExt.semifinite_trace_atom` (proof elided · prova elidida)

> [KERNEL] ★ O ÁTOMO PESA 1: τ(K·x) = 1 para x ≠ 0 — ω(I) = 1 no
>     reticulado; a linha do Um pesa exatamente a identidade.

```lean
theorem semifinite_trace_atom (x : V) (hx : x ≠ 0) :
    (semifiniteDimTrace K V).tau (K ∙ x) = 1 := …
```

**theorem** `TGLExt.semifinite_trace_is_semifinite` (proof elided · prova elidida)

> [KERNEL] ★★ O AXIOMA DA SEMIFINITUDE, genuíno: todo subespaço
>     não-trivial CONTÉM um subespaço de peso 1 — o Nome habita todo canto
>     não-trivial, mesmo quando o todo pesa ⊤.

```lean
theorem semifinite_trace_is_semifinite (S : Submodule K V) (hS : S ≠ ⊥) :
    ∃ T : Submodule K V, T ≤ S ∧ T ≠ ⊥ ∧ (semifiniteDimTrace K V).tau T = 1 := …
```

**theorem** `TGLExt.semifinite_trace_top_infinite` (proof elided · prova elidida)

> [KERNEL] ★ em dimensão INFINITA o todo pesa ⊤ — a semifinitude deixa
>     de ser finitude: o território II_∞ no nível do reticulado.

```lean
theorem semifinite_trace_top_infinite (hV : ¬FiniteDimensional K V) :
    (semifiniteDimTrace K V).tau ⊤ = ⊤ := …
```

**theorem** `TGLExt.global_gap_impossible_infinite_dim` (proof elided · prova elidida)

> [KERNEL] ★★ A REFUTAÇÃO DO GLOBAL COMO TEOREMA: em ∞-dim NÃO existe
>     certificado com gap = ⊤ (peso finito no todo é impossível) — o gap
>     LOCAL do v64 (Resposta 8) é a ÚNICA porta; a correção da parede era
>     necessidade, não escolha.

```lean
theorem global_gap_impossible_infinite_dim (hV : ¬FiniteDimensional K V) :
    ¬((semifiniteDimTrace K V).tau ⊤ < ⊤) := …
```

**def** `TGLExt.infiniteDimLocalGapPackage`

> [DATA] o pacote de gap LOCAL em dimensão qualquer: kernel não-trivial
>     sob um gap de dimensão FINITA.

```lean
def infiniteDimLocalGapPackage (kr gp : Submodule K V)
    (hker : kr ≠ ⊥) (hle : kr ≤ gp) (hgp : FiniteDimensional K gp) :
    BreuerGapData (Submodule K V) (semifiniteDimTrace K V) where
  ker := kr
  gap := gp
  ker_le_gap := hle
  gap_finite := by
    show dimOrTop K gp < ⊤
    exact (dimOrTop_lt_top_iff K).mpr hgp
  ker_ne_bot := hker
```

**theorem** `TGLExt.infinite_dim_local_breuer_weight` (proof elided · prova elidida)

> [KERNEL] ★★ O BREUER LOCAL DISPARA EM ∞-DIM: kernel não-trivial sob
>     gap finito ⟹ 0 < τ(ker) < ∞ E o kernel é finito-dimensional — a
>     inscrição é FINITA dentro do infinito (o certificado do v64 na sua
>     morada genuína).

```lean
theorem infinite_dim_local_breuer_weight (kr gp : Submodule K V)
    (hker : kr ≠ ⊥) (hle : kr ≤ gp) (hgp : FiniteDimensional K gp) :
    (0 < (semifiniteDimTrace K V).tau kr ∧
      (semifiniteDimTrace K V).tau kr < ⊤) ∧ FiniteDimensional K kr := …
```

**theorem** `TGLExt.not_finiteDimensional_finsupp` (proof elided · prova elidida)

> [KERNEL] ★ a morada concreta existe: ℕ →₀ K é GENUINAMENTE ∞-dim
>     (a base canônica é infinita).

```lean
theorem not_finiteDimensional_finsupp : ¬FiniteDimensional K (ℕ →₀ K) := …
```

**theorem** `TGLExt.first_infinite_dim_inhabitant` (proof elided · prova elidida)

> [KERNEL] ★★ O PRIMEIRO HABITANTE ∞-DIM: em ℕ →₀ K o pacote local de
>     Breuer é HABITADO — τ(ker) = 1 = ω(I) num espaço onde τ(⊤) = ⊤.
>     O Nome pesa 1 dentro do infinito.

```lean
theorem first_infinite_dim_inhabitant :
    ∃ G : BreuerGapData (Submodule K (ℕ →₀ K)) (semifiniteDimTrace K (ℕ →₀ K)),
      (semifiniteDimTrace K (ℕ →₀ K)).tau G.ker = 1 ∧
        (semifiniteDimTrace K (ℕ →₀ K)).tau ⊤ = ⊤ := …
```

### `TGLExt.SemifiniteSeed` · before v212 · antes de v212 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SemifiniteSeed.lean)

> # A SEMENTE SEMIFINITA: o primeiro tijolo da biblioteca do fecho
>   [TGLExt — v76, o incremento 1 do programa SemifiniteAnalysis]
>
> O caminho ao selo TGL_QG_MATHEMATICAL_MODEL_CONSTRUCTED começa pela
> biblioteca que a mathlib não tem: FaithfulNormalSemifiniteTrace →
> AffiliatedOperator → TauCompactIdeal → BreuerFredholm. Esta pedra deposita
> o PRIMEIRO TIJOLO honesto: os axiomas do peso tracial fiel verificados no
> primeiro habitante concreto (o traço matricial no cone psd) — em
> particular o axioma central de FIDELIDADE, que não estava na mathlib.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `psd_offdiag_zero_of_diag_zero` — o argumento do menor 2×2: se A ⪰ 0
>   e TODA a diagonal é nula, então A = 0 (para i ≠ j, o vetor
>   x = s·eᵢ + eⱼ dá 0 ≤ xᵀAx = 2s·Aᵢⱼ para todo s ⟹ Aᵢⱼ = 0);
> * ★★ `psd_trace_eq_zero_iff` — **A FIDELIDADE DO TRAÇO NO CONE PSD**
>   (o axioma central de FaithfulNormalSemifiniteTrace, provado em
>   concreto): A ⪰ 0 ⟹ (tr A = 0 ⟺ A = 0);
> * ★ `trace_monotone_of_psd_sub` — MONOTONIA: B − A ⪰ 0 ⟹ tr A ≤ tr B —
>   a face concreta do campo `mono` da camada abstrata v64;
> * ★ `matrix_trace_is_faithful_weight` — O PRIMEIRO HABITANTE: positividade
>   + fidelidade + monotonia empacotadas — os axiomas do peso tracial no
>   primeiro modelo concreto (normalidade é trivial em dimensão finita;
>   a semifinitude é a finitude).
>
> HONESTIDADE: dimensão FINITA — o tijolo 1 de um programa nomeado
> plurianual (o contínuo II_∞/III₁ exige operadores afiliados e
> normalidade genuína); NENHUMA flag concreta do fecho se move com isto
> (os probes v75 garantem). β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.psd_offdiag_zero_of_diag_zero` (proof elided · prova elidida)

> [KERNEL] ★ o argumento do menor 2×2: A ⪰ 0 com diagonal toda nula ⟹
>     A = 0 (o vetor x = s·eᵢ + eⱼ força cada entrada fora da diagonal).

```lean
theorem psd_offdiag_zero_of_diag_zero (A : Matrix n n ℝ) (hA : A.PosSemidef)
    (hdiag : ∀ i, A i i = 0) : A = 0 := …
```

**theorem** `TGLExt.psd_trace_eq_zero_iff` (proof elided · prova elidida)

> [KERNEL] ★★ A FIDELIDADE DO TRAÇO NO CONE PSD — o axioma central de
>     `FaithfulNormalSemifiniteTrace`, provado no primeiro habitante
>     concreto: A ⪰ 0 ⟹ (tr A = 0 ⟺ A = 0).

```lean
theorem psd_trace_eq_zero_iff (A : Matrix n n ℝ) (hA : A.PosSemidef) :
    A.trace = 0 ↔ A = 0 := …
```

**theorem** `TGLExt.trace_monotone_of_psd_sub` (proof elided · prova elidida)

> [KERNEL] ★ MONOTONIA do traço na ordem de Loewner (a face concreta do
>     campo `mono` da camada abstrata v64): B − A ⪰ 0 ⟹ tr A ≤ tr B.

```lean
theorem trace_monotone_of_psd_sub (A B : Matrix n n ℝ)
    (h : (B - A).PosSemidef) : A.trace ≤ B.trace := …
```

**theorem** `TGLExt.matrix_trace_is_faithful_weight` (proof elided · prova elidida)

> [KERNEL] ★ O PRIMEIRO HABITANTE da biblioteca semifinita: o traço
>     matricial satisfaz os três axiomas do peso tracial fiel no cone psd —
>     positividade, FIDELIDADE e monotonia (normalidade trivial em dimensão
>     finita; a semifinitude é a finitude). O tijolo 1 do caminho
>     SemifiniteAnalysis → ... → CanonicalBoundaryWitness.

```lean
theorem matrix_trace_is_faithful_weight :
    (∀ A : Matrix n n ℝ, A.PosSemidef → 0 ≤ A.trace) ∧
      (∀ A : Matrix n n ℝ, A.PosSemidef → (A.trace = 0 ↔ A = 0)) ∧
      (∀ A B : Matrix n n ℝ, (B - A).PosSemidef → A.trace ≤ B.trace) := …
```

### `TGLExt.SemifiniteWeight` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SemifiniteWeight.lean)

> # O SEGUNDO TIJOLO: o PESO que sobrevive — Tr em kernel, e ∞ = 2∞
>   [TGLExt — v120, o incremento 41 do programa SemifiniteAnalysis]
>
> O v119 provou que o ESTADO tracial morre pela bipartição (2φ(1)=φ(1)
> com φ(1) finito ⟹ φ=0). Esta pedra constrói o PESO semifinito Tr e
> prova POR QUE ele sobrevive à mesma bipartição:
>
> * `opWeight` — o peso diagonal Tr(a) = Σₙ ⟨eₙ, a eₙ⟩ ∈ [0,∞],
>   valorado em ℝ≥0∞ (o peso NÃO é um funcional limitado — é a régua
>   não-limitada que o tipo I∞ ainda admite);
> * ★★ `opWeight_one_top` — Tr(1) = ∞: a casa inteira pesa INFINITO;
> * ★★★ `opWeight_atom_one` — **Tr(P_Nome) = 1 = ω(I)**: o átomo do
>   Nome pesa EXATAMENTE 1 sob o peso verdadeiro da álgebra plena — a
>   terceira face da mesma identidade (dimOrTop v76; canto de Breuer
>   v106; agora o Tr operatorial);
> * ★★ `opWeight_halving_invariant` — O PESO ABSORVE A BIPARTIÇÃO:
>   Tr(u·a·c_E) = Tr(a) — a meia-casa pesa o mesmo que a casa;
> * ★★★ `state_dies_weight_survives` — O TEOREMA-SÍNTESE: o estado
>   morre (v119), o peso vale ∞ na unidade, e a bipartição é ABSORVIDA
>   (∞ = 2∞ é consistente; φ(1) = 2φ(1) finito não é). É a distinção
>   I∞/III posta em kernel: o que decide é ONDE a régua estoura.
>
> O QUE FALTA (nomeado): normalidade do peso (continuidade σ-fraca),
> a teoria GERAL de pesos sobre vN, e o fator concreto SEM NENHUM peso
> semifinito (Araki–Woods/Powers) = III₁ — o programa, pedra a pedra.
> O V2 segue RESERVADO (lição v103, décima aplicação).
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.opWeight`

> o peso diagonal: Tr(a) = Σₙ ⟨eₙ, a eₙ⟩ (parte real, em [0,∞]).
>     Nos positivos é O peso canônico; a fórmula é total.

```lean
def opWeight (a : ellTwo →L[ℂ] ellTwo) : ℝ≥0∞ :=
  ∑' n, ENNReal.ofReal ((a (inscriptions n) : ℕ → ℂ) n).re
```

**theorem** `TGLExt.opWeight_term` (proof elided · prova elidida)

```lean
theorem opWeight_term (a : ellTwo →L[ℂ] ellTwo) (n : ℕ) :
    ((a (inscriptions n) : ℕ → ℂ) n).re
      = (inner ℂ (inscriptions n) (a (inscriptions n))).re := …
```

**theorem** `TGLExt.opWeight_one_top` (proof elided · prova elidida)

> [KERNEL] ★★ Tr(1) = ∞: cada inscrição pesa 1 e há infinitas —
>     o peso NÃO é um estado (a régua não-limitada).

```lean
theorem opWeight_one_top : opWeight 1 = ⊤ := …
```

**theorem** `TGLExt.opWeight_atom_one` (proof elided · prova elidida)

> [KERNEL] ★★★ Tr(P_Nome) = 1 = ω(I): a terceira face da identidade
>     do canto — o átomo do Nome pesa exatamente 1 sob o peso da álgebra
>     plena.

```lean
theorem opWeight_atom_one : opWeight firstAtom.starProjection = 1 := …
```

**theorem** `TGLExt.coEven_inscription_even` (proof elided · prova elidida)

```lean
theorem coEven_inscription_even (n : ℕ) :
    coEven (inscriptions (2 * n)) = inscriptions n := …
```

**theorem** `TGLExt.coEven_inscription_odd` (proof elided · prova elidida)

```lean
theorem coEven_inscription_odd (n : ℕ) (hn : n % 2 = 1) :
    coEven (inscriptions n) = 0 := …
```

**theorem** `TGLExt.evenShift_coord` (proof elided · prova elidida)

```lean
theorem evenShift_coord (x : ellTwo) (n : ℕ) :
    ((evenShift x : ellTwo) : ℕ → ℂ) (2 * n) = (x : ℕ → ℂ) n := …
```

**theorem** `TGLExt.opWeight_halving_invariant` (proof elided · prova elidida)

> [KERNEL] ★★ O PESO ABSORVE A BIPARTIÇÃO: Tr(u·a·c_E) = Tr(a) —
>     a meia-casa pesa o mesmo que a casa inteira.

```lean
theorem opWeight_halving_invariant (a : ellTwo →L[ℂ] ellTwo) :
    opWeight (evenShift * a * coEven) = opWeight a := …
```

**theorem** `TGLExt.state_dies_weight_survives` (proof elided · prova elidida)

> [KERNEL] ★★★ O ESTADO MORRE, O PESO SOBREVIVE: (i) todo estado
>     tracial é zero (v119); (ii) Tr(1) = ∞; (iii) a bipartição é
>     ABSORVIDA pelo peso (Tr(u·1·c_E) = Tr(1); ∞ = 2∞ é consistente —
>     φ(1) = 2φ(1) finito não é). A distinção I∞/III em kernel: o tipo
>     é decidido por ONDE a régua estoura.

```lean
theorem state_dies_weight_survives :
    (∀ T : TracialState, ∀ a, T.φ a = 0)
      ∧ opWeight 1 = ⊤
      ∧ opWeight (evenShift * 1 * coEven) = opWeight 1 := …
```

### `TGLExt.SignatureInTheLimit` · before v212 · antes de v212 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SignatureInTheLimit.lean)

> # A PEDRA 87 — SignatureInTheLimit: a assinatura tipo-III DENTRO do objeto
>   [TGLExt — v131, Bloco A do PLANO_ULTIMA_FLAG, pedra 5 de 5]
>
> A pedra 86 cunhou M_TGL. Esta pedra transporta a ASSINATURA para DENTRO
> dele — as testemunhas são elementos de andar finito, que JÁ vivem em M_TGL:
>
> * `tState_kron_split` — o estado fatoriza no produto tensorial (a
>   generalização da coerência);
> * ★★ `omega_ratio_site0/site1` (e inversos) — AS RAZÕES MODULARES
>   REALIZADAS NO OBJETO: ω(AB) = r·ω(BA) com A,B ∈ M_TGL, para os
>   geradores r = μ₀/(1−μ₀) e r = μ₁/(1−μ₁) e seus inversos;
> * ★★★ `omega_not_tracial_mix` — ω NÃO É TRACIAL sobre M_TGL (perfil com
>   μ₀ ≠ ½): o estado do objeto completado carrega a assimetria modular;
> * ★★ `ladder_in_object` — A ESCADA INTEIRA NO OBJETO: no perfil constante,
>   ω(π(up_N)π(down_N)) = l^{N+1}·ω(π(down_N)π(up_N)) para TODO N — o
>   reticulado de razões λ^{N+1} das pedras 71/81/82, agora DENTRO de M_TGL;
> * ★★★ `signature_log_dense` — A MARCA DE III₁ NO OBJETO: no perfil
>   alternado (⅓,¼), o subgrupo aditivo GERADO pelos log-ratios realizados
>   em M_TGL é DENSO em ℝ (via a marca log-densa da pedra 72: os geradores
>   ½ e ⅓ estão realizados).
>
> HONESTIDADE (nomeada, sem véu): a densidade é do subgrupo GERADO pelas
> razões realizadas (o análogo da S-invariante de Connes); a realização de
> CADA elemento do subgrupo por uma palavra explícita multi-sítio fica
> nomeada como abertura. "Fator" (centro trivial) e "sem peso normal"
> seguem o programa (Bloco B do plano). O gate NÃO se move por esta pedra.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.tState_kron_split` (proof elided · prova elidida)

> [KERNEL] ★ a fatorização tensorial do estado (generaliza a coerência:
>     B = 1 recupera `tState_towerStep`).

```lean
theorem tState_kron_split (P : SiteProfile) {N : ℕ}
    (A : Matrix (chainIdx N) (chainIdx N) ℂ)
    (B : Matrix (Fin 2) (Fin 2) ℂ) :
    tState P (N + 1) (A ⊗ₖ B)
      = tState P N A * ∑ s, ((siteW (P.w (N + 1)) s : ℝ) : ℂ) * B s s := …
```

**theorem** `TGLExt.tState_single_diag` (proof elided · prova elidida)

> o estado numa matriz-unidade diagonal: o peso daquele índice.

```lean
theorem tState_single_diag (P : SiteProfile) (N : ℕ) (i : chainIdx N) :
    tState P N (Matrix.single i i (1 : ℂ)) = ((towerW P N i : ℝ) : ℂ) := …
```

**def** `TGLExt.objRatio`

> a razão modular r REALIZADA no objeto M_TGL: elementos A,B ∈ M_TGL
>     (imagens π de andares finitos) com ω(AB) = r·ω(BA) e ω(BA) ≠ 0.

```lean
def objRatio (P : SiteProfile) (r : ℝ) : Prop :=
  ∃ (N : ℕ) (A B : Matrix (chainIdx N) (chainIdx N) ℂ),
    omegaState P (towerPi P A * towerPi P B)
      = ((r : ℝ) : ℂ) * omegaState P (towerPi P B * towerPi P A)
    ∧ omegaState P (towerPi P B * towerPi P A) ≠ 0
```

**theorem** `TGLExt.omegaState_pi_mul` (proof elided · prova elidida)

> o levantamento: ω dos produtos π é o estado dos produtos de andar.

```lean
theorem omegaState_pi_mul {N : ℕ}
    (A B : Matrix (chainIdx N) (chainIdx N) ℂ) :
    omegaState P (towerPi P A * towerPi P B) = tState P N (A * B) := …
```

**theorem** `TGLExt.tState_E01_E10` (proof elided · prova elidida)

> [KERNEL] ★ o estado dos produtos E01·E10 no sítio 0.

```lean
theorem tState_E01_E10 (P : SiteProfile) :
    tState P 0 (Matrix.single (0 : Fin 2) 1 (1 : ℂ)
        * Matrix.single (1 : Fin 2) 0 (1 : ℂ))
      = ((P.w 0 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.tState_E10_E01` (proof elided · prova elidida)

```lean
theorem tState_E10_E01 (P : SiteProfile) :
    tState P 0 (Matrix.single (1 : Fin 2) 0 (1 : ℂ)
        * Matrix.single (0 : Fin 2) 1 (1 : ℂ))
      = ((1 - P.w 0 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.omega_ratio_site0` (proof elided · prova elidida)

> [KERNEL] ★★ A RAZÃO DO SÍTIO 0 REALIZADA: ω(AB) = (μ₀/(1−μ₀))·ω(BA).

```lean
theorem omega_ratio_site0 (P : SiteProfile) :
    objRatio P (P.w 0 / (1 - P.w 0)) := …
```

**theorem** `TGLExt.omega_ratio_site0_inv` (proof elided · prova elidida)

> [KERNEL] ★★ o INVERSO também: ω(BA) = ((1−μ₀)/μ₀)·ω(AB).

```lean
theorem omega_ratio_site0_inv (P : SiteProfile) :
    objRatio P ((1 - P.w 0) / P.w 0) := …
```

**theorem** `TGLExt.tState_site1` (proof elided · prova elidida)

> [KERNEL] ★ os produtos do sítio 1 (andar 1: 1 ⊗ E).

```lean
theorem tState_site1 (P : SiteProfile) :
    tState P 1 (((1 : Matrix (chainIdx 0) (chainIdx 0) ℂ)
        ⊗ₖ Matrix.single (0 : Fin 2) 1 (1 : ℂ))
      * ((1 : Matrix (chainIdx 0) (chainIdx 0) ℂ)
        ⊗ₖ Matrix.single (1 : Fin 2) 0 (1 : ℂ)))
      = ((P.w 1 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.tState_site1_rev` (proof elided · prova elidida)

```lean
theorem tState_site1_rev (P : SiteProfile) :
    tState P 1 (((1 : Matrix (chainIdx 0) (chainIdx 0) ℂ)
        ⊗ₖ Matrix.single (1 : Fin 2) 0 (1 : ℂ))
      * ((1 : Matrix (chainIdx 0) (chainIdx 0) ℂ)
        ⊗ₖ Matrix.single (0 : Fin 2) 1 (1 : ℂ)))
      = ((1 - P.w 1 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.omega_ratio_site1` (proof elided · prova elidida)

> [KERNEL] ★★ A RAZÃO DO SÍTIO 1 REALIZADA (e o inverso, por simetria).

```lean
theorem omega_ratio_site1 (P : SiteProfile) :
    objRatio P (P.w 1 / (1 - P.w 1)) := …
```

**theorem** `TGLExt.omega_ratio_site1_inv` (proof elided · prova elidida)

```lean
theorem omega_ratio_site1_inv (P : SiteProfile) :
    objRatio P ((1 - P.w 1) / P.w 1) := …
```

**theorem** `TGLExt.omega_not_tracial` (proof elided · prova elidida)

> [KERNEL] ★★★ ω NÃO É TRACIAL SOBRE M_TGL: com μ₀ ≠ ½, existem A,B
>     (imagens da torre, membros de M_TGL) com ω(AB) ≠ ω(BA) — a assimetria
>     modular VIVE no objeto completado.

```lean
theorem omega_not_tracial (P : SiteProfile) (h : P.w 0 ≠ 1 / 2) :
    ∃ A B : TowerHilbert P →L[ℂ] TowerHilbert P,
      A ∈ theFactorObject P ∧ B ∈ theFactorObject P
      ∧ omegaState P (A * B) ≠ omegaState P (B * A) := …
```

**def** `TGLExt.constProfile`

> o perfil constante: todo sítio pesa μ = l/(1+l) (a razão é l).

```lean
def constProfile (l : ℝ) (hl : 0 < l) : SiteProfile where
  w := fun _ => l / (1 + l)
  pos := fun _ => div_pos hl (by linarith)
  lt_one := fun _ => by
    rw [div_lt_one (by linarith : (0 : ℝ) < 1 + l)]
    linarith
```

**theorem** `TGLExt.tState_chainWord` (proof elided · prova elidida)

```lean
theorem tState_chainWord (l : ℝ) (hl : 0 < l) :
    ∀ N : ℕ, tState (constProfile l hl) N (chainUp N * chainDown N)
        = (((l / (1 + l)) ^ (N + 1) : ℝ) : ℂ)
      ∧ tState (constProfile l hl) N (chainDown N * chainUp N)
        = (((1 / (1 + l)) ^ (N + 1) : ℝ) : ℂ)
  | 0 => by
      have h1l : (1 : ℝ) + l ≠ 0 := …
```

**theorem** `TGLExt.ladder_in_object` (proof elided · prova elidida)

> [KERNEL] ★★ A ESCADA NO OBJETO: a razão l^{N+1} realizada em M_TGL
>     para TODO andar N — o reticulado das pedras 71/81/82, dentro do
>     objeto completado.

```lean
theorem ladder_in_object (l : ℝ) (hl : 0 < l) (N : ℕ) :
    objRatio (constProfile l hl) (l ^ (N + 1)) := …
```

**def** `TGLExt.mixProfile`

> o perfil alternado: sítios pares pesam ⅓ (razão ½), ímpares ¼ (razão ⅓).

```lean
def mixProfile : SiteProfile where
  w := fun n => if n % 2 = 0 then 1 / 3 else 1 / 4
  pos := fun n => by
    by_cases h : n % 2 = 0
    · rw [if_pos h]; norm_num
    · rw [if_neg h]; norm_num
  lt_one := fun n => by
    by_cases h : n % 2 = 0
    · rw [if_pos h]; norm_num
    · rw [if_neg h]; norm_num
```

**theorem** `TGLExt.mixProfile_ratio0` (proof elided · prova elidida)

```lean
theorem mixProfile_ratio0 : mixProfile.w 0 / (1 - mixProfile.w 0) = 1 / 2 := …
```

**theorem** `TGLExt.mixProfile_ratio1` (proof elided · prova elidida)

```lean
theorem mixProfile_ratio1 : mixProfile.w 1 / (1 - mixProfile.w 1) = 1 / 3 := …
```

**def** `TGLExt.realizedLog`

> os log-ratios realizados no objeto do perfil alternado.

```lean
def realizedLog : Set ℝ :=
  {t : ℝ | ∃ r : ℝ, 0 < r ∧ objRatio mixProfile r ∧ t = Real.log r}
```

**theorem** `TGLExt.log_half_realized` (proof elided · prova elidida)

```lean
theorem log_half_realized : Real.log ((1 : ℝ) / 2) ∈ realizedLog := …
```

**theorem** `TGLExt.log_third_realized` (proof elided · prova elidida)

```lean
theorem log_third_realized : Real.log ((1 : ℝ) / 3) ∈ realizedLog := …
```

**theorem** `TGLExt.signature_log_dense` (proof elided · prova elidida)

> [KERNEL] ★★★ A MARCA DE III₁ NO OBJETO COMPLETADO: o subgrupo aditivo
>     gerado pelos log-ratios REALIZADOS em M_TGL(⅓,¼) é DENSO em ℝ — a
>     S-invariante do objeto toca todo ponto (via a marca da pedra 72).

```lean
theorem signature_log_dense :
    Dense ((AddSubgroup.closure realizedLog : AddSubgroup ℝ) : Set ℝ) := …
```

**theorem** `TGLExt.signature_in_the_limit` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE DA PEDRA 87: a assinatura tipo-III vive DENTRO
>     do objeto — ω não-tracial + a escada l^{N+1} em todo andar + o subgrupo
>     log-denso dos ratios realizados (perfil ⅓,¼).

```lean
theorem signature_in_the_limit :
    (∃ A B : TowerHilbert mixProfile →L[ℂ] TowerHilbert mixProfile,
      A ∈ theFactorObject mixProfile ∧ B ∈ theFactorObject mixProfile
      ∧ omegaState mixProfile (A * B) ≠ omegaState mixProfile (B * A))
    ∧ (∀ (l : ℝ) (hl : 0 < l) (N : ℕ),
        objRatio (constProfile l hl) (l ^ (N + 1)))
    ∧ Dense ((AddSubgroup.closure realizedLog : AddSubgroup ℝ) : Set ℝ) := …
```

### `TGLExt.Solder4D` · before v212 · antes de v212 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Solder4D.lean)

> # A solda 4D: so(1,3), a marca não-compacta e a curvatura recuperada
>   [TGLExt — v63, o enfrentamento solo da segunda metade do aberto]
>
> Das duas metades do único teorema aberto (Dirac de Breuer–Fredholm + solda
> 4D operádica), esta pedra ataca a SEGUNDA na sua face kernelizável:
>
> * `eta4` — a métrica de Minkowski 4D; ★ `solderMetric4_symm` +
>   `solderMetric4_det` + `solder4_lorentzian` — a métrica soldada 4D é
>   simétrica, `det g = −(det e)²`, e o caráter lorentziano (det < 0)
>   sobrevive a QUALQUER solda invertível (a face determinante; a assinatura
>   plena de Sylvester é \[KNOWN clássico, kernel OPEN]);
> * os SEIS geradores de so(1,3) (boosts K₁K₂K₃, rotações J₁J₂J₃) com
>   ★ `generators_in_so13` — a propriedade DEFINIDORA `XᵀΗ + ΗX = 0` provada
>   para todos;
> * ★ `bracket_in_so_eta` — o FECHAMENTO SOB COLCHETE para η GERAL (álgebra
>   pura, qualquer dimensão): o espaço das η-antissimétricas é uma álgebra
>   de Lie — a solda tem onde morar;
> * ★ `so_eta_infinitesimal_isometry` — METRICIDADE: os geradores de so(η)
>   são exatamente as isometrias infinitesimais de η (a face algébrica de
>   `∇g = 0` para conexão so(1,3)-valuada);
> * ★ `boosts_close_in_minus_rotation` + `rotations_close_in_rotation` —
>   A MARCA NÃO-COMPACTA: `[K₁,K₂] = −J₃` mas `[J₁,J₂] = +J₃` — o sinal
>   que distingue Lorentz de Euclides está em kernel; e o corolário físico
>   ★ `boosts_curvature_is_rotation`: A CURVATURA DE DOIS BOOSTS É UMA
>   ROTAÇÃO (a face algébrica da precessão de Thomas–Wigner) — o análogo
>   4D do R = 2c₁c₂ do v60;
> * ★ `lorentzRep_injective` — a representação 6-paramétrica é FIEL; e
>   ★ `curvature4_recovered` — a curvatura 4D dos boosts determina seus
>   SEIS coeficientes de forma ÚNICA (instância 4D do
>   `solder_recovers_curvature`, v56);
> * ★ `susy_discrete_threshold` — bônus para a PRIMEIRA metade: na face
>   discreta, `H = BᴴB + c•1 ⪰ c•1` — o limiar ¼ do parceiro SUSY (v59)
>   como teorema de matrizes (o espectro do contínuo começa ACIMA de ¼;
>   o zero de H₋ fica isolado).
>
> HONESTIDADE. O que segue aberto após esta pedra: a solda como CAMPO
> (x-dependente, ∇e = 0 diferencial) gerada pela dinâmica de Ψ; a assinatura
> plena (1,3) de Sylvester em kernel; e a metade de Breuer–Fredholm no core
> semifinito genuíno — esta última é a PAREDE (a mathlib não tem traços
> semifinitos/Breuer; formalizar do zero é pesquisa de meses) e vai à
> Pergunta 8. β JAMAIS entra. Sem sorry, sem axiom. Negativo honesto é
> resultado.

**def** `TGLExt.eta4`

> a métrica de Minkowski 4D: `η = diag(1,−1,−1,−1)`.

```lean
def eta4 : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal ![1, -1, -1, -1]
```

**theorem** `TGLExt.eta4_symm` (proof elided · prova elidida)

```lean
theorem eta4_symm : eta4ᵀ = eta4 := …
```

**theorem** `TGLExt.eta4_det` (proof elided · prova elidida)

```lean
theorem eta4_det : eta4.det = -1 := …
```

**def** `TGLExt.solderMetric4`

> a métrica soldada 4D: `g = eᵀ η e`.

```lean
def solderMetric4 (e : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  eᵀ * eta4 * e
```

**theorem** `TGLExt.solderMetric4_symm` (proof elided · prova elidida)

> [KERNEL] ★ g é simétrica.

```lean
theorem solderMetric4_symm (e : Matrix (Fin 4) (Fin 4) ℝ) :
    (solderMetric4 e)ᵀ = solderMetric4 e := …
```

**theorem** `TGLExt.solderMetric4_det` (proof elided · prova elidida)

> [KERNEL] ★ `det g = −(det e)²`.

```lean
theorem solderMetric4_det (e : Matrix (Fin 4) (Fin 4) ℝ) :
    (solderMetric4 e).det = -(e.det ^ 2) := …
```

**theorem** `TGLExt.solder4_lorentzian` (proof elided · prova elidida)

> [KERNEL] ★ O CARÁTER LORENTZIANO SOBREVIVE EM 4D: solda invertível ⟹
>     `det g < 0` (a face determinante; Sylvester pleno = KNOWN clássico).

```lean
theorem solder4_lorentzian {e : Matrix (Fin 4) (Fin 4) ℝ} (he : e.det ≠ 0) :
    (solderMetric4 e).det < 0 := …
```

**def** `TGLExt.K1`

```lean
def K1 : Matrix (Fin 4) (Fin 4) ℝ := !![0,1,0,0; 1,0,0,0; 0,0,0,0; 0,0,0,0]
```

**def** `TGLExt.K2`

```lean
def K2 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,1,0; 0,0,0,0; 1,0,0,0; 0,0,0,0]
```

**def** `TGLExt.K3`

```lean
def K3 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,1; 0,0,0,0; 0,0,0,0; 1,0,0,0]
```

**def** `TGLExt.J1`

```lean
def J1 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,0; 0,0,0,0; 0,0,0,-1; 0,0,1,0]
```

**def** `TGLExt.J2`

```lean
def J2 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,0; 0,0,0,1; 0,0,0,0; 0,-1,0,0]
```

**def** `TGLExt.J3`

```lean
def J3 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,0; 0,0,-1,0; 0,1,0,0; 0,0,0,0]
```

**def** `TGLExt.InSOEta`

> a propriedade DEFINIDORA de so(η): `Xᵀ η + η X = 0`.

```lean
def InSOEta {n : Type} [Fintype n] (η X : Matrix n n ℝ) : Prop :=
  Xᵀ * η + η * X = 0
```

**theorem** `TGLExt.generators_in_so13` (proof elided · prova elidida)

> [KERNEL] ★ OS SEIS GERADORES ESTÃO EM so(1,3): a propriedade definidora
>     provada para todos (boosts e rotações).

```lean
theorem generators_in_so13 :
    InSOEta eta4 K1 ∧ InSOEta eta4 K2 ∧ InSOEta eta4 K3 ∧
    InSOEta eta4 J1 ∧ InSOEta eta4 J2 ∧ InSOEta eta4 J3 := …
```

**theorem** `TGLExt.bracket_in_so_eta` (proof elided · prova elidida)

> [KERNEL] ★ FECHAMENTO SOB COLCHETE (η GERAL, qualquer dimensão): o
>     colchete de duas η-antissimétricas é η-antissimétrica — so(η) é uma
>     álgebra de Lie: a solda tem onde morar.

```lean
theorem bracket_in_so_eta {n : Type} [Fintype n]
    {η X Y : Matrix n n ℝ} (hX : InSOEta η X) (hY : InSOEta η Y) :
    InSOEta η (X * Y - Y * X) := …
```

**theorem** `TGLExt.so_eta_infinitesimal_isometry` (proof elided · prova elidida)

> [KERNEL] ★ METRICIDADE: os elementos de so(η) são as ISOMETRIAS
>     INFINITESIMAIS de η — `⟨Xv, ηw⟩ + ⟨v, η(Xw)⟩ = 0` (a face algébrica
>     de `∇g = 0` para conexão so(1,3)-valuada).

```lean
theorem so_eta_infinitesimal_isometry {n : Type} [Fintype n]
    {η X : Matrix n n ℝ} (hX : InSOEta η X) (v w : n → ℝ) :
    (X.mulVec v) ⬝ᵥ (η.mulVec w) + v ⬝ᵥ (η.mulVec (X.mulVec w)) = 0 := …
```

**def** `TGLExt.curv4`

> a curvatura da conexão 4D constante: `F₁₂ = [A₁, A₂]`.

```lean
def curv4 (A₁ A₂ : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  A₁ * A₂ - A₂ * A₁
```

**theorem** `TGLExt.boosts_close_in_minus_rotation` (proof elided · prova elidida)

> [KERNEL] ★ A MARCA NÃO-COMPACTA (metade 1): `[K₁, K₂] = −J₃` — dois
>     boosts fecham em MENOS uma rotação.

```lean
theorem boosts_close_in_minus_rotation : curv4 K1 K2 = -J3 := …
```

**theorem** `TGLExt.rotations_close_in_rotation` (proof elided · prova elidida)

> [KERNEL] ★ A MARCA NÃO-COMPACTA (metade 2): `[J₁, J₂] = +J₃` — duas
>     rotações fecham em MAIS uma rotação. O SINAL relativo é o que separa
>     Lorentz de Euclides — e ele está em kernel.

```lean
theorem rotations_close_in_rotation : curv4 J1 J2 = J3 := …
```

**theorem** `TGLExt.boosts_curvature_is_rotation` (proof elided · prova elidida)

> [KERNEL] ★ A CURVATURA DE DOIS BOOSTS É UMA ROTAÇÃO (Thomas–Wigner,
>     face algébrica): `F₁₂(c₁K₁, c₂K₂) = −c₁c₂·J₃` — o análogo 4D do
>     `R = 2c₁c₂` do v60.

```lean
theorem boosts_curvature_is_rotation (c₁ c₂ : ℝ) :
    curv4 (c₁ • K1) (c₂ • K2) = (-(c₁ * c₂)) • J3 := …
```

**def** `TGLExt.lorentzRep`

> a representação 6-paramétrica de so(1,3): `c ↦ Σ cᵢ Gᵢ`.

```lean
def lorentzRep (c : Fin 6 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  c 0 • K1 + c 1 • K2 + c 2 • K3 + c 3 • J1 + c 4 • J2 + c 5 • J3
```

**theorem** `TGLExt.lorentzRep_zero_iff` (proof elided · prova elidida)

```lean
theorem lorentzRep_zero_iff (c : Fin 6 → ℝ) :
    lorentzRep c = 0 ↔ c = 0 := …
```

**theorem** `TGLExt.lorentzRep_injective` (proof elided · prova elidida)

> [KERNEL] ★ a representação de so(1,3) é FIEL (injetiva).

```lean
theorem lorentzRep_injective : Function.Injective lorentzRep := …
```

**theorem** `TGLExt.curvature4_recovered` (proof elided · prova elidida)

> [KERNEL] ★ A CURVATURA 4D RECUPERADA: a curvatura de dois boosts
>     determina seus SEIS coeficientes de forma ÚNICA na representação fiel
>     (a instância 4D do `solder_recovers_curvature`, v56) — e o único
>     coeficiente não-nulo é a ROTAÇÃO J₃ com peso `−c₁c₂`.

```lean
theorem curvature4_recovered (c₁ c₂ : ℝ) :
    ∃! c : Fin 6 → ℝ, lorentzRep c = curv4 (c₁ • K1) (c₂ • K2) := …
```

**theorem** `TGLExt.susy_discrete_threshold` (proof elided · prova elidida)

> [KERNEL] ★ O LIMIAR SUSY DISCRETO: `H = BᴴB + c•1 ⪰ c•1` — a face de
>     matrizes do limiar ¼ (v59): o parceiro `H₊ = Laplaciano + ¼` fica
>     ACIMA de ¼; o zero de `H₋` fica isolado do contínuo.

```lean
theorem susy_discrete_threshold {n m : Type} [Fintype n] [Fintype m]
    [DecidableEq n] (B : Matrix m n ℂ) (c : ℝ) :
    ((c : ℂ) • (1 : Matrix n n ℂ)) ≤ Bᴴ * B + (c : ℂ) • 1 := …
```

### `TGLExt.SolderField` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SolderField.lean)

> # A SOLDA CONTÍNUA: o campo g(x) = E(x)ᵀ η E(x) — e o QUARTO FLIP
>   [TGLExt — v107, o incremento 27 do programa SemifiniteAnalysis]
>
> O v63 provou a solda PONTUAL (g = eᵀηe simétrica; det g = −det(e)²).
> Esta pedra a eleva a CAMPO sobre o frame CURVO do v104:
>
> * `theSolderField` — g(x) = solderMetric4(E(x)) com E o frame curvo:
>   ★ diagonal explícita diag((1+x₀²)², −1, −1, −1);
>   ★ SIMÉTRICA em todo ponto; ★ SUAVE (C^∞ entrada a entrada);
>   ★ `theSolderField_det_neg` — det g(x) = −(1+x₀²)² < 0 em TODA PARTE:
>   o volume lorentziano JAMAIS degenera (a face do sinal, típada);
>   ★ NÃO-CONSTANTE (a solda é genuinamente curva — herda o forte);
> * `SolderFieldData` — o contrato TIPADO do 4º flip: frame forte +
>   g nascida da solda + suavidade + det < 0 + não-constância;
> * ★★★ `qgStrongCertificate_solder` — O QUARTO FLIP: o nome reservado
>   ganha termo com contrato Σ'. O selo NÃO se move (4 < 6).
>
> HONESTIDADE (a lição do v103 aplicada a nós mesmos): o contrato de
> EINSTEIN **não** é tipado nesta pedra — um tipo sem CURVATURA como
> estrutura seria mais fraco que o espírito da flag, e flipar sobre ele
> seria bancada. A curvatura contínua (geometria riemanniana plena)
> não está na mathlib de hoje: o 5º flip fica NOMEADO e reservado;
> a assinatura plena (1,3) de Sylvester idem (det < 0 é a metade
> honesta tipável em 4D).
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.theSolderField`

> O CAMPO SOLDADO: g(x) = E(x)ᵀ η E(x) sobre o frame curvo.

```lean
def theSolderField (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  solderMetric4 (theCurvedFrame.E x)
```

**theorem** `TGLExt.theSolderField_eq` (proof elided · prova elidida)

> [KERNEL] ★ a forma diagonal explícita da solda curva.

```lean
theorem theSolderField_eq (x : Fin 4 → ℝ) :
    theSolderField x
      = Matrix.diagonal (fun i => if i = 0 then profileFn x ^ 2 else -1) := …
```

**theorem** `TGLExt.theSolderField_symm` (proof elided · prova elidida)

> [KERNEL] ★ g é simétrica em todo ponto (herdado da solda pontual).

```lean
theorem theSolderField_symm (x : Fin 4 → ℝ) :
    (theSolderField x)ᵀ = theSolderField x := …
```

**theorem** `TGLExt.theSolderField_det` (proof elided · prova elidida)

> [KERNEL] ★ o determinante do campo: det g(x) = −(1+x₀²)².

```lean
theorem theSolderField_det (x : Fin 4 → ℝ) :
    (theSolderField x).det = -(profileFn x ^ 2) := …
```

**theorem** `TGLExt.theSolderField_det_neg` (proof elided · prova elidida)

> [KERNEL] ★★ O VOLUME LORENTZIANO JAMAIS DEGENERA: det g(x) < 0 em
>     toda parte (a face do sinal em 4D, tipada; Sylvester pleno = nomeado).

```lean
theorem theSolderField_det_neg (x : Fin 4 → ℝ) :
    (theSolderField x).det < 0 := …
```

**theorem** `TGLExt.theSolderField_nondegenerate` (proof elided · prova elidida)

```lean
theorem theSolderField_nondegenerate (x : Fin 4 → ℝ) :
    IsUnit (theSolderField x).det := …
```

**theorem** `TGLExt.theSolderField_smooth` (proof elided · prova elidida)

> [KERNEL] ★ a solda é SUAVE (C^∞, entrada a entrada).

```lean
theorem theSolderField_smooth (i j : Fin 4) :
    ContDiff ℝ (⊤ : ℕ∞) (fun x => theSolderField x i j) := …
```

**theorem** `TGLExt.theSolderField_nonconstant` (proof elided · prova elidida)

> [KERNEL] ★ a solda é genuinamente CURVA: g NÃO é constante.

```lean
theorem theSolderField_nonconstant :
    ∃ x y : Fin 4 → ℝ, theSolderField x ≠ theSolderField y := …
```

**structure** `TGLExt.SolderFieldData`

> [DATA — o contrato FORTE da solda] frame forte + métrica NASCIDA da
>     solda (g = EᵀηE) + suavidade + volume lorentziano nunca-nulo +
>     não-constância (a solda plana da bancada NÃO entra).

```lean
structure SolderFieldData where
  frame : SmoothFrameData
  g : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  solder_eq : ∀ x, g x = solderMetric4 (frame.E x)
  g_symm : ∀ x, (g x)ᵀ = g x
  g_smooth : ∀ i j : Fin 4, ContDiff ℝ (⊤ : ℕ∞) (fun x => g x i j)
  lorentz_det : ∀ x, (g x).det < 0
  frame_nonconstant : ∃ x y : Fin 4 → ℝ, frame.E x ≠ frame.E y
```

**def** `TGLExt.theSolderData`

> [KERNEL] ★★ o habitante: a solda curva completa.

```lean
def theSolderData : SolderFieldData where
  frame := theCurvedFrame
  g := theSolderField
  solder_eq := fun _ => rfl
  g_symm := theSolderField_symm
  g_smooth := theSolderField_smooth
  lorentz_det := theSolderField_det_neg
  frame_nonconstant := curvedFrame_nonconstant
```

**def** `TGLExt.qgStrongCertificate_solder`

> [KERNEL] ★★★ O QUARTO FLIP: o nome reservado do gate ganha termo —
>     solda forte com métrica não-constante. O selo NÃO se move (4 < 6).

```lean
def qgStrongCertificate_solder :
    Σ' (s : SolderFieldData), ∃ x y : Fin 4 → ℝ, s.g x ≠ s.g y :=
  ⟨theSolderData, theSolderField_nonconstant⟩
```

**theorem** `TGLExt.solder_frame_eq_strong` (proof elided · prova elidida)

> [KERNEL — cola] a solda e o certificado forte compartilham o MESMO
>     frame (o par é compatível; o mestre contínuo é o 5º flip, nomeado).

```lean
theorem solder_frame_eq_strong :
    theSolderData.frame = theStrongCertificate.frame := …
```

