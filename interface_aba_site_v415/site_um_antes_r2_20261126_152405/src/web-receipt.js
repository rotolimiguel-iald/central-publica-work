import { digestText, draftReceipt, hex, signReceipt, proofMessage } from './receipt.js';
import { sealedVerdicts } from './sealed-summary.js';

function openIdentity() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open('iald-um-receipt', 1);
    request.onupgradeneeded = () => request.result.createObjectStore('identity');
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

export async function browserIdentity() {
  const db = await openIdentity();
  try {
    const current = await new Promise((resolve, reject) => {
      const request = db.transaction('identity').objectStore('identity').get('ed25519');
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
    });
    if (current) return current;
    const candidate = await crypto.subtle.generateKey('Ed25519', false, ['sign', 'verify']);
    return await new Promise((resolve, reject) => {
      const transaction = db.transaction('identity', 'readwrite');
      const store = transaction.objectStore('identity');
      const get = store.get('ed25519');
      let selected;
      get.onsuccess = () => {
        selected = get.result || candidate;
        if (!get.result) store.add(candidate, 'ed25519');
      };
      transaction.oncomplete = () => resolve(selected);
      transaction.onabort = () => reject(transaction.error);
    });
  } finally { db.close(); }
}

export async function browserReceipt(report) {
  const edition = report.edition;
  if (!report.core || !report.seal || !edition.pins) throw new Error('RECEIPT_OFFICIAL_PINS_REQUIRED');
  const identity = await browserIdentity();
  const key = hex(await crypto.subtle.exportKey('raw', identity.publicKey));
  const machineHash = await digestText(JSON.stringify({
    cpu: Math.ceil((navigator.hardwareConcurrency || 0) / 4) * 4,
    ram: Math.ceil((navigator.deviceMemory || 0) / 8)
  }));
  const stages = report.rows.map(row => ({
    id: row.id,
    state: row.reason === 'not_requested' ? 'not_requested' : row.state === 'diverges' ? 'mismatch' : row.state,
    sha256: row.actual?.sha256 || null
  }));
  return signReceipt(draftReceipt(edition, key, machineHash, stages, 'conference', null, sealedVerdicts(report.seal)),
    identity.privateKey);
}

export function saveReceipt(receipt) {
  const link = document.createElement('a');
  const blob = new Blob([JSON.stringify(receipt, null, 2) + '\n'], { type: 'application/json' });
  link.href = URL.createObjectURL(blob);
  link.download = 'recibo-um-' + receipt.payload.release.version + '.json';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

export async function askReference(base, receipt, question, language) {
  async function post(action, body) {
    const response = await fetch(new URL('iald-local/' + action, base), { method: 'POST',
      headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(65000) });
    const value = await response.json();
    if (!response.ok) throw new Error(value.error || 'PORTÃO INDISPONÍVEL');
    return value;
  }
  const { nonce } = await post('challenge', { receipt });
  const key = await browserIdentity();
  const station = null;
  const proof = hex(await crypto.subtle.sign('Ed25519', key.privateKey, proofMessage(receipt, nonce, question, station, language)));
  return post('ask', { receipt, nonce, proof, question, station, language });
}
