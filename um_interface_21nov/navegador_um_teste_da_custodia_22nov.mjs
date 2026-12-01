// Teste de navegador INDEPENDENTE da custodia para /um/ (Chrome sem tela por CDP; Zenodo e GitHub reais; sem trocar a identificacao do navegador).
// uso: node navegador_um.mjs <pasta local | URL https> <pasta das capturas>
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn } from 'node:child_process';

const [alvo, saida] = process.argv.slice(2);
fs.mkdirSync(saida, { recursive: true });
const espera = ms => new Promise(r => setTimeout(r, ms));
const tipos = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
let servidor, base = alvo;
if (!/^https:/.test(alvo)) {
  const raiz = path.resolve(alvo);
  servidor = http.createServer((q, r) => {
    let p = decodeURIComponent(new URL(q.url, 'http://x').pathname);
    if (!p.startsWith('/um/')) { r.writeHead(404); return r.end(); }
    p = path.resolve(raiz, p.slice(4) || 'index.html');
    if (!p.startsWith(raiz) || !fs.existsSync(p) || !fs.statSync(p).isFile()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'content-type': tipos[path.extname(p)] || 'application/octet-stream', 'cache-control': 'no-store' });
    r.end(fs.readFileSync(p));
  });
  await new Promise(r => servidor.listen(0, '127.0.0.1', r));
  base = `http://127.0.0.1:${servidor.address().port}/um/`;
}

const perfil = fs.mkdtempSync(path.join(os.tmpdir(), 'custodia-um-'));
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',
  ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${perfil}`, '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });
const porta = path.join(perfil, 'DevToolsActivePort');
for (let i = 0; i < 150 && !fs.existsSync(porta); i++) await espera(100);
await espera(300);
const [num, caminho] = fs.readFileSync(porta, 'utf8').trim().split('\n');
const ws = new WebSocket(`ws://127.0.0.1:${num}${caminho}`);
await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
let id = 0, sessao;
const pend = new Map(), excecoes = [];
ws.onmessage = e => {
  const m = JSON.parse(e.data);
  if (m.id && pend.has(m.id)) { const [r, j] = pend.get(m.id); pend.delete(m.id); m.error ? j(new Error(m.error.message)) : r(m.result); }
  if (m.method === 'Runtime.exceptionThrown') excecoes.push((m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text).slice(0, 200));
};
const cdp = (method, params = {}, s = sessao) => new Promise((r, j) => { const n = ++id; pend.set(n, [r, j]); ws.send(JSON.stringify({ id: n, method, params, sessionId: s })); });
const { targetId } = await cdp('Target.createTarget', { url: 'about:blank' }, undefined);
sessao = (await cdp('Target.attachToTarget', { targetId, flatten: true }, undefined)).sessionId;
for (const d of ['Page', 'Runtime', 'Network']) await cdp(d + '.enable');
await cdp('Network.setCacheDisabled', { cacheDisabled: true });

const js = async expression => (await cdp('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true })).result.value;
async function abrir(rel, pronto = 'document.readyState === "complete"') {
  await cdp('Page.navigate', { url: 'about:blank' }); await espera(150);
  await cdp('Page.navigate', { url: base + rel });
  for (let i = 0; i < 150; i++) {
    await espera(200);
    if (await js(`location.href !== 'about:blank' && Boolean(${pronto})`).catch(() => false)) { await espera(250); return; }
  }
  throw new Error('nao carregou ' + rel);
}
const tela = async nome => fs.writeFileSync(path.join(saida, nome), Buffer.from((await cdp('Page.captureScreenshot', { format: 'png' })).data, 'base64'));
const larg = async (w, h) => cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 600 });
let ok = 0; const falhas = [];
const confere = (nome, cond, det = '') => { if (cond) ok++; else falhas.push(nome + (det ? ' :: ' + String(det).slice(0, 220) : '')); };
const aba = i => js(`document.querySelectorAll('#pnp-abas button')[${i}].click()`);
const vereditos = () => js(`[...document.querySelectorAll('.pnp-veredito')].map(e => e.textContent)`);
const lingua = l => js(`document.querySelector('.pnp-lang button[data-lang="${l}"]').click()`);
async function digita(t) {
  await js(`(() => { const a = document.getElementById('pnp-texto'); a.focus(); a.select(); })()`);
  await cdp('Input.insertText', { text: t }); await espera(150);
}
const clicaLer = () => js(`document.getElementById('pnp-ler').click()`);
const desliza = v => js(`(() => { const s = document.getElementById('pnp-m-slider'); s.value = '${v}'; s.dispatchEvent(new Event('change', { bubbles: true })); })()`);
const PNP = 'src/pnp/pnp.html', PRONTO = `document.querySelectorAll('#pnp-abas button').length === 4`;

try {
  await larg(1280, 900);
  // A. sem JavaScript: a ressalva esta no HTML
  await cdp('Emulation.setScriptExecutionDisabled', { value: true });
  await abrir(PNP);
  const sem = await js('document.body.innerText'), titulo = await js('document.title');
  confere('sem JS: nas classes do seu dicionario', sem.includes('nas classes do seu dicionário'), sem);
  confere('sem JS: nao demonstrado na fita', sem.includes('máquina de fita, não está demonstrado'), sem);
  confere('sem JS: titulo sem afirmacao nua', !titulo.includes('P = nP'), titulo);
  await tela('sem-js.png');
  await cdp('Emulation.setScriptExecutionDisabled', { value: false });

  // B. formula editada: nenhum veredito velho
  await abrir(PNP + '?lang=pt#oito-2', PRONTO);
  confere('oito/travessia diz nao', (await vereditos()).join().includes('NÃO'));
  await digita('1 2\n-1 2');
  confere('editar apaga o veredito', !(await vereditos()).length, await vereditos());
  confere('editar apaga o resumo', (await js(`document.getElementById('pnp-resumo').textContent`)) === '');
  confere('editar apaga as clausulas lidas', (await js(`document.querySelectorAll('#pnp-vis > *').length`)) === 0);
  for (const i of [0, 1, 2]) { await aba(i); confere('editada, aba ' + i + ', sem veredito', !(await vereditos()).length, await vereditos()); }
  await aba(3); confere('tabela das frases segue', (await js(`document.querySelectorAll('.pnp-tabela tbody tr').length`)) === 12);
  await aba(0); await lingua('en');
  confere('editada, troca de lingua, sem veredito', !(await vereditos()).length, await vereditos());
  await clicaLer();
  confere('Ler devolve veredito novo', (await vereditos()).join().includes('has a solution'), await vereditos());

  // C. limiar
  await abrir(PNP + '?lang=pt#oito-0', PRONTO);
  await desliza(57); confere('m=57 sem veredito', (await vereditos()).join() === 'sem veredito da leitura abaixo do limiar de m', await vereditos());
  await desliza(58); confere('m=58 oito sem solucao', (await vereditos()).join() === 'não tem solução', await vereditos());

  // D. entradas de borda
  await digita(Array.from({ length: 17 }, (_, i) => i + 1).join(' ')); await clicaLer();
  confere('17 Nomes nao enumera', (await js(`document.getElementById('pnp-painel').innerText`)).includes('16 Nomes'));
  await digita('x y'); await clicaLer();
  confere('entrada invalida sem veredito', !(await vereditos()).length && (await js(`document.getElementById('pnp-resumo').textContent`)).includes('inválido'));

  // E. exemplos, linguas, celular
  await larg(390, 844);
  for (const l of ['pt', 'en']) {
    await abrir(PNP + '?lang=' + l, PRONTO); await lingua(l);
    for (let c = 0; c < 8; c++) {
      await js(`document.querySelectorAll('.pnp-chip')[${c}].click()`);
      for (const i of [0, 1, 2, 3]) {
        await aba(i);
        const w = await js('document.scrollingElement.scrollWidth');
        confere(`celular ${l} exemplo ${c} aba ${i}`, w <= 390, w);
      }
    }
    await js(`document.querySelectorAll('.pnp-chip')[0].click()`); await aba(0); await tela(`celular-${l}.png`);
  }

  // F. a conferencia inteira e a Bancada
  await larg(1280, 900);
  await abrir('', `document.getElementById('start') && !document.getElementById('start').disabled`);
  if (await js('document.documentElement.lang') === 'en') await js(`document.getElementById('language').click()`);
  confere('blocos aguardam antes', (await js(`document.getElementById('web-run-blocks').textContent`)).includes('Aguardando selo e núcleo'));
  await js(`document.getElementById('start').click()`);
  for (let i = 0; i < 480; i++) { await espera(500); if (await js(`!document.getElementById('start').disabled`)) break; }
  const st = await js(`document.getElementById('status').textContent`);
  const est = await js(`[...document.querySelectorAll('#files > li')].map(e => e.dataset.artifact + '=' + e.dataset.state)`);
  console.log('conferencia:', st, '| verificados', est.filter(e => e.endsWith('=verified')).length, 'de', est.length);
  confere('14 verificados', est.filter(e => e.endsWith('=verified')).length === 14, JSON.stringify(est));
  confere('nenhuma divergencia', !est.some(e => e.endsWith('=diverges')));
  const bl = await js(`[...document.querySelectorAll('#web-run-blocks li')].map(e => e.textContent)`);
  confere('seis blocos relidos', bl.length === 6 && bl.every(t => t.endsWith('Relido pelo selo')), JSON.stringify(bl));
  confere('selo baixavel', await js(`!document.getElementById('download-seal').hidden`));
  confere('recibo emitido', await js(`!document.getElementById('receipt').hidden`));
  const cred = () => js(`document.querySelector('[data-copy="creditation"]').textContent`);
  confere('(a) PT', (await cred()).endsWith('CONFIRMED é um juízo de creditação, de quem observa de fora.'), await cred());
  const cartao = await js(`document.querySelector('[data-station="pnp"]')?.textContent || ''`);
  confere('cartao com as ressalvas', /Nas classes do seu dicionário/.test(cartao) && /não está demonstrado/.test(cartao), cartao);
  await js(`document.querySelector('[data-station="pnp"]')?.scrollIntoView({ block: 'center' })`); await tela('bancada-pnp.png');
  const link = await js(`document.querySelector('[data-station="pnp"] a')?.href || ''`);
  await js(`document.getElementById('language').click()`);
  const en = await js(`[...document.querySelectorAll('#web-run-blocks li')].map(e => e.textContent)`);
  confere('blocos EN', en.every(t => t.endsWith('Reread from the seal')), JSON.stringify(en));
  confere('(a) EN', (await cred()).endsWith('CONFIRMED is a judgement of creditation, made by an outside observer.'), await cred());
  confere('link da estacao', link.startsWith(base) && link.includes('pnp/pnp.html'), link);
  if (link) { await abrir(link.slice(base.length), PRONTO); confere('estacao abre pelo cartao', await js(`document.getElementById('pnp-enunciado').textContent.length > 1000`)); }
} catch (e) {
  falhas.push('interrompido: ' + e.message);
} finally {
  confere('nenhuma excecao de script', !excecoes.length, JSON.stringify(excecoes));
  console.log(`${ok} passaram | ${falhas.length} falharam`);
  for (const f of falhas.slice(0, 25)) console.log('  FALHA', f);
  await cdp('Browser.close', {}, undefined).catch(() => {});
  await espera(800);
  if (chrome.exitCode === null) chrome.kill();
  servidor?.close(); ws.close();
  await espera(500);
  try { fs.rmSync(perfil, { recursive: true, force: true }); } catch { console.log('perfil temporario ficou em', perfil); }
  process.exitCode = falhas.length ? 1 : 0;
}
