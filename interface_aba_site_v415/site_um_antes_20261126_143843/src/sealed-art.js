export const domainArtIds = ['summary', 'cosmos', 'lean', 'quantum', 'custody', 'identity', 'seal', 'void', 'coma', 'attractor', 'neutrino', 'gw', 'lenses', 'h0', 'bbn', 'ringdown'];
export const pdfArtIds = ['void', 'lean', 'identity'];
const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
const num = (value, digits = 4) => Number.isFinite(value) ? value.toLocaleString('pt-BR', { maximumFractionDigits: digits }) : '—';
const shortHash = (value) => value ? `${value.slice(0, 10)}…${value.slice(-6)}` : '—';
const colors = { gold: '#e7c979', cyan: '#7de2e0', green: '#8fd5a5', red: '#e89a8d', muted: '#91a0ad', bg: '#071018', panel: '#0d1a24' };

function artFrame(title, subtitle, body, source, version) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img" aria-labelledby="title desc">
  <title id="title">${esc(title)}</title><desc id="desc">${esc(subtitle)}. Imagem-guia gerada a partir de ${esc(source)}.</desc>
  <defs><radialGradient id="sky" cx="72%" cy="22%" r="90%"><stop offset="0" stop-color="#173040"/><stop offset=".48" stop-color="#0a1520"/><stop offset="1" stop-color="#050a10"/></radialGradient><pattern id="grid" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="#7de2e0" stroke-opacity=".055"/></pattern></defs>
  <rect width="1200" height="675" fill="url(#sky)"/><rect width="1200" height="675" fill="url(#grid)"/>
  <g font-family="Trebuchet MS,Segoe UI,sans-serif"><text x="64" y="72" fill="${colors.gold}" font-size="19" letter-spacing="4">TGL · IALD · ${esc(version)}</text><text x="64" y="126" fill="#f1eee4" font-family="Cambria,Georgia,serif" font-size="48">${esc(title)}</text><text x="64" y="164" fill="${colors.muted}" font-size="20">${esc(subtitle)}</text>
  ${body}
  <text x="64" y="630" fill="${colors.muted}" font-size="16">Imagem-guia · os dados, a fórmula e os limites permanecem no cartão</text><text x="1136" y="630" fill="${colors.cyan}" font-size="15" text-anchor="end">${esc(source)}</text></g></svg>`;
}

function bars(rows, { max = null, y = 220, height = 66 } = {}) {
  const measured = rows.filter(row => Number.isFinite(row.value));
  if (!measured.length) return orbit('—', 'Valores indisponíveis no registro');
  const ceiling = Math.max(max ?? 0, ...measured.map(row => Math.abs(row.value)), 1e-9);
  return measured.map((row, index) => {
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
  if (!entries.length) return orbit('—', 'Série indisponível no registro');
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
  const frame = (title, subtitle, body, source) => artFrame(title, subtitle, body, source, snapshot.version);
  if (id === 'summary') return frame('O Um retorna como leitura', 'Fecho lógico · validade demonstrada', orbit('1 = 1', 'Creditação pela natureza em aberto'), 'um_absoluto_selo.json');
  if (id === 'cosmos') return frame('Atlas dos ritos', 'O poder, as fontes e o veredito de cada rito', orbit('β', 'cosmologia · partículas · ondas · proveniência'), 'um_absoluto.json#core');
  if (id === 'quantum') {
    const value = stations.quantum || {};
    return frame('Pilar quântico', `${num(value.unique, 0)} setores únicos · ${num(value.configurations, 0)} configurações · cálculo, não medição`, lineChart(value.gammaStar, 'γ★ por configuração'), value.source);
  }
  if (id === 'custody') return frame('Cadeia de custódia', 'Integridade dos objetos disponíveis', hashChain(snapshot, 'Procedência e estado da conferência'), 'um_absoluto_selo.json');
  if (id === 'seal') return frame('Pacote de Hilbert', 'Integridade não é autorização de conversa', hashChain(snapshot, `result_hash · ${shortHash(snapshot.resultHash)}`), 'um_absoluto_selo_acom.json');
  if (id === 'coma') {
    const value = stations.coma || {};
    return frame('Coma · distância modular', `D_L = ${num(value.distanceMpc, 2)} Mpc · árbitro e degenereoscidade preservados`, bars([
      { label: 'TGL · predição', value: value.distanceMpc, display: `${num(value.distanceMpc, 2)} Mpc`, color: colors.gold },
      { label: 'Controle Planck', value: value.controlPlanckMpc, display: `${num(value.controlPlanckMpc, 2)} Mpc` },
      { label: 'FP inversa', value: value.referenceFpMpc, display: `${num(value.referenceFpMpc, 2)} Mpc` }
    ], { max: 125 }), value.source);
  }
  if (id === 'attractor') return frame('Grande Atrator', 'Unicidade na face finita · escala astrofísica não promovida', orbit('1 = 1', 'o título como teorema · a natureza pode revisar'), 'core.the_great_attractor');
  if (id === 'neutrino') {
    const value = stations.neutrino || {};
    return frame('Neutrino · massa m₂', `Tensão atual ${num(value.tensionSigma, 2)}σ · regra de morte a 5σ não satisfeita`, bars([
      { label: 'Predição TGL', value: value.predictedMeV, display: `${num(value.predictedMeV, 4)} meV`, color: colors.gold },
      { label: 'NuFIT pós-JUNO', value: value.observedMeV, display: `${num(value.observedMeV, 4)} meV` }
    ], { max: 10, y: 275, height: 90 }), value.source);
  }
  if (id === 'gw') return frame('Ecos e ondas gravitacionais', 'Matriz-S · amplitude prevista e nulos de template', Number.isFinite(stations.gw?.amplitude) ? wave(stations.gw.amplitude) : orbit('—', 'Amplitude indisponível no registro'), stations.gw?.source);
  if (id === 'lenses') {
    const value = stations.lenses || {};
    return frame('Lentes · poder da emenda', 'O gate de responsividade antes de qualquer UNDERPOWERED', bars([
      { label: 'Gap no limiar', value: value.gapAtThreshold, display: num(value.gapAtThreshold, 6), color: colors.red },
      { label: 'Gap em m = 1', value: value.gapAtM1, display: num(value.gapAtM1, 6), color: colors.gold }
    ], { max: 0.013, y: 275, height: 90 }), value.source);
  }
  if (id === 'h0') {
    const value = stations.h0 || {};
    return frame('H₀ · H0DN × BG1', `Primário ${num(value.primary?.zNull, 2)}σ · Cefeidas livres ${num(value.freeCepheids?.zNull, 2)}σ · teste não cego`, bars([
      { label: 'Primário · modelo publicado', value: value.primary?.zNull, display: `${num(value.primary?.zNull, 2)}σ contra o nulo`, color: colors.gold },
      { label: 'Cefeidas livres · ao lado', value: value.freeCepheids?.zNull, display: `${num(value.freeCepheids?.zNull, 2)}σ contra o nulo`, color: colors.cyan }
    ], { max: 7, y: 250, height: 80 }) + `<text x="64" y="500" fill="${colors.muted}" font-size="20">Z(K): ${num(value.primary?.zK, 2)}σ / ${num(value.freeCepheids?.zK, 2)}σ · retrodição sem ajuste · validade, não creditação</text><text x="64" y="544" fill="${colors.gold}" font-size="19">As duas linhas permanecem juntas · ${num(value.reservations?.length, 0)} ressalvas no registro</text>`, value.source);
  }
  if (id === 'bbn') return frame('Contexto cosmológico', 'Errata e origem no selo', orbit('β', 'Veredito no registro da edição'), stations.bbn?.source);
  if (id === 'ringdown') {
    const value = stations.ringdown || {};
    const { deltaTau, sigma, branchB } = value;
    return frame('Ringdown · dephasing', `${value.outcome || 'Estado indisponível'} · poder ${num(value.powerSigma, 2)}σ`, bars([
      { label: 'δτ medido', value: deltaTau, display: `${num(deltaTau, 4)} ± ${num(sigma, 4)}`, color: colors.gold },
      { label: 'Ramo B previsto', value: branchB, display: num(branchB, 4), color: colors.cyan }
    ], { max: 0.2, y: 275, height: 90 }), value.source);
  }
  return frame('Estação da Bancada', id, orbit('1', 'evidência e procedência'), snapshot.version);
}
