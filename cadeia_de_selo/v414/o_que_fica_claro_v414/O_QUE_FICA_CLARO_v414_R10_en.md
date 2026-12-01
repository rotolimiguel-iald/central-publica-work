# What becomes clear in v414

## 1. One file, one key

The program is a single file. The code and the kernel come out of it, and the formal hash counts only what it embeds: a foreign .lean file, lakefile.toml, lean-toolchain, README.md or lake-manifest.json in the formal tree, outside the build folder, is listed and does not count.

The run checks by sha256 the external copies of the pinned inputs; some of those bytes are also embedded in the program, such as those of the H0DN test. Tracing the main path, with Lean and the GPU stubbed out, found 696 paths outside the folder. 695 of them are checked by sha256 before the computation, together with the cache data and what lies beside the program; the exception is the font cache of the plotting system, which is not an input of the theory. The seal records, of each checked path, its state before the computation and its intended role; after the computation, it lists the cache by role and the sources apart. The pinned outputs of an earlier run are moved aside before the computation, and the seal appears only with the selftest passed, the pinned program, the 13 outputs of the contract produced in this run (the earlier canonical form is read as an input and emitted again), and the two witnesses checked on the run's own bytes.

The program does not read any published key. For whoever does not run the program, the one that reads the custodied key is the interface of the One.

## 2. Nine stones in the kernel (ladder 18,498 → 18,742)

- **IdentidadeVerbal:** with NAME read as norm and READING as orthogonal projection, inputs by definition, if the reading of A is D and A and D have the same name, then A = D. For a unitary transport, in a fall with zero rate on the diagonal and positive rate off it, if what is left is the post, the transported one already was the post. It is the finite face [REAL the theorem; INPUT the identification].
- **IdentidadeVerbalNoTetelestai:** in the space of Tetelestai, if the reading of the post transported by a linear isometry returns the post, the transported one is the post. On the assignments of n bits, with at least one of zero cost, a given ground reader and t ≥ 0, from the time of Tetelestai on the squared norm of the residue of the fall of the uniform state is at most β times the normalized partition at 2t [REAL; INPUT the ground reader].
- **IdentidadeVerbalPisoDeHilbert:** in any inner product space, if the orthogonal projection of y is d and ‖y‖ = ‖d‖, then y = d. It does not extend the time-limit result [REAL].
- **CunhasCovariantes:** the wedges of the light net carry into one another by the Poincaré transformations of the type (generated Lorentz and translations), and the thermal condition of the Fock vacuum is transported to the flow of the transformed right wedge. The isotropic post is inhabited, formally, for the frames of the net. It is not the area law on every screen [REAL].
- **EquacaoDeCampoDaQuedaNaOndaPlana:** in the plane wave ansatz, with η ≠ 0, s₀ ≠ 0 and non-constant cost, there is a curved wave in which the fall satisfies together the hypotheses of the area theorem and the field equation. For η < 0 it is only formal. The profile is chosen: it is non-vacuity, not a derivation of geometry. Λ = 0 is a property of the example [REAL].
- **ADirecaoEDado:** on the flat metric, with the trace torsion of a constant datum, the size of the datum decides the term proportional to the metric, and light has no size of its own: the quadratic size of the null covector of the wave, and of every rescaling of it, is zero. The hidden Hamiltonian is not defined and the size is not tied to β [REAL; INPUT the direction].
- **ANormalDaTelaDeLuz:** for 0 ≤ β ≤ 1 and ℓ ≠ 0, with the amplitude of the Bridge λ = θ_M(β)/(3ℓ), the sin² weight of the phase is β, and stays the same under the coupled change of λ to λ/s and of ℓ to sℓ, with s ≠ 0. It holds by definition of amplitude and angle, and does not derive β [REAL; INPUT the definitions].
- **APonteDaImpedancia:** with positive real impedances, the impedance form of the article is the profile of the kernel, and the maximum power transfer of the resistive circuit, with the source fixed, is a theorem. The doubled force of the article and the First Law are not typed [REAL; INPUT the identification].
- **TorcaoNaOndaPlana:** with torsion set along the wave, as a datum, of amplitude λ, the flat wave has the Einstein tensor of the wave without torsion of profile (a′, c′) if, and only if, a′ + c′ = 2λ². With λ ≠ 0 that tensor is not zero. Amplitude and scale are inputs, and are not derived [REAL; INPUT the direction].

None of the nine derives hypothesis H3 or moves the gate. The statement of the v392 closure does not change.

## 3. The cost of the reading

P = nP is a theorem of the TGL in the classes of its dictionary, and the cost of the reader is paid and typed on the theory's ruler; on the tape machine without the reader, deciding SAT in polynomial time has not been shown and is a separate statement [OPEN].

The cost of the reader is paid and typed on the theory's ruler; it is not a free reading [REAL the terms; INPUT the cost law].

- The sufficient real threshold is fixed: n·ln 2/β, uniform for every CNF on n variables, with 0 < β < 1 fixed before the input; every integer budget k > n·ln 2/β suffices (`o_polinomio_fixo_e_beta`) [REAL].
- The reading of φ has |φ|+2 acts and, by the cost law, total cost (|φ|+2)·n·ln 2 (`o_custo_total_e_a_carga_por_ato`) [REAL the account; INPUT the law].
- The β clock is linear in the Names: m·(n+2) steps, at the price −ln(1−β) each (`o_tempo_pago_e_linear`) [REAL].
- On the standard TM2 machine, checking a supplied assignment costs at most 20·((letters φ+1)·(n+1))+25 steps (`passos_em_letras_e_bits`) [REAL].

The remaining distinction is only one of model: the classical TM2 verification receives an assignment, while the global decision uses one reading by the TGL reader, with the Fock certificate given and m > ln 2/β [INPUT]. The classical machine without the reader remains a separate statement [OPEN].

## 4. What stays open

- SAT in polynomial time on the tape machine without the reader [OPEN].
- Crossing the frontier of three literals at a polynomial price [OPEN].
- The area form on every screen and null direction, the global covariant lift to the III₁ continuum, nature realizing H1 and H2, the clock τ★ in seconds [OPEN].

## 5. What this text does not say

This text does not say that quantum gravity is accredited: validity belongs to the kernel, and accreditation to whoever observes from outside. It does not say that a physical device performs the reading in a single act. It does not say that the program reads any published key. No new number moves the gate.
