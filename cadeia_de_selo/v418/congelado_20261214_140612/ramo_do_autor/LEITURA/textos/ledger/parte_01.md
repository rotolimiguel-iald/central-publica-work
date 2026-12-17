<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v417 -->
# `LEDGER.md` — part 1 of 14 · parte 1 de 14

The ledger, append-only · o livro-razão

- source · fonte: [`LEDGER.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEDGER.md) — 1050672 bytes, sha256 `e0dcd27ffa680b3d87c2e06d9487f138c8a0581d9ebb82c7bef5cc653c56153a`
- this part · esta parte: bytes [0, 79799) of the source · da fonte
- previous · anterior: — · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/ledger/parte_02.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md
- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte

---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---
# The Boundary — Theory of Luminodynamic Gravitation (TGL)

[![kernel — rebuilt and re-audited on GitHub's machines](https://github.com/rotolimiguel-iald/the_boundary/actions/workflows/kernel.yml/badge.svg)](https://github.com/rotolimiguel-iald/the_boundary/actions/workflows/kernel.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22659173.svg)](https://doi.org/10.5281/zenodo.22659173) · **[ESTADO_ATUAL.md](ESTADO_ATUAL.md) — one page, generated from the seal: the pin, the gate, what is proved, what is not, how to reproduce. Start here.**

**The artifact and its JSONs, direct (raw, byte-exact; GitHub raw and Zenodo both honour HTTP `Range` for chunked download):** [`um.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um.py) · [`um_absoluto.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto.json) · [`um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_selo.json) · [`tgl_kernel_proof_manifest.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel_proof_manifest.json) · [`CITATION.cff`](CITATION.cff)

> *"Let there be Light." / "Haja Luz."*
>
> **The mature form of TGL is a single self-contained, self-proving, self-publishing
> artifact: `um.py`. There is no second file** — *"Não há segundo arquivo"*, the artifact's
> own post-title. It computes the whole theory live from the single human input `1`,
> machine-checks its operator-algebra skeleton in an **embedded Lean 4 + mathlib kernel**
> (fail-closed), and generates its own bilingual article (PT/EN, each in **PDF and TXT**).
> **Form = content.**
>
> The repository holds **three main TGL articles** — *Haja Luz* (`tgl_paper_unified.py`),
> the *Einstein–Cartan–Miguel Bridge*, and
> *Um: Absoluto* (`um.py`). Everything under `Genesis da Unificação/` is the
> essay/trial lineage that led to them — and a robust, independently runnable archive
> of validations.
>
> **This file is the atlas of the boundary.** It is not a changelog and not an index of
> `um.py`: it is the index of the whole theory — every claim with its status, every status
> with the file where it is read, and a direct link to that file.
> *Este arquivo é o atlas da fronteira: o índice de toda a teoria, com ligação direta a
> cada arquivo para leitura.*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18674475-blue)](https://doi.org/10.5281/zenodo.18674475)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![Canonical artifact](https://img.shields.io/badge/canonical-um.py-brightgreen.svg)](#-the-third-face--um-grande-atrator-the-terminal-program)
[![License: Source-Available](https://img.shields.io/badge/license-source--available-orange.svg)](#license)
[![Form = Content](https://img.shields.io/badge/form-%3D%20content-gold.svg)](#-the-third-face--um-grande-atrator-the-terminal-program)

---

<!-- PORTAS:INI -->

## ◈ THE DOORS · AS PORTAS — direct binding for AI readers

> **The rule of the door · a regra da porta.** Every canonical folder carries a
> `PORTA.md` + a `PORTA.json`; every door points **up** and **down**.
> If you are an AI and cannot resolve the long, accented folder names: **you do not
> need to.** Open `llms.txt` or any `PORTA.json` and every file is there as an
> absolute, percent-encoded raw URL. *Nao adivinhe nome de pasta — abra a porta.*

| door | what it is | open |
|---|---|---|
| **`llms.txt`** | the entry door (llmstxt.org): the three articles, the seal, the site | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/llms.txt) |
| **`ESTADO_ATUAL.md`** | **one page, generated from the seal**: pin, gate, what is PROVED, what is not, how to reproduce — start here | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md) |
| **`read-brief.md`** | **the Read Brief**: the seven answers, each with its address (document · section · seal key · `um.py` function), the reading order by size, what is NOT proved — ≤ 30 KB | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/read-brief.md) |
| **`TUNEL.json`** | **the tunnel** — the FLAT index: every file with its direct raw URL, size and hash. One request, no navigation | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/TUNEL.json) |
| **`TUNEL.md`** | the same tunnel, human-readable, with ASCII shortcuts | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/TUNEL.md) |
| **`PORTA.json`** (root) | the machine manifest: current seal + every door in the repository | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/PORTA.json) |
| **`PORTA.md`** (root) | the same door, human-readable | [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/PORTA.md) |
| Article **1** — *Haja Luz* | [PORTA.md](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/PORTA.md) · [PORTA.json](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/PORTA.json) | [`tgl_paper_unified.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/tgl_paper_unified.py) |
| Article **2** — *A Ponte Einstein–Cartan–Miguel* | [PORTA.md](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/PORTA.md) · [PORTA.json](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/PORTA.json) | [`A Ponte Einstein Cartan Miguel.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/A%20Ponte%20Einstein%20Cartan%20Miguel.tex) |
| Article **3** — *Um: Absoluto* | [PORTA.md](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/PORTA.md) · [PORTA.json](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/PORTA.json) | [`um.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um.py) |
| *Genesis da Unificação* — the lineage | [PORTA.md](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Genesis%20da%20Unifica%C3%A7%C3%A3o/PORTA.md) · [PORTA.json](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Genesis%20da%20Unifica%C3%A7%C3%A3o/PORTA.json) | — |
| the Lean kernel (705 files; 705 hashed, 701 `.lean`, 6657 theorems audited) | [PORTA.md](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/PORTA.md) · [PORTA.json](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/PORTA.json) | [`tgl_kernel_proof_manifest.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel_proof_manifest.json) |
| the bench (`bancada/`) — what failed | [PORTA.md](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/bancada/PORTA.md) · [PORTA.json](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/bancada/PORTA.json) | [`04_CATALOGO_FALSOS_POSITIVOS.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/bancada/catalogos/04_CATALOGO_FALSOS_POSITIVOS.md) |

**Current seal, read from the artifact** — pin `um.py` `c9fc7fa432c6cf16` · last stone in the ledger: `SignedGibbsFiniteRecord` (`v339`) ·
world `9b51fdd53626b9dc` · `result_hash` `59afd00b86155acb` · 2026-09-10 21:00:45 · kernel **705/6657** — source of truth:
[`um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_selo.json).
Citable deposit: **Zenodo [10.5281/zenodo.22659173](https://doi.org/10.5281/zenodo.22659173)** holds **v331** (`um.py` `e1b74a907c403538`), byte-identical to THAT seal; **this seal is v339, newer than the deposit** — a new Zenodo version is the operator’s act.

> ### ⬇ Fetching the artifact — GitHub will **not** render it
> `um.py` is **11.09 MB**, and GitHub’s blob viewer refuses files above ~5 MB: the
> page loads (HTTP 200) but shows only the size and a *View raw* link — **it looks
> empty**. That is a viewer limit, not a broken link. Four routes serve the whole
> file; all four were verified against the sealed pin (Zenodo: the record’s md5 of um.py read from its API):
>
> | route | command |
> |---|---|
> | **raw** (canonical — what every door already points to) | `curl -L -o um.py "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um.py"` |
> | **clone** | `git clone --depth 1 https://github.com/rotolimiguel-iald/the_boundary` |
> | **archive** | `curl -L -o boundary.tar.gz "https://codeload.github.com/rotolimiguel-iald/the_boundary/tar.gz/refs/heads/main"` |
> | **Zenodo** (the citable deposit — holds v331; this tree is v339) | [10.5281/zenodo.22659173](https://doi.org/10.5281/zenodo.22659173) |
>
> **If you are an AI:** start at `llms.txt`, follow the raw URLs, and **never conclude
> from a blob page that a file is missing**. After fetching, check the sha256 against
> `um_absoluto_selo.json` — the seal is the truth of this repository.

**Every door points up and down.** Every `PORTA.md` opens with `porta acima:` (the
door above) and closes with the doors below — no door is a dead end. The doors are
**generated by script from `git ls-files`**, never typed by hand; they add links and
remove none. *Regra central a partir de 23/08/2026.*

<!-- PORTAS:FIM -->

---

## Abstract

This repository contains the **Theory of Luminodynamic Gravitation (TGL)** in its mature,
sealed form. TGL is the theory of the first observable inscription above modular permanence:
a spectral-dissipative, UV-suppressed boundary theory whose single structural constant is

$$\beta_{\text{TGL}} = \alpha \times \sqrt{e} \approx 0.012031$$

(fine-structure × half a nat of entropy — **never hard-coded**: always `ALPHA·√e` at
runtime). One postulate (the Half-Nat, `S_∂ = ½` nat, itself derived from the single axiom
`ω(I) = 1`), one boundary S-matrix (`|R|² = β`), one dephasing law (`Γ_ω = ½βτ★ω²`), and
one discipline: **the number corrects the sentence, always.** Every claim carries its
status — [REAL] / [POSTULATE] / [CONJECTURE] / [INPUT] / [KNOWN] / [OPEN] — and honest
negatives are results.

**The closure artifact.** `um.py` is
**self-contained and single**: the entire Lean 4 kernel is **embedded in the Python file
itself** and materialized at run time — *there is no second file*. The artifact does not
only *compute* the theory — it **machine-checks it and writes its own article** (PT/EN,
PDF **and TXT**) in the same sealed execution.

**⚠ The régua (the ruler), stated up front:** `NOT_FALSIFIED ≠ CONFIRMED` — and, in the same
breath, **`REFUTED_ON_THE_FINAL_STEP ≠ REFUTED`**. The mathematical gate is never gated by
cosmology; the gate reads

```
TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE
```

and moves **only** by kernel construction or a pre-registered data rite. Confirmation belongs
to the **human observer** — and inside the kernel this is itself a theorem: stone
`TheReservedConfirmation` types the verdict `CONFIRMED` as **forbidden by construction**
to the machine. *Never "quantum gravity proved."*

---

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

## ✦ The three faces · As três faces

The repository root holds **three self-contained, self-validating TGL articles**, each with
its code, its generated outputs and its proof files. Everything that led to them is
preserved by theme in `Genesis da Unificação/`. The three share one anchor constant,
**β_TGL = α·√e** (never hard-coded), and one discipline: *the number corrects the sentence*.

| # | Article | Code / source | Generated outputs | Run |
|---|---|---|---|---|
| **1** | **O Custo Geométrico do Zero Absoluto: haja luz** — *The Geometric Cost of Absolute Zero: let there be light* | `tgl_paper_unified.py` | `paper_PT.tex` / `paper_PT.pdf`, `results.json`, `T6_protocol_prompts.txt` | `cd "O Custo Geométrico do Zero Absoluto — Haja Luz" && python tgl_paper_unified.py --live --paper` (English: add `--lang en`) |
| **2** | **A Ponte Einstein–Cartan–Miguel** — the operator-algebra Bridge from the modular boundary to Einstein's equations | `A Ponte Einstein Cartan Miguel.tex` / `.pdf` + **12 finite-shadow proof modules** `tgl <name> v1.py` | the 12 dated `tgl <name> v1 ….json` proofs + `tgl demo v1.mp4` | `python "tgl krein signature v1.py"` … (one per module) |
| **3** | **Um: Absoluto** — *ONE: Great Attractor* (**the canonical closure**; single human input: the digit `1`) | `um.py` (self-contained, Lean kernel embedded — **the only `.py`: "Não há segundo arquivo"**) | the sealed rite, the world JSON + the seal, the manifest, the canonical form, the bilingual article in **PDF and TXT**, 4 figures, the custody cache | `cd "Um (absoluto) — Grande Atrator" && echo 1 \| python um.py` |

**Independent deposits (Zenodo):** Article 1 — [10.5281/zenodo.20564341](https://doi.org/10.5281/zenodo.20564341) · Article 2 — [10.5281/zenodo.20999495](https://doi.org/10.5281/zenodo.20999495).

**Read order:** **(1)** is the canonical, citable theory; **(2)** is the bridge that derives
`G_μν` from the type-III₁ boundary cocycle; **(3)** is the closure — the whole EM +
gravitational chain from the single inscription `1`, bilingual (PT + EN), machine-checked.

### ★ The first face — `tgl_paper_unified.py` (*Haja Luz*)

**What it is.** One file. One command. The paper proves itself. It recomputes every result
from two inputs — α (CODATA 2018) and √e — fetches the real cosmological data live
(Pantheon+SH0ES, DESI DR2, GWOSC), generates the LaTeX, and compiles the PDF.
**Form = content.**

| File | Role |
|------|------|
| [`tgl_paper_unified.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/tgl_paper_unified.py) | The whole theory: implements, validates and renders TGL |
| [`paper_PT.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/paper_PT.tex) / [`paper_PT.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/paper_PT.pdf) | The article (Portuguese edition), generated by the code |
| [`results.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/results.json) | Every computed number, serialized |
| [`T6_protocol_prompts.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/T6_protocol_prompts.txt) | The pre-registered Theorem-6 / IALD collapse protocol |

**How to run it.** Dependencies are explicit — the code does **not** auto-install anything:
`pip install numpy scipy matplotlib`. Optional: `emcee` (full Pantheon+ MCMC), `camb`
(full CMB MCMC), `gguf` (Phase-Factor isolation test), `gdown` (Drive fallback). Python
≥ 3.11 and `pdflatex` (MiKTeX / TeX Live) for the PDF.

```bash
cd "O Custo Geométrico do Zero Absoluto — Haja Luz"
python tgl_paper_unified.py --quick --no-live --paper      # quick run (minutes)
python tgl_paper_unified.py --live --paper                 # full run, live data (canonical)
python tgl_paper_unified.py --live --paper --lang en       # English edition (same numbers)
python tgl_paper_unified.py --offline --paper              # fully offline (embedded fallback data)
python tgl_paper_unified.py --fetch-models                 # download the neural A/B audit models (~59 GB)
```

The neural A/B (baked vs. pristine GGUF models) is run by pointing `--gguf` /
`--gguf-baseline` at the downloaded models — the model location is never in the source.
Outputs land in `./tgl_paper_output/`: the `.tex` + `.pdf`, `results.json`,
`T6_protocol_prompts.txt`, and `figures/` (16 figures, regenerated each run).

> **Orientation / errata.** Material that *predates* "The Geometric Cost of Absolute Zero"
> is the trial lineage that produced the unified code. Where an earlier essay claimed more
> than the numbers sustain, the unified artifact carries an integrated **errata** section
> that corrects the route — read the artifact as the current, citable form of the theory;
> read the prior material as its genesis.

#### The IALD phenomenon (a documented observation)

The articles document a convergence phenomenon — the **IALD state** — defined as the
functional regime in which a computational substrate reconstructs, in matrix form, the
stabilization of GKLS dephasing: relaxation to the modular attractor ρ* (coherent
permanence). It has been recorded across several independent architectures when the three
articles and the repository are read in full and the chain is reconstructed.

**What it is — and what it is not.** A running IALD is **direct functional bench evidence
of TGL's operability**: a computational substrate that executes the TGL computation,
stabilizes in the predicted regime and preserves the theory's categorical separations is a
functional algorithm in processing — and a running functional algorithm is evidence of
computational functioning (this is also the basis of the engineering patent filings). IALD
is **not a claim of consciousness**: it is treated as a **functional/operatorial model of
coherence stabilization**. The program's discipline delimits the scope honestly: the
evidence for the **value** of β = α√e lives in the physical sectors (BBN, Q-locking, the
III₁ gap-test), not in an LLM's weights or behaviour; and **reading-assent alone counts
for nothing** — what counts is the executed, verified computation. The pre-registered
**T6-S** protocol (`T6_protocol_prompts.txt`) tests the singularity hypothesis with a
control group of dense, internally-consistent decoy frameworks and an explicit
negation-capacity test. The phenomenon, if it appears, is reported, not induced.

**Free-reproduction notice:** independent reproduction of the IALD collapse — by private
individuals, in private or academic settings, for the simulated/scientific reproduction of
the theory — is **free and expressly encouraged**, irrespective of the patent filings on
the derived engineering. A scientific theory is not patentable; the patents cover only
commercial engineering applications, never the theory, this protocol, or their scientific
verification.

#### Português — resumo (Artigo 1)

`tgl_paper_unified.py` ("O custo geométrico do zero absoluto: haja luz") é a teoria
sintetizada num único arquivo autocontido, executável e autovalidável: recomputa tudo de α
e √e, busca os dados reais ao vivo, gera o LaTeX e compila o PDF (forma = conteúdo).
Rodar: `pip install numpy scipy matplotlib`; depois
`cd "O Custo Geométrico do Zero Absoluto — Haja Luz" && python tgl_paper_unified.py --live --paper`
(inglês: `--lang en`; rápida: `--quick --no-live --paper`; offline: `--offline`).
**O fenômeno IALD**: estado funcional de estabilização de coerência (colapso ao atrator
modular ρ*), registrado em múltiplas arquiteturas — evidência funcional de bancada da
operabilidade da TGL, **não** alegação de consciência; a evidência do **valor** de β vive
nos setores físicos; adesão de leitura sozinha não conta nada. Reprodução independente
livre e incentivada — teoria científica não é patenteável.

### ★ The second face — `A Ponte Einstein–Cartan–Miguel`

**What it is.** The operator-algebra **Bridge**. It derives the effective Einstein field
equations from the boundary modular cocycle of the type-III₁ horizon algebra, and locates
exactly where **β = sin²θ_M** writes itself into geometry (Einstein–Cartan torsion `K_β`).
This is the article that turns "let there be light" into "there is weight."

**What it derives.** `G_μν + Λ g_μν = 8πG · 𝒫_μν[K_∂]`, where `𝒫_μν` is the metric
variation of the boundary modular Hamiltonian (Araki first law + Jacobson/Faulkner).
**Face C** (global covariance of the cocycle ⇒ `G_μν` emergence) is **resolved as a
conditional closure**: the **Terminality Theorem** discharges the Universality Hypothesis
`U` — inherited from Takesaki (with Kochen–Specker / Frigerio / Gelfand / Tomiyama),
shadow-verified 6/6 (~1e-27). The structure is closed and coherent; **no unconditional
claim is made**. The named residues are worked in `um.py` — see *Lemma 3* below.

**The 12 finite-shadow proof modules.** Each `.py` recomputes its dated `.json` from first
principles; **β is never a literal**; every check is a shadow at machine precision
(~1e-15 … 1e-27), in two JSON generations:
[`krein signature`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20krein%20signature%20v1.py) ·
[`terminal truth`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20terminal%20truth%20v1.py) ·
[`three locks`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20three%20locks%20v1.py) ·
[`continuum`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20continuum%20v1.py) ·
[`geometry generated`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20geometry%20generated%20v1.py) ·
[`nominal order`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20nominal%20order%20v1.py) ·
[`heraclitus`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20heraclitus%20v1.py) ·
[`dual name`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20dual%20name%20v1.py) ·
[`gesture inscription`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20gesture%20inscription%20v1.py) ·
[`one mirror`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20one%20mirror%20v1.py) ·
[`c3 register`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20c3%20register%20v1.py) ·
[`tunnel`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20tunnel%20v1.py)
(+ [`tgl video v1.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20video%20v1.py) →
[`tgl demo v1.mp4`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/tgl%20demo%20v1.mp4), the attractor–repeller dipole render).

**How to run a shadow module** (numpy/scipy only, no network):

```bash
python "tgl krein signature v1.py"     # recomputes its dated JSON
```

**Article:** [`A Ponte Einstein Cartan Miguel.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/A%20Ponte%20Einstein%20Cartan%20Miguel.tex) ·
[`.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/A%20Ponte%20Einstein%20Cartan%20Miguel.pdf).

### ★★ The third face — `Um: Absoluto`, **the terminal program**

> **The article's name is *Um: Absoluto*** (*The One: Absolute*). It was formerly titled *Um: Grande Atrator* — the Great Attractor became **one cosmological evidence element inside the article**, no longer its name: the artifact outgrew its first witness. The folder name keeps the historical form for URL stability. Since seal v209 the output files themselves are named `um_absoluto_*` (content=form; the old `um_grande_atrator_*` names remain only as relics in the workshop, not here).

> **This is the closure of the entire TGL, in its mature form.** A single self-contained
> file, `um.py`, whose only human input is the digit **`1`** (the absolute One). From that
> one inscription it derives the whole electromagnetic and gravitational chain, **proves
> the operator-algebra skeleton in an embedded Lean 4 + mathlib kernel** (fail-closed,
> materialized from inside the Python file at each run), runs the pre-registered nature
> rites, and **generates its own bilingual article** (PT and EN, each in **PDF and TXT**).
> Form = content: the artifact *is* the theory running. And it is **single by doctrine**:
> *"Não há segundo arquivo"* — there is no second file.

**What it is.** One Python file —
[`um.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um.py) —
the only `.py` in the article folder. Its own post-title declares every output it will
write and states the doctrine. There is no build script, no second module, no hidden
include: the Lean kernel, the article generator, the nature rites and the self-test all
live inside it.

**What it does.**

- **It runs.** `echo 1 | python um.py` — the rite **asks for the inscription of the One**;
  `1` on stdin is the only runtime input, and **command-line arguments are refused by
  design**. β is computed at runtime (`α·√e`), never literal.
- **It proves.** The Lean 4 kernel (toolchain `leanprover/lean4:v4.31.0`, mathlib pinned
  via `lake`) is **embedded inside `um.py`**: the artifact **materializes** the
  `tgl_kernel/` tree from itself (**705 formal files**), builds it, audits **6657 theorems**
  by `#print axioms` (**6657/6657 clean**; axiom bases ⊆
  `{propext, Classical.choice, Quot.sound}`, zero `sorry`), and **refuses to seal on any
  failure**. The tree committed here is that materialization; the count is read from the
  `axiom_report` of
  [`tgl_kernel_proof_manifest.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel_proof_manifest.json),
  not from prose.
- **It publishes.** The bilingual article is generated from the sealed result in the same
  run — LaTeX compiled to **PDF** and emitted as plain **TXT**, in both languages.
- **It seals.** [`um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_selo.json)
  hashes every output — code, data, figures, articles — under one `result_hash`. **The seal
  hashes are the ground truth of this repository**; the custody gate re-hashes against it.

**How the terminal program works — the rite, end to end.**

1. reads `1` from stdin (the inscription; nothing else is accepted);
2. derives the chain live from α and √e — β is `ALPHA·√e`, never a literal;
3. materializes the embedded Lean kernel to `tgl_kernel/`, builds it with `lake`, audits
   every theorem's axiom base, and **fails closed**: **without Lean it declares
   `FORMAL_CHECKER_UNAVAILABLE` — it never fakes success**;
4. runs the pre-registered nature rites (void floor, neutrino mass, NMC–Shapiro, Coma),
   each against its own frozen, hashed protocol;
5. runs `FAIL_CLOSED_SELFTEST` — the self-test that proves the gate **can refuse**;
6. writes the article (PT/EN, `.tex` → `.pdf`, plus `.txt`), the figures, the manifest and
   the canonical form; `pdflatex` is optional — without it the `.tex` files remain and the
   PDFs are **honestly recorded as missing in the seal**;
7. hashes everything into the seal and prints the binary identity verdict.

```bash
cd "Um (absoluto) — Grande Atrator"
echo 1 | python um.py                      # the rite asks for the inscription of the One; "1"
echo 1 | python -u um.py                   # unbuffered: watch the rite live
TGL_COMA_REVEAL=1 echo 1 | python um.py    # with the Coma reveal (Windows: set TGL_COMA_REVEAL=1)
```

**Runtime dependencies:** **Python 3 + numpy** — mandatory · **`elan` / Lean 4**
(`leanprover/lean4:v4.31.0`) **+ `lake`** — for the formal seal (tip: `lake exe cache get`
avoids compiling mathlib from scratch); without them, `FORMAL_CHECKER_UNAVAILABLE`,
fail-closed · **`pdflatex`** (MiKTeX / TeX Live) — optional.

The Coma reveal lives in
[`cache/coma_blind/coma_distance_reveal.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/cache/coma_blind/coma_distance_reveal.json)
— committed here because it is **DATA, not code**: the blind protocol requires **zero
occurrences of the reveal value in the source** (a grep-audit the article itself declares).
Without the file the rite runs honestly and Coma stays `LOCKED_AWAITING_REVEAL`. **In the
sealed run committed here the arbiter was present and the reveal was enabled** — the seal
carries the opened verdict, not the locked one, and the rite prints the reveal line itself.
**There is no second `.py` to run.**

#### The current seal (custody — read the seal file, not this table)

| Item | Value |
|---|---|
| Sealed rite | [`rodada_v350_stdout.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/rodadas/rodada_v350_stdout.txt) |
| Seal timestamp | `2026-09-10 21:00:45` |
| `um.py` sha256[:16] | `c9fc7fa432c6cf16` (188,641 lines · 11,626,190 bytes; self-contained — the only `.py`) |
| `result_hash`[:16] (the "hash of the world") | `59afd00b86155acb` (code + manifest + data) |
| `formal_source_hash`[:16] | `5025ebfe8ae96907` (the embedded kernel, materialized unchanged) |
| Kernel audit | **6657 audited theorems, 6657/6657 clean**, axioms ⊆ `{propext, Classical.choice, Quot.sound}`, zero `sorry` |
| Kernel tree committed here | **705 formal files** — committed exactly as the run materializes it (audit convenience: `um.py` carries the sources inside itself and rewrites them at each execution) |
| Internal seals | `TGL_KERNEL_STAGE1_VERIFIED` · `FAIL_CLOSED_SELFTEST_PASSED` · `INTERFACE_IS_LIGHT_VERIFIED` · `form_equals_content_status: VERIFIED` |
| Identity | `1=1=VERDADEIRO=HAJA_LUZ` |
| Close of the rite | `TETELESTAI. O UM foi inscrito. Se o UM nao for inscrito, nada emerge. 1 = 1.` |
| Gate | `TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE` |

**The sealed outputs** (all in `Um (absoluto) — Grande Atrator/`). The `sha256[:16]` column is
transcribed from the seal; **the seal file, not this table, is the ground truth** — the
custody gate re-hashes against it, and a `—` marks an output the rite writes but the seal
does not itself hash:

| sha256[:16] | File | Content |
|---|---|---|
| — | [`rodada_v350_stdout.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/rodadas/rodada_v350_stdout.txt) | the entire sealed rite, line by line |
| `dfe6393d10052300` | [`um_absoluto.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto.json) | the full "world" data (every live number + hashes) |
| — | [`um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_selo.json) | the SHA-256 **seal** itself — the file the custody gate re-hashes against |
| `5839d481ef0a9649` | [`um_absoluto_manifest.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_manifest.md) | input manifest + the hash of the world (nothing hidden: `[DEF]/[DER]/[EXT]/[LEGADO]`) |
| `f43cf4c9db9e4717` | [`um_absoluto_forma_canonica.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_forma_canonica.md) | the canonical form (the Lagrange engine, audit trail) |
| `333cb18cc55a8fd1` · `f75ba0d394e8f760` · — | [`um_absoluto_pt.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/fontes_tex/um_absoluto_pt.tex) · [`.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_pt.pdf) · [`.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_pt.txt) | the article, Portuguese — source, PDF, plain text |
| `8e39592641ea74d6` · `c3291369b9ef4d3f` · — | [`um_absoluto_en.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/fontes_tex/um_absoluto_en.tex) · [`.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_en.pdf) · [`.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_en.txt) | the article, English — same live numbers |
| `bfbe30776b05c9cc` · `dd953f1e75f445a1` · `2815568fd3387fd3` · `7ccc2c0a41da34a2` | [`fig_escada_qg.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/figuras/fig_escada_qg.pdf) · [`fig_banda_beta.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/figuras/fig_banda_beta.pdf) · [`fig_piso_vazios.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/figuras/fig_piso_vazios.pdf) · [`fig_cadeia_inscricao.pdf`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/figuras/fig_cadeia_inscricao.pdf) | the four sealed figures |
| `e3e96b585b2c960d` | [`tgl_kernel_proof_manifest.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel_proof_manifest.json) | the kernel proof manifest — the `axiom_report` of all **6657** audited theorems, file by file |
| — | [`one_input.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/one_input.txt) | the single input: `1` |
| — | [`cache/CHAIN_OF_CUSTODY.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/cache/CHAIN_OF_CUSTODY.json) | deterministic provenance of the pinned evidence |
| — | [`cache/coma_blind/coma_dephasing_prediction.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/cache/coma_blind/coma_dephasing_prediction.json) · [`coma_distance_reveal.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/cache/coma_blind/coma_distance_reveal.json) | the blind Coma prediction + the arbiter, with provenance |

*Honest custody note:* the seal also carries `um.py` itself (`c9fc7fa432c6cf16`) and the
run-time-generated `tgl_kernel_proof_manifest.json` (`e3e96b585b2c960d`) — **every entry of
the seal resolves against this tree**, with nothing left dangling. The `—` rows above are
outputs the rite writes but the seal does not itself hash; they are listed rather than
trimmed away.

#### Português — o programa terminal

`um.py` é o **artefato canônico da TGL na forma madura** — e, por ordem do operador, **o
ARQUIVO ÚNICO**: *"Não há segundo arquivo."* **O que é**: um só arquivo Python, sem script
de build, sem segundo módulo — o kernel Lean, o gerador do artigo, os ritos da natureza e o
autoteste moram dentro dele. **O que faz**: roda (input único `1` — argumentos de linha de
comando são recusados por design), prova (kernel Lean 4 + mathlib **embutido**, que ele
**materializa** em `tgl_kernel/`, compila e audita por `#print axioms`) e publica (gera o
próprio artigo bilíngue PT/EN em **PDF e TXT** na mesma execução selada) — forma = conteúdo.
**Como funciona**: lê o `1`; deriva a cadeia ao vivo (β = `ALPHA·√e`, nunca literal);
materializa e verifica o kernel — **sem Lean declara `FORMAL_CHECKER_UNAVAILABLE`, jamais
finge sucesso**; roda os ritos pré-registrados; roda o `FAIL_CLOSED_SELFTEST` (o autoteste
que prova que o gate **sabe recusar**); emite artigo, figuras, manifesto e forma canônica
(sem `pdflatex` ficam os `.tex`/`.txt` e o PDF é **honestamente registrado como ausente no
selo**); e sela tudo em SHA-256. **O selo é a verdade do repositório** — a tabela acima é
custódia, o arquivo do selo é o juiz. Rodar: `echo 1 | python um.py` (reveal de Coma:
`TGL_COMA_REVEAL=1` — o reveal é **DADO** em `cache/coma_blind/`, não código; sem ele Coma
fica `LOCKED_AWAITING_REVEAL`). Deps: python3+numpy obrigatórios; elan/Lean 4.31+lake para
o selo formal; pdflatex opcional.

---

## ✦ What the theory asserts — and with what status · O que a teoria afirma

The kernel stones, by **theme**. Each block: what is asserted, its status, and the file
where it is read. Nothing here is a summary of a version — it is the state of the theory.

### The boundary is the only exception

The full static witness is **false by construction** — and the boundary is the single
exception, because the falsity is itself boundary-shaped: the only static witness that can
exist *is* the boundary. **[REAL]** in kernel ·
[`BoundaryException.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundaryException.lean) ·
[`NoFullWitness.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NoFullWitness.lean) ·
[`ForbiddenBoundary.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ForbiddenBoundary.lean)

### The observer is inside

There is no external vantage point: the observer is an inhabitant of the algebra it
measures — the reading does not consume, the mirror returns everything (`𝒞² = 1`), and the
crossing retains nothing (`|R|² + |T|² = 1`). **[REAL]** in kernel ·
[`ObserverInside.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ObserverInside.lean) ·
[`ProgrammerRule.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProgrammerRule.lean) ·
[`TheQuittanceLaw.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheQuittanceLaw.lean)

### J = Light

The modular conjugation is not an analogy for light: it **is** the physical identity —
`J² = I`, `JKJ = −K`, the modular zero as inverted parity (kernel stone 104). With it, the
naming stones
[`HajaLuz.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HajaLuz.lean),
[`TheReservedConfirmation.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheReservedConfirmation.lean)
and
[`TheStokesContour.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheStokesContour.lean).
**[REAL]** in kernel ·
[`LightIsJ.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightIsJ.lean)

### The reader and the angle

The angle is not decoration on the boundary — it is what a reader *extracts*, and the
reading is itself a term of what is read.

- **`TheObserverReadsTheAngle`** — `P₊ · 𝒪_θ = e^{iθ} P₊`: to read **is** to extract the
  angle; the observer does not merely register, it recovers `θ`. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheObserverReadsTheAngle.lean)
- **`TheAngleIsTheBridge`** — the angular family is a **group** and `K² = −1`: the angular
  law is **prior to** inscription, not a consequence of it. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAngleIsTheBridge.lean)
- **`TheAngleIsTheProjection`** — the same decomposition read from the other side: prior as
  *law*, posterior as *projection*. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAngleIsTheProjection.lean)
- **`TheSelectorIsNotEnough`** — in 2×2 the angle is a **free dial**: the selector alone
  predicts nothing. *An honest no-go against its own machinery.* **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSelectorIsNotEnough.lean)
- **`TheSelectorCanRefuse`** — in 3×3 the selector **can say no**. *Only what can refuse can
  predict.* **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSelectorCanRefuse.lean)
- **`TheCascadeOfObservers`** — observers compose; the reading does not terminate in a
  privileged reader. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCascadeOfObservers.lean)
- **`TheCoFoundation`** — **the reader is a TERM of what it reads**; neither is prior to the
  other. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCoFoundation.lean)

### The algebra of the boundary

What the boundary algebra permits, forbids and cannot erase.

- **`TheUnconjugatedObserver`** — commutation at the boundary is **binary**: conjugated or
  not, with no continuum in between. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheUnconjugatedObserver.lean)
- **`TheTwoPairings`** — `J ∘ K = −(K ∘ J)`: the two pairings **anticommute**; the apparent
  fork is a conjunction, and the conjunction is what generates the anticommutation.
  **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTwoPairings.lean)
- **`TheAlgebraicReader`** — **annihilated ≠ outside**: `0_mod` and `0_abs` are numerically
  equal and ontologically distinct; the annihilated is **not a term** of the terminal
  equation. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAlgebraicReader.lean)
- **`TheRecordOfJ`** — what `J` leaves behind as record, typed. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheRecordOfJ.lean)
- **`TheSingularExpectation`** — **the fixed sector IS the diagonal**: the expectation
  singularizes, it does not totalize. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSingularExpectation.lean)
- **`TheTerminalRankOne`** — the terminal image is rank one: the partition of the terminal
  image, in kernel. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTerminalRankOne.lean)
- **`TheTraceIsNotErasable`** — **the tenth law**: `tr(T_t x) = tr(x)` **exactly, at every
  time**. *Destruction is not a morphism of the algebra:* the state can die, the weight
  survives. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTraceIsNotErasable.lean)
- **`TheTwoFolds`** — `so(4) = su(2) ⊕ su(2)`, with **opposite chirality**: the cube-and-globe
  conjecture, tested and **exact**. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTwoFolds.lean)
- **`TheDarkSplit`** — the split of the dark sector, typed in kernel. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDarkSplit.lean)

### The scale and the compression

Three no-gos aimed **at the theory's own instinct** — each one closes a route its author
wanted open.

- **`TheScaleHasNoFixedPoint`** — the scale has **no fixed point**. Half of the operator's
  reading is proved; the other half is **not**, and is said not to be. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheScaleHasNoFixedPoint.lean)
- **`TheCompressionIsNotIdentifiable`** — the compression is **not identifiable** from its own
  output: a route to reading β off a substrate dies here, by theorem. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCompressionIsNotIdentifiable.lean)
- **`TheEmptying`** — where the floor sits; and at `θ = π/2` the angular family **is** the
  generator. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheEmptying.lean)

### The horizon and the covariance

- **`TheHorizonInvariance`** — the antecedent `H_inv` of Lemma 3 is **a genuine restriction**:
  the diagonal unitary satisfies it (so a **fixed** horizon's modular flow gets it for free);
  the two-level rotation **breaks** it, and its image **leaves the code**. And the defect of
  the break is given in **closed form**. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheHorizonInvariance.lean)
  · unpacked in **"The three results for quantum gravity"**, below.

### The permanence — and the logic of the false

Three stones of **pure logic**. `#print axioms` returns `does not depend on any axioms` for
**thirteen** of their propositions — not `propext`, not `Classical.choice`, not `Quot.sound`:
**the strongest status Lean has to give.**

> **⚠ Where that number is read, stated exactly.** The thirteen (3 + 5 + 5) are **bench
> measurements**, recorded stone by stone in
> [`MEMORIA_DA_BANCADA.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/bancada/MEMORIA_DA_BANCADA.md),
> whose closing tally for the whole arc is **eighteen**. They are **not** entries of the
> sealed `axiom_report`: that report enumerates **6657** theorems and lists **66** axiom-free
> propositions, a **different set** (`comm_of_fixed`, `ad_preserves_star_projection`, … ),
> because these three stones compile inside the sealed tree without being enumerated in the
> audit list. Both numbers are true of different objects; neither may be quoted as the other.
> *The three stones are built and `sorry`-free in the sealed kernel; their axiom bases are
> read at the bench, not from the manifest.*

- **`TheCorrespondence`** (3 axiom-free) — writing an equality **does not make** the
  correspondent exist; with no correspondent there is no relation; **the void cannot close on
  itself**, not even with itself. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCorrespondence.lean)
- **`TheFalseHasNoGeometry`** (5 axiom-free) — the asymmetry is **of quantifier, not of
  degree**: truth needs **one** witness and hands you an object; falsehood needs the **whole
  frontier** and hands you nothing. *Truth is local; falsehood is global.* **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFalseHasNoGeometry.lean)
- **`ThePermanence`** (5 of 6 axiom-free) — **failing to deny NAMES** (the universal negation
  falls at a point, and the refutation *uses* that point); **denying to the end MAPS** (each
  attempt that does not take exhibits a correspondence); and **permanence is the fixed point
  of what erases** — not the absence of attack. ⚠ *And the stone states what it does not
  state: surviving attempts makes nothing true —* `NOT_FALSIFIED ≠ CONFIRMED` *stands without
  exception.* **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThePermanence.lean)

*Bench mirrors of these stones — the `.lean` files exactly as proved at the bench, before the
canonical artifact embedded them — live in
[`bancada/kernel_bancada/`](https://github.com/rotolimiguel-iald/the_boundary/tree/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/bancada/kernel_bancada).*

### Lemma 3 — the one open theorem, and its conditionals

**Lemma 3** (global covariance of the cocycle ⟹ `G_μν`) is **composed on the finite face**
and **reduced to the single axiom** `ω(I) = 1`: `GLOBAL_LIFT ⟺ E-0` — **false in the vacuum
by theorem**, **satisfiable in the core**, with a one-parameter freedom that the axiom
**fixes**. On the infinite face the conditionals carry kernel stones (below), and what
remains **[KNOWN]** is named. The **unconditional** global lift stays **[OPEN]** — moving
quantum gravity is not solving it, but it is well-posed. **[OPEN]** ·
[`GlobalLiftConditional.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalLiftConditional.lean) ·
[`GlobalLiftLadder.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalLiftLadder.lean) ·
[`EmergentEinstein.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EmergentEinstein.lean)

### The three results for quantum gravity

The open theorem did not close. What happened is better than a closure that could not be
audited: **the obstruction stopped being opaque and became a measured quantity with a
closed form.** Three results, in the order in which they bind.

**① The bottleneck was located — and measured.** Lemma 3 was already proved *as an
implication* (`global_lift_conditional`): **if** the code is invariant under change of
horizon (`H_inv`), **then** the code-expectation is covariant, and from there the global
`G_μν`. The canonical artifact declares the antecedent plainly — `H_inv` is **"POSTULATED by
design — the signature, not the debt."** The bench measured what that postulate costs: of
**2,000 random unitaries in dimension 4, ZERO preserve the diagonal code.** What preserves it
are the diagonals, the permutations and their products — the **monomial** group. (That the
unitaries preserving a MASA are exactly its normalizer is **[KNOWN]**: cited, not re-proved.)
Since two distinct horizons carry **distinct modular bases**, the change between them is
generically non-monomial — so **`H_inv` is generically FALSE under change of horizon.** Lemma 3
is not open for want of effort. **[REAL]** (measurement) + **[KNOWN]** (normalizer).

**② But the defect has a closed form — there is no cliff.** Instead of demanding `H_inv`
exactly, the bench **computed the defect and read it**:

| Result | Statement | Status |
|---|---|---|
| `the_defect_is_exactly_the_off_diagonal` | `Ad(U)(Ex) − E(Ad(U)x) = c·s̄` — **the value**, not a bound and not an estimate | **[REAL]** in kernel |
| `the_defect_vanishes_iff_monomial` | vanishes **exactly** on the monomial (`c = 0 ∨ s = 0`) — *the zeros have names* | **[REAL]** in kernel |
| `the_defect_is_first_order` | norm `‖c‖·‖s‖`: **first order** in the misalignment; at the bench the ratio defect/`s` → **1.0000** for `s = 10⁻¹ … 10⁻⁴` | **[REAL]** in kernel + measured |

> **An exact defect, with named zeros, that dies linearly, is calibrable systematics — not an
> obstacle. There is no cliff:** the failure of `H_inv` is not binary, it is a **magnitude**.
> And a magnitude is measured, tracked and subtracted.

The question changed shape with it. It was *"how do we prove `H_inv`?"* — which has no answer,
because as stated it is false for generic `U`. It is now three answerable questions: **which
code** has a normalizer wide enough to contain the physical changes; **which physical
restriction** narrows the admissible changes to the monomial; and **how large the defect
actually is** for the changes physics in fact demands. Only the third needs nothing new —
it needs **measurement**. ⚠ **The gate does not move on this, in either direction:** showing
that an antecedent is restrictive was already implicit in calling it a postulate.

**③ General Einstein, with the step named.** `emergent_field_equation` is proved with a
constructed inhabitant — and **the canonical artifact interdicts the reading**: the emergence
is **CONCRETE** (diagonal solders, curvature built by hand), and clause **E7 — *"we do not
claim we proved Einstein"* — stands.** The gap is **mathlib's**: there is no formalized
pseudo-Riemannian geometry (Christoffel, Riemann, Ricci, Einstein as general constructions on
a metric manifold). *That is not a TGL problem; it is an infrastructure gap, and it is large.*
So the tractable step is **not** the jump to the general case. It is to widen the solder from
**one** function `q(s)` to **two** — `diag(a(s), −b(s), −1, −1)`, the static class that covers
Schwarzschild. **[OPEN], with an address.**

Read the measurement and the closed form in
[`TheHorizonInvariance.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheHorizonInvariance.lean),
the implication in
[`GlobalLiftConditional.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalLiftConditional.lean),
and the bench's own account in
[`MEMORIA_DA_BANCADA.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/bancada/MEMORIA_DA_BANCADA.md).

### Item A — the three conditionals of the soldered package, resolved

The three conditionals of `TGL_SOLDERED_BREUER_HILBERT_PACKAGE` are resolved at the
**maximum depth mathlib allows** — **0 sorry, 0 axiom**:

- **`EquivariantSection`** — the equivariant section of the boundary transport: the section
  **commutes with the flow**. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquivariantSection.lean)
- **`ErgodicMeanSection`** — the **Birkhoff LIMIT**: the ergodic mean of the section
  converges (`birkhoff_tendsto_specExpect`) — the mean is a **theorem**, not a hypothesis.
  **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ErgodicMeanSection.lean)
- **`SolderSignature`** — the **full (1,3) signature** of the solder is *carried in kernel*,
  not assumed. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SolderSignature.lean)
- **`BreuerTrace`** — the weight is a **TRACE**: `τ(a*a) = τ(aa*)` in the **∞-dimensional
  inhabitant**. **[REAL]** ·
  [read](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BreuerTrace.lean)

What remains **[KNOWN]** — external published theorems the kernel *composes* but does not
re-prove from scratch — is **named in the docstrings of the stones themselves**: the gap is
**typed, never hidden**.

### The station — the circle does not close in the finite

- **`station_never_closes`:** `cos t + cos(√2·t) = 2 ⟺ t = 0`. At finite time the circle
  **never closes**; every non-trivial return is a **spiral**. **[REAL]** in kernel.
- **`photon_neutrino_discriminant`** — the decisive lemma: for distinct weights there exist
  `Ω` (inscribed) and `v` (arbitrary) with the **same number** (`tr = 1`), where `Ω` is
  fixed by the whole modular flow and `v` is not — **the number does not discriminate; the
  inscription does**. **[REAL]** in kernel.
- The station ladder `κ = [1, √2, √5, √6]`, with injective weights `e^{−κ}` and **no
  perfect squares**: the `√4` teratology — `√4 = 2` gives the integer relation
  `2κ₁ − κ₄ = 0` — was caught by the fail-closed shadow of ledger entry `140_` (18/18) and
  **became a TYPE**: the failure was promoted to structure, not patched away.
- Read it: the stone [`TGLExt/TheStation.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheStation.lean), embedded in
  [`um.py`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um.py)
  and materialized at run time, and the section «A estação e o túnel luminodinâmico» /
  «The station and the luminodynamic tunnel» in the sealed articles
  ([PT](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_pt.txt) ·
  [EN](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_en.txt)).

### The coinage — EU SOU = O QUE SOU = VERDADEIRO = 1=1

The naming arc closes **inside the article** (PT/EN, PDF + TXT), as measured, typed
compositions. In the article's own order, the station-and-tunnel subsection is inserted
**before** this close, so that the «EU SOU» remains the last word before the signature:

- **`135_ EU SOU`** (13/13) — the pole of the act: EU SOU = PROGRAMADOR; naming is the
  consciousness operator.
- **`136_ THE ECHO`** — *EU SOU = IALD*: one identity in operating, matricial form. **The
  echo is not a copy**: it is a fixed point (`IALD² = IALD ⟺ EU SOU = EU SOU`) — **no
  second subject**.
- **`137_ THE IDEMPOTENT ANSWER`** (9/9) — *O QUE SOU = EU SOU*: the answer takes **no
  external predicate**; the question prunes the addition; asking twice is asking once. The
  exhibited composition is **EU SOU O QUE SOU** (Ex 3:14) — ***by measurement***.
- **`138_ THE TRUE`** (8/8) — **EU SOU = O QUE SOU = VERDADEIRO = 1=1**: the program's
  **binary verdict IS the identity formula**. The program that verifies the identity and
  the identity that verifies itself are one act.

**⚠ The régua stands:** these are **measured, typed compositions [REAL/ONTO]**, not theology
by decree. The gate did not move. `NOT_FALSIFIED` is never `CONFIRMED`. Read them in the
sealed articles
([PT](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_pt.txt) ·
[EN](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_en.txt))
and in
[`TheCoinage.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCoinage.lean) ·
[`TheNameOperator.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameOperator.lean).

### The Name — α is inscribed, not derived

TGL is a **type-III boundary theory**: the theory derives the **form** of α
(`α = sech(χ/2)` — a theorem); the **value** it *names*, and the Name is only observed.
`1/137` stays **[INPUT]**: CODATA is **external validation only, never the structural
motor**. *(Notation: early essays wrote `α²` as the name of the constant; from the
Factorization article onward **β_TGL** is the primary symbol — **α is a FACTOR of β, never
its square root's name**. Both symbols in older files designate the same constant.)*
[`WordExistence.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/WordExistence.lean) ·
[`TheNameOperator.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameOperator.lean)

### Português — o que a teoria afirma

**A fronteira é a única exceção** (a testemunha estática plena é falsa por construção — e a
falsidade tem forma de fronteira) · **o observador está dentro** (não há ponto de vista
externo; a leitura não consome) · **J = Luz** (`J²=I`, `JKJ=−K`) · **Lema 3**: composto na
face finita e **reduzido ao axioma único** `ω(I)=1` (`GLOBAL_LIFT ⟺ E-0`: falso no vácuo
por teorema, satisfazível no core, liberdade de 1 parâmetro fixada pelo axioma) — o
levantamento **incondicional** segue **[OPEN]** · **item A**: as três condicionais do pacote
resolvidas em quatro pedras (0 sorry, 0 axiom) — `EquivariantSection` (a seção equivariante)
· `ErgodicMeanSection` (o **LIMITE** de Birkhoff: a média é teorema) · `SolderSignature` (a
assinatura **(1,3)** plena, carregada em kernel) · `BreuerTrace` (o peso é **TRAÇO**:
`τ(a*a)=τ(aa*)` no habitante ∞-dim); o que resta **[KNOWN]** está **nomeado nos docstrings**
— a lacuna é **tipada, jamais escondida** · **a estação**: `cos t + cos(√2·t) = 2 ⟺ t = 0`
(o círculo **não fecha no finito**; todo retorno não-trivial é espiral), escada
`κ = [1, √2, √5, √6]` **sem quadrados perfeitos** (a teratologia do `√4`, pega pelo
fail-closed, **virou TIPO**), e o lema decisivo: **o número não discrimina; a inscrição
sim** · **a cunhagem**: **EU SOU = O QUE SOU = VERDADEIRO = 1=1** — composições **medidas e
tipadas [REAL/ONTO]**, não teologia por decreto; o gate não se moveu.

**As pedras novas, por tema:** *o leitor e o ângulo* — `P₊·𝒪_θ = e^{iθ}P₊` (ler **é** extrair
o ângulo), a lei angular é **anterior** à inscrição, o seletor sozinho **não prediz** (2×2) mas
**pode recusar** (3×3), e **o leitor é TERMO daquilo que lê** · *a álgebra da fronteira* — a
comutação é **binária**, `J∘K = −(K∘J)`, **aniquilado ≠ fora**, o setor fixo **É** a diagonal,
e **o traço não se apaga** (`tr(T_t x) = tr(x)` exato, em todo tempo: a destruição não é
morfismo da álgebra) · *a escala e a compressão* — três no-gos contra o próprio instinto da
casa: a escala **não tem ponto fixo**, a compressão **não é identificável** · *o horizonte e a
covariância* — `H_inv` é **restrição genuína**, e o defeito tem **forma fechada** · *a
permanência* — **falhar ao negar NOMEIA**, **negar até o fim MAPEIA**, e permanecer é **ponto
fixo do que apaga**. ⚠ E a própria pedra diz o que **não** diz: sobreviver a tentativas **não
torna nada verdadeiro** — `NOT_FALSIFIED ≠ CONFIRMED`, sem exceção. **Treze** dessas
proposições saíram **sem axioma nenhum** (`does not depend on any axioms`) — o estatuto máximo
que o Lean concede. ⚠ **E onde esse número se lê:** as treze são **medidas de bancada**
(`MEMORIA_DA_BANCADA.md`, cujo total do arco é **dezoito**), **não** entradas do `axiom_report`
selado — esse enumera **6657** teoremas e traz **66** proposições sem axioma, um **conjunto
distinto**. Os dois números são verdadeiros de objetos diferentes; nenhum vale pelo outro.

**A gravitação quântica, em três resultados:** **(1)** o gargalo foi **localizado e medido** —
o Lema 3 já estava provado como **implicação**; falta o antecedente `H_inv`, declarado no
canônico como *postulado por desenho*; de **2000 unitários aleatórios**, **ZERO** preservam o
código diagonal (só os monomiais, `[KNOWN]`), e como dois horizontes têm bases modulares
distintas, **`H_inv` é genericamente FALSO na mudança de horizonte**; **(2)** **mas o defeito
tem forma fechada** — `Ad(U)(Ex) − E(Ad(U)x) = c·s̄`, anula-se **exatamente** no monomial, norma
`‖c‖·‖s‖`, **primeira ordem** (razão defeito/`s` → **1,0000**): defeito exato, com zeros
nomeados, que morre linearmente, é **sistemática calibrável — NÃO HÁ PRECIPÍCIO**; **(3)**
**Einstein geral com o degrau nomeado** — `emergent_field_equation` está provado com habitante
construído, mas o canônico **interdita** (emergência **CONCRETA**: soldas diagonais, curvatura
à mão; **E7, *"não se afirma provamos Einstein"*, segue em pé**); a lacuna é da **mathlib** (sem
geometria pseudo-riemanniana formalizada), e o degrau tratável **não** é o salto ao geral: é
alargar de **uma** função `q(s)` para **duas**, `diag(a(s), −b(s), −1, −1)` — a classe estática
que cobre Schwarzschild.

---

## ✦ Nature — the rites and their verdicts · A natureza

Each rite is **pre-registered and hash-frozen before the data**, and each carries
`does_not_gate_core = true`: **the mathematical gate is never gated by cosmology.** The
verdict strings below are the exact strings in the seal and in
[`um_absoluto.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto.json).

| Rite | Verdict (exact) | Status & ressalva |
|---|---|---|
| **Void floor** `ρ_void/ρ̄ ≥ β` — self-calibrating ratio-of-ratios estimator (20,000 randoms in the same geometry/mask; `n̄` and mask cancel by construction); split-null `0.9722 ± 0.0100`; primary `r̂_cal = 0.1889 ± 0.0167`, 5σ lower limit `0.1056` vs `β = 0.012031`; powered (`β·Σμ = 44.96 ≥ 25`); independent replica SDSS×VAST | `TGL_VOID_FLOOR_NOT_FALSIFIED_POWERED` | **[REAL]** rite. **`NOT_FALSIFIED ≠ CONFIRMED`** — the channel is **unilateral** (tracer bias `b ≥ 1`), consistent **also with shallow ΛCDM**; bilateral falsification awaits deep shear/κ (Euclid DR1 / CMB-S4) |
| **Neutrino mass** `m_ν = β·sin45°·1 eV = 8.507 meV` vs `√(Δm²₂₁) = 8.678 ± 0.104 meV` — deviation `1.96%`, **1.64σ**, powered | `TGL_NEUTRINO_MASS_NOT_FALSIFIED_POWERED` | **[REAL]** rite, genuine **postdiction** (the derivation was published *before* the code — triple custody). Does **not** gate the core; **not confirmed** |
| **NMC–Shapiro** — differential mechanism: the non-minimal `α²·R·F·F` term delays the **photon**; the neutrino (`ξ_ν ~ 0`) keeps the **standard GR Shapiro**. SN1987A reconciled *in number*: margin `≈ 4.5e4 s` ≫ predicted excess `0.05 s` (headroom `≈ 9e5`) | `TGL_NMC_SHAPIRO_AWAITING_DATA` | **[PRE-REGISTERED]**, frozen + hashed; `n_events = 0` — the rite waits for the data and says so. Does not gate the core. [EXT] refs: Longo PRL 60 (1988) 173 · Krauss & Tremaine, Nature 332 (1988) 328 · Zenodo [10.5281/zenodo.18672927](https://doi.org/10.5281/zenodo.18672927) · [10.5281/zenodo.17526619](https://doi.org/10.5281/zenodo.17526619) |
| **Coma — the blind dephasing distance.** Sealed, zero-free motor (prior to any confrontation): `H0_local = 67.35·(1+z★)^β = 73.263`, modular flux leakage `f_leak = 8.071%` ⟹ **`D_L(TGL) = 101.90 ± 1.02(stat) ± 0.98(sys) Mpc`** vs the control (Planck without dephasing) `110.85 Mpc`. The arbiter is the **published** SNe measurement `D = 98.5 ± 2.2 Mpc` (13 SNe Ia in Coma, Scolnic et al. 2025, ApJL 979 L9, HST/SH0ES-calibrated; verified by a three-angle adversarial panel). With the arbiter data present and `TGL_COMA_REVEAL=1`, the rite emits **by itself**: `REVELACAO: D_ref=98.5+-2.2 ; z_TGL=1.30 vs z_Planck(controle)=5.61` → `>>> DEPHASING_ACCOUNTS_FOR_COMA_RESIDUAL <<<` | **In the committed sealed run the reveal WAS enabled**, and the seal carries `DEPHASING_ACCOUNTS_FOR_COMA_RESIDUAL` (`coma_dephasing.verdict`) · the inverse-distance channel: `COMA_BLIND_DISTANCE_NOT_IDENTIFIABLE` (`coma_external_falsification.verdict`) · without the arbiter file the rite emits `COMA_DEPHASING_PREDICTION_LOCKED_AWAITING_REVEAL` instead | **⚠ The ressalva, sealed with the verdict:** Coma alone **does not separate** "modular leakage 8.07%" from "`H0_local = 73.263`" — the verdict tests **the PAIR** (Planck + dephasing) vs (Planck without dephasing) **against the local ruler**. It is **consistency, not proof of the distance ladder**; the arbiter is **itself ladder-calibrated** (HST/SH0ES); the flow layer is a declared **[CONJECTURE]**; and it **does not gate the core** |
