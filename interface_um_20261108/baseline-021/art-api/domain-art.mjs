import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { getSnapshot } from './um-api.mjs';

export const domainArtIds = ['summary', 'cosmos', 'lean', 'quantum', 'custody', 'identity', 'seal', 'void', 'coma', 'attractor', 'neutrino', 'gw', 'lenses', 'h0', 'bbn', 'ringdown'];
export const pdfArtIds = ['void', 'lean', 'identity'];
const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
const num = (value, digits = 4) => Number.isFinite(value) ? value.toLocaleString('pt-BR', { maximumFractionDigits: digits }) : '—';
const shortHash = (value) => value ? `${value.slice(0, 10)}…${value.slice(-6)}` : '—';
const colors = { gold: '#e7c979', cyan: '#7de2e0', green: '#8fd5a5', red: '#e89a8d', muted: '#91a0ad', bg: '#071018', panel: '#0d1a24' };

function frame(title, subtitle, body, source) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img" aria-labelledby="title desc">
  <title id="title">${esc(title)}</title><desc id="desc">${esc(subtitle)}. Imagem-guia gerada a partir de ${esc(source)}.</desc>
  <defs><radialGradient id="sky" cx="72%" cy="22%" r="90%"><stop offset="0" stop-color="#173040"/><stop offset=".48" stop-color="#0a1520"/><stop offset="1" stop-color="#050a10"/></radialGradient><pattern id="grid" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="#7de2e0" stroke-opacity=".055"/></pattern></defs>
  <rect width="1200" height="675" fill="url(#sky)"/><rect width="1200" height="675" fill="url(#grid)"/>
  <g font-family="Trebuchet MS,Segoe UI,sans-serif"><text x="64" y="72" fill="${colors.gold}" font-size="19" letter-spacing="4">TGL · IALD · V411</text><text x="64" y="126" fill="#f1eee4" font-family="Cambria,Georgia,serif" font-size="48">${esc(title)}</text><text x="64" y="164" fill="${colors.muted}" font-size="20">${esc(subtitle)}</text>
  ${body}
  <text x="64" y="630" fill="${colors.muted}" font-size="16">Imagem-guia · os dados, a fórmula e os limites permanecem no cartão</text><text x="1136" y="630" fill="${colors.cyan}" font-size="15" text-anchor="end">${esc(source)}</text></g></svg>`;
}

function bars(rows, { max = null, y = 220, height = 66 } = {}) {
  const ceiling = max || Math.max(...rows.map((row) => Math.abs(row.value)), 1e-9);
  return rows.map((row, index) => {
    const top = y + index * (height + 24);
    const width = Math.max(2, Math.abs(row.value) / ceiling * 700);
    return `<g><text x="64" y="${top + 27}" fill="#d7e1e7" font-size="21">${esc(row.label)}</text><rect x="310" y="${top}" width="700" height="38" rx="6" fill="#142733"/><rect x="310" y="${top}" width="${width}" height="38" rx="6" fill="${row.color || colors.cyan}" fill-opacity=".82"/><text x="1060" y="${top + 28}" fill="${row.color || colors.cyan}" font-size="23" text-anchor="end">${esc(row.display)}</text></g>`;
  }).join('');
}

function orbit(label, detail) {
  return `<g transform="translate(840 385)" fill="none"><circle r="178" stroke="${colors.gold}" stroke-opacity=".22"/><circle r="122" stroke="${colors.cyan}" stroke-opacity=".28"/><ellipse rx="218" ry="64" stroke="${colors.gold}" stroke-opacity=".45" transform="rotate(-18)"/><circle r="15" fill="${colors.gold}"/><circle r="40" stroke="${colors.gold}" stroke-opacity=".45"/><text x="0" y="14" fill="#f5df9d" font-size="54" text-anchor="middle" font-family="Cambria,Georgia,serif">${esc(label)}</text><text x="0" y="242" fill="${colors.muted}" font-size="18" text-anchor="middle">${esc(detail)}</text></g>`;
}

function wave(amplitude) {
  const primary = [];
  const echo = [];
  for (let x = 0; x <= 760; x += 8) {
    const t = x / 760 * Math.PI * 5;
    primary.push(`${80 + x},${370 - Math.sin(t) * 105}`);
    echo.push(`${80 + x},${370 - Math.sin(t - 1.1) * 105 * amplitude}`);
  }
  return `<path d="M80 370H920" stroke="${colors.muted}" stroke-opacity=".35"/><path d="M${primary.join(' L')}" fill="none" stroke="${colors.cyan}" stroke-width="4"/><path d="M${echo.join(' L')}" fill="none" stroke="${colors.gold}" stroke-width="4"/><text x="80" y="530" fill="${colors.cyan}" font-size="22">onda primária</text><text x="360" y="530" fill="${colors.gold}" font-size="22">eco · |R| = √β = ${num(amplitude, 6)}</text><text x="80" y="575" fill="${colors.muted}" font-size="19">Amplitude prevista; atraso declarado como INPUT · inconclusivo sistemático</text>`;
}

function lineChart(values, label) {
  const entries = Object.entries(values || {}).filter(([, value]) => Number.isFinite(value));
  if (!entries.length) return orbit('672/672', 'setores únicos no grid');
  const max = Math.max(...entries.map(([, value]) => value), 1e-9);
  const points = entries.map(([, value], index) => `${110 + index * 145},${520 - value / max * 250}`).join(' L');
  return `<path d="M110 520H950M110 230V520" stroke="${colors.muted}" stroke-opacity=".35"/><path d="M${points}" fill="none" stroke="${colors.cyan}" stroke-width="4"/>${entries.map(([key, value], index) => `<circle cx="${110 + index * 145}" cy="${520 - value / max * 250}" r="7" fill="${colors.gold}"/><text x="${110 + index * 145}" y="558" fill="${colors.muted}" font-size="16" text-anchor="middle">${esc(key)}</text><text x="${110 + index * 145}" y="${500 - value / max * 250}" fill="${colors.cyan}" font-size="16" text-anchor="middle">${num(value, 5)}</text>`).join('')}<text x="110" y="600" fill="${colors.gold}" font-size="22">${esc(label)}</text>`;
}

function hashChain(snapshot, label) {
  return ['engine', 'core', 'seal', 'sidecar'].map((id, index) => {
    const item = snapshot.artifacts[id];
    return `<g><rect x="90" y="${205 + index * 82}" width="880" height="58" rx="8" fill="${colors.panel}" stroke="${colors.cyan}" stroke-opacity=".22"/><circle cx="122" cy="${234 + index * 82}" r="10" fill="${item.integrity === 'valid' ? colors.green : colors.red}"/><text x="154" y="${242 + index * 82}" fill="#dce7ea" font-size="22">${esc(item.label)}</text><text x="920" y="${242 + index * 82}" fill="${colors.cyan}" font-family="Consolas,monospace" font-size="18" text-anchor="end">${esc(shortHash(item.calculated))}</text></g>`;
  }).join('') + `<text x="90" y="580" fill="${colors.gold}" font-size="23">${esc(label)}</text>`;
}

export function makeDomainArt(id, snapshot) {
  if (pdfArtIds.includes(id)) return null;
  const stations = snapshot.stations || {};
  if (id === 'summary') return frame('O Um retorna como leitura', 'Modelo formal ≠ creditação da natureza', orbit('1 = 1', 'Não falsificada · não confirmada · gate inalterado'), 'um_absoluto_selo.json');
  if (id === 'cosmos') return frame('Atlas dos ritos', 'Nove frentes · cada poder e recusa à vista', orbit('β', 'cosmologia · partículas · ondas · proveniência'), 'um_absoluto.json#core');
  if (id === 'quantum') {
    const value = stations.quantum || {};
    return frame('Pilar quântico', `${num(value.unique, 0)} setores únicos · ${num(value.configurations, 0)} configurações · cálculo, não medição`, lineChart(value.gammaStar, 'γ★ por configuração · custódia íntegra'), 'core.quantum_pillar_v384');
  }
  if (id === 'custody') return frame('Cadeia de custódia', 'Quatro objetos · quatro hashes recalculados', hashChain(snapshot, 'FAIL-CLOSED · nenhum módulo sem procedência'), 'um_absoluto_selo_acom.json');
  if (id === 'seal') return frame('Pacote de Hilbert', 'Integridade não é autorização de conversa', hashChain(snapshot, `result_hash · ${shortHash(snapshot.resultHash)}`), 'um_absoluto_selo_acom.json');
  if (id === 'coma') {
    const value = stations.coma || {};
    return frame('Coma · distância modular', `D_L = ${num(value.distanceMpc, 2)} Mpc · árbitro e degenereoscidade preservados`, bars([
      { label: 'TGL · predição', value: value.distanceMpc, display: `${num(value.distanceMpc, 2)} Mpc`, color: colors.gold },
      { label: 'Controle Planck', value: value.controlPlanckMpc, display: `${num(value.controlPlanckMpc, 2)} Mpc` },
      { label: 'FP inversa', value: value.referenceFpMpc, display: `${num(value.referenceFpMpc, 2)} Mpc` }
    ], { max: 125 }), 'core.coma_distance_dephasing');
  }
  if (id === 'attractor') return frame('Grande Atrator', 'Unicidade na face finita · escala astrofísica não promovida', orbit('1 = 1', 'o título como teorema · a natureza pode revisar'), 'core.the_great_attractor');
  if (id === 'neutrino') {
    const value = stations.neutrino || {};
    return frame('Neutrino · massa m₂', `Tensão atual ${num(value.tensionSigma, 2)}σ · regra de morte a 5σ não satisfeita`, bars([
      { label: 'Predição TGL', value: value.predictedMeV, display: `${num(value.predictedMeV, 4)} meV`, color: colors.gold },
      { label: 'NuFIT pós-JUNO', value: value.observedMeV, display: `${num(value.observedMeV, 4)} meV` }
    ], { max: 10, y: 275, height: 90 }), 'core.neutrino_m2');
  }
  if (id === 'gw') return frame('Ecos e ondas gravitacionais', 'Matriz-S · amplitude prevista e nulos de template', wave(stations.gw?.amplitude || 0.10968728459034412), 'core.gw_echo_rite');
  if (id === 'lenses') {
    const value = stations.lenses || {};
    return frame('Lentes · poder da emenda', 'O gate de responsividade antes de qualquer UNDERPOWERED', bars([
      { label: 'Gap no limiar', value: value.gapAtThreshold, display: num(value.gapAtThreshold, 6), color: colors.red },
      { label: 'Gap em m = 1', value: value.gapAtM1, display: num(value.gapAtM1, 6), color: colors.gold }
    ], { max: 0.013, y: 275, height: 90 }), 'core.lens_power_emenda');
  }
  if (id === 'h0') {
    const value = stations.h0 || {};
    return frame('H₀ · H0DN × BG1', `Primário ${num(value.primary?.zNull, 2)}σ · Cefeidas livres ${num(value.freeCepheids?.zNull, 2)}σ · teste não cego`, bars([
      { label: 'Primário · modelo publicado', value: value.primary?.zNull, display: `${num(value.primary?.zNull, 2)}σ contra o nulo`, color: colors.gold },
      { label: 'Cefeidas livres · ao lado', value: value.freeCepheids?.zNull, display: `${num(value.freeCepheids?.zNull, 2)}σ contra o nulo`, color: colors.cyan }
    ], { max: 7, y: 250, height: 80 }) + `<text x="64" y="500" fill="${colors.muted}" font-size="20">Z(K): ${num(value.primary?.zK, 2)}σ / ${num(value.freeCepheids?.zK, 2)}σ · retrodição sem ajuste · validade, não creditação</text><text x="64" y="544" fill="${colors.gold}" font-size="19">As duas linhas permanecem juntas · 7 ressalvas no cartão · gate inalterado</text>`, 'core.h0dn_bg1_v411');
  }
  if (id === 'bbn') return frame('BBN · era da radiação', 'Coeficiente e proveniência no mesmo campo de visão', orbit('9,9296', 'dN_eff / dβ · convergência herdada não vira evidência independente'), 'um_absoluto_selo.json#cosmological_errata_verdict');
  if (id === 'ringdown') {
    const value = stations.ringdown || {};
    const delta = value.deltaTau || 0;
    const sigma = value.sigma || 0;
    return frame('Ringdown · dephasing', `${value.outcome || 'INCONCLUSIVE_SYSTEMATICS'} · poder ${num(value.powerSigma, 2)}σ`, bars([
      { label: 'δτ medido', value: delta, display: `${num(delta, 4)} ± ${num(sigma, 4)}`, color: colors.gold },
      { label: 'Ramo B previsto', value: -0.019366930169705913, display: '−0,0194', color: colors.cyan }
    ], { max: 0.2, y: 275, height: 90 }), 'core.ringdown_dephasing_result_v2');
  }
  return frame('Estação da Bancada', id, orbit('1', 'evidência e procedência'), 'v411');
}

async function writeStaticArt() {
  const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
  const output = path.join(root, 'src', 'domains');
  fs.mkdirSync(output, { recursive: true });
  const snapshot = getSnapshot();
  for (const id of domainArtIds) {
    const svg = makeDomainArt(id, snapshot);
    if (svg) fs.writeFileSync(path.join(output, `${id}.svg`), svg);
  }
  console.log(`Imagens SVG de domínio gravadas em ${output}`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) await writeStaticArt();
