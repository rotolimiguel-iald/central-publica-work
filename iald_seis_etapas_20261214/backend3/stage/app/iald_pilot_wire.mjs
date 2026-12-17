// Ψ-NET v1. No provider, credentials, DOM storage or retry of chat submissions.
import {PROTOCOL as LEGACY, CODEC, REQUEST_LIMIT, WIRE_LIMIT, strictJSON,
        prepareRequest, WireError} from './chat_wire_codec.mjs';

export const PROTOCOL = 'iald-psi-net/1', PROFILE = 'acom-exact-ref/1';
const BLOCK = 524288, TTL = 900, LIMIT = 12;
const encoder = new TextEncoder();
const bytes = s => encoder.encode(s);
const json = obj => bytes(JSON.stringify(obj));
const need = (ok, code) => { if (!ok) throw new WireError(code); };
const hex = s => typeof s === 'string' && /^[a-f0-9]{64}$/.test(s);
const same = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);
const hash = async raw => [...new Uint8Array(await crypto.subtle.digest('SHA-256', raw))]
  .map(n => n.toString(16).padStart(2, '0')).join('');
const now = () => performance.now();
let recentLink; // A single volatile estimate. No content, references or cross-scope reuse.
function previousLink(account, conversation, at) {
  const sample = recentLink;
  return sample && sample.account === account && sample.conversation === conversation &&
    at >= sample.at && at-sample.at < 300000 ? sample.link : {};
}
function remember(account, conversation, at, planMs, samples) {
  if (!(planMs > 0 && planMs < 20000) || samples.length < 2) return;
  const rates = samples.map(s => s.bytes * 1000 / (s.ms-planMs))
    .filter(x => Number.isFinite(x) && x > 0).sort((a,b) => a-b);
  if (rates.length < 2) return;
  recentLink = {account,conversation,at,link:{rttMs:planMs,
    bytesPerSecond:rates[Math.floor(rates.length/2)]}};
}

// Explicit scenario until the caller supplies measured link parameters.
// Do not mistake navigator.connection.downlink for an upload rate.
const defaults = Object.freeze({bytesPerSecond: 125000, rttMs: 80, headers: 900,
  restoreMs: 3, blockMs: 4, marginMs: 2});
export function estimate({legacyBytes, finalBytes, extraMs, controlBytes = 0, rounds = 0,
                          missing = 0, measuredControlMs = 0, link = {}}) {
  const p = {...defaults, ...link};
  const valid = [legacyBytes, finalBytes, extraMs, controlBytes, rounds, missing, measuredControlMs,
    p.rttMs, p.headers, p.restoreMs, p.blockMs, p.marginMs, p.bytesPerSecond]
    .every(x => Number.isFinite(x) && x >= 0) && p.bytesPerSecond > 0;
  if (!valid) return {use:false, reason:'unknown_cost'};
  const transfer = n => 1000 * n / p.bytesPerSecond;
  // The final submit RTT/headers are common to both alternatives. The plan
  // time is charged at least its observed value (including server processing).
  const controlMs = Math.max(measuredControlMs, rounds * p.rttMs + transfer(controlBytes + rounds*p.headers));
  const totalBytes = finalBytes + controlBytes + rounds*p.headers;
  const legacyMs = transfer(legacyBytes);
  const pilotMs = extraMs + p.restoreMs + missing*p.blockMs + controlMs + transfer(finalBytes);
  const use = totalBytes < legacyBytes && pilotMs + p.marginMs < legacyMs;
  return {use, reason:use?'net_saving':'legacy_faster', legacyBytes, finalBytes, totalBytes,
    rounds, missing, legacyMs, pilotMs, extraMs, controlMs};
}

function eligible(session, pilot) {
  const cap = session?.wire;
  return pilot?.enabled === true && Array.isArray(pilot.features) && pilot.features.includes('wire')
    && cap?.protocol === PROTOCOL && cap.profile === PROFILE && cap.block_bytes === BLOCK && cap.ttl === TTL
    && Array.isArray(cap.bases) && cap.bases.length <= 4
    && session.transport?.protocol === LEGACY && session.transport.codec === CODEC
    && session.transport.bases === false && !!globalThis.crypto?.subtle;
}

async function stripBase(messages, bases) {
  const first = messages[0];
  if (first?.role !== 'system' || typeof first.content !== 'string') return '';
  let text;
  for (const base of bases) {
    need(hex(base?.sha256) && Number.isInteger(base.chars) && base.chars > 0 && base.chars <= 65536,
      'wire_base_offer');
    if (first.content.length < base.chars) continue;
    // Python's pin counts Unicode code points, not UTF-16 code units.
    text ??= Array.from(first.content.slice(0, 131072));
    const prefix = text.slice(0, base.chars).join('');
    if (await hash(bytes(prefix)) !== base.sha256) continue;
    first.content = first.content.slice(prefix.length);
    return base.sha256;
  }
  return '';
}

function documentPart(value) {
  if (typeof value !== 'string' || !value.startsWith('\n\n[ARQUIVO: ')) return;
  // Only contiguous blocks emitted by enviarTexto. A stray footer in a
  // question must not move the question into the reusable attachment cache.
  const footer = '\n[FIM]\n';
  let cursor = 0;
  while (value.startsWith('\n\n[ARQUIVO: ', cursor)) {
    const headerEnd = value.indexOf('\n', cursor+2);
    if (headerEnd < 0 || value[headerEnd-1] !== ']') return;
    const end = value.indexOf(footer, headerEnd+1);
    if (end < 0) return;
    cursor = end + footer.length;
  }
  if (value.includes(footer, cursor) || value[cursor] !== '\n') return;
  const prefix = value.slice(0, cursor);
  const raw = bytes(prefix);
  if (raw.length > 2000000 || raw.length < 4096) return;
  return {kind:'text', raw, tail:value.slice(prefix.length)};
}

function imagePart(value) {
  if (typeof value !== 'string' || value.length < 4096) return;
  const match = /^data:(image\/(?:png|jpe?g|gif|webp));base64,/.exec(value);
  if (!match) return;
  const text = value.slice(match[0].length);
  if (text.length > 4*Math.ceil(8000000/3)) return;
  let decoded;
  try { decoded = atob(text); } catch { return; }
  if (btoa(decoded) !== text || decoded.length > 8000000) return;
  const raw = new Uint8Array(decoded.length);
  for (let i = 0; i < raw.length; i++) raw[i] = decoded.charCodeAt(i);
  return {kind:match[1], raw, tail:''};
}

async function collect(messages) {
  const items = [], links = [];
  async function take(i, j, target, key, part) {
    if (!part) return;
    const {kind, raw, tail} = part, sha256 = await hash(raw);
    let index = items.findIndex(x => x.spec.kind === kind && x.spec.sha256 === sha256);
    if (index < 0) {
      index = items.length;
      items.push({spec:{kind, size:raw.length, sha256}, raw});
    }
    links.push({i, j, index, sha256});
    target[key] = tail;
  }
  for (let i = 0; i < messages.length && links.length < LIMIT; i++) {
    const msg = messages[i];
    if (msg?.role !== 'user') continue;
    if (typeof msg.content === 'string') {
      await take(i, -1, msg, 'content', documentPart(msg.content));
    } else if (Array.isArray(msg.content)) {
      for (let j = 0; j < Math.min(100, msg.content.length) && links.length < LIMIT; j++) {
        const p = msg.content[j];
        if (!p || typeof p !== 'object' || Object.keys(p).length !== 2) continue;
        if (p.type === 'text') await take(i, j, p, 'text', documentPart(p.text));
        if (p.type === 'image_url' && p.image_url && Object.keys(p.image_url).length === 1)
          await take(i, j, p.image_url, 'url', imagePart(p.image_url.url));
      }
    }
  }
  return {items, links};
}

function slotsFor(items, response) {
  need(Array.isArray(response.slots) && response.slots.length === items.length, 'wire_slots');
  const seen = new Set(), missing = [];
  response.slots.forEach((slot, k) => {
    const {spec, raw} = items[k], count = Math.ceil(raw.length/BLOCK);
    need(slot?.sha256 === spec.sha256 && slot.kind === spec.kind && slot.size === raw.length &&
      typeof slot.ref === 'string' && /^[a-zA-Z0-9_-]{32}$/.test(slot.ref) && !seen.has(slot.ref)
      && Number.isInteger(slot.ttl_ms) && slot.ttl_ms > 0 && slot.ttl_ms <= TTL*1000, 'wire_slot');
    seen.add(slot.ref);
    need(Array.isArray(slot.have) && slot.have.length <= count &&
      slot.have.every((n, i) => Number.isInteger(n) && n >= 0 && n < count && (!i || n > slot.have[i-1]))
      && slot.complete === (slot.have.length === count), 'wire_have');
    for (let index = 0; index < count; index++) {
      if (!slot.have.includes(index)) missing.push({ref:slot.ref,index,
        data:raw.subarray(index*BLOCK, (index+1)*BLOCK), last:index === count-1 ||
          slot.have.filter(n => n > index).length === count-1-index});
    }
  });
  return missing;
}

function frame(header, data) {
  const h = json(header), packet = new Uint8Array(4 + h.length + data.length);
  new DataView(packet.buffer).setUint32(0, h.length);
  packet.set(h, 4); packet.set(data, 4+h.length);
  return packet;
}

// Match Python's compact JSON serialization on this app's scalar domain.
// Unusual legacy values stay on the legacy path before any block is sent.
function compatible(value) {
  if (typeof value === 'number') return Number.isSafeInteger(value) ||
    (Math.abs(value) >= .0001 && Math.abs(value) < 1e15);
  if (typeof value === 'string') return !/[\uD800-\uDFFF]/u.test(value);
  if (value && typeof value === 'object')
    return Object.keys(value).every(k => compatible(k) && compatible(value[k]));
  return true;
}

export async function preparePilot(raw, session, {pilot, legacy, call, link, check = () => {},
                                                  clock = now, negotiationMs = 0} = {}) {
  const prior = legacy ? await legacy.prepare(raw) : {body:raw, mode:'identity'};
  check();
  if (!legacy || !eligible(session, pilot)) return prior;
  const started = clock(), obj = strictJSON(raw, REQUEST_LIMIT);
  need(hex(session.account) && obj?.account === session.account, 'account_changed');
  if (!Array.isArray(obj.messages) || !obj.messages.length || obj.messages.length > 1000
      || Object.hasOwn(obj, 'iald_transport') || Object.hasOwn(obj, 'private_handle')
      || !compatible(obj) || !same(json(obj), raw)) return prior;
  const {account, iald_conv, request_id} = obj;
  need(typeof iald_conv === 'string' && /^[a-zA-Z0-9_-]{1,64}$/.test(iald_conv)
      && (obj.conversation_id === undefined || obj.conversation_id === iald_conv), 'wire_conversation');
  const learn = link === undefined && clock === now;
  link ??= previousLink(account, iald_conv, started);
  const common = {account, iald_conv, protocol:PROTOCOL};
  async function control(op, body, binary = false) {
    check();
    const response = await call('/api/iald/wire/' + op, {method:'POST', body,
      headers:{'Content-Type':binary?'application/octet-stream':'application/json'}});
    check();
    need(response?.protocol === PROTOCOL && response.account === account &&
      response.iald_conv === iald_conv, 'wire_ack_scope');
    return response;
  }

  const base = await stripBase(obj.messages, session.wire.bases);
  const {items, links} = await collect(obj.messages);
  if (!base && !items.length) return prior;
  const rawHash = await hash(raw), skeleton = json(obj);
  const candidate = skeleton.length > 1024 ? await prepareRequest(skeleton, session) : null;
  const compressed = candidate?.mode === 'envelope'
    ? strictJSON(candidate.body, WIRE_LIMIT).iald_transport : null;
  function wrap(refs) {
    return json({account, request_id, iald_conv, iald_transport:{protocol:PROTOCOL, profile:PROFILE,
      raw_bytes:raw.length, sha256:rawHash, base, refs, encoding:compressed ? CODEC : 'identity',
      payload:compressed || obj}});
  }

  const legacyBytes = prior.body.length;
  const opts = {...defaults, ...link};
  let missing = [], refs = [], controlBytes = 0, planMs = 0, expiry = Infinity;
  if (items.length) {
    const body = json({...common, items:items.map(x => x.spec)});
    const optimistic = estimate({legacyBytes, finalBytes:wrap([]).length,
      controlBytes:body.length, rounds:1, extraMs:clock()-started+negotiationMs, link});
    if (!optimistic.use) return {...prior, cost:optimistic};
    const before = clock();
    const plan = await control('plan', body);
    planMs = clock() - before;
    if (plan.available === false && plan.reason === 'wire_capacity' && !Object.hasOwn(plan,'slots'))
      return {...prior, cost:{use:false, reason:'wire_capacity'}};
    missing = slotsFor(items, plan);
    refs = links.map(({index,...rest}) => ({...rest, ref:plan.slots[index].ref}));
    expiry = before + Math.min(...plan.slots.map(slot => slot.ttl_ms));
    controlBytes = body.length + json(plan).length;
  }
  const packet = wrap(refs);
  if (packet.length > WIRE_LIMIT) return prior;
  const frames = [];
  for (const {ref, index, data, last} of missing) {
    const sha256 = await hash(data);
    const header = {...common, ref, index, sha256};
    const body = frame(header, data);
    controlBytes += body.length + json({...header, complete:last}).length;
    frames.push({header, body, last});
  }
  const rounds = frames.length + (items.length ? 1 : 0);
  const cost = estimate({legacyBytes, finalBytes:packet.length,
    extraMs:Math.max(0, clock()-started-planMs) + negotiationMs, controlBytes, rounds,
    missing:frames.length, measuredControlMs:planMs + frames.length*opts.rttMs +
      frames.reduce((n, x) => n + x.body.length*1000/opts.bytesPerSecond, 0), link});
  if (!cost.use || clock()+cost.pilotMs+opts.rttMs >= expiry) return {...prior, cost:{...cost,use:false}};

  // Idempotent block writes only. No automatic resubmission and no silent
  // fallback after a control/ACK error. The durable job is still unattempted.
  const samples = [];
  for (const {header, body, last} of frames) {
    need(clock() < expiry, 'wire_expired');
    const before = clock();
    const ack = await control('block', body, true);
    if (learn && body.length >= BLOCK) samples.push({bytes:body.length, ms:clock()-before});
    need(ack.ref === header.ref && ack.index === header.index && ack.sha256 === header.sha256 &&
      ack.complete === last, 'wire_block_ack');
  }
  check();
  need(clock() < expiry, 'wire_expired');
  if (learn) remember(account, iald_conv, clock(), planMs, samples);
  cost.link = {bytesPerSecond:opts.bytesPerSecond, rttMs:opts.rttMs};
  cost.elapsedMs = clock()-started + negotiationMs;
  return {body:packet, mode:PROTOCOL, cost, base:!!base, references:refs.length};
}

