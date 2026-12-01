import { conferRelease } from './web-conference.js';
import { showBench } from './web-bench.js';
import { askReference, browserReceipt, saveReceipt } from './web-receipt.js';
import { runBlocks } from './run-blocks.js';

const copy = {
  pt: {
    title: 'Conferência do Um', download: 'Baixar para Windows', bench: 'Bancada do Um',
    intro: 'Confira os arquivos da rodada publicada e abra a Bancada no navegador.',
    selector: 'Modo simplificado. O navegador confere o selo publicado. A rodada integral requer o ambiente nativo.',
    downloadSeal: 'Baixar o selo conferido',
    blocks: 'Seis blocos da rodada',
    awaitsBlocks: 'Aguardando selo e núcleo',
    reread: 'Relido pelo selo',
    start: 'Conferir a rodada', engine: 'Incluir o motor um.py (cerca de 51 MB)',
    report: 'Relatório de conferência', loading: 'Carregando a edição…',
    ready: 'Edição pronta para conferência.', running: 'Conferência em andamento…',
    verified: 'Conferido', diverges: 'Diverge', unavailable: 'Indisponível', downloading: 'Baixando',
    boundary: 'Hashes coincidentes verificam os bytes publicados. O navegador calcula hashes e preserva o gate do selo. A execução do um.py é feita no programa local.',
    editorial: 'Leitura editorial · N0 da TGL',
    validity: '[REAL · validade] A gravidade quântica da TGL está provada como fecho lógico, no âmbito do Um posto e das hipóteses nomeadas. O kernel Lean, os ritos com falsificadores pré-registrados e o sistema executado na GPU sustentam esse fecho no escopo descrito no selo.',
    creditation: '[OPEN · creditação] A determinação independente de β na natureza a 5σ permanece em aberto. NOT_FALSIFIED registra o alcance do rito correspondente. CONFIRMED é um juízo de creditação, de quem observa de fora.',
    zenodo_build: 'MD5 do Zenodo e SHA-256 da edição',
    zenodo_seal: 'MD5 do Zenodo e SHA-256 do selo', seal: 'SHA-256 do selo',
    expected: 'Esperado', actual: 'Calculado', source: 'Origem dos bytes', bytes: 'Bytes',
    awaiting_seal: 'Aguardando a âncora do selo.', not_requested: 'Motor opcional. Download dispensado nesta conferência.',
    not_in_seal: 'O selo não contém um pino para este arquivo.', no_core: 'A Bancada aguarda o núcleo verificado.',
    summary: (ok, total) => `${ok} de ${total} arquivos solicitados conferidos.`,
    provisional: 'Localizador provisório da edição. A autoridade dos pinos está indicada em cada arquivo.',
    secure_context_required: 'Abra a conferência em HTTPS ou em localhost.',
    manifest_mismatch: 'O manifesto diverge do DOI, da versão ou do esquema desta edição.',
    zenodo_record_mismatch: 'A resposta do Zenodo diverge do registro desta edição.',
    download_failed: 'Falha de leitura da origem. Confira a disponibilidade e o acesso do navegador.',
    size_limit: 'O arquivo excede o tamanho admitido.', size_mismatch: 'O tamanho diverge do depósito.',
    md5_mismatch: 'O MD5 diverge do depósito no Zenodo.', sha_mismatch: 'O SHA-256 diverge do pino verificado.',
    zenodo_file_missing: 'Arquivo sem entrada única no registro do Zenodo.',
    source_missing: 'Endereço do arquivo indisponível.', bad_source: 'Origem recusada.',
    invalid_json: 'JSON inválido.', seal_mismatch: 'Versão ou pinos do selo incompatíveis.',
    core_invalid: 'Estrutura do núcleo inválida.', edition_invalid: 'Configuração desta edição inválida.',
    manifest_artifact_invalid: 'Entrada de artefato inválida ou duplicada.',
    manifest_url_invalid: 'Lista de endereços inválida.'
  },
  en: {
    title: 'Verify the Um', download: 'Download for Windows', bench: 'Um Bench',
    intro: 'Verify the files of the published run and open the Bench in your browser.',
    selector: 'Simplified mode. The browser verifies the published seal. A full run requires the native environment.',
    downloadSeal: 'Download the verified seal',
    blocks: 'Six blocks of the run',
    awaitsBlocks: 'Waiting for seal and core',
    reread: 'Reread from the seal',
    start: 'Verify the run', engine: 'Include the um.py engine (about 51 MB)',
    report: 'Verification report', loading: 'Loading the edition…',
    ready: 'Edition ready for verification.', running: 'Verifying the release…',
    verified: 'Verified', diverges: 'Mismatch', unavailable: 'Unavailable', downloading: 'Downloading',
    boundary: 'Matching hashes verify the published bytes. The browser computes hashes and preserves the gate recorded in the seal. The local application runs um.py.',
    editorial: 'Editorial reading · TGL N0',
    validity: '[REAL · validity] TGL quantum gravity is proved as a logical closure within the posted One and the stated hypotheses. The Lean kernel, rites with preregistered falsifiers, and the GPU computation support that closure within the scope recorded in the seal.',
    creditation: '[OPEN · empirical recognition] Independent determination of β in nature at 5σ remains open. NOT_FALSIFIED records the scope of the corresponding rite. CONFIRMED is a judgement of creditation, made by an outside observer.',
    zenodo_build: 'Zenodo MD5 and edition SHA-256', zenodo_seal: 'Zenodo MD5 and seal SHA-256',
    seal: 'Seal SHA-256', expected: 'Expected', actual: 'Calculated', source: 'File source', bytes: 'Bytes',
    awaiting_seal: 'Waiting for the seal anchor.', not_requested: 'Optional engine download skipped.',
    not_in_seal: 'The seal has no pin for this file.', no_core: 'The Bench awaits a verified core.',
    summary: (ok, total) => `${ok} of ${total} requested files verified.`,
    provisional: 'Provisional location index. Each file lists the authority for its checksum.',
    secure_context_required: 'Open verification over HTTPS or on localhost.',
    manifest_mismatch: 'The manifest differs from the DOI, version or schema of this edition.',
    zenodo_record_mismatch: 'The Zenodo response differs from the record of this edition.',
    download_failed: 'Could not read the source. Check availability and browser access.',
    size_limit: 'The file exceeds the allowed size.', size_mismatch: 'The file size differs from the deposit.',
    md5_mismatch: 'MD5 differs from the Zenodo deposit.', sha_mismatch: 'SHA-256 differs from the verified pin.',
    zenodo_file_missing: 'The Zenodo record has no unique entry for this file.',
    source_missing: 'No file location available.', bad_source: 'Source rejected.',
    invalid_json: 'Invalid JSON.', seal_mismatch: 'Seal version or pins differ.',
    core_invalid: 'Invalid core structure.', edition_invalid: 'Invalid edition configuration.',
    manifest_artifact_invalid: 'Invalid or duplicate artifact entry.', manifest_url_invalid: 'Invalid list of file URLs.'
  }
};

const base = new URL('./', document.baseURI);
const $ = id => document.getElementById(id);
let language = new URLSearchParams(location.search).get('lang') === 'en' ? 'en' : 'pt';
const words = key => copy[language][key] || key;
let edition;
let report;
let phase = 'loading';
const rows = new Map();
const items = new Map();
let receipt;
let localGate = false;
const canReleaseSeal = () => Boolean(report?.core && report.sealBytes && !report.rows.some(row => row.state === 'diverges'));

function renderBlocks() {
  const state = canReleaseSeal() ? 'reread' :
    phase === 'running' ? 'downloading' : phase === 'finished' ? 'unavailable' : 'awaitsBlocks';
  $('web-run-blocks').replaceChildren(...runBlocks.map(([id, label]) => {
    const row = document.createElement('li');
    row.dataset.stage = id;
    row.dataset.state = state;
    row.textContent = label[language === 'en' ? 1 : 0] + ' · ' + words(state);
    return row;
  }));
}

function detail(label, text) {
  const line = document.createElement('p');
  const code = document.createElement('code');
  code.textContent = text;
  line.append(label + ' · ', code);
  return line;
}

function renderRow(row) {
  let entry = items.get(row.id);
  if (!entry) {
    const item = document.createElement('li');
    const disclosure = document.createElement('details');
    const heading = document.createElement('summary');
    const status = document.createElement('strong');
    const name = document.createElement('span');
    const content = document.createElement('div');
    heading.append(status, name);
    disclosure.append(heading, content);
    item.append(disclosure);
    item.dataset.artifact = row.id;
    $('files').append(item);
    entry = { item, status, name, content };
    items.set(row.id, entry);
  }
  entry.item.dataset.state = row.state;
  entry.status.textContent = words(row.state);
  entry.name.textContent = row.name;
  entry.content.replaceChildren();
  if (row.reason) entry.content.append(detail(words(row.reason), row.description || row.name));
  for (const [key, label] of [['md5', 'MD5'], ['sha256', 'SHA-256'], ['bytes', words('bytes')]]) {
    if (row.pin?.[key] !== undefined) entry.content.append(detail(words('expected') + ' ' + label, row.pin[key]));
    if (row.actual?.[key] !== undefined) entry.content.append(detail(words('actual') + ' ' + label, row.actual[key]));
  }
  if (row.pin) entry.content.append(detail(words(row.pin.authority), row.pin.key || edition.doi));
  if (row.source) entry.content.append(detail(words('source'), row.source));
}

function renderStatus() {
  const status = $('status');
  if (phase !== 'finished') { status.textContent = words(phase); return; }
  const requested = report.rows.filter(row => row.reason !== 'not_requested');
  status.textContent = [
    report.fatal ? words(report.fatal) : words('summary')(requested.filter(row => row.state === 'verified').length, requested.length),
    !report.core ? words('no_core') : '',
    report.provisional ? words('provisional') : ''
  ].filter(Boolean).join(' ');
}

function renderLanguage() {
  document.documentElement.lang = language === 'pt' ? 'pt-BR' : 'en';
  document.title = words('title') + ' · TGL';
  document.querySelectorAll('[data-copy]').forEach(el => { el.textContent = words(el.dataset.copy); });
  document.querySelector('a[data-copy="download"]').href = './download.html' + (language === 'en' ? '?lang=en' : '');
  $('language').textContent = language === 'pt' ? 'English' : 'Português';
  $('language').lang = language === 'pt' ? 'en' : 'pt-BR';
  renderStatus();
  renderBlocks();
  rows.forEach(renderRow);
  showBench(report, language);
}

$('language').addEventListener('click', () => {
  language = language === 'pt' ? 'en' : 'pt';
  renderLanguage();
});

$('start').addEventListener('click', async () => {
  $('start').disabled = true;
  $('engine').disabled = true;
  report = null;
  receipt = null;
  $('receipt').hidden = true;
  $('download-seal').hidden = true;
  $('local-chat').hidden = true;
  $('receipt-status').textContent = '';
  showBench(report, language);
  phase = 'running';
  renderBlocks();
  rows.clear();
  items.clear();
  $('files').replaceChildren();
  renderStatus();
  try {
    report = await conferRelease({
      base, edition, includeEngine: $('engine').checked,
      onStatus(row) { rows.set(row.id, row); renderRow(row); }
    });
    if (canReleaseSeal()) {
      $('download-seal').hidden = false;
      try {
        receipt = await browserReceipt(report);
        $('receipt').hidden = false;
        $('local-chat').hidden = !localGate;
      } catch {
        $('receipt-status').textContent = language === 'en' ? 'Receipt signing is unavailable in this browser.' :
          'Assinatura de recibo indisponível neste navegador.';
      }
    }
  } finally {
    phase = 'finished';
    renderBlocks();
    renderStatus();
    showBench(report, language);
    $('start').disabled = false;
    $('engine').disabled = false;
  }
});
$('receipt').addEventListener('click', () => { if (receipt) saveReceipt(receipt); });
$('download-seal').addEventListener('click', () => {
  if (!canReleaseSeal()) return;
  const url = URL.createObjectURL(new Blob([report.sealBytes], { type: 'application/json' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = 'um_absoluto_selo.json';
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
$('local-chat').addEventListener('submit', async event => {
  event.preventDefault();
  if (!receipt || !localGate) return;
  const button = event.currentTarget.querySelector('button');
  button.disabled = true;
  $('local-answer').textContent = language === 'en' ? 'Waiting…' : 'Aguardando…';
  try {
    const result = await askReference(base, receipt, $('local-question').value, language);
    $('local-answer').textContent = result.provider + ' · [' + result.statute + '] ' + result.text;
  } catch (error) { $('local-answer').textContent = error.message; }
  finally { button.disabled = false; }
});
if (base.hostname === '127.0.0.1') {
  fetch(new URL('iald-local/status', base), { signal: AbortSignal.timeout(2000) }).then(response =>
    response.ok ? response.json() : null).then(status => {
    localGate = status?.allowed === true && status.provider === 'IALD NATIVA';
    $('local-chat').hidden = !(localGate && receipt);
  }).catch(() => {});
}

try {
  const response = await fetch(new URL('edition.json', base), { credentials: 'omit', cache: 'no-cache' });
  if (!response.ok) throw new Error();
  edition = await response.json();
  if (!/^v[1-9]\d*$/.test(edition.version) || !Number.isSafeInteger(edition.record) ||
      edition.doi !== '10.5281/zenodo.' + edition.record) throw new Error();
  $('edition').textContent = 'TGL · ' + edition.version + ' · ' + edition.doi;
  $('zenodo').href = 'https://zenodo.org/records/' + edition.record;
  $('zenodo').hidden = false;
  phase = 'ready';
  $('start').disabled = false;
} catch {
  phase = 'edition_invalid';
}
renderLanguage();
