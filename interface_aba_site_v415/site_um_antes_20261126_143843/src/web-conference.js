import { hex, md5 } from './md5.js';

const SHA256 = /^[a-f0-9]{64}$/;
const MAX_METADATA = 2 * 1024 ** 2;
const MAX_FILE = 128 * 1024 ** 2;
const SEAL = 'um_absoluto_selo.json';
const CORE = 'um_absoluto.json';
const ENGINE = 'um.py';
const DOMAINS = ['cosmologico', 'computacional', 'particulas', 'custodia'];

class VerificationError extends Error {
  constructor(code, state = 'unavailable', actual = {}) {
    super(code);
    this.state = state;
    this.actual = actual;
  }
}

function require(value, code, state = 'diverges') {
  if (!value) throw new VerificationError(code, state);
}

function json(bytes) {
  try { return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes)); }
  catch { throw new VerificationError('invalid_json', 'diverges'); }
}

function publishablePath(value) {
  return typeof value === 'string' && value.length <= 500 &&
    value.split('/').every(part => part && part !== '.' && part !== '..' && !/[\\:%?#\x00-\x1f]/.test(part));
}

function manifestRows(value, edition) {
  require(value?.esquema === 'iald.um.conferencia/1' &&
    value.versao === edition.version && value.doi === edition.doi &&
    Array.isArray(value.artefatos) && value.artefatos.length <= 256, 'manifest_mismatch');
  const rows = [
    { id: 'seal', name: SEAL, domain: 'custodia', urls: value.selo?.urls },
    { id: 'core', name: CORE, domain: 'custodia', urls: value.core?.urls },
    { id: 'engine', name: ENGINE, domain: 'computacional', urls: value.um_py?.urls }
  ];
  const ids = new Set(rows.map(row => row.id));
  const files = new Set(rows.map(row => row.name));
  for (const item of [...value.artefatos, ...(value.sidecar_acom ? [value.sidecar_acom] : [])]) {
    require(item && typeof item.id === 'string' && /^[a-z0-9][a-z0-9_-]{0,79}$/.test(item.id) &&
      publishablePath(item.caminho) && DOMAINS.includes(item.dominio) &&
      !ids.has(item.id) && !files.has(item.caminho) &&
      typeof item.descricao === 'string' && item.descricao.length <= 500, 'manifest_artifact_invalid');
    ids.add(item.id);
    files.add(item.caminho);
    rows.push({ id: item.id, name: item.caminho, description: item.descricao, domain: item.dominio, urls: item.urls });
  }
  for (const row of rows) {
    row.urls ??= [];
    require(Array.isArray(row.urls) && row.urls.length <= 8 && row.urls.every(url =>
      typeof url === 'string' && url.length <= 2048), 'manifest_url_invalid');
  }
  return rows;
}

function urlFor(value, base) {
  let url;
  try { url = new URL(value, base); }
  catch { throw new VerificationError('bad_source'); }
  const local = url.origin === base.origin && url.pathname.startsWith(base.pathname);
  const remote = url.protocol === 'https:' && !url.port && (
    (url.hostname === 'raw.githubusercontent.com' && url.pathname.startsWith('/rotolimiguel-iald/the_boundary/')) ||
    url.hostname === 'teoriadagravitacaoluminodinamica.com' ||
    url.hostname === 'zenodo.org'
  );
  require(!url.username && !url.password && !url.hash && (local || remote), 'bad_source', 'unavailable');
  return url.href;
}

async function read(fetcher, url, max, signal) {
  const response = await fetcher(url, {
    credentials: 'omit', redirect: 'error', referrerPolicy: 'no-referrer', cache: 'no-cache',
    signal: signal ? AbortSignal.any([signal, AbortSignal.timeout(120000)]) : AbortSignal.timeout(120000)
  });
  require(response.ok && response.body, 'download_failed', 'unavailable');
  const reader = response.body.getReader();
  const chunks = [];
  let size = 0;
  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      size += value.byteLength;
      require(size <= max, 'size_limit', 'diverges');
      chunks.push(value);
    }
    return new Blob(chunks).arrayBuffer();
  } finally {
    await reader.cancel().catch(() => {});
  }
}

function depositedFile(record, edition, name) {
  const matches = record.files.filter(item => item?.key === name);
  require(matches.length === 1, 'zenodo_file_missing', 'unavailable');
  const { checksum, size, links } = matches[0];
  require(typeof checksum === 'string' && /^md5:[a-f0-9]{32}$/i.test(checksum) &&
    Number.isSafeInteger(size) && size > 0 && size <= MAX_FILE, 'zenodo_pin_invalid');
  const content = links?.content ?? links?.self ??
    'https://zenodo.org/api/records/' + edition.record + '/files/' + encodeURIComponent(name) + '/content';
  let download;
  try { download = new URL(content); } catch { throw new VerificationError('zenodo_pin_invalid', 'diverges'); }
  require(download.origin === 'https://zenodo.org' && !download.username && !download.password &&
    (download.pathname.startsWith('/api/records/' + edition.record + '/files/') ||
      download.pathname.startsWith('/records/' + edition.record + '/files/')), 'zenodo_pin_invalid');
  // Some API responses call the direct download "self"; links to file metadata
  // are replaced with the canonical download route for that record and key.
  const fileUrl = download.pathname.startsWith('/api/') && !download.pathname.endsWith('/content')
    ? 'https://zenodo.org/api/records/' + edition.record + '/files/' + encodeURIComponent(name) + '/content'
    : download.href;
  return { md5: checksum.slice(4).toLowerCase(), bytes: size, url: fileUrl };
}

function pinFor(seal, name) {
  const pins = seal.sha256;
  const key = Object.hasOwn(pins, name) ? name : name.split('/').at(-1);
  const sha256 = Object.hasOwn(pins, key) ? pins[key] : undefined;
  return SHA256.test(sha256) ? { key, sha256 } : null;
}

async function verifyBytes(bytes, pin) {
  const actual = { bytes: bytes.byteLength };
  if (pin.bytes !== undefined && pin.bytes !== bytes.byteLength) {
    throw new VerificationError('size_mismatch', 'diverges', actual);
  }
  if (pin.md5) {
    actual.md5 = md5(bytes);
    if (actual.md5 !== pin.md5) throw new VerificationError('md5_mismatch', 'diverges', actual);
  }
  if (pin.sha256) {
    actual.sha256 = hex(await crypto.subtle.digest('SHA-256', bytes));
    if (actual.sha256 !== pin.sha256) throw new VerificationError('sha_mismatch', 'diverges', actual);
  }
  return actual;
}

export async function conferRelease({
  base, edition, includeEngine = false, fetcher = fetch, onStatus = () => {}, signal
}) {
  const report = { edition, rows: [], seal: null, core: null, fatal: null };
  const update = (row, change) => { Object.assign(row, change); onStatus({ ...row }); };
  const readAt = (url, max) => read(fetcher, url, max, signal);

  async function examine(row, pin, parse) {
    update(row, { state: 'downloading', pin });
    let lastFailure;
    const urls = [...new Set([...row.urls, ...(pin.url ? [pin.url] : [])])];
    for (const candidate of urls) {
      let source;
      try {
        source = urlFor(candidate, base);
        const bytes = await readAt(source, pin.bytes ?? MAX_FILE);
        const actual = await verifyBytes(bytes, pin);
        const document = parse?.(bytes);
        update(row, { state: 'verified', source, actual });
        return document;
      } catch (error) {
        if (signal?.aborted) throw error;
        if (!lastFailure || lastFailure.state !== 'diverges') {
          lastFailure = { state: error.state || 'unavailable', reason: error instanceof VerificationError ? error.message : 'download_failed',
            actual: error.actual, source };
        }
      }
    }
    update(row, lastFailure || { state: 'unavailable', reason: 'source_missing' });
    return null;
  }

  try {
    require(globalThis.crypto?.subtle, 'secure_context_required', 'unavailable');
    require(/^v[1-9]\d*$/.test(edition.version) && Number.isSafeInteger(edition.record) &&
      edition.doi === '10.5281/zenodo.' + edition.record && SHA256.test(edition.sealSha256), 'edition_invalid');
    const locator = new URL('MANIFESTO_DE_CONFERENCIA_' + edition.version + '.json', base);
    const manifest = json(await readAt(locator.href, MAX_METADATA));
    report.provisional = manifest.provisorio === true;
    report.rows = manifestRows(manifest, edition);
    const [sealRow, coreRow, engineRow, ...additional] = report.rows;
    for (const row of report.rows) {
      update(row, { state: 'unavailable', reason: row.id === 'engine' && !includeEngine ? 'not_requested' : 'awaiting_seal' });
    }
    const zenodo = 'https://zenodo.org/api/records/' + edition.record;
    const record = json(await readAt(zenodo, MAX_METADATA));
    require(String(record?.id) === String(edition.record) && (record.doi ?? record.metadata?.doi) === edition.doi &&
      Array.isArray(record.files), 'zenodo_record_mismatch');
    const sealPin = { ...depositedFile(record, edition, SEAL), sha256: edition.sealSha256, authority: 'zenodo_build' };
    report.seal = await examine(sealRow, sealPin, bytes => {
      const seal = json(bytes);
      require(seal?.um_version === edition.version && seal.sha256 && typeof seal.sha256 === 'object' &&
        !Array.isArray(seal.sha256) && pinFor(seal, CORE) && pinFor(seal, ENGINE), 'seal_mismatch');
      report.sealBytes = bytes;
      return seal;
    });
    if (!report.seal) return report;
    report.core = await examine(coreRow, { ...pinFor(report.seal, CORE), authority: 'seal' }, bytes => {
      const core = json(bytes);
      require(core?.core && typeof core.core === 'object' && !Array.isArray(core.core), 'core_invalid');
      return core;
    });
    for (const row of additional) {
      const pinned = pinFor(report.seal, row.name);
      if (pinned) await examine(row, { ...pinned, authority: 'seal' });
      else update(row, { state: 'unavailable', reason: 'not_in_seal' });
    }
    if (includeEngine) {
      try {
        const pin = depositedFile(record, edition, ENGINE);
        await examine(engineRow, { ...pin, ...pinFor(report.seal, ENGINE), authority: 'zenodo_seal' });
      } catch (error) {
        if (signal?.aborted) throw error;
        update(engineRow, { state: error.state || 'unavailable', reason: error instanceof VerificationError ? error.message : 'download_failed' });
      }
    }
  } catch (error) {
    if (signal?.aborted) throw error;
    report.fatal = error instanceof VerificationError ? error.message : 'download_failed';
  }
  return report;
}
