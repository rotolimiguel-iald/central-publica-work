import { moduleSummary, sealedVerdicts, stationSummary } from './sealed-summary.js';
import { makeDomainArt } from './sealed-art.js';
import { pnpStation } from './pnp/station.js';

const groups = [
  ['cosmologico', ['Cosmológico', 'Cosmology'], [
    ['void', ['Piso dos vazios', 'Void floor']],
    ['coma', ['Distância de Coma', 'Coma distance']],
    ['attractor', ['Grande Atrator', 'Great Attractor']],
    ['gw', ['Ecos gravitacionais', 'Gravitational echoes']],
    ['lenses', ['Lentes gravitacionais', 'Gravitational lenses']],
    ['h0', ['H₀ · H0DN × BG1', 'H₀ · H0DN × BG1']],
    ['bbn', ['Contexto cosmológico do selo', 'Cosmological context in the seal']],
    ['ringdown', ['Ringdown · dephasing', 'Ringdown · dephasing']]
  ]],
  ['computacional', ['Computacional', 'Computation'], [
    ['summary', ['Fecho formal', 'Formal closure']],
    ['lean', ['Kernel Lean', 'Lean kernel']],
    ['pnp', ['P = nP', 'P = nP']],
    ['quantum', ['Pilar quântico', 'Quantum pillar']],
    ['identity', ['Identidade e fronteira', 'Identity and boundary']]
  ]],
  ['particulas', ['Partículas', 'Particles'], [
    ['neutrino', ['Massa do neutrino', 'Neutrino mass']]
  ]],
  ['custodia', ['Custódia', 'Custody'], [
    ['custody', ['Registro da rodada', 'Run record']]
  ]]
];

const labels = {
  identity: ['Identidade', 'Identity'], version: ['Versão', 'Version'], verdict: ['Veredito do registro', 'Recorded verdict'],
  outcome: ['Resultado', 'Outcome'], timestamp: ['Data no selo', 'Timestamp in seal'],
  gate: ['Gate no selo', 'Gate in the seal'], fourDegrees: ['Veredito dos quatro degraus', 'Four-degrees verdict'],
  estimate: ['Estimativa', 'Estimate'], sigma: ['Incerteza', 'Uncertainty'], power: ['Poder em unidades de β', 'Power in β units'],
  betaFloor: ['Piso β', 'β floor'], powered: ['Poder previsto atingido', 'Target power reached'],
  distanceMpc: ['Distância predita (Mpc)', 'Predicted distance (Mpc)'],
  sigmaStatMpc: ['Incerteza estatística (Mpc)', 'Statistical uncertainty (Mpc)'],
  sigmaSysMpc: ['Incerteza sistemática (Mpc)', 'Systematic uncertainty (Mpc)'],
  controlPlanckMpc: ['Controle Planck (Mpc)', 'Planck control (Mpc)'],
  referenceFpMpc: ['Plano fundamental inverso (Mpc)', 'Inverse fundamental plane (Mpc)'],
  allVerified: ['Verificações do registro passaram', 'Checks in the record passed'],
  amplitude: ['Amplitude prevista', 'Predicted amplitude'], sign: ['Sinal previsto', 'Predicted sign'],
  gapAtThreshold: ['Diferença no limiar', 'Gap at the threshold'], gapAtM1: ['Diferença em m = 1', 'Gap at m = 1'],
  primary: ['Primário', 'Primary'], freeCepheids: ['Cefeidas livres', 'Free Cepheids'],
  zNull: ['Z contra o nulo', 'Z against the null'], zK: ['Z contra K', 'Z against K'],
  D: ['D', 'D'], pUnilateral: ['p unilateral', 'One-sided p'], branch: ['Ramo', 'Branch'], model: ['Modelo de erro', 'Error model'],
  K: ['K', 'K'], lawKmS_Mpc: ['Lei em km/s/Mpc', 'Law in km/s/Mpc'], reservations: ['Ressalvas do rito', 'Caveats'],
  deltaTau: ['δτ', 'δτ'], branchB: ['δτ predito para o ramo B', 'Predicted δτ for branch B'], powerSigma: ['Poder (σ)', 'Power (σ)'],
  formalAttached: ['Certificado formal anexado', 'Formal certificate attached'],
  buildOk: ['Build Lean passou', 'Lean build passed'], auditOk: ['Auditoria passou', 'Audit passed'],
  sorryAbsent: ['sorryAx ausente', 'sorryAx absent'], declarations: ['Entradas no relatório de axiomas', 'Entries in the axiom report'],
  leanVersion: ['Lean no registro', 'Lean in the record'], mode: ['Modo do cálculo publicado', 'Published calculation mode'],
  unique: ['Setores únicos', 'Unique sectors'], configurations: ['Configurações', 'Configurations'],
  identitiesChecked: ['Identidades verificadas', 'Identities checked'], custodyOk: ['Cadeia de custódia passou', 'Custody chain passed'],
  computedNotMeasured: ['Resultado computado', 'Computed result'],
  angle: ['Ângulo de Miguel (°)', 'Miguel angle (°)'], one: ['Inscrição', 'Inscription'],
  predictedMeV: ['Massa prevista (meV)', 'Predicted mass (meV)'], observedMeV: ['Referência observada (meV)', 'Observed reference (meV)'],
  observedSigmaMeV: ['Incerteza da referência (meV)', 'Reference uncertainty (meV)'],
  tensionSigma: ['Tensão (σ)', 'Tension (σ)'], killRuleSatisfied: ['Critério de falsificação atingido', 'Falsification criterion reached'],
  resultHash: ['Hash de resultado do selo', 'Result hash in the seal']
};

const artIds = new Set(['coma', 'neutrino', 'h0', 'quantum', 'lenses', 'gw', 'ringdown']);
const objectUrls = new Set();
let renderedReport;
let renderedLanguage;

function addMetrics(parent, entry, language) {
  const list = document.createElement('dl');
  for (const [key, value] of Object.entries(entry)) {
    if (!Object.hasOwn(labels, key) || value == null) continue;
    const term = document.createElement('dt');
    const item = document.createElement('dd');
    term.textContent = labels[key][language];
    if (Array.isArray(value)) {
      const notes = document.createElement('ul');
      for (const note of value.filter(note => typeof note === 'string')) {
        const line = document.createElement('li');
        line.textContent = note;
        notes.append(line);
      }
      item.append(notes);
    } else if (typeof value === 'object') {
      addMetrics(item, value, language);
    } else if (typeof value === 'number') {
      item.textContent = new Intl.NumberFormat(language ? 'en' : 'pt-BR', { maximumSignificantDigits: 10 }).format(value);
    } else if (typeof value === 'boolean') {
      item.textContent = value ? ['Sim', 'Yes'][language] : ['Não', 'No'][language];
    } else {
      item.textContent = value;
    }
    list.append(term, item);
  }
  parent.append(list);
}

export function benchSnapshot(report) {
  if (!report?.seal || !report.core || report.rows.find(row => row.id === 'core')?.state !== 'verified') return null;
  const seal = report.seal;
  const core = report.core.core;
  const stations = Object.fromEntries(groups.flatMap(([, , cards]) => cards)
    .map(([id]) => [id, stationSummary(core, seal, id) || moduleSummary(core, seal, id)]));
  stations.summary = { ...sealedVerdicts(seal), formalAttached: seal.formal_certificate_attached,
    source: 'um_absoluto_selo.json' };
  stations.identity = { one: core.ONE, angle: core.theta_M_deg, source: 'um_absoluto.json#core' };
  stations.custody = { version: seal.um_version, timestamp: seal.timestamp, resultHash: seal.result_hash,
    identity: seal.identity, source: 'um_absoluto_selo.json' };
  return { version: seal.um_version, stations };
}

function cardFor(id, title, snapshot, language) {
  const card = document.createElement('article');
  card.className = 'station';
  card.dataset.station = id;
  const heading = document.createElement('h3');
  heading.textContent = title[language];
  card.append(heading);
  if (id === 'pnp') {
    const subtitle = document.createElement('p');
    subtitle.textContent = language ? pnpStation.englishSubtitle : pnpStation.subtitle;
    const scope = document.createElement('p');
    scope.textContent = pnpStation.scopes[language];
    const link = document.createElement('a');
    link.href = new URL('./pnp/pnp.html?lang=' + (language ? 'en' : 'pt'), import.meta.url);
    link.target = '_blank';
    link.rel = 'noopener';
    link.textContent = pnpStation.actions[language];
    card.append(subtitle, scope, link);
    return card;
  }
  if (artIds.has(id)) {
    const svg = makeDomainArt(id, snapshot);
    if (svg) {
      const image = document.createElement('img');
      image.alt = '';
      image.loading = 'lazy';
      image.src = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' }));
      objectUrls.add(image.src);
      card.append(image);
    }
  }
  const data = snapshot.stations[id];
  if (data) {
    addMetrics(card, data, language);
    const source = document.createElement('p');
    source.className = 'source';
    source.textContent = ['Fonte no registro verificado', 'Source in verified record'][language] + ' · ' + data.source;
    card.append(source);
  }
  return card;
}

export function showBench(report, locale) {
  if (renderedReport === report && renderedLanguage === locale) return;
  renderedReport = report;
  renderedLanguage = locale;
  const bench = document.getElementById('bench');
  const domains = document.getElementById('bench-domains');
  const snapshot = benchSnapshot(report);
  const open = new Set([...domains.querySelectorAll('details[open]')].map(section => section.dataset.domain));
  for (const url of objectUrls) URL.revokeObjectURL(url);
  objectUrls.clear();
  domains.replaceChildren();
  bench.hidden = !snapshot;
  if (!snapshot) return;
  const language = locale === 'en' ? 1 : 0;
  document.getElementById('bench-scope').textContent =
    ['Resultados transcritos do núcleo e do selo conferidos', 'Results read from the verified core and seal'][language] + ' · ' + snapshot.version;
  for (const [id, title, cards] of groups) {
    const group = document.createElement('details');
    group.className = 'panel domain';
    group.dataset.domain = id;
    group.open = open.has(id) || (open.size === 0 && id === 'cosmologico');
    const summary = document.createElement('summary');
    summary.textContent = title[language];
    const grid = document.createElement('div');
    grid.className = 'station-grid';
    grid.append(...cards.map(([key, name]) => cardFor(key, name, snapshot, language)));
    group.append(summary, grid);
    domains.append(group);
  }
}
