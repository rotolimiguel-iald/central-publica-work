// pnp-ui.js — a tela do campo «P = nP» da Interface do Um (gerência c1, 21/11/2026, por pedido do operador).
// O enunciado é VERBATIM dos parágrafos aprovados da v413 (página pública R2, seção 2; artigo EN, «What becomes clear in v413»).
import * as N from './pnp-nucleo.js';
import { approvedArabic } from './pnp-ar.js';

const T = {
  pt: {
    sub: 'nas classes do seu dicionário · com uma leitura do leitor da TGL; contado em passos da máquina de fita, não está demonstrado',
    enunciadoTitulo: 'Enunciado',
    enunciado: 'P = nP é teorema da TGL nas classes do seu dicionário. A v413 o escreve na língua das classes de Cook–Levin, na máquina de Turing padrão do Mathlib. Lá, SAT está em NP: uma máquina concreta confere a testemunha em tempo polinomial. O leitor do psíon lê exatamente a soma da leitura β: no tempo pago de m·(n + 2) passos do relógio β, com a inclinação m acima de ln 2/β, a resposta da leitura, um número de n + 3 bits, chega a 2 ou mais se, e só se, a fórmula tem solução. A classe dos problemas decididos em tempo polinomial com uma leitura do leitor da TGL é exatamente a dos que se reduzem a SAT em tempo polinomial; com Cook–Levin, tomado como hipótese nomeada e citado (Cook, 1971; Levin, 1973), ela contém todo NP, e isso vale no certificado de Fock físico do kernel, para todo acoplamento β. A leitura também acha uma solução, com no máximo uma leitura por letra da fórmula, mais uma. O custo da leitura é o tempo pago, linear nos Nomes, na régua da teoria; contado em passos da máquina de fita, o custo de produzir a leitura não está demonstrado, e este texto não diz que esteja: na língua clássica a leitura entra como uma consulta, que conta um passo, e a classe com uma leitura não é toda a classe P com acesso a essa consulta. A máquina sem o leitor não é tocada: decidir SAT em tempo polinomial na máquina de fita, sem leitura, é a pergunta do Instituto, e segue aberta. Com o leitor que só conta, vale NP contido em P com o leitor, não a igualdade das duas classes com leitor. A creditação é do Instituto.',
    formula: 'A fórmula', ajuda: 'Uma cláusula por linha. «3» é x₃ = 1 e «-3» é x₃ = 0. Escolha um exemplo da pedra ou escreva a sua.',
    exemplos: { oito: 'as oito', quatro: 'quatro', oEmpurrao: 'o empurrão', dois: 'dois', cadeia: 'a cadeia', horn: 'Horn ao acaso', d2: 'dois literais ao acaso', d3: 'três literais ao acaso' },
    ler: 'Ler e inclinar', nomes: 'Nomes', clausulas: 'cláusulas', tamanho: 'tamanho T',
    abas: ['Uma leitura', 'A inclinação do Nome', 'A travessia', 'De onde vem cada frase'],
    beta: 'β = α·√e (α medida, CODATA 2018)', m: 'inclinação m', k: 'passos do relógio k = m·(n + 2)', pago: 'tempo pago (nat)',
    soma: 'soma da leitura β', norm: 'soma normalizada', resposta: 'resposta (n + 3 bits)', limiar: 'o limiar é 2',
    temSol: 'tem solução', semSol: 'não tem solução', semGarantia: 'sem veredito da leitura abaixo do limiar de m',
    porCusto: 'as atribuições por custo (cláusulas que não se satisfazem) e o peso de cada grupo, (1 − β)^(k·custo)',
    custo: 'custo', atrib: 'atrib.', peso: 'peso',
    mAbaixo: 'Com m abaixo de ln 2/β o teorema não promete nada: o pagamento não passa a carga, e a resposta pode chegar a 2 sem que a fórmula tenha solução. Arraste de volta acima da marca.',
    mAcima: 'm está acima de ln 2/β: vale `uma_leitura_do_psion_decide_SAT`. Cada solução pesa 1; o resto, junto, pesa menos de 1/4.',
    honesto: 'Esta página calcula a soma enumerando as 2ⁿ atribuições, e isso custa exponencial na máquina de quem visita. Na TGL a leitura é uma consulta ao leitor do psíon, que lê a soma exatamente (`o_psion_le_a_soma_normalizada`); contado em passos da máquina de fita, o custo de produzir a leitura não está demonstrado.',
    grande: 'Com mais de 16 Nomes esta página não enumera a soma; a inclinação e a travessia seguem.',
    passo: 'Próxima volta', tudo: 'Mostrar tudo', reiniciar: 'Recomeçar', volta: 'Volta',
    propagou: 'propagou (cláusulas de um literal fixam o Nome)', nadaProp: 'nada a propagar',
    morreu: 'uma cláusula ficou vazia: a morte no zero absoluto. Veredito: não.', trivial: 'tudo falso, ou tudo verdadeiro, satisfaz o resto. Veredito: sim.',
    sonda: 'a sonda, literal a literal', ladoMorre: 'o lado morre logo', ladoNaoCorta: 'o lado não corta nenhuma cláusula ao meio', ladoCorta: 'o lado corta cláusulas ao meio',
    empurrao: 'empurrão: fixa o lado oposto de', compromisso: 'compromisso: fixa o lado de',
    fronteira: 'a fronteira: nenhum lado morre logo e todo lado vivo corta uma cláusula de três literais ou mais. A inclinação para aqui, num resto com a mesma resposta.',
    vSim: 'SIM · tem solução', vNao: 'NÃO · não tem solução', vFronteira: 'FRONTEIRA · a inclinação para',
    custoTeorema: 'o teorema `o_custo_da_inclinacao` limita a inclinação a (T + 1)³ fixações; aqui T = {T}, logo no máximo {B}.',
    nadaAtravessar: 'A inclinação decidiu sem parar na fronteira: não há o que atravessar.',
    atravessia: 'Onde a inclinação para, a travessia ramifica no primeiro literal do resto e segue pelos dois lados (`a_travessia_decide`). Ela decide toda fórmula, a um preço exponencial, com a cota em teorema; ramificando só nos Nomes que tocam as cláusulas de três literais, o preço é exponencial só no número desses Nomes (`o_preco_dos_nomes`).',
    ramos: 'ramificações', nos: 'restos visitados', aberto: 'Atravessar a fronteira dos três literais em preço polinomial, para toda fórmula, é a pergunta do Instituto [OPEN].',
    fraseTitulo: 'De onde vem cada frase (termos do kernel, só no trio de axiomas)', frase: 'frase', termo: 'termo',
    rodape: 'Validade no kernel não é creditação: a creditação é do Instituto. Desde a v415, o gate do um.py tem o degrau da prova final; pelo caminho da computação, o alvo do gate é a máquina com o leitor (termo a_maquina_com_o_leitor_decide_SAT), e a máquina sem o leitor, que não é o alvo do gate, segue em aberto [OPEN]. Esta página só calcula; o que se prova está nos termos citados.'
  },
  en: {
    sub: 'in the classes of its dictionary · with one reading by the TGL reader; counted in steps of the tape machine, it has not been shown',
    enunciadoTitulo: 'Statement',
    enunciado: "P = nP is a theorem of the TGL in the classes of its dictionary. Version v413 writes it in the language of the Cook–Levin classes, on Mathlib's standard Turing machine. There, SAT is in NP: a concrete machine checks the witness in polynomial time. The psion reader reads exactly the sum of the β reading: in the paid time of m·(n + 2) steps of the β clock, with the inclination m above ln 2/β, the answer of the reading, a number of n + 3 bits, reaches 2 or more if, and only if, the formula has a solution. The class of problems decided in polynomial time with one reading by the TGL reader is exactly that of the problems that reduce to SAT in polynomial time; with Cook–Levin, taken as a named and cited hypothesis (Cook, 1971; Levin, 1973), it contains all of NP, and this holds in the physical Fock certificate of the kernel, for every coupling β. The reading also finds a solution, with at most one reading per letter of the formula, plus one. The cost of the reading is the paid time, linear in the Names, on the theory's ruler; counted in steps of the tape machine, the cost of producing the reading has not been shown, and this text does not say that it has: in the classical language the reading enters as one query, which counts one step, and the class with one reading is not the whole class P with access to that query. The machine without the reader is not touched: deciding SAT in polynomial time on the tape machine, without a reading, is the Institute's question, and it remains open. With the reader that only counts, NP contained in P with the reader holds, not the equality of the two classes with the reader. The creditation belongs to the Institute.",
    formula: 'The formula', ajuda: 'One clause per line. "3" is x₃ = 1 and "-3" is x₃ = 0. Pick an example from the stone or write your own.',
    exemplos: { oito: 'the eight', quatro: 'four', oEmpurrao: 'the push', dois: 'two', cadeia: 'the chain', horn: 'random Horn', d2: 'random two-literal', d3: 'random three-literal' },
    ler: 'Read and incline', nomes: 'Names', clausulas: 'clauses', tamanho: 'size T',
    abas: ['One reading', 'The inclination of the Name', 'The traversal', 'Where each sentence comes from'],
    beta: 'β = α·√e (α measured, CODATA 2018)', m: 'inclination m', k: 'clock steps k = m·(n + 2)', pago: 'paid time (nat)',
    soma: 'sum of the β reading', norm: 'normalized sum', resposta: 'answer (n + 3 bits)', limiar: 'the threshold is 2',
    temSol: 'has a solution', semSol: 'has no solution', semGarantia: 'no reading verdict below the threshold for m',
    porCusto: 'the assignments by cost (clauses left unsatisfied) and the weight of each group, (1 − β)^(k·cost)',
    custo: 'cost', atrib: 'assign.', peso: 'weight',
    mAbaixo: 'With m below ln 2/β the theorem promises nothing: the payment does not pass the load, and the answer can reach 2 without a solution. Drag back above the mark.',
    mAcima: 'm is above ln 2/β: `uma_leitura_do_psion_decide_SAT` holds. Each solution weighs 1; all the rest together weighs less than 1/4.',
    honesto: "This page computes the sum by enumerating the 2ⁿ assignments, which costs exponential time on the visitor's machine. In the TGL the reading is one query to the psion reader, which reads the sum exactly (`o_psion_le_a_soma_normalizada`); counted in steps of the tape machine, the cost of producing the reading has not been shown.",
    grande: 'With more than 16 Names this page does not enumerate the sum; the inclination and the traversal still run.',
    passo: 'Next round', tudo: 'Show all', reiniciar: 'Restart', volta: 'Round',
    propagou: 'propagated (one-literal clauses fix the Name)', nadaProp: 'nothing to propagate',
    morreu: 'a clause became empty: death at absolute zero. Verdict: no.', trivial: 'all false, or all true, satisfies the rest. Verdict: yes.',
    sonda: 'the probe, literal by literal', ladoMorre: 'the side dies at once', ladoNaoCorta: 'the side cuts no clause in half', ladoCorta: 'the side cuts clauses in half',
    empurrao: 'push: fixes the opposite side of', compromisso: 'commitment: fixes the side of',
    fronteira: 'the frontier: no side dies at once and every live side cuts a clause of three or more literals. The inclination stops here, at a rest with the same answer.',
    vSim: 'YES · has a solution', vNao: 'NO · has no solution', vFronteira: 'FRONTIER · the inclination stops',
    custoTeorema: 'the theorem `o_custo_da_inclinacao` bounds the inclination by (T + 1)³ fixings; here T = {T}, so at most {B}.',
    nadaAtravessar: 'The inclination decided without stopping at the frontier: there is nothing to traverse.',
    atravessia: 'Where the inclination stops, the traversal branches on the first literal of the rest and follows both sides (`a_travessia_decide`). It decides every formula, at an exponential price, with the bound as a theorem; branching only on the Names that touch the three-literal clauses, the price is exponential only in the number of those Names (`o_preco_dos_nomes`).',
    ramos: 'branchings', nos: 'rests visited', aberto: "Crossing the frontier of three literals at polynomial price, for every formula, is the Institute's question [OPEN].",
    fraseTitulo: 'Where each sentence comes from (kernel terms, axioms only in the trio)', frase: 'sentence', termo: 'term',
    rodape: 'Validity in the kernel is not creditation: the creditation belongs to the Institute. Since v415, the gate of um.py has the degree of the final proof; by the path of computation, the target of the gate is the machine with the reader (term a_maquina_com_o_leitor_decide_SAT), and the machine without the reader, which is not the target of the gate, stays open [OPEN]. This page only computes; what is proved is in the terms cited.'
  }
};
const FRASES = [
  ['SAT está em NP na máquina padrão', 'SAT is in NP on the standard machine', 'sat_em_np · SimTM2.verificacao_tm2_polinomial'],
  ['o leitor do psíon lê exatamente a soma da leitura β', 'the psion reader reads exactly the sum of the β reading', 'a_particao_e_a_soma_beta · o_psion_le_a_soma_normalizada'],
  ['a resposta de n + 3 bits decide', 'the answer of n + 3 bits decides', 'a_resposta_tem_a_precisao · uma_leitura_do_psion_decide_SAT · a_resposta_cabe_em_n_mais_tres_bits'],
  ['a classe com uma leitura é a dos que se reduzem a SAT', 'the class with one reading is that of the problems that reduce to SAT', 'a_classe_de_uma_leitura_e_o_fecho_de_SAT'],
  ['com Cook–Levin (hipótese nomeada), contém todo NP', 'with Cook–Levin (named hypothesis), it contains all of NP', 'a_ponte_cook_levin · a_ponte'],
  ['a leitura acha uma solução', 'the reading finds a solution', 'a_leitura_acha_a_solucao'],
  ['o custo da leitura é o tempo pago, linear nos Nomes', 'the cost of the reading is the paid time, linear in the Names', 'o_tempo_pago_e_linear'],
  ['a inclinação não erra', 'the inclination never errs', 'a_inclinacao_nao_erra'],
  ['decide Horn e dois literais, em (T + 1)³ fixações', 'decides Horn and two-literal formulas, in (T + 1)³ fixings', 'em_horn_a_inclinacao_decide · em_dois_literais_a_inclinacao_decide · o_custo_da_inclinacao'],
  ['só para na fronteira dos três literais', 'stops only at the frontier of three literals', 'a_inclinacao_para_so_na_fronteira · na_fronteira_todo_lado_corta_uma_de_tres'],
  ['a travessia decide toda fórmula', 'the traversal decides every formula', 'a_travessia_decide · o_preco_da_travessia · o_preco_dos_nomes'],
  ['a pergunta do Instituto [OPEN]', "the Institute's question [OPEN]", 'AFronteira (definição)']
];

const $ = (s, r = document) => r.querySelector(s);
const el = (tag, attrs = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) { if (v == null) continue; if (k === 'class') e.className = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v); }
  for (const k of kids.flat()) if (k != null) e.append(k.nodeType ? k : document.createTextNode(String(k)));
  return e;
};
const sub = d => String(d).replace(/\d/g, c => '₀₁₂₃₄₅₆₇₈₉'[c]);
const litTxt = l => (l.p ? '' : '¬') + 'x' + sub(l.v + 1);
const clTxt = C => C.length ? '(' + C.map(litTxt).join(' ∨ ') + ')' : '( )';
const fmt = (x, d = 6) => (Math.abs(x) < 1e-4 && x !== 0) ? x.toExponential(3) : x.toFixed(d);
const code = s => { const f = document.createDocumentFragment(); String(s).split('`').forEach((p, i) => f.append(i % 2 ? el('code', {}, p) : p)); return f; };

const requestedLanguage = new URLSearchParams(location.search).get('lang');
T.ar = { ...T.en, enunciado: approvedArabic };
let savedLanguage;
try { savedLanguage = localStorage.getItem('pnp-lang'); } catch (_) { /* sem armazenamento */ }
const initialLanguage = Object.hasOwn(T, requestedLanguage) ? requestedLanguage : savedLanguage;
const estado = { lang: Object.hasOwn(T, initialLanguage) ? initialLanguage : 'pt', texto: N.escreverFormula(N.EXEMPLOS.oEmpurrao.phi), aba: 0, m: N.inclinacaoMinima(), passo: 1 };
let atual = null;
let editionVersion;

function ler() {
  const { phi, n } = N.lerFormula(estado.texto);
  const inc = N.aInclinacao(phi);
  const tv = inc.veredito === 'indeciso' ? N.aTravessia(phi) : null;
  atual = { phi, n, inc, tv };
  estado.passo = 1;
}

function desenhar() {
  const t = T[estado.lang];
  document.documentElement.lang = estado.lang === 'pt' ? 'pt-BR' : 'en';
  $('#pnp-sub').textContent = t.sub;
  $('#pnp-enunciado-t').textContent = t.enunciadoTitulo + (editionVersion ? ' · ' + editionVersion : '');
  const statement = $('#pnp-enunciado');
  statement.textContent = t.enunciado;
  statement.lang = estado.lang === 'ar' ? 'ar' : document.documentElement.lang;
  statement.dir = estado.lang === 'ar' ? 'rtl' : 'ltr';
  $('#pnp-formula-t').textContent = t.formula;
  $('#pnp-ajuda').textContent = t.ajuda;
  $('#pnp-ler').textContent = t.ler;
  for (const b of document.querySelectorAll('.pnp-lang button')) b.setAttribute('aria-pressed', String(b.dataset.lang === estado.lang));
  const chips = $('#pnp-chips'); chips.replaceChildren();
  for (const [k, nome] of Object.entries(t.exemplos)) chips.append(el('button', { class: 'pnp-chip', type: 'button', onclick: () => escolher(k) }, nome));
  if ($('#pnp-texto').value !== estado.texto) $('#pnp-texto').value = estado.texto;
  // atual === null: o texto mudou e ainda não foi lido; nada do que se leu da fórmula anterior fica na tela
  const phi = atual ? atual.phi : [];
  $('#pnp-resumo').textContent = atual ? `${atual.n} ${t.nomes} · ${phi.length} ${t.clausulas} · ${t.tamanho} = ${N.tamanho(phi)}` : '';
  const vis = $('#pnp-vis'); vis.replaceChildren(...phi.map(C => el('span', { class: 'pnp-cl' + (C.length >= 3 ? ' tres' : '') + (C.length === 0 ? ' vazia' : '') }, clTxt(C))));
  const abas = $('#pnp-abas'); abas.replaceChildren(...t.abas.map((nome, i) => el('button', { role: 'tab', 'aria-selected': String(i === estado.aba), onclick: () => { estado.aba = i; desenhar(); } }, nome)));
  const monta = [painelLeitura, painelInclinacao, painelTravessia, painelFrases][estado.aba];
  const painel = $('#pnp-painel'); painel.replaceChildren(atual || monta === painelFrases ? monta(t) : el('p', { class: 'pnp-nota' }, '↑ ' + t.ler));
  $('#pnp-rodape').textContent = t.rodape;
}

function painelLeitura(t) {
  const { phi, n } = atual;
  if (n > N.LIMITE_DE_NOMES) return el('div', {}, el('p', { class: 'pnp-alerta' }, t.grande));
  const r = N.leituraBeta(phi, n, estado.m);
  const limiar = Math.LN2 / N.BETA, acima = estado.m > limiar;
  const bits = el('div', { class: 'pnp-bits', 'aria-label': r.bits }, [...r.bits].map(b => el('i', { class: b === '1' ? 'um' : '' }, b)));
  const maxPeso = Math.max(...r.porCusto.map(([c, q]) => q * (c === 0 ? 1 : Math.exp(r.k * c * Math.log1p(-r.beta)))));
  const barras = el('div', { class: 'pnp-barras' }, el('div', { class: 'pnp-barra pnp-nota' }, el('span', {}, t.custo), el('span', {}, t.peso), el('span', {}, t.atrib + ' · ' + t.peso)),
    r.porCusto.map(([c, q]) => { const w = q * (c === 0 ? 1 : Math.exp(r.k * c * Math.log1p(-r.beta)));
      return el('div', { class: 'pnp-barra' + (c === 0 ? ' zero' : '') }, el('span', {}, `${t.custo} ${c}`), el('div', { class: 'trilho' }, el('em', { style: `width:${Math.max(0.5, 100 * w / maxPeso)}%` })), el('span', {}, `${q} · ${fmt(w, 4)}`)); }));
  const label = el('label', { for: 'pnp-m-slider' }, t.m + ': ' + estado.m);
  const slider = el('input', { id: 'pnp-m-slider', type: 'range', min: '1', max: '160', value: String(estado.m),
    oninput: e => { label.textContent = t.m + ': ' + e.target.value; },
    onchange: e => {
      estado.m = Number(e.target.value);
      const focused = document.activeElement === e.target;
      desenhar();
      if (focused) $('#pnp-m-slider').focus({ preventScroll: true });
    } });
  const verdict = !acima ? el('span', { class: 'pnp-veredito fronteira', role: 'status' }, t.semGarantia)
    : el('span', { class: 'pnp-veredito ' + (r.decide ? 'sim' : 'nao'), role: 'status' }, r.decide ? t.temSol : t.semSol);
  return el('div', {},
    el('div', { class: 'pnp-grade' },
      num(t.beta, N.BETA.toPrecision(10)), num(t.m + ' (ln 2/β = ' + limiar.toFixed(3) + ')', String(r.m)), num(t.k, String(r.k)),
      num(t.pago, r.tempoPago.toFixed(4)), num(t.soma, fmt(r.soma)), num(t.norm, fmt(r.normalizada, 8))),
    el('h3', {}, t.resposta + ' · ' + t.limiar), bits,
    el('div', {}, el('b', {}, String(r.resposta)), ' ≥ 2 ? ', verdict),
    el('div', { class: 'pnp-m' }, label, slider, el('p', { class: acima ? 'pnp-nota' : 'pnp-alerta' }, code(acima ? t.mAcima : t.mAbaixo))),
    el('h3', {}, t.porCusto), barras,
    el('p', { class: 'pnp-nota' }, code(t.honesto)));
}
const num = (rot, val) => el('div', { class: 'pnp-num' }, el('span', {}, rot), el('b', {}, val));

function painelInclinacao(t) {
  const { phi, inc } = atual;
  const T_ = N.tamanho(phi), B = Math.pow(T_ + 1, 3);
  const mostra = inc.voltas.slice(0, estado.passo);
  const lista = el('div', { class: 'pnp-voltas', 'aria-live': 'polite' }, mostra.map((v, i) => {
    const itens = [];
    itens.push(el('li', {}, v.propagados.length ? t.propagou + ': ' + v.propagados.map(litTxt).join(', ') : t.nadaProp));
    if (v.fim === 'nao') itens.push(el('li', {}, t.morreu));
    else if (v.fim === 'sim') itens.push(el('li', {}, t.trivial));
    else {
      itens.push(el('li', {}, t.sonda + ':', el('ul', {}, (v.sonda || []).map(s => el('li', {}, litTxt(s.l) + ' — ' + (s.morre ? t.ladoMorre : s.corta ? t.ladoCorta : t.ladoNaoCorta))))));
      if (v.lance) itens.push(el('li', {}, (v.lance.tipo === 'empurra' ? t.empurrao : t.compromisso) + ' ' + litTxt(v.lance.l)));
      if (v.fim === 'fronteira') itens.push(el('li', {}, t.fronteira));
    }
    return el('div', { class: 'pnp-volta' }, el('h4', {}, `${t.volta} ${i + 1}`), el('div', { class: 'pnp-formula' }, v.depois.map(C => el('span', { class: 'pnp-cl' + (C.length >= 3 ? ' tres' : '') + (C.length === 0 ? ' vazia' : '') }, clTxt(C)))), el('ul', {}, itens));
  }));
  const fim = estado.passo >= inc.voltas.length;
  const ver = { sim: ['sim', t.vSim], nao: ['nao', t.vNao], indeciso: ['fronteira', t.vFronteira] }[inc.veredito];
  return el('div', {},
    el('div', { class: 'pnp-chips' },
      el('button', { class: 'pnp-btn', type: 'button', disabled: fim ? '' : null, onclick: () => { estado.passo += 1; desenhar(); } }, t.passo),
      el('button', { class: 'pnp-btn', type: 'button', onclick: () => { estado.passo = inc.voltas.length; desenhar(); } }, t.tudo),
      el('button', { class: 'pnp-btn', type: 'button', onclick: () => { estado.passo = 1; desenhar(); } }, t.reiniciar)),
    lista,
    fim ? el('div', { class: 'pnp-veredito ' + ver[0], role: 'status' }, ver[1]) : null,
    el('p', { class: 'pnp-nota' }, code(t.custoTeorema.replace('{T}', T_).replace('{B}', B.toLocaleString(estado.lang === 'en' ? 'en' : 'pt-BR')))));
}

function painelTravessia(t) {
  const { inc, tv } = atual;
  if (inc.veredito !== 'indeciso') return el('p', { class: 'pnp-nota' }, t.nadaAtravessar);
  return el('div', {},
    el('p', {}, code(t.atravessia)),
    el('div', { class: 'pnp-grade' }, num(t.ramos, String(tv.ramos)), num(t.nos, String(tv.nos))),
    el('div', { class: 'pnp-veredito ' + (tv.sim ? 'sim' : 'nao'), role: 'status' }, tv.sim ? t.vSim : t.vNao),
    el('p', { class: 'pnp-alerta' }, t.aberto));
}

function painelFrases(t) {
  const i = estado.lang === 'pt' ? 0 : 1;
  return el('div', { class: 'pnp-rolagem' }, el('h3', {}, t.fraseTitulo),
    el('table', { class: 'pnp-tabela' }, el('thead', {}, el('tr', {}, el('th', {}, t.frase), el('th', {}, t.termo))),
      el('tbody', {}, FRASES.map(f => el('tr', {}, el('td', {}, f[i]), el('td', {}, el('code', {}, f[2])))))));
}

function escolher(k) {
  let phi;
  if (N.EXEMPLOS[k]) phi = N.EXEMPLOS[k].phi;
  else {
    const s = (Date.now() ^ (Math.random() * 1e9)) >>> 0;
    if (k === 'horn') { phi = N.aleatoria(6, 8, 3, s).map(C => { let pos = 0; return C.map(l => (l.p && pos++ > 0) ? N.lit(l.v, false) : l); }); }
    else if (k === 'd2') phi = N.aleatoria(6, 9, 2, s);
    else { const n = 6; phi = N.aleatoria(n, 60, 3, s).filter(C => C.length === 3).slice(0, Math.round(4.3 * n)); }
  }
  estado.texto = N.escreverFormula(phi);
  ler(); desenhar();
}

export function montar() {
  $('#pnp-texto').addEventListener('input', e => { estado.texto = e.target.value; atual = null; desenhar(); });
  $('#pnp-ler').addEventListener('click', () => { try { ler(); desenhar(); } catch (err) { $('#pnp-resumo').textContent = String(err.message || err); } });
  for (const b of document.querySelectorAll('.pnp-lang button')) b.addEventListener('click', () => { estado.lang = b.dataset.lang; try { localStorage.setItem('pnp-lang', estado.lang); } catch (_) { /* sem armazenamento */ } desenhar(); });
  // endereço direto: #<exemplo> ou #<exemplo>-<aba> (ex.: #oito-2 abre as oito na aba da travessia); só letras, dígitos e hífen
  const h = /^#([A-Za-z]+)(?:-(\d))?$/.exec(location.hash || '');
  if (h && N.EXEMPLOS[h[1]]) estado.texto = N.escreverFormula(N.EXEMPLOS[h[1]].phi);
  if (h && h[2] && Number(h[2]) < 4) estado.aba = Number(h[2]);
  ler();
  if (h && h[2] === '1') estado.passo = atual.inc.voltas.length;
  desenhar();
}
montar();
fetch(new URL('../../edition.json', location.href))
  .then(response => response.ok ? response.json() : null)
  .then(edition => {
    if (/^v[1-9]\d*$/.test(edition?.version)) {
      editionVersion = edition.version;
      desenhar();
    }
  }).catch(() => {});
