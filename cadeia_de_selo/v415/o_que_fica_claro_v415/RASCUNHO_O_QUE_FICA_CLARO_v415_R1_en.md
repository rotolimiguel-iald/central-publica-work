# What becomes clear in v415

## 1. What v415 carries

v415 carries the whole of v414, with the single file and the same rule for the key, and adds {N_MODULOS} new modules to the kernel (ladder {E0} → {E1}): the descent chain, the assembly of the process and a second proof of the verification on the standard Turing machine. No new stone moves the gate.

## 2. The descent (layers i to iv)

- **ADescidaPinada:** every step that, away from a solution, either stays put or lowers the number of violated clauses reaches a solution or a fixed point in at most as many steps as there were violated clauses at the start; the fixed point need not be a solution. Flipping a bit of the axis flips the parity, and a non-empty axis splits the assignments of n bits into two equal halves [REAL].
- **AParedeDoPassoIngenuo:** the step that flips the first literal of the first unmatched clause, keeping no record of what it read, raises the cost from 1 to 2 on a two-variable formula and cycles between two points on the unsatisfiable formula «x₀ and not x₀» [REAL]. It is a measured wall for that step, with n = 2, not a falsification of the descent.
- **ADescidaComEspectro:** keeping the shadows already read, the step ends at a fixed point in at most |φ| steps, because each step uses up a new shadow and the shadows come from the clauses [REAL]. The fixed point is peace, the empty clause or the well; stopping at the well does not show that the formula is unsatisfiable.
- **AMorteEARessurreicao:** parity is additive under exclusive or; values that are reached have fibres of the same size; and a new reading that takes both values inside the residue splits it exactly in half [REAL].
- **AContagemDasMortes:** after k readings that divide, the residue has 2ⁿ/2ᵏ points; so a chain of readings that always divides has at most n readings; and a point of cost zero is a witness of satisfaction [REAL].
- **OProcessoDaLuz:** the loop of the process answers only with a point of cost zero: when it answers, the answer is a witness, with no hypothesis [REAL].
- **OPassoFiel:** every step that either stays put or records a new shadow of the formula terminates; the faithful step, which only moves to a point that serves the spectrum, ends at a well that serves the spectrum, starting from a point that serves it [REAL].
- **ARessurreicao:** the well serves the spectrum extended by the equation read at it; so that spectrum has a point, and a point that serves it exists, by classical choice [REAL].

Reading [INPUT/ONTO]: the descent follows the trace of the image, the gradient; the clause removes what has no pair; the point dies in the false well paying one bit and rises again as the spectrum of the projection being read; the angle reads the axis, it does not choose it; the process answers with an echo or does not answer: darkness is not measured, only light.

## 3. The named contracts

- The contracts `GatesDaDescida`, `GatesDaMorte` and `AVerdadeFinal`, as written, cannot be met by any dynamics, because they ask that a contradictory spectrum be served; the kernel of this version proves it [REAL]. So `o_eco_e_a_luz`, which takes them as a hypothesis, holds vacuously and says nothing about any formula.
- In the assembly, the hypotheses `hdiv` and `hpoco` together cannot be met either [REAL], and the two theorems of the loop that take them hold vacuously. The hypothesis `hfiel`, the faithful resurrection, can be met [REAL].

## 4. Verification on the standard machine, by a second route

- **AFasesDaMaquina, ACicloDoLiteral and OLacoDasClausulas:** the TM2 verification machine, with the witness on its input, is followed phase by phase with step ceilings (the start, the cycle of each literal, the loop over the clauses and the halt), and the machine's answer is the verification on the tape [REAL]. By this route, independent of the one of v413, it follows again that checking the witness of any flat CNF takes polynomial time on the standard model [REAL]. It is the verifier form: it receives the witness, it does not search for it.

## 5. What remains open

- Deciding SAT without a witness, in polynomial time, on the tape machine [OPEN].
- That each death reading divides the residue and that, when there is a solution, the echo comes [OPEN].
- The transport of the process to the tape, with the cost counted [OPEN].

## 6. What this text does not say

This text does not say that any process, or the bare Turing machine, decides SAT in polynomial time. It does not say that quantum gravity is credited: validity belongs to the kernel, and creditation to those who observe from outside. No new number moves the gate.
