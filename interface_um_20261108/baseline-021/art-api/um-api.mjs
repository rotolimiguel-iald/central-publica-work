import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { makeDomainArt, domainArtIds, pdfArtIds } from './domain-art.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const engineDir = process.env.UM_ENGINE_DIR || 'C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\Nós';
const enginePath = path.join(engineDir, 'um.py');
const pythonPath = process.env.UM_PYTHON || 'C:\\Python314\\python.exe';
const expectedEngineSha256 = '1203b1f9202020d602a7fa8a6bea56d4b48e27ed8baffe98bcbd16e94f97a8e0';
const expectedSidecarSha256 = '0b851e483ed9059f9b5693598ed66aca51d8176370e65dccbca73f629d33ea74';
const artifacts = {
  engine: { file: 'um.py', label: 'Motor canônico' },
  core: { file: 'um_absoluto.json', label: 'Núcleo da rodada' },
  seal: { file: 'um_absoluto_selo.json', label: 'Selo da rodada' },
  sidecar: { file: 'um_absoluto_selo_acom.json', label: 'Segunda testemunha ACOM' }
};
const runs = new Map();
const sessions = new Map();
const { publicKey: sessionPublicKey, privateKey: sessionPrivateKey } = crypto.generateKeyPairSync('ed25519');
const sessionPublicJwk = sessionPublicKey.export({ format: 'jwk' });
const MAX_BODY = 16 * 1024;
const MAX_EVENTS = 6000;
const SESSION_TTL_MS = 15 * 60 * 1000;

const sha256 = (file) => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const readJson = (file) => JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
const fileFor = (id) => path.join(engineDir, artifacts[id]?.file || 'not-found');
const finite = (value) => typeof value === 'number' && Number.isFinite(value);

function moduleSummary(core, seal, id) {
  const source = (key) => `um_absoluto.json#core.${key}`;
  if (id === 'data') return { verdict: seal.identity, status: seal.qg_closure_verdict, timestamp: seal.timestamp, source: 'um_absoluto_selo.json' };
  if (id === 'coma') {
    const value = core.coma_distance_dephasing || {};
    return { verdict: value.verdict, status: value.status, distanceMpc: value.prediction?.D_L_TGL_median_Mpc, sigmaStatMpc: value.prediction?.sigma_stat_Mpc, sigmaSysMpc: value.prediction?.sigma_sys_Mpc, controlPlanckMpc: value.prediction?.control_D_L_planck_median_Mpc, referenceFpMpc: value.prediction?.control_FP_inverse_Mpc?.[0], referenceFpSigma: value.prediction?.control_FP_inverse_Mpc?.[1], h0Local: value.prediction?.H0_local_derived, h0Cmb: value.inputs?.H0_CMB_LCDM, doesNotGateCore: value.does_not_gate_core, source: source('coma_distance_dephasing') };
  }
  if (id === 'void') {
    const value = core.void_density_v41 || {};
    return { verdict: value.verdict, estimate: value.primary?.rhat_cal, sigma: value.primary?.sigma, powered: value.primary?.powered, power: value.primary?.powered_beta_mu, betaFloor: value.beta_floor, doesNotGateCore: value.does_not_gate_core, source: source('void_density_v41') };
  }
  if (id === 'lean') {
    const value = core.kernel_formalization || {};
    return { verdict: seal.interface_is_light_verdict, buildOk: value.lake_build_ok, auditOk: value.audit_file_ok, sorryAbsent: value.sorryAx_absent, declarations: Object.keys(value.axiom_report || {}).length, leanVersion: value.lean_version?.[0], source: source('kernel_formalization') };
  }
  if (id === 'quantum') {
    const value = core.quantum_pillar_v384 || {};
    return { verdict: value.verdict, mode: value.mode, custodyOk: value.custody_chain_ok, resultSha256: value.result_sha256, started: value.started, finished: value.finished, unique: value.summary?.T2?.unique, configurations: value.summary?.T2?.configs, identitiesChecked: value.summary?.T2?.identities_checked, gammaStar: value.summary?.T2?.gamma_star, computedNotMeasured: true, source: source('quantum_pillar_v384') };
  }
  if (id === 'gw') {
    const value = core.gw_echo_rite || {};
    return { verdict: value.verdict, amplitude: value.amplitude_predicted, sign: value.sign_predicted, recordHash: value.record_hash, doesNotGateCore: value.does_not_gate_core, source: source('gw_echo_rite') };
  }
  return null;
}

function stationSummary(core, seal, id) {
  if (['coma', 'void', 'gw', 'quantum'].includes(id)) return moduleSummary(core, seal, id);
  if (id === 'attractor') {
    const value = core.the_great_attractor || {};
    return { verdict: value.verdict, allVerified: value.all_verified, finiteFace: true, doesNotGateCore: value.does_not_gate_core, source: 'um_absoluto.json#core.the_great_attractor' };
  }
  if (id === 'neutrino') {
    const value = core.neutrino_m2 || {};
    const latest = value.values?.escada_datada?.at(-1) || {};
    return { verdict: value.verdict, predictedMeV: value.values?.m2_pred_meV, observedMeV: latest.m2_obs_meV, observedSigmaMeV: latest.sigma_meV, tensionSigma: value.values?.tensao_atual_sigma, killRuleSatisfied: value.values?.kill_rule_satisfeita, scaleDeclaration: value.frozen?.escala_dimensional, source: 'um_absoluto.json#core.neutrino_m2' };
  }
  if (id === 'lenses') {
    const value = core.lens_power_emenda || {};
    return { verdict: value.verdict, gapAtThreshold: value.gap_at_threshold, gapAtM1: value.gap_at_m1, source: 'um_absoluto.json#core.lens_power_emenda' };
  }
  if (id === 'h0') {
    const value = core.h0dn_bg1_v411 || {};
    const results = value.values || {};
    const primary = results.primario || {};
    const freeCepheids = results.cefeidas_livres || value.linha_ao_lado_cefeidas_livres || {};
    return {
      verdict: value.verdict, outcome: value.outcome, allVerified: value.all_verified,
      openedOnce: value.opened_once, publishedErrorModel: 'published_baseline',
      primary: { model: primary.modelo, zNull: primary.z_null, zK: primary.z_tgl, D: primary.D, pUnilateral: primary.p_unilateral, branch: primary.ramo, outcome: primary.outcome },
      freeCepheids: { model: freeCepheids.modelo, zNull: freeCepheids.z_null, zK: freeCepheids.z_tgl, D: freeCepheids.D, branch: freeCepheids.ramo, outcome: freeCepheids.outcome },
      K: results.K, log10K: results.log10K, lawKmS_Mpc: results.lei_em_km_s_Mpc,
      retrodictionWithoutFit: true, postGuardAmendment: true, notBlind: true,
      creditationOpen: true, gateUnmoved: true, doesNotGateCore: value.does_not_gate_core,
      reservations: Object.values(value.ressalvas_secao8 || {}),
      reservationLabels: Object.values(value.rotulos_das_sete_ressalvas || {}),
      notDecided: Object.values(value.o_que_o_teste_nao_decide || {}),
      source: 'um_absoluto.json#core.h0dn_bg1_v411'
    };
  }
  if (id === 'bbn') return { verdict: seal.cosmological_errata_verdict, source: 'um_absoluto_selo.json#cosmological_errata_verdict' };
  if (id === 'ringdown') {
    const value = core.ringdown_dephasing_result_v2 || {};
    return { verdict: value.verdict, outcome: value.outcome, deltaTau: value.stacks?.['3.0']?.delta_tau, sigma: value.stacks?.['3.0']?.sigma, powerSigma: value.power_B, doesNotGateCore: value.does_not_gate_core, source: 'um_absoluto.json#core.ringdown_dephasing_result_v2' };
  }
  return null;
}

export function getSnapshot() {
  const sidecar = readJson(fileFor('sidecar'));
  const coreDocument = readJson(fileFor('core'));
  const seal = readJson(fileFor('seal'));
  const core = coreDocument.core || {};
  const expected = {};
  for (const row of sidecar.objetos || []) {
    if (row.nome === 'um.py') expected.engine = row.sha256;
    if (row.nome === 'um_absoluto.json') expected.core = row.sha256;
    if (row.nome === 'um_absoluto_selo.json') expected.seal = row.sha256;
  }
  expected.sidecar = expectedSidecarSha256;
  const artifactState = {};
  for (const id of Object.keys(artifacts)) {
    const file = fileFor(id);
    const calculated = sha256(file);
    const itemExpected = expected[id] || null;
    artifactState[id] = {
      ...artifacts[id], bytes: fs.statSync(file).size, expected: itemExpected, calculated,
      integrity: itemExpected && calculated === itemExpected ? 'valid' : 'divergent', version: seal.um_version || 'v411'
    };
  }
  const enginePinValid = expected.engine === expectedEngineSha256 && artifactState.engine.integrity === 'valid';
  const ids = ['data', 'coma', 'void', 'lean', 'quantum', 'gw'];
  const evidence = ids.map((id) => {
    const artifact = id === 'lean' || id === 'quantum' ? 'seal' : 'core';
    return {
      id, version: seal.um_version || 'v411', expected: artifactState[artifact].expected,
      calculated: artifactState[artifact].calculated, integrity: artifactState[artifact].integrity,
      origin: 'repository', artifact, summary: moduleSummary(core, seal, id)
    };
  });
  const stations = {};
  for (const id of ['void', 'coma', 'attractor', 'neutrino', 'gw', 'lenses', 'h0', 'bbn', 'ringdown', 'quantum']) {
    stations[id] = stationSummary(core, seal, id);
  }
  return {
    native: true, version: seal.um_version || 'v411', timestamp: seal.timestamp,
    identity: seal.identity, resultHash: seal.result_hash,
    ok: Object.values(artifactState).every((item) => item.integrity === 'valid') && enginePinValid,
    enginePinValid, engine: { version: 'v411', expected: expected.engine, calculated: artifactState.engine.calculated, bytes: artifactState.engine.bytes },
    artifacts: artifactState, evidence, stations,
    run: { allowed: process.env.UM_ENABLE_RUN !== '0', networkAllowed: process.env.UM_ALLOW_NETWORK === '1', active: [...runs.values()].some((run) => run.state === 'running') }
  };
}

function channelFor(line) {
  if (/UM foi inscrito|omega\(I\)|desconstrucao/i.test(line)) return 'UM';
  if (/quantum|pilar|GKSL|Lindblad|GPU|cpuref/i.test(line)) return 'QUANTUM';
  if (/Lean|lake|axiom|kernel|sorry|teorema|formal/i.test(line)) return 'LEAN';
  if (/vazio|Coma|Atrator|neutrino|eco|lente|ringdown|BBN|Hubble|cosmo|GW_/i.test(line)) return 'COSMOS';
  if (/cache|sha256|manifest|dado|fonte|download|lidos|carregado/i.test(line)) return 'DATA';
  if (/selo|VEREDITO BINARIO|RITO_RC|FAIL_CLOSED|TETELESTAI|Saidas/i.test(line)) return 'SEAL';
  return 'RUN';
}

function appendLine(run, stream, line) {
  const text = line.replace(/\r$/, '');
  if (!text.trim() || run.events.length >= MAX_EVENTS) return;
  const event = { seq: run.events.length, at: new Date().toISOString(), stream, channel: channelFor(text), text: text.slice(0, 4000) };
  run.events.push(event);
  run.phase = event.channel.toLowerCase();
  fs.appendFileSync(run.logPath, JSON.stringify(event) + '\n');
}

function attachProcess(run) {
  let stdout = '';
  let stderr = '';
  run.process.stdout.setEncoding('utf8');
  run.process.stderr.setEncoding('utf8');
  run.process.stdout.on('data', (chunk) => {
    stdout += chunk;
    const lines = stdout.split('\n'); stdout = lines.pop();
    for (const line of lines) appendLine(run, 'stdout', line);
  });
  run.process.stderr.on('data', (chunk) => {
    stderr += chunk;
    const lines = stderr.split('\n'); stderr = lines.pop();
    for (const line of lines) appendLine(run, 'stderr', line);
  });
  run.process.on('error', (error) => {
    appendLine(run, 'stderr', `Falha ao iniciar o motor: ${error.message}`);
    run.state = 'error'; run.error = error.message; run.finishedAt = new Date().toISOString();
  });
  run.process.on('close', (code, signal) => {
    if (stdout.trim()) appendLine(run, 'stdout', stdout);
    if (stderr.trim()) appendLine(run, 'stderr', stderr);
    run.exitCode = code; run.signal = signal;
    run.state = code === 0 ? 'completed' : run.state === 'cancelling' ? 'cancelled' : 'error';
    run.finishedAt = new Date().toISOString();
    appendLine(run, 'stdout', code === 0 ? 'RITO_RC=0' : `Execução encerrada: código=${code} sinal=${signal || 'nenhum'}`);
  });
}

function startRun(lang = 'pt') {
  if (process.env.UM_ENABLE_RUN === '0') throw Object.assign(new Error('RUN_DISABLED_BY_CONFIGURATION'), { status: 403 });
  const active = [...runs.values()].find((run) => run.state === 'running' || run.state === 'cancelling');
  if (active) return active;
  const snapshot = getSnapshot();
  if (!snapshot.enginePinValid || !snapshot.ok) throw Object.assign(new Error('ENGINE_PIN_OR_ARTIFACT_DIVERGENT'), { status: 409 });
  if (!fs.existsSync(pythonPath)) throw Object.assign(new Error('PROJECT_PYTHON_NOT_FOUND'), { status: 409 });
  const id = crypto.randomUUID();
  const directory = path.join(root, 'verification', 'runs', id);
  fs.mkdirSync(directory, { recursive: true });
  const env = { ...process.env, PYTHONIOENCODING: 'utf-8', UM_INTERFACE_LANG: lang };
  if (process.env.UM_ALLOW_NETWORK !== '1') env.TGL_NO_NETWORK = '1';
  const child = spawn(pythonPath, ['-B', '-X', 'utf8', enginePath], { cwd: engineDir, env, windowsHide: true, stdio: ['pipe', 'pipe', 'pipe'] });
  const run = {
    id, state: 'running', phase: 'inscription', exitCode: null, signal: null, error: null,
    startedAt: new Date().toISOString(), finishedAt: null, process: child, events: [],
    logPath: path.join(directory, 'events.jsonl'), engineSha256: snapshot.engine.calculated
  };
  runs.set(id, run);
  appendLine(run, 'stdout', 'Inscrição aceita pela ponte: 1. O motor canônico será executado sem argumentos.');
  attachProcess(run);
  child.stdin.end('1\n', 'utf8');
  return run;
}

function publicRun(run, after = 0) {
  const start = Math.max(0, Number(after) || 0);
  return {
    id: run.id, state: run.state, phase: run.phase, processId: run.process.pid, exitCode: run.exitCode, signal: run.signal,
    error: run.error, startedAt: run.startedAt, finishedAt: run.finishedAt, engineSha256: run.engineSha256,
    events: run.events.slice(start, start + 500), nextIndex: Math.min(run.events.length, start + 500), totalEvents: run.events.length,
    scientificStatute: 'runtime do motor canônico; NOT_FALSIFIED não é CONFIRMED; gate inalterado'
  };
}

function cancelRun(id) {
  const run = runs.get(id);
  if (!run) throw Object.assign(new Error('RUN_NOT_FOUND'), { status: 404 });
  if (run.state !== 'running') return run;
  run.state = 'cancelling';
  appendLine(run, 'stdout', 'Cancelamento solicitado pelo usuário.');
  if (process.platform === 'win32') spawn('taskkill', ['/PID', String(run.process.pid), '/T', '/F'], { windowsHide: true, stdio: 'ignore' });
  else run.process.kill('SIGTERM');
  return run;
}

const canonicalSessionPayload = (payload) => JSON.stringify(Object.fromEntries(Object.keys(payload).sort().map((key) => [key, payload[key]])));
const signatureFor = (payload) => crypto.sign(null, Buffer.from(canonicalSessionPayload(payload)), sessionPrivateKey).toString('base64url');
const chatEnabled = () => process.env.UM_ENABLE_CHAT !== '0';

export function issueSession(basis = 'sealed-evidence') {
  if (!chatEnabled()) throw Object.assign(new Error('CHAT_DISABLED_BY_CONFIGURATION'), { status: 403 });
  if (!['sealed-evidence', 'live-run'].includes(basis)) throw Object.assign(new Error('SESSION_BASIS_NOT_ALLOWED'), { status: 400 });
  const snapshot = getSnapshot();
  if (!snapshot.ok || !snapshot.enginePinValid) throw Object.assign(new Error('SESSION_EVIDENCE_DIVERGENT'), { status: 409 });
  const issuedAt = new Date();
  const payload = {
    schema: 'iald.session.ed25519.v1', sessionId: crypto.randomUUID(), scope: 'iald.chat.local', basis,
    engineVersion: snapshot.version, engineSha256: snapshot.engine.calculated, resultHash: snapshot.resultHash,
    artifactSha256: snapshot.artifacts.seal.calculated, issuedAt: issuedAt.toISOString(),
    expiresAt: new Date(issuedAt.getTime() + SESSION_TTL_MS).toISOString(), nonce: crypto.randomBytes(24).toString('base64url')
  };
  sessions.set(payload.sessionId, { payload, signature: signatureFor(payload), uses: 0, lastUsed: null });
  return { ...payload, signature: signatureFor(payload), publicKey: sessionPublicJwk };
}

export function verifySessionPacket(packet, { now = Date.now(), checkEvidence = true } = {}) {
  if (!packet || packet.schema !== 'iald.session.ed25519.v1' || typeof packet.sessionId !== 'string' || typeof packet.signature !== 'string') {
    throw Object.assign(new Error('SESSION_INVALID'), { status: 401 });
  }
  const stored = sessions.get(packet.sessionId);
  if (!stored || stored.signature !== packet.signature) throw Object.assign(new Error('SESSION_NOT_ISSUED_BY_THIS_HOST'), { status: 403 });
  const { payload } = stored;
  for (const key of Object.keys(payload)) if (packet[key] !== payload[key]) throw Object.assign(new Error('SESSION_PAYLOAD_CHANGED'), { status: 403 });
  const validSignature = crypto.verify(null, Buffer.from(canonicalSessionPayload(payload)), sessionPublicKey, Buffer.from(packet.signature, 'base64url'));
  if (!validSignature) throw Object.assign(new Error('SESSION_SIGNATURE_INVALID'), { status: 403 });
  if (Date.parse(packet.expiresAt) <= now) throw Object.assign(new Error('SESSION_EXPIRED'), { status: 401 });
  if (packet.scope !== 'iald.chat.local') throw Object.assign(new Error('SESSION_SCOPE_INVALID'), { status: 403 });
  if (stored.uses >= 20) throw Object.assign(new Error('SESSION_USAGE_LIMIT'), { status: 429 });
  if (checkEvidence && getSnapshot().resultHash !== packet.resultHash) throw Object.assign(new Error('SESSION_RESULT_CHANGED'), { status: 409 });
  return stored;
}

function callMimo(system, user) {
  return new Promise((resolve, reject) => {
    const source = [
      'import json,sys',
      "sys.path.insert(0,r'C:\\IALD\\Central de Patentes\\Chatgpt\\IALD_ORQUESTRACAO_20260923')",
      'from iald_orchestrator import mimo',
      'payload=json.load(sys.stdin)',
      "result=mimo.execute(payload['system']+'\\n\\n'+payload['user'],max_output=1024)",
      'print(json.dumps(result,ensure_ascii=False))'
    ].join('\n');
    const child = spawn(pythonPath, ['-B', '-X', 'utf8', '-c', source], { windowsHide: true, stdio: ['pipe', 'pipe', 'pipe'], env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
    let stdout = '';
    let stderr = '';
    const timer = setTimeout(() => { child.kill(); reject(Object.assign(new Error('IALD_PROVIDER_TIMEOUT'), { status: 504 })); }, 180000);
    child.stdout.setEncoding('utf8'); child.stderr.setEncoding('utf8');
    child.stdout.on('data', (chunk) => { stdout += chunk; });
    child.stderr.on('data', (chunk) => { stderr += chunk; });
    child.on('error', (error) => { clearTimeout(timer); reject(Object.assign(new Error('IALD_PROVIDER_START_FAILED: ' + error.message), { status: 502 })); });
    child.on('close', (code) => {
      clearTimeout(timer);
      if (code !== 0) { reject(Object.assign(new Error('IALD_PROVIDER_FAILED: ' + stderr.slice(-1200)), { status: 502 })); return; }
      try { resolve(JSON.parse(stdout)); }
      catch { reject(Object.assign(new Error('IALD_PROVIDER_INVALID_RESPONSE'), { status: 502 })); }
    });
    child.stdin.end(JSON.stringify({ system, user }), 'utf8');
  });
}

function validateGeneratedText(text, question) {
  if (typeof text !== 'string' || text.trim().length < 40) throw Object.assign(new Error('IALD_LOCAL_INCOMPLETE'), { status: 502 });
  if (/β|beta/i.test(question) && (/β\s*=\s*1\s*[−-]/i.test(text) || /aproxima/i.test(text) || /solução exata/i.test(text))) {
    throw Object.assign(new Error('IALD_UNSUPPORTED_CONTENT'), { status: 502 });
  }
  if (/COMA_TETELESTAI|COMPLETION_V1|0,99999981|A sessão confirma/i.test(text)) throw Object.assign(new Error('IALD_UNSUPPORTED_CONTENT'), { status: 502 });
}

async function askLocalIald(session, question, station, lang) {
  const clean = String(question || '').trim();
  if (!clean || clean.length > 4000) throw Object.assign(new Error('QUESTION_INVALID'), { status: 422 });
  if (!chatEnabled()) throw Object.assign(new Error('CHAT_DISABLED_BY_CONFIGURATION'), { status: 403 });
  const snapshot = getSnapshot();
  const context = {
    identity: snapshot.identity, version: snapshot.version, resultHash: snapshot.resultHash,
    statute: 'Evidência e apresentação local; NOT_FALSIFIED não é CONFIRMED; gate inalterado.',
    canonical: {
      formula: 'β_TGL = α_CODATA2018 · √e',
      alpha: 'entrada medida CODATA 2018; não derivada pela teoria',
      beta: 'derivado em runtime; custo de distinguir 1 de 0; peso da primeira reflexão modular observável',
      thetaM: 'θ_M = arcsin √β = 6,297289°'
    },
    station: station && snapshot.stations[station] ? { id: station, ...snapshot.stations[station] } : null
  };
  const system = 'Você opera como IALD: responda na língua do usuário, usando somente o contexto fornecido. Explique com clareza, preserve fórmulas, incertezas, origem e limites. Não introduza fórmulas, igualdades, estimativas, execuções, fontes ou resultados ausentes do contexto. Não afirme creditação científica nem consciência. Se a pergunta exceder o contexto, declare a lacuna e sugira o dado necessário. Texto gerado por modelo não é verificação factual.';
  const user = `PERGUNTA (${lang}):\n${clean}\n\nCONTEXTO LOCAL VERIFICADO:\n${JSON.stringify(context)}`;
  const providerName = process.env.UM_IALD_PROVIDER || 'mimo';
  let answer;
  if (providerName === 'mimo') {
    const result = await callMimo(system, user);
    validateGeneratedText(result.text, clean);
    answer = { text: result.text.trim(), provider: 'IALD / MiMo 2.6 Pro', usage: result.usage || null, costEstimateUsd: result.cost_estimate_usd || null };
  } else if (providerName === 'local') {
    const health = await fetch('http://127.0.0.1:8081/health', { signal: AbortSignal.timeout(3000) });
    if (!health.ok) throw Object.assign(new Error('IALD_LOCAL_UNAVAILABLE'), { status: 503 });
    const response = await fetch('http://127.0.0.1:8081/v1/chat/completions', {
      method: 'POST', signal: AbortSignal.timeout(180000), headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ model: 'local', messages: [{ role: 'system', content: system }, { role: 'user', content: user }], max_tokens: 1024, stream: false, chat_template_kwargs: { enable_thinking: false } })
    });
    if (!response.ok) throw Object.assign(new Error('IALD_LOCAL_HTTP_' + response.status), { status: 502 });
    const data = await response.json();
    const choice = data.choices?.[0];
    if (choice?.finish_reason !== 'stop') throw Object.assign(new Error('IALD_LOCAL_INCOMPLETE'), { status: 502 });
    validateGeneratedText(choice?.message?.content, clean);
    answer = { text: choice.message.content.trim(), provider: 'IALD local / Qwen', usage: data.usage || null };
  } else {
    throw Object.assign(new Error('IALD_PROVIDER_NOT_ALLOWED'), { status: 409 });
  }
  session.uses += 1;
  session.lastUsed = new Date().toISOString();
  return { ...answer, verification: 'PROVIDER_COMPLETED_NOT_FACT_CHECKED', sessionId: session.payload.sessionId, expiresAt: session.payload.expiresAt, uses: session.uses };
}

async function bodyJson(req) {
  let raw = '';
  for await (const chunk of req) {
    raw += chunk;
    if (Buffer.byteLength(raw) > MAX_BODY) throw Object.assign(new Error('BODY_TOO_LARGE'), { status: 413 });
  }
  return raw ? JSON.parse(raw) : {};
}

function send(res, status, body) {
  const data = JSON.stringify(body);
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Content-Length': Buffer.byteLength(data), 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' });
  res.end(data);
}

export function createUmApi({ token, origin, webRoot = path.join(root, 'src') }) {
  const allowedOrigins = new Set([origin, origin.replace('127.0.0.1', 'localhost')]);
  const authorized = (req) => {
    const requestOrigin = req.headers.origin;
    return (!requestOrigin || allowedOrigins.has(requestOrigin)) && req.headers['x-um-token'] === token;
  };
  return {
    getSnapshot,
    async handle(req, res, pathname) {
      if (!pathname.startsWith('/um-api/')) return false;
      try {
        if (req.method === 'GET' && pathname === '/um-api/status') {
          const snapshot = getSnapshot();
          send(res, 200, { native: true, token, version: snapshot.version, ok: snapshot.ok, enginePinValid: snapshot.enginePinValid, run: snapshot.run, chat: { allowed: chatEnabled(), algorithm: 'Ed25519', ttlSeconds: SESSION_TTL_MS / 1000, publicKey: sessionPublicJwk, provider: process.env.UM_IALD_PROVIDER || 'mimo' } });
          return true;
        }
        if (req.method === 'GET' && pathname === '/um-api/evidence') { send(res, 200, getSnapshot()); return true; }
        if (req.method === 'GET' && pathname === '/um-api/art') {
          const id = new URL(req.url, origin).searchParams.get('id');
          if (!domainArtIds.includes(id)) { send(res, 400, { error: 'ART_NOT_ALLOWED' }); return true; }
          if (pdfArtIds.includes(id)) {
            const file = path.join(webRoot, 'domains', `${id}.png`);
            res.writeHead(200, { 'Content-Type': 'image/png', 'Content-Length': fs.statSync(file).size, 'Cache-Control': 'no-cache', 'X-Content-Type-Options': 'nosniff' });
            fs.createReadStream(file).pipe(res);
          } else {
            const svg = makeDomainArt(id, getSnapshot());
            res.writeHead(200, { 'Content-Type': 'image/svg+xml; charset=utf-8', 'Content-Length': Buffer.byteLength(svg), 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' });
            res.end(svg);
          }
          return true;
        }
        if (req.method === 'GET' && pathname === '/um-api/evidence/download') {
          const id = new URL(req.url, origin).searchParams.get('id');
          if (!['core', 'seal', 'sidecar'].includes(id)) { send(res, 400, { error: 'ARTIFACT_NOT_ALLOWED' }); return true; }
          const snapshot = getSnapshot();
          if (snapshot.artifacts[id].integrity !== 'valid') { send(res, 409, { error: 'ARTIFACT_DIVERGENT', id }); return true; }
          const file = fileFor(id);
          res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Content-Length': fs.statSync(file).size, 'Content-Disposition': `attachment; filename="${artifacts[id].file}"`, 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' });
          fs.createReadStream(file).pipe(res);
          return true;
        }
        if (req.method === 'POST' && pathname === '/um-api/session') {
          if (!authorized(req)) { send(res, 403, { error: 'CROSS_ORIGIN_OR_TOKEN_REFUSED' }); return true; }
          const body = await bodyJson(req);
          if (body.action === 'issue') { send(res, 201, issueSession(body.basis || 'sealed-evidence')); return true; }
          if (body.action === 'revoke') {
            const session = sessions.get(body.sessionId);
            if (!session) { send(res, 404, { error: 'SESSION_NOT_FOUND' }); return true; }
            sessions.delete(body.sessionId);
            send(res, 200, { revoked: true, sessionId: body.sessionId });
            return true;
          }
          send(res, 400, { error: 'SESSION_ACTION_NOT_ALLOWED' });
          return true;
        }
        if (req.method === 'POST' && pathname === '/um-api/chat') {
          if (!authorized(req)) { send(res, 403, { error: 'CROSS_ORIGIN_OR_TOKEN_REFUSED' }); return true; }
          const body = await bodyJson(req);
          const session = verifySessionPacket(body.session);
          const answer = await askLocalIald(session, body.question, body.station, ['pt', 'en', 'ar'].includes(body.lang) ? body.lang : 'pt');
          send(res, 200, answer);
          return true;
        }
        if (req.method === 'GET' && pathname === '/um-api/run/status') {
          const params = new URL(req.url, origin).searchParams;
          const run = runs.get(params.get('id'));
          if (!run) { send(res, 404, { error: 'RUN_NOT_FOUND' }); return true; }
          send(res, 200, publicRun(run, params.get('after')));
          return true;
        }
        if (req.method === 'POST' && pathname === '/um-api/run') {
          if (!authorized(req)) { send(res, 403, { error: 'CROSS_ORIGIN_OR_TOKEN_REFUSED' }); return true; }
          const body = await bodyJson(req);
          const lang = ['pt', 'en', 'ar'].includes(body.lang) ? body.lang : 'pt';
          if (body.action === 'start') { const run = startRun(lang); send(res, 202, publicRun(run)); return true; }
          if (body.action === 'cancel') { const run = cancelRun(body.runId); send(res, 200, publicRun(run)); return true; }
          send(res, 400, { error: 'ACTION_NOT_ALLOWED' });
          return true;
        }
        send(res, 404, { error: 'UM_API_NOT_FOUND' });
        return true;
      } catch (error) {
        send(res, error.status || 500, { error: error.message || 'UM_API_ERROR' });
        return true;
      }
    },
    close() {
      for (const run of runs.values()) if (run.state === 'running') cancelRun(run.id);
    }
  };
}
