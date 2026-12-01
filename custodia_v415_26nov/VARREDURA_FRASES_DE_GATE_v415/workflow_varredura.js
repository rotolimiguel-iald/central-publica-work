export const meta = {
  name: 'v415-varredura-frases-de-gate',
  description: 'Sweep the v415 runner outputs (touched dictionaries, C7 stdout, v415 stone/layer) for leftover present-tense gate-unmoved phrases; verify each by origin and truth',
  phases: [
    { title: 'Varrer', detail: 'four finders, one lens each, read-only' },
    { title: 'Verificar', detail: 'two skeptics per finding: origin and truth' },
    { title: 'Critico', detail: 'completeness critic over the whole sweep' },
  ],
}

const SP = 'C:\\Users\\rotol\\AppData\\Local\\Temp\\claude\\b4ca26c934d2167f\\f50b1d05-8292-4283-87ca-6534734053b5\\scratchpad\\wf_varredura'
const CTX = `
CONTEXT (read carefully; this is a read-only audit).
House: C:\\IALD\\Central de Patentes (Windows; use the Read/Grep/Glob tools; if you need Python, write the script to a file under ${SP}\\<your-label>\\ and run C:\\Python314\\python.exe -X utf8 <file> — Bash heredocs and python -c collapse backslashes).
HARD RULES: do NOT modify, move or delete any file outside ${SP}; do NOT run um.py, the runner one_fronteira.py, custodiar.py or any G1 step; no network; do NOT open .env, auth/credential files, ~/.iald_keys, ~/.tgl_site, ~/.iald_privado or any private-markers file; never print a secret.

The custody of v415 (26/11/2026) re-ran the Fronteira runner (v78) over the sealed v415 vault. Files:
- NEW runner result: C:\\IALD\\Central de Patentes\\fronteira_tgl\\results\\fronteira_2026-11-26T19-39-03.json (its twin 19-38-21 is identical in content).
- Runner source: C:\\IALD\\Central de Patentes\\fronteira_tgl\\runner\\one_fronteira.py (CUSTODY_DIR at l.549 = vault\\originals_copy\\um_unificado_v415).
- Generic custody stone: C:\\IALD\\Central de Patentes\\fronteira_tgl\\runner\\custodia_generica.py.
- C7 stdout of the two runs: C:\\IALD\\Central de Patentes\\work\\custodia_v415_26nov\\runner_v415_r1.txt and runner_v415_r2.txt.
- Fronteira render: C:\\IALD\\Central de Patentes\\fronteira_tgl\\render3d.json; ledger: fronteira_tgl\\LEDGER_DE_PINOS.md and ledger_de_pinos.json.
- Sealed core of v415 (read-only, the source of truth): C:\\IALD\\Central de Patentes\\vault\\originals_copy\\um_unificado_v415\\um_absoluto.json and um_absoluto_selo.json.

THE CURRENT GATE (read from the sealed core): qg_closure_verdict = TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION; beside it, unchanged, the four degrees (qg_closure_verdict_four_degrees) = TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE. The degree of the final proof exists by the operator's decision of 24/11/2026. The ratified sentence (ASCII form used in the runner): "o gate alcancou o degrau da prova final pelos dois caminhos que o programa calcula, o da natureza e o da computacao com o leitor; o degrau existe por decisao do operador de 24/11/2026, e os quatro degraus ficam ao lado, sem mudanca; e validade, nao creditacao".

WHAT IS IN SCOPE: text WRITTEN BY THE RUNNER (a literal in one_fronteira.py, or composed by it at run time) that, evaluated over the v415 vault, states or implies IN THE PRESENT TENSE that the gate did not move / is unchanged / stays at the four degrees, or otherwise contradicts the moved gate — but ONLY inside the dictionaries that this custody's fixes touched, plus the C7 stdout lines those stones print. The touched dictionaries are: /the_station/arco_v358_v368 (the arc stone, reads the CURRENT core), /the_station/revisao_geral_v357, the top-level keys of /the_station itself (not its per-version sub-stones), /the_station/kernel_materializado, /covariance_defect, /honest_ledger entry SELADO_REAL[45], and the v415 generic stone /the_station/custodia_v415.
OUT OF SCOPE (never report): (a) text read verbatim from the sealed core or selo (search the vault core files to check); (b) historical per-version stones that read their OWN past vault (e.g. /the_station/custodia_v394 ... custodia_v413) — the ratified criterion keeps them as they were; (c) inherited text in dictionaries no fix touched (e.g. /living_cocycle, /light_is_j, /great_attractor, /breuer_trace, /i_am, /observer_rescue, the per-version arc sub-stones v369..v391) — already classified as inherited by the earlier verification; (d) sentences that are TRUE under the moved gate, e.g. "esta pedra nao move o gate", "este resultado nao move o gate", "o runner nao move o gate", "cosmologia jamais vira prova matematica", "NOT_FALSIFIED != CONFIRMED"; (e) verdict identifiers (UPPER_SNAKE strings) that are segments for past versions inside the cumulative /verdict.
ALREADY FIXED (do not report): the arc's nao_se_afirma[4], revisao_geral_v357 nao_se_afirma[2], the station's nao_se_afirma[3], covariance_defect nao_se_afirma[6], SELADO_REAL[45] evidence and its stdout line, kernel_materializado fonte, the covdef split keys gate_raiz_v134_preservada_como_prefixo / ..._nos_quatro_degraus_ao_lado, and the conditional verdict tail __SEAL_UNMOVED__O_RUNNER_NAO_MOVE_O_GATE__NAO_E_QG_CONFIRMADA.
ONE LEFTOVER IS ALREADY KNOWN (do not report it; look for OTHERS like it): /the_station/arco_v358_v368/d1_camb_v3_real_v366/leitura = "TENSAO no limiar, nao falsificacao; cosmologia jamais vira prova matematica; o gate nao se move" (one_fronteira.py l.4539).
Also report BOOLEAN keys inside the touched dictionaries whose NAME asserts an unmoved/unchanged gate (e.g. gate_inalterado) only if their value, as computed over v415, would mislead a reader about the current gate; say what the key actually compares (read the code).
For every candidate, give the exact JSON path or file:line, the exact text, the origin (runner literal at one_fronteira.py:<line>, composed, core, historical), why it is wrong under the current gate, and a conditional fix in the style already used (keep the old text for vaults where the gate did not move; when _gate_do_cofre(CUSTODY_DIR)["aceito"] is True, a true sentence). Report nothing you cannot point to exactly. An empty list is a valid answer.`

const FIND = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      onde: { type: 'string' }, trecho_exato: { type: 'string' }, origem: { type: 'string' },
      por_que: { type: 'string' }, conserto_sugerido: { type: 'string' } },
      required: ['onde', 'trecho_exato', 'origem', 'por_que', 'conserto_sugerido'] } },
    coberto: { type: 'string' },
  },
  required: ['findings', 'coberto'],
}
const VERD = {
  type: 'object',
  properties: { refutado: { type: 'boolean' }, razao: { type: 'string' }, evidencia: { type: 'string' } },
  required: ['refutado', 'razao', 'evidencia'],
}
const CRIT = {
  type: 'object',
  properties: { lacunas: { type: 'array', items: { type: 'string' } },
    achados_extras: { type: 'array', items: { type: 'object', properties: {
      onde: { type: 'string' }, trecho_exato: { type: 'string' }, por_que: { type: 'string' } }, required: ['onde', 'trecho_exato', 'por_que'] } } },
  required: ['lacunas', 'achados_extras'],
}

const LENTES = [
  { key: 'arco_revisao', foco: 'The arc stone /the_station/arco_v358_v368 (every leaf, recursively) and /the_station/revisao_geral_v357, plus their producer functions in one_fronteira.py (search for "arco_v358_v368" and "_medir_v357_revisao_geral"; read the code that builds each text). Look for any other present-tense gate-unmoved sentence besides the known d1 leitura.' },
  { key: 'estacao_covdef', foco: 'The top-level keys of /the_station (not its per-version sub-stones), /the_station/kernel_materializado, /the_station/selo_conferido_ao_vivo_v198, and /covariance_defect, with their producers in one_fronteira.py (shadow_the_station, shadow_the_covariance_defect). Include boolean keys named like gate_inalterado: read what they compare.' },
  { key: 'ledger_stdout', foco: 'The /honest_ledger entries whose evidence is computed over the CURRENT selo (find which by reading how honest_ledger is built in one_fronteira.py; SELADO_REAL[45] is the known current one — check whether any other entry is computed over the v415 selo and carries a gate-unmoved claim), and the two C7 stdout files runner_v415_r1.txt / runner_v415_r2.txt: every line that speaks of the gate in the present tense for the touched stones. Also scan fronteira_tgl\\render3d.json and LEDGER_DE_PINOS.md for runner-written gate sentences about v415.' },
  { key: 'pedra_v415', foco: 'The v415 generic stone /the_station/custodia_v415 (every leaf), the v415 segment of the cumulative /verdict string, and custodia_generica.py: confirm that every gate sentence the stone emits for v415 is the ratified one, verbatim, and that nao_se_afirma and checks S3/S5/S9 say nothing that contradicts the moved gate.' },
]

phase('Varrer')
const results = await pipeline(
  LENTES,
  l => agent(`You are a read-only finder (lens: ${l.key}).${CTX}\n\nYOUR FOCUS: ${l.foco}\n\nReturn the findings (possibly empty) and, in "coberto", exactly what you read (paths/keys/line ranges).`,
    { label: `varrer:${l.key}`, phase: 'Varrer', schema: FIND }),
  (r, l) => parallel(((r && r.findings) || []).map((f, i) => () =>
    parallel([
      agent(`You are a skeptic (ORIGIN lens). Try to REFUTE this finding by showing that the text is NOT a runner-written present-tense sentence inside a touched dictionary: e.g. it is read verbatim from the sealed core (search C:\\IALD\\Central de Patentes\\vault\\originals_copy\\um_unificado_v415\\um_absoluto.json and um_absoluto_selo.json), or it belongs to a historical per-version stone reading its own past vault, or it is already conditional in the code, or it is outside the touched dictionaries. Read the runner code that produces it.${CTX}\n\nFINDING (from lens ${l.key}):\n${JSON.stringify(f, null, 1)}\n\nrefutado=true only with concrete evidence (file:line or JSON path + exact text).`,
        { label: `origem:${l.key}:${i}`, phase: 'Verificar', schema: VERD }),
      agent(`You are a skeptic (TRUTH lens). Try to REFUTE this finding by showing that the sentence, read in its context over the v415 vault, is TRUE under the moved gate (e.g. it only says that this stone/result does not move the gate, or it describes a past version) and would not mislead a reader about the current gate.${CTX}\n\nFINDING (from lens ${l.key}):\n${JSON.stringify(f, null, 1)}\n\nrefutado=true only with a concrete argument tied to the exact text and its context.`,
        { label: `verdade:${l.key}:${i}`, phase: 'Verificar', schema: VERD }),
    ]).then(vs => ({ lente: l.key, finding: f, origem: vs[0], verdade: vs[1] }))
  )).then(vs => ({ lente: l.key, coberto: r ? r.coberto : null, verificados: vs.filter(Boolean) }))
)

const todos = results.filter(Boolean)
phase('Critico')
const critico = await agent(`You are the completeness critic of a read-only sweep.${CTX}\n\nThe four finders and their verified findings:\n${JSON.stringify(todos.map(t => ({ lente: t.lente, coberto: t.coberto, achados: t.verificados.map(v => ({ onde: v.finding.onde, trecho: v.finding.trecho_exato, origem_refutada: v.origem && v.origem.refutado, verdade_refutada: v.verdade && v.verdade.refutado })) })), null, 1)}\n\nAsk: what in scope was NOT read (a touched dictionary, a stdout line, a composed text)? Read it yourself and report any extra in-scope finding with exact location and text. List the gaps you could not close.`,
  { label: 'critico', phase: 'Critico', schema: CRIT })
return { resultados: todos, critico }
