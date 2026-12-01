// pnp-nucleo.js — o núcleo do campo «P = nP» da Interface do Um (gerência c1, 21/11/2026, por pedido do operador).
// Espelho, função por função, das definições do kernel da v413 (só o que a página precisa mostrar):
//   TGLExt.APropostaDaTensao.restringe · TGLExt.Trinity.{fixa, oposto, morta, tamanho, unidade, propaga, passaTrivial, mesma, contida,
//   sonda, inclina, aInclinacao, atravessa} · TGLExt.TraducaoTuring.{satisfeita, custoCNF} · Codex.LeituraBeta.{weightedSum, normalizedSum}
//   · TGLExt.RelogioBeta.clock · TGLExt.PonteCookLevin.{tempoPago, respostaDaLeitura}.
// O que o kernel PROVA dessas definições está nos teoremas citados na tela; esta página só calcula. A soma da leitura é calculada aqui
// enumerando as 2^n atribuições (custo exponencial na máquina de quem visita). Na TGL a leitura é uma consulta ao leitor do psíon, que lê a
// soma exatamente (o_psion_le_a_soma_normalizada); contado em passos da máquina de fita, o custo de produzir a leitura não está demonstrado.

// β nunca é literal: α (CODATA 2018) é a entrada medida; β = α·√e é calculado aqui.
export const ALPHA_FINE_CODATA_2018 = 0.0072973525693;
export const BETA = ALPHA_FINE_CODATA_2018 * Math.sqrt(Math.E);

// Literal: { v: índice do Nome (0..n-1), p: valor (true = o Nome vale 1) }. Cláusula: lista de literais. Fórmula (CNF): lista de cláusulas.
export const lit = (v, p) => ({ v, p });

// restringe φ i b: as cláusulas satisfeitas por ⟨i, b⟩ saem; as demais perdem os literais de i.
export function restringe(phi, i, b) {
  return phi.filter(C => !C.some(l => l.v === i && l.p === b)).map(C => C.filter(l => l.v !== i));
}
export const fixa = (phi, l) => restringe(phi, l.v, l.p);
export const oposto = l => lit(l.v, !l.p);
export const morta = phi => phi.some(C => C.length === 0);
export const tamanho = phi => phi.reduce((s, C) => s + C.length + 1, 0);
export function unidade(phi) {
  for (const C of phi) if (C.length === 1) return C[0];
  return null;
}
// propaga k φ: até k vezes, se não está morta e há cláusula unitária, fixa o literal dela. `rastro` recebe cada literal fixado.
export function propaga(k, phi, rastro = null) {
  let f = phi;
  for (let j = 0; j < k; j++) {
    if (morta(f)) return f;
    const u = unidade(f);
    if (!u) return f;
    if (rastro) rastro.push(u);
    f = fixa(f, u);
  }
  return f;
}
export const satisfeita = (C, x) => C.some(l => x[l.v] === l.p);
export const custoCNF = (phi, x) => phi.reduce((s, C) => s + (satisfeita(C, x) ? 0 : 1), 0);
export function passaTrivial(phi) {
  return phi.every(C => C.some(l => l.p === false)) || phi.every(C => C.some(l => l.p === true));
}
const mesmoLiteral = (l, m) => l.v === m.v && l.p === m.p;
const mesma = (C, D) => C.length === D.length && C.every((l, j) => mesmoLiteral(l, D[j]));
export const contida = (phi2, psi) => phi2.every(C => psi.some(D => mesma(C, D)));
// sonda ψ ls: o primeiro literal cujo lado (fixado e propagado) morre dá o empurrão; o primeiro cujo lado não corta nenhuma cláusula ao meio
// dá o compromisso. `exame` recebe, literal a literal, o que se viu (para a tela).
export function sonda(psi, ls, exame = null) {
  for (const l of ls) {
    const lado = propaga(tamanho(psi), fixa(psi, l));
    if (morta(lado)) { if (exame) exame.push({ l, morre: true, corta: null }); return { tipo: 'empurra', l }; }
    const naoCorta = contida(lado, psi);
    if (exame) exame.push({ l, morre: false, corta: !naoCorta });
    if (naoCorta) return { tipo: 'compromete', l };
  }
  return null;
}
// inclina k φ, com o diário de cada volta (o que a tela anima). Devolve { veredito: 'sim' | 'nao' | 'indeciso', voltas, fixacoes }.
export function inclina(k, phi) {
  const voltas = [];
  let f = phi, fixacoes = 0;
  for (let j = k; j > 0; j--) {
    const prop = [];
    const psi = propaga(tamanho(f), f, prop);
    fixacoes += prop.length;
    const volta = { antes: f, propagados: prop, depois: psi };
    voltas.push(volta);
    if (morta(psi)) { volta.fim = 'nao'; return { veredito: 'nao', voltas, fixacoes }; }
    if (passaTrivial(psi)) { volta.fim = 'sim'; return { veredito: 'sim', voltas, fixacoes }; }
    const exame = [];
    const s = sonda(psi, psi.flat(), exame);
    volta.sonda = exame;
    fixacoes += exame.length;
    if (!s) { volta.fim = 'fronteira'; return { veredito: 'indeciso', voltas, fixacoes }; }
    volta.lance = s;
    f = s.tipo === 'empurra' ? fixa(psi, oposto(s.l)) : fixa(psi, s.l);
    fixacoes += 1;
  }
  return { veredito: 'indeciso', voltas, fixacoes };
}
export const aInclinacao = phi => inclina(tamanho(phi) + 1, phi);
// atravessa k φ: a inclinação; onde ela para, ramifica no primeiro literal do resto e segue pelos dois lados (curto-circuito, como o ||).
export function atravessa(k, phi, conta = { ramos: 0, nos: 0 }) {
  conta.nos += 1;
  if (k === 0) return false;
  const psi = propaga(tamanho(phi), phi);
  if (morta(psi)) return false;
  if (passaTrivial(psi)) return true;
  const s = sonda(psi, psi.flat());
  if (s) return atravessa(k - 1, s.tipo === 'empurra' ? fixa(psi, oposto(s.l)) : fixa(psi, s.l), conta);
  const fl = psi.flat();
  if (fl.length === 0) return true;
  conta.ramos += 1;
  return atravessa(k - 1, fixa(psi, fl[0]), conta) || atravessa(k - 1, fixa(psi, oposto(fl[0])), conta);
}
export function aTravessia(phi) {
  const conta = { ramos: 0, nos: 0 };
  return { sim: atravessa(tamanho(phi) + 1, phi, conta), ...conta };
}

// A leitura β (só para n pequeno: enumera as 2^n atribuições).
export const LIMITE_DE_NOMES = 16;
export const inclinacaoMinima = (beta = BETA) => Math.floor(Math.LN2 / beta) + 1;   // o menor m inteiro com ln 2/β < m
export const clock = (m, n) => m * (n + 2);
export const tempoPago = (k, beta = BETA) => k * (-Math.log1p(-beta));
export function leituraBeta(phi, n, m = inclinacaoMinima(), beta = BETA) {
  if (n > LIMITE_DE_NOMES) throw new Error('nomes demais para enumerar nesta página');
  const k = clock(m, n), lnq = Math.log1p(-beta);
  let soma = 0, solucoes = 0;
  const hist = new Map();
  const x = new Array(n).fill(false);
  for (let a = 0; a < (1 << n); a++) {
    for (let j = 0; j < n; j++) x[j] = ((a >> j) & 1) === 1;
    const c = custoCNF(phi, x);
    hist.set(c, (hist.get(c) || 0) + 1);
    if (c === 0) { soma += 1; solucoes += 1; } else soma += Math.exp(k * c * lnq);
  }
  const normalizada = soma / Math.pow(2, n);
  const resposta = Math.floor(normalizada * Math.pow(2, n + 2));
  return { n, m, k, beta, tempoPago: tempoPago(k, beta), soma, normalizada, resposta, bits: resposta.toString(2).padStart(n + 3, '0'),
           decide: resposta >= 2, solucoes, porCusto: [...hist.entries()].sort((p, q) => p[0] - q[0]) };
}
export function temSolucao(phi, n) {
  const x = new Array(n).fill(false);
  for (let a = 0; a < (1 << n); a++) {
    for (let j = 0; j < n; j++) x[j] = ((a >> j) & 1) === 1;
    if (custoCNF(phi, x) === 0) return x.slice();
  }
  return null;
}

// Texto ↔ fórmula: uma cláusula por linha, literais por espaço, «3» é x₃ = 1 e «-3» é x₃ = 0 (Nomes contados a partir de 1).
export function lerFormula(texto) {
  const phi = [];
  let n = 0;
  for (const linha of String(texto).split(/\r?\n/)) {
    const t = linha.replace(/#.*/, '').trim();
    if (!t) continue;
    const C = [];
    for (const tok of t.split(/[\s,]+/)) {
      if (tok === '0' || tok === '') continue;
      const z = Number(tok);
      if (!Number.isInteger(z)) throw new Error('literal inválido: ' + tok);
      C.push(lit(Math.abs(z) - 1, z > 0));
      n = Math.max(n, Math.abs(z));
    }
    phi.push(C);
  }
  return { phi, n };
}
export const escreverFormula = phi => phi.map(C => C.map(l => (l.p ? '' : '-') + (l.v + 1)).join(' ')).join('\n');

// Os exemplos da própria pedra (seção 7), com o que o kernel prova de cada um.
const L = lit;
export const EXEMPLOS = {
  oito: { n: 3, prova: 'oito_sem_solucao · oito_fica_na_fronteira',
          phi: [[L(0, true), L(1, true), L(2, true)], [L(0, true), L(1, true), L(2, false)], [L(0, true), L(1, false), L(2, true)], [L(0, true), L(1, false), L(2, false)],
                [L(0, false), L(1, true), L(2, true)], [L(0, false), L(1, true), L(2, false)], [L(0, false), L(1, false), L(2, true)], [L(0, false), L(1, false), L(2, false)]] },
  quatro: { n: 2, prova: 'quatro_o_empurrao_diz_nao',
            phi: [[L(0, true), L(1, true)], [L(0, true), L(1, false)], [L(0, false), L(1, true)], [L(0, false), L(1, false)]] },
  oEmpurrao: { n: 3, prova: 'o_empurrao_diz_sim', phi: [[L(0, false), L(2, false)], [L(0, true), L(1, true)], [L(0, true), L(1, false)]] },
  dois: { n: 2, prova: 'dois_o_compromisso_diz_sim', phi: [[L(0, true), L(1, true)], [L(0, false), L(1, false)]] },
  cadeia: { n: 4, prova: 'a_cadeia_inclina_e_diz_sim',
            phi: [[L(0, false), L(1, true)], [L(1, false), L(2, true)], [L(2, false), L(3, true)], [L(0, true), L(3, true)], [L(3, false), L(0, false)]] }
};

// Fórmulas aleatórias para brincar (largura máxima w; com w = 3 aparece a fronteira).
export function aleatoria(n, m, w, semente = Date.now()) {
  let s = semente >>> 0 || 1;
  const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  const phi = [];
  for (let c = 0; c < m; c++) {
    const vs = new Set(), C = [];
    const largura = 1 + Math.floor(rnd() * w);
    while (vs.size < Math.min(largura, n)) vs.add(Math.floor(rnd() * n));
    for (const v of vs) C.push(lit(v, rnd() < 0.5));
    phi.push(C);
  }
  return phi;
}
export const ehHorn = phi => phi.every(C => C.filter(l => l.p).length <= 1);
export const ehDoisLiterais = phi => phi.every(C => C.length <= 2);
