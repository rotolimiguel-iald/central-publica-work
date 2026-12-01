import { PIN_IDS, SHA256 } from './custody-manifest.js';

export const FORMAT = 'iald.um.receipt/1';
export const modes = ['conference', 'partial', 'full'];
export const states = ['verified', 'completed', 'mismatch', 'unavailable', 'not_requested'];
const idPattern = /^[a-z0-9][a-z0-9_-]{0,79}$/;

export function canonical(value) {
  if (Array.isArray(value)) return '[' + value.map(canonical).join(',') + ']';
  if (value !== null && typeof value === 'object') {
    return '{' + Object.keys(value).sort().map(key => JSON.stringify(key) + ':' + canonical(value[key])).join(',') + '}';
  }
  return JSON.stringify(value);
}

const exact = (value, keys) => value && typeof value === 'object' && !Array.isArray(value) &&
  Object.keys(value).length === keys.length && keys.every(key => Object.hasOwn(value, key));
const pinSet = value => exact(value, PIN_IDS) && PIN_IDS.every(id => typeof value[id] === 'string' && SHA256.test(value[id]));
const digest = value => typeof value === 'string' && SHA256.test(value);
const encoded = value => new TextEncoder().encode(canonical(value));
export const hex = bytes => Array.from(new Uint8Array(bytes), byte => byte.toString(16).padStart(2, '0')).join('');
export const unhex = text => Uint8Array.from(text.match(/../g), part => Number.parseInt(part, 16));
export const digestText = async text => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));

export function validPayload(payload) {
  const fields = ['format', 'release', 'mode', 'issuedAt', 'publicKey', 'machineHash', 'stages', 'run'];
  if (payload && Object.hasOwn(payload, 'verdicts')) {
    fields.push('verdicts');
    if (!exact(payload.verdicts, ['gate', 'fourDegrees']) ||
        !Object.values(payload.verdicts).every(value => typeof value === 'string' && /^[A-Z0-9_]{1,512}$/.test(value))) return false;
  }
  if (!exact(payload, fields) ||
      payload.format !== FORMAT || !modes.includes(payload.mode) ||
      !exact(payload.release, ['version', 'doi', 'pins']) || !/^v[1-9]\d*$/.test(payload.release.version) ||
      !/^10\.5281\/zenodo\.[1-9]\d*$/.test(payload.release.doi) || !pinSet(payload.release.pins) ||
      !digest(payload.publicKey) || !digest(payload.machineHash) ||
      typeof payload.issuedAt !== 'string' || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$/.test(payload.issuedAt) ||
      !Number.isFinite(Date.parse(payload.issuedAt)) || new Date(payload.issuedAt).toISOString() !== payload.issuedAt ||
      !Array.isArray(payload.stages) || !payload.stages.length || payload.stages.length > 300) return false;
  const ids = new Set();
  for (const stage of payload.stages) {
    if (!exact(stage, ['id', 'state', 'sha256']) || typeof stage.id !== 'string' || !idPattern.test(stage.id) ||
        ids.has(stage.id) || !states.includes(stage.state) ||
        (['verified', 'completed'].includes(stage.state) ? !digest(stage.sha256) :
          (stage.sha256 !== null && (stage.state !== 'mismatch' || !digest(stage.sha256))))) return false;
    ids.add(stage.id);
  }
  if (payload.mode === 'conference') return payload.run === null &&
    ['seal', 'core'].every(id => payload.stages.some(s => s.id === id && s.state === 'verified' && s.sha256 === payload.release.pins[id])) &&
    !payload.stages.some(s => s.state === 'completed');
  return exact(payload.run, ['pins', 'resultHash']) && pinSet(payload.run.pins) &&
    payload.run.pins.engine === payload.release.pins.engine && digest(payload.run.resultHash) &&
    payload.stages.some(s => s.state === 'completed') &&
    (payload.mode !== 'full' || ['seal', 'core'].every(id => payload.stages.some(s =>
      s.id === id && s.state === 'completed' && s.sha256 === payload.run.pins[id])));
}

export async function signReceipt(payload, privateKey) {
  if (!validPayload(payload)) throw new Error('RECEIPT_INVALID');
  const signature = hex(await crypto.subtle.sign('Ed25519', privateKey, encoded(payload)));
  return { payload, signature };
}

export async function verifyReceipt(receipt, edition = null) {
  if (!exact(receipt, ['payload', 'signature']) || !validPayload(receipt.payload) ||
      typeof receipt.signature !== 'string' || !/^[a-f0-9]{128}$/.test(receipt.signature)) return false;
  const { payload } = receipt;
  if (edition && (payload.release.version !== edition.version || payload.release.doi !== edition.doi ||
      PIN_IDS.some(id => edition.pins[id] !== payload.release.pins[id]))) return false;
  try {
    const key = await crypto.subtle.importKey('raw', unhex(payload.publicKey), 'Ed25519', false, ['verify']);
    return await crypto.subtle.verify('Ed25519', key, unhex(receipt.signature), encoded(payload));
  } catch { return false; }
}

export const releaseIdentity = edition => ({ version: edition.version, doi: edition.doi, pins: edition.pins });

export function proofMessage(receipt, nonce, question, station, language) {
  return encoded({ purpose: 'iald.um.question/1', receipt: receipt.signature, nonce, question, station, language });
}

export function draftReceipt(edition, publicKey, machineHash, stages, mode = 'conference', run = null, verdicts = null) {
  return { format: FORMAT, release: releaseIdentity(edition), mode, issuedAt: new Date().toISOString(), publicKey,
    machineHash, stages, run, ...(verdicts ? { verdicts } : {}) };
}
