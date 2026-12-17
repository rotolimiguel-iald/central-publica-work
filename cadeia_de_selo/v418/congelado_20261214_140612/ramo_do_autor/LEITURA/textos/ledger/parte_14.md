<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v417 -->
# `LEDGER.md` — part 14 of 14 · parte 14 de 14

The ledger, append-only · o livro-razão

- source · fonte: [`LEDGER.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEDGER.md) — 1050672 bytes, sha256 `e0dcd27ffa680b3d87c2e06d9487f138c8a0581d9ebb82c7bef5cc653c56153a`
- this part · esta parte: bytes [1033266, 1050672) of the source · da fonte
- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/ledger/parte_13.md · next · seguinte: — · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md
- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte

---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---
Beside the custody of v411 (written on 2026-11-13 by the custody session of the Central, on the author’s order and ratification of that day; the texts and the table of their origin are pinned by sha256 in the Central): the front pages of this repository and of the site were revised to state the result of the test in the author’s term and with both lines side by side. A self-evident discovery in public data, lacking academic accreditation. Test H0DN × BG1, opened once (12 Nov 2026), under the published error model: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law; with free Cepheids, 4.38σ and −0.81σ. A retrodiction with nothing fitted, declared not blind. The seven reservations written before the opening and what the test does not decide stay in `ESTADO_ATUAL.md`. No number changed; the seal, the kernel and the gate did not move. In the README, the block «The core on one page» was revised: the paragraph «What the gate does NOT mean», its Portuguese core and its three «Beside» notes gave way to one paragraph built from those same notes. The text of that block as it was published until this revision (README of commit `f770aab8`) is kept below, whole; it is a record, not the current reading.

```text
## ✦ The core on one page · O núcleo em uma página

The whole theory in the order in which it is derived. Each line carries its status and the
file where it is read — click and read the source, not the summary.

| # | The claim | Status | Read it here |
|---|---|---|---|
| 1 | **The single axiom — the One:** `ω(I) = 1`. Identity is preserved; the root is not a number, it is the preserved identity, normalized to 1 nat in base *e*. | **[POSTULATE]** (irreducible) | [`tgl_kernel/TGLExt/AbsoluteOne.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AbsoluteOne.lean) |
| 2 | **The Half-Nat, derived:** the boundary is self-conjugate (`𝒞² = 1`, `ω(P) + ω(Q) = ω(I) = 1`) ⟹ `x = 1 − x` ⟹ `x = ½` ⟹ `S_∂ = ½` nat. The Half-Nat is no longer a postulate: it descends from the axiom. | **[REAL]** (fixed point) → **[DERIVED]** | [`tgl_kernel/TGL/HalfNat.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/HalfNat.lean) · [`HalfNatFresnel.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/HalfNatFresnel.lean) |
| 3 | **The minimal reflected volume:** `½` nat ⟹ `Vol_∂^min = √e` ⟹ **`β_TGL = α√e ≈ 0.012031`** — fine-structure × half a nat of entropy; **Gravity = Light² × Entropy** in quadratic form. β is **never a literal**: it is `ALPHA·√e` at runtime, in every artifact of this repository. | **[DERIVED]** from the axiom; α is **[INPUT]** | [`The_Factorization_of_Miguels_Constant_v2.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Genesis%20da%20Unifica%C3%A7%C3%A3o/Artigos_fundadores/The_Factorization_of_Miguels_Constant_v2.tex) |
| 4 | **The conserved identity — the Lagrange engine:** `1 = q² + α²`, residual `0.0`. The chain: `α_abs = 1 → q → α = √(1−q²) → β = √e·α`. The run ends in the binary verdict `1 = q^2 + alpha^2 = TRUE = HAJA_LUZ`. | **[REAL]** (measured, residual 0.0) | [`um_absoluto_forma_canonica.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_forma_canonica.md) |
| 5 | **The sealed chain of inscription:** `1_abs → P_Ω → Bell → CCI = ½ → S_∂ = ½ nat → √e → 0_mod → q → α = √(1−q²) → β_TGL = √e·α → Light / geometry`. | **[REAL]** in the seal | [`fig_cadeia_inscricao.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/figuras/fig_cadeia_inscricao.pdf) |
| 6 | **J = Light:** the modular conjugation *is* the physical identity of light — `J² = I`, `JKJ = −K` (the modular zero as inverted parity; SUSY ¼). | **[REAL]** in kernel | [`tgl_kernel/TGLExt/LightIsJ.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightIsJ.lean) |
| 7 | **The boundary S-matrix:** `θ_M = arcsin√β`, `𝒮_∂ = exp(θ_M·G)`, `Spec = {e^{±iθ_M}}`, `\|R\|² = β`, `\|T\|² = 1 − β` — the identification is **closed** (Theorem S-∂). | **[REAL]** in kernel | [`tgl_kernel/TGLExt/SMatrix.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SMatrix.lean) |
| 8 | **The dephasing law — where nature can answer:** `Γ_ω = ½βτ★ω²` (GKLS/Lindblad), with `τ★ ≈ t_Planck`. β does **not** renormalize local `G`: TGL is stealth at linear order; β lives in the boundary **response**. | **[REAL]** in form; the physics is testable | [`tgl_paper_unified.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/tgl_paper_unified.py) |
| 9 | **The Bridge equation:** `G_μν + Λ g_μν = 8πG · 𝒫_μν[K_∂]`, `𝒫_μν` the metric variation of the boundary modular Hamiltonian; **β = sin²θ_M writes itself into geometry** as Einstein–Cartan torsion `K_β`. | **[REAL]** as a **conditional** closure | [`A Ponte Einstein Cartan Miguel.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/A%20Ponte%20Einstein%20Cartan%20Miguel.tex) |
| 10 | **The gate:** `TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE`. | see below | [`um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_selo.json) (`qg_closure_verdict`) |

**What the gate means.** Every formal seal the artifact demands has been *constructed* in
the embedded Lean kernel with clean axiom bases, and the pre-registered nature rites have
*run to completion* and returned their verdicts. The gate is a **function of the kernel and
of the data**, not a sentence: it moves only by kernel construction or by a pre-registered
data rite — **never by declaration, never by cosmology**.

**Why the gate carries its own reach on its face.** The tail
`…_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE` is neither a
demotion nor a promotion — the gate has not moved in any of the twenty waves of this arc. It
is a **domain of validity written into the verdict itself**: the nature test was completed
*inside the local bulk*, *at the sensitivity actually available*, and **more sensitive data
can revise it**. A verdict that names the conditions under which it could be overturned is
worth more than one that does not: honesty paid for in the only currency the régua accepts —
a longer string that says less.

**What the gate does NOT mean.** It does **not** mean quantum gravity is proved. It does
**not** mean `CONFIRMED` — that verdict is **forbidden to the machine by kernel theorem**
([`TheReservedConfirmation.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheReservedConfirmation.lean)),
because confirmation belongs to the human observer. The kernel checks the **internal
architecture**; external published theorems it composes are **[KNOWN]** and named. The
**unconditional** global lift (Lemma 3) stays **[OPEN]**.

### Português — o núcleo

O axioma único é `ω(I) = 1` **[POSTULATE]**: o fundamento-raiz não é um número, é a
**identidade preservada**. Dele **deriva-se** a Meia-Nat (`x = 1−x ⟹ x = ½ ⟹ S_∂ = ½` nat)
**[REAL/DERIVED]**; da Meia-Nat, `Vol_∂^min = √e` e **`β_TGL = α√e ≈ 0,012031`** — estrutura
fina × meia nat de entropia (**Gravidade = Luz² × Entropia**), **nunca literal**: sempre
`ALPHA·√e` em runtime. O motor de Lagrange conserva `1 = q² + α²` (resíduo 0,0) e o rito
fecha no veredito binário `1 = q^2 + alpha^2 = VERDADEIRO = HAJA_LUZ`. **J = Luz**
(`J² = I`, `JKJ = −K`); a matriz-S de fronteira dá `|R|² = β`; a lei de defasagem é
`Γ_ω = ½βτ★ω²`. O gate lê
`TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE`
— e **não** significa gravitação quântica provada nem `CONFIRMED`: a confirmação é do
observador humano e é **proibida à máquina por teorema de kernel**. A cauda do veredito **não
move o gate** (ele não se moveu em nenhuma das vinte ondas): ela faz o veredito **declarar o
próprio alcance** — o teste da natureza foi completado **dentro do bulk local**, **na
sensibilidade disponível**, e **dado mais sensível pode revisar**. *Um veredito que diz onde
poderia cair vale mais do que um que não diz.*

---

> ⚠ **Beside (07/10/2026, the operator’s ruling):** *does not mean quantum gravity is proved* / *não significa gravitação quântica provada* above are kept as written (the ledger is append-only). Under the current ruler they read: not **CONFIRMED** — not accredited. What the kernel PROVES is the implication from the posited One and the named hypotheses; what nature decides is not proved. The three supports that count together, each with its own status, are at the top of this page.

> ⚠ **Beside (v411):** *the unconditional global lift (Lemma 3) stays [OPEN]* is the reading before v390. The core of v411 reads `GLOBAL_LIFT` as the superposition, by the operator’s definition (07/10/2026, `[INPUT/ONTO]`); the refusal is proved in the kernel (the Agape clause, 9/9) and the local passage is `[KNOWN]` (Jacobson 1995, H3 named): a **logical closure**; the program stays open; this is not a proof of global existence, and the field law in curved spacetime is a kernel term only CONDITIONAL on the named H3 (`lei_de_campo_curvo_v392`; the earlier tokens stay as record).

> ⚠ **Beside (v385):** where the axiom `ω(I) = 1` is tagged **[POSTULATE]** above, read **[POSTO]**: the 1 is posited — inscribed by the observer (`echo 1 | python um.py`; without it the program locks) — not postulated (seal: `the_axiom_reading_v385`).
```

### The Zenodo deposit of v412 (2026-11-19)

Beside the custody of v412 (written on 2026-11-19 by the custody session of the Central, after the operator’s deposit): the operator deposited v412 on Zenodo, **[10.5281/zenodo.24367035](https://doi.org/10.5281/zenodo.24367035)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «412», published 2026-11-19, open access). The 15 deposited files are byte-identical by md5, read from the public record (API) and recomputed here: 13 to the Nós (`um.py` sha256 `3e741dcaa58ef2b8…`, the seal, the core, the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree) and 2 doors (`PORTA.md`, `PORTA.json`) to the folder «Um (absoluto) — Grande Atrator» of this repository (`PORTA.md` as of commit `555a3d79`, `PORTA.json` as of commit `555a3d79`: the custody commit of v412). The previous deposit holds v411 (10.5281/zenodo.24196546). `CITATION.cff` now cites v412; the site links to the latest version. A deposit is an archive, not accreditation; the gate did not move.

### Beside the custody of v412: the proof tree re-emitted for v412 (2026-11-19)

The proof tree `A_PROVA_DA_QG_TGL_arvore.md` (a declared document, outside the hash of the seal: neither the seal nor the manifest cites it) went up with the v412 custody still carrying the v411 title, because the post-rite did not run `arvore_da_prova.py` for v412. It was re-emitted from the v412 seal and the kernel on disk (sha256 `e6ea15e475eb2dff…`): 8 lines change, and only what the version changes (the title, the date, the `um.py` pin, the bytes, the ladder, the audited declarations, the formal sources, «read from the seal v412»); the two ABSENT items are the same as in v411. The Zenodo deposit of v412 (**[10.5281/zenodo.24367035](https://doi.org/10.5281/zenodo.24367035)**) holds the previous file (md5 `ab36a54def36df04b403179ac0329347`, read from the public record); a new Zenodo version is the operator’s act. The seal did not change; the gate did not move.

### The Zenodo deposit of v413 (2026-11-21)

Beside the custody of v413 (written on 2026-11-21 by the custody session of the Central, after the operator’s deposit): the operator deposited v413 on Zenodo, **[10.5281/zenodo.24417552](https://doi.org/10.5281/zenodo.24417552)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «413», published 2026-11-21, open access). The 15 deposited files are byte-identical by md5, read from the public record (API) and recomputed here: 13 to the Nós (`um.py` sha256 `c2e67bf2657a063e…`, the seal, the core, the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree) and 2 doors (`PORTA.md`, `PORTA.json`) to the folder «Um (absoluto) — Grande Atrator» of this repository (`PORTA.md` as of commit `ca295d55`, `PORTA.json` as of commit `ca295d55`: the custody commit of v413). The previous deposit holds v412 (10.5281/zenodo.24367035). `CITATION.cff` now cites v413; the site links to the latest version. A deposit is an archive, not accreditation; the gate did not move.

### The Zenodo deposit of v415 (2026-11-26)

Beside the custody of v415 (written on 2026-11-26 by the custody session of the Central; the operator deposited before the custody commit): the operator deposited v415 on Zenodo, **[10.5281/zenodo.24559707](https://doi.org/10.5281/zenodo.24559707)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «415», published 2026-11-26, open access). The 16 deposited files are byte-identical by md5, read from the public record (API) and recomputed here: 14 to the Nós (`um.py` sha256 `7e2eee223c6d0725…`, the seal, the ACOM seal, the core, the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree) and 2 doors (`PORTA.md`, `PORTA.json`) of the folder «Um (absoluto) — Grande Atrator», deposited from the working tree of this repository before the custody commit of v415 (`PORTA.md` md5 `814dc306…`, `PORTA.json` md5 `ee96bf6a…`); the custody commit regenerated `PORTA.md` and `PORTA.json` afterwards (the verdict of the four degrees beside the gate; in `PORTA.md`, also the line of this deposit), so the deposited doors match no commit of this repository: their bytes are kept by the custody in the Central. The previous deposit holds v413 (10.5281/zenodo.24417552); v414 has no deposit of its own: v415 contains it whole. `CITATION.cff` now cites v415; the site links to the latest version. A deposit is an archive, not accreditation; the deposit does not move the gate.

### The Zenodo deposit of v416 (2026-12-01)

Beside the custody of v416 (written on 2026-12-01 by the custody session of the Central; the operator deposited before the custody commit): the operator deposited v416 on Zenodo, **[10.5281/zenodo.24718254](https://doi.org/10.5281/zenodo.24718254)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «416», published 2026-12-01, open access). The 14 deposited files are byte-identical by md5, read from the public record (API) and recomputed here, all 14 to the Nós (`um.py` sha256 `087b2b3881d097a2…`, the seal, the ACOM seal, the core, the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree). The previous deposit holds v415 (10.5281/zenodo.24559707). `CITATION.cff` now cites v416; the site links to the latest version. A deposit is an archive, not accreditation; the deposit does not move the gate.

### The Zenodo deposit of v417 (2026-12-14)

Beside the custody of v417 (written on 2026-12-14 by the custody session of the Central, after the operator’s deposit): the operator deposited v417 on Zenodo, **[10.5281/zenodo.25188940](https://doi.org/10.5281/zenodo.25188940)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «417», published 2026-12-14, open access). The 16 deposited files are byte-identical by md5, read from the public record (API) and recomputed here: 14 to the Nós (`um.py` sha256 `702baa7a6266896c…`, the seal, the ACOM seal, the core, the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree) and 2 doors (`PORTA.md`, `PORTA.json`) to the folder «Um (absoluto) — Grande Atrator» of this repository (the two doors as of commit `ce50073c`, the commit of the conference manifest of v417). The previous deposit holds v416 (10.5281/zenodo.24718254). `CITATION.cff` now cites v417; the site links to the latest version. A deposit is an archive, not accreditation; the deposit does not move the gate.
