// Testes da custodia sobre a ORDEM 008 (HEAD c8ad2b8): so pastas descartaveis do scratchpad; nao lanca o motor, nao toca servico.
// Processos: encerra so os PIDs que este teste criou.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn, execFileSync } from 'node:child_process';
import { pathToFileURL, fileURLToPath } from 'node:url';

const UI = 'C:/IALD/um_interface';
const mod = n => import(pathToFileURL(`${UI}/scripts/${n}`).href);
const { physicalRunPath, stageRunInputs } = await mod('run-isolation.mjs');
const { identityOf, verifyRunIdentity } = await mod('run-identity.mjs');
const { selectExecution } = await mod('capacity.mjs');
const { runtimeEnvironment, isolatedPythonFlags } = await mod('runtime-environment.mjs');
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const T = fs.realpathSync.native(fs.mkdtempSync(path.join(AQUI, 't008-')));
let ok = 0; const falhas = [];
const confere = (nome, cond, det = '') => { if (cond) ok++; else falhas.push(nome + (det ? ' :: ' + det : '')); };
const recusa = f => { try { f(); return null; } catch (e) { return e.message || String(e); } };
const espera = ms => new Promise(r => setTimeout(r, ms));
const vivo = p => { try { process.kill(p, 0); return true; } catch { return false; } };

// 1. caminhos protegidos, escritos de varios modos (so resolucao, nada se escreve)
for (const p of ['C:/IALD/Artigo/Haja_Luz', 'c:\\iald\\artigo\\haja_luz\\cache', 'C:\\IALD\\um_interface\\..\\Site\\x', 'C:/IALD/Artigo/the_boundary/novo',
  '\\\\?\\C:\\IALD\\Site\\tgl', '\\\\.\\C:\\IALD\\Site\\tgl', '\\\\localhost\\c$\\IALD\\Site\\tgl', '\\\\127.0.0.1\\c$\\IALD\\Site\\tgl', 'C:\\IALD\\Site.\\tgl']) {
  confere('caminho protegido recusado: ' + p, recusa(() => physicalRunPath('teste', p)));
}
const jp = path.join(T, 'juncao_site'); fs.symlinkSync('C:\\IALD\\Site', jp, 'junction');
confere('juncao para o Site recusada', recusa(() => physicalRunPath('teste', jp)));
confere('subpasta atras da juncao recusada', recusa(() => physicalRunPath('teste', path.join(jp, 'tgl'))));
fs.unlinkSync(jp);
confere('pasta comum aceita', !recusa(() => physicalRunPath('teste', path.join(T, 'saida'))));

// 2. copia fisica
const doador = path.join(T, 'doador'), pk = path.join(doador, 'packages'); fs.mkdirSync(path.join(pk, 'm'), { recursive: true });
fs.writeFileSync(path.join(pk, 'm', 'a.olean'), 'bytes');
let saida = path.join(T, 'r1'); fs.mkdirSync(saida);
await stageRunInputs(saida, { packages: pk }, new AbortController().signal);
const copia = path.join(saida, 'tgl_kernel', '.lake', 'packages', 'm', 'a.olean');
confere('copia igual', fs.readFileSync(copia, 'utf8') === 'bytes');
fs.writeFileSync(copia, 'mudou');
confere('escrever na copia nao muda o doador', fs.readFileSync(path.join(pk, 'm', 'a.olean'), 'utf8') === 'bytes');
fs.symlinkSync(path.join(pk, 'm'), path.join(pk, 'link'), 'junction');
saida = path.join(T, 'r2'); fs.mkdirSync(saida);
confere('doador com juncao recusado', await stageRunInputs(saida, { packages: pk }, new AbortController().signal).then(() => false, () => true));
fs.unlinkSync(path.join(pk, 'link'));

// 3. a limpeza (rm recursivo do Node) nao atravessa juncao, no Node do sistema e no embarcado
const apaga = 'require("fs").rmSync(process.argv[1], { recursive: true, force: true })';
for (const [rot, node] of [['sistema', process.execPath], ['embarcado', `${UI}/native/runtime/node.exe`]]) {
  const alvo = path.join(T, 'alvo_' + rot), rod = path.join(T, 'rodada_' + rot);
  fs.mkdirSync(alvo); fs.writeFileSync(path.join(alvo, 'precioso'), '1'); fs.mkdirSync(path.join(rod, 'sub'), { recursive: true });
  fs.symlinkSync(alvo, path.join(rod, 'sub', 'packages'), 'junction');
  execFileSync(node, ['-e', apaga, rod]);
  confere('limpeza nao atravessa juncao: ' + rot, fs.existsSync(path.join(alvo, 'precioso')) && !fs.existsSync(rod));
}

// 4. identidade contra o selo publicado
const E = `${UI}/native/engine`, selo = JSON.parse(fs.readFileSync(`${E}/um_absoluto_selo.json`, 'utf8')), nucleo = JSON.parse(fs.readFileSync(`${E}/um_absoluto.json`, 'utf8')).core;
const pub = identityOf(selo, nucleo, crypto.createHash('sha256').update(fs.readFileSync(`${E}/um.py`)).digest('hex'));
confere('identidade publicada completa', Object.values(pub).every(v => v !== undefined && v !== null), JSON.stringify(pub));
confere('o publicado bate consigo', !recusa(() => verifyRunIdentity(E, pub)));
for (const [c, v] of Object.entries(pub)) {
  const mau = typeof v === 'number' ? v + 1 : c.startsWith('sha') || c === 'result_hash' ? '0'.repeat(64) : c === 'um_version' ? 'v999' : v + '_X';
  confere('divergencia barra: ' + c, (recusa(() => verifyRunIdentity(E, { ...pub, [c]: mau })) || '').includes(c));
}

// 5. seletor e ambiente
const G = 2 ** 30, m = (livre, global, ram = 64) => ({ python: '3.14', ramBytes: ram * G, ramFreeBytes: ram / 2 * G, diskFreeBytes: 100 * G, networkAllowed: true,
  lean: true, lake: true, mathlibPresent: true, mathlibBuilt: true, nvmlAvailable: true, gpus: [{}], requiredModules: ['numpy', 'torch'],
  modules: { numpy: '1', torch: '1', cuda: true, cudaDevice: { totalBytes: 32 * G, freeBytes: livre * G, globalFreeBytes: global * G } } });
const S = { ok: true, enginePinValid: true, runIdentity: pub, run: { configured: true } };
confere('placa livre: completo', selectExecution(m(27, 26), S, true).mode === 'complete');
confere('placa ocupada: so gpu', selectExecution(m(27.7, 4.56), S, true).reasons.join() === 'gpu');
confere('RAM abaixo do piso', selectExecution(m(27, 26, 24), S, true).reasons.includes('ram'));
confere('sem manifesto oficial: sem completo', selectExecution(m(27, 26), S, false).mode !== 'complete');
const env = runtimeEnvironment(T, { ...process.env, ANTHROPIC_API_KEY: 'x', GH_TOKEN: 'x', PYTHONPATH: 'x', OPENAI_API_KEY: 'x' });
confere('ambiente fechado', !['ANTHROPIC_API_KEY', 'GH_TOKEN', 'PYTHONPATH', 'OPENAI_API_KEY'].some(k => k in env));

// 6. cancelamento com o Python do venv (no Windows ha um lancador no meio)
const py = `${UI}/native/runtime/python-rito-v413/Scripts/python.exe`;
const runDir = path.join(T, 'rodada_proc'); fs.mkdirSync(runDir);
fs.writeFileSync(path.join(runDir, 'sintetico.py'), [
  'import os, subprocess, sys, time, site, json',
  'n = subprocess.Popen([sys.executable, "-c", "import os,time; open(\'neto.pid\',\'w\').write(str(os.getpid())); time.sleep(90)"])',
  'json.dump({"filho": os.getpid(), "lancador_neto": n.pid, "usersite": site.ENABLE_USER_SITE, "path": sys.path}, open("info.json", "w"))',
  'time.sleep(90)'].join('\n'));
const proc = spawn(py, [...isolatedPythonFlags, `${UI}/scripts/run-guard.py`, String(process.pid), path.join(runDir, 'sintetico.py')],
  { cwd: runDir, env, windowsHide: true, stdio: ['pipe', 'ignore', 'pipe'] });
let err = ''; proc.stderr.on('data', d => { err += d; });
for (let i = 0; i < 150 && !fs.existsSync(path.join(runDir, 'neto.pid')); i++) await espera(200);
await espera(2500);
if (fs.existsSync(path.join(runDir, 'neto.pid'))) {
  const info = JSON.parse(fs.readFileSync(path.join(runDir, 'info.json'), 'utf8')), neto = Number(fs.readFileSync(path.join(runDir, 'neto.pid'), 'utf8'));
  confere('sem pasta do usuario no sys.path', !info.usersite && !info.path.some(p => /roaming.python/i.test(p)), info.path.join(';'));
  proc.kill('SIGKILL'); await espera(3500);
  const pids = [...new Set([info.filho, info.lancador_neto, neto])], sobras = pids.filter(vivo);
  confere('cancelar derruba filho e neto', !sobras.length, 'vivos ' + sobras);
  for (const p of sobras) try { process.kill(p, 'SIGKILL'); } catch { /* encerrou sozinho */ }
  confere('telemetria gravada', fs.existsSync(path.join(runDir, 'telemetry.json')));
} else { confere('processo sintetico subiu', false, err.slice(-400)); proc.kill('SIGKILL'); }

await espera(500);
try { fs.rmSync(T, { recursive: true, force: true }); } catch { console.log('ficou', T); }
console.log(`${ok} passaram | ${falhas.length} falharam`);
for (const f of falhas) console.log('  FALHA', f);
process.exitCode = falhas.length ? 1 : 0;
