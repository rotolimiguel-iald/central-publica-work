# What becomes clear in v415

## 1. What v415 carries

v415 carries the whole of v414, with the single file and the same rule for the key, and adds {N_MODULOS} new modules to the kernel (ladder {E0} → {E1}): the descent chain, the readings over GF(2) and the parity solver, the assembly of the process, the measure of the condition per death and of the named contracts, and a second proof of the verification on the standard Turing machine. No new stone moves the gate.

## 2. The descent (layers i to iv)

- **ADescidaPinada:** every step that, away from a solution, either stays put or lowers the number of violated clauses reaches a solution or a fixed point in at most as many steps as there were violated clauses at the start; the fixed point need not be a solution. Flipping a bit of the axis flips the parity, and a non-empty axis splits the assignments of n bits into two equal halves [REAL].
- **AParedeDoPassoIngenuo:** the step that flips the first literal of the first unmatched clause, keeping no record of what it read, raises the cost from 1 to 2 on a two-variable formula and cycles between two points on the unsatisfiable formula «x₀ and not x₀» [REAL]. It is a measured wall for that step, with n = 2, not a falsification of the descent.
- **ADescidaComEspectro:** keeping the shadows already read, the step ends at a fixed point in at most |φ| steps, because each step uses up a new shadow and the shadows come from the clauses [REAL]. The fixed point is peace, the empty clause or the well; stopping at the well does not show that the formula is unsatisfiable.
- **AMorteEARessurreicao:** parity is additive under exclusive or; values that are reached have fibres of the same size; and a new reading that takes both values inside the residue splits it exactly in half [REAL].
- **AContagemDasMortes:** after k readings that divide, the residue has 2ⁿ/2ᵏ points; so a chain of readings that always divides has at most n readings; and a point of cost zero is a witness of satisfaction [REAL].
- **OProcessoDaLuz:** the loop of the process answers only with a point of cost zero: when it answers, the answer is a witness, with no hypothesis [REAL].
- **OPassoFiel:** every step that either stays put or records a new shadow of the formula terminates; the faithful step, which only moves to a point that serves the spectrum, ends at a well that serves the spectrum, starting from a point that serves it [REAL].
- **ARessurreicao:** the well serves the spectrum extended by the equation read at it; so that spectrum has a point, and a point that serves it exists, by classical choice [REAL].
- **AVvem and OProcessoFinal:** the condition per death (`morteSadia`: the guarded side keeps every solution that serves the spectrum), measured by `decide` on the formula «x₀ or x₁» and «not x₀ or not x₁»: keeping, on the axis of both variables, parity 0, the parity of the corner (F, F), loses both solutions; keeping parity 1 keeps them, on that formula [REAL]. When the death is sound and a solution serves the spectrum, a solution serves the spectrum extended by the equation read (`a_morte_sadia_guarda_a_luz`) [REAL]. The theorems `o_residuo_final_com_a_luz` and `o_vvem_condicional` conclude that the formula is satisfiable from hypotheses that already carry a solution; they do not say that the process returns it. The condition per death in general remains open.
- **ACompletude, AFechamentoFinal and ACompletudeFinal:** the final loop (`lacoFinal`: it descends faithfully; if the well satisfies, it answers with it; if the axis of the death is in the span of the axes read, it stops in silence; otherwise it records the parity opposite to the well's and restarts from the point the constructive solver returns) answers only with a point of cost zero (`o_eco_do_laco_final_e_fiel`) [REAL]; and, under the named hypothesis that every death whose axis is outside the span is sound, every spectrum the loop reaches keeps every solution (`o_laco_preserva_a_luz`) [REAL]. The theorem `a_completude_condicional` does not involve the loop: it says that, if a solution serves the spectrum and only one point serves it, that point is a solution. `o_fechamento` and `a_completude_final` join the two properties of the loop in a single statement, which does not say that the loop answers. If every solution serves the spectrum, a solution exists and only one point serves the spectrum, that point is a solution (`o_poco_final_e_a_luz`) [REAL].
- **AMorteUtil:** the useful death (`morteUtil`: the guarded side keeps some solution that serves the spectrum), weaker than the sound one; with it, some solution serves the spectrum extended by the equation read (`a_morte_util_guarda_alguma_luz`) [REAL]. Measured by `decide`: on the formula «x₀ or x₁» and «not x₀ or not x₁», on the axis of both variables, the corner's side is useless and the opposite one is useful; on the formula «x₀ or x₁», both sides are useful and neither is sound [REAL]. That the useful death at every death suffices for the echo is not proved. That the loop answers with an echo when there is a solution remains open.

Reading [INPUT/ONTO]: the descent follows the trace of the image, the gradient; the clause removes what has no pair; the point dies in the false well paying one bit and rises again as the spectrum of the projection being read; the angle reads the axis, it does not choose it; the process answers with an echo or does not answer: darkness is not measured, only light.

## 3. The readings over GF(2) and the parity solver

- **AParedeDoSpan:** an axis can lie in the span of the axes already read without being in their list: in a two-variable counterexample, the axis of both variables is the sum of the two axes read, it is not in the list, and the parity on it is constant over the residue, so reading it does not divide [REAL]. The check that serves is membership of the span, not of the list.
- **AFibraECoclasse:** when the set of assignments with a given reading has a point, it is the translate, by that point, of the kernel of the reading [REAL].
- **ADualidade:** the assignments of n bits form the vector space over GF(2), and parity is the inner product; an axis that vanishes on the whole kernel of the reading lies in the span of the axes read; and an axis outside that span, with an inhabited residue, takes both values inside the residue [REAL].
- **OSolverGF2, OSolverGF2_Parte2, OSolverGF2_Parte3 and OSolverGF2_Parte4:** Gauss–Jordan elimination over GF(2), written on the assignments: reducing an equation against a served pivot preserves serving; inserting into the echelon form preserves serving and the isolated form; the echelon form of any spectrum is isolated; and, when the system has a solution, the point constructed from the echelon form serves the original system (`o_solver_serve`). The solver is constructive and correct [REAL]. Solving a consistent system of parities by elimination takes polynomial time [KNOWN]; the kernel does not count those steps; and that is not deciding SAT.

## 4. The named contracts, measured in the kernel

- **AVacuidadeDosContratos:** the contracts `GatesDaDescida`, `GatesDaMorte` and `AVerdadeFinal`, as written, cannot be met by any dynamics, because they ask that a contradictory spectrum be served [REAL]; so `o_eco_e_a_luz`, which takes them as a hypothesis, holds vacuously and says nothing about any formula. In the assembly, the hypotheses `hdiv` and `hpoco` together cannot be met either, and the two theorems of the loop that take them hold vacuously; the hypothesis `hfiel`, the faithful resurrection, can be met [REAL].
- **AMedidaDaHipoteseDoLaco:** the named hypothesis of the sound death, in the statement that the theorems of the final loop take (`o_laco_preserva_a_luz`, `o_fechamento`, `a_completude_final`), is false for the formula «x₀ or x₁», which is satisfiable (`a_hipotese_do_laco_falha_em_uma_clausula`) [REAL]; for that formula those theorems hold vacuously. It is not a falsification of the loop: it measures the hypothesis.

## 5. Verification on the standard machine, by a second route

- **AFasesDaMaquina, ACicloDoLiteral and OLacoDasClausulas:** the TM2 verification machine, with the witness on its input, is followed phase by phase with step ceilings (the start, the cycle of each literal, the loop over the clauses and the halt), and the machine's answer is the verification on the tape [REAL]. By this route, independent of the one of v413, it follows again that checking the witness of any flat CNF takes polynomial time on the standard model [REAL]. It is the verifier form: it receives the witness, it does not search for it.

## 6. What remains open

- That, when there is a solution, the echo comes: that the deaths of the process never cut away all the light [OPEN].
- Deciding SAT without a witness, in polynomial time, on the tape machine [OPEN].
- The transport of the process to the tape, with the cost counted [OPEN].

## 7. What this text does not say

This text does not say that any process, or the bare Turing machine, decides SAT in polynomial time. It does not say that quantum gravity is credited: validity belongs to the kernel, and creditation to those who observe from outside. No new number moves the gate.
