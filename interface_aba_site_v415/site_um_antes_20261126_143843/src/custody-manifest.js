export const SHA256 = /^[a-f0-9]{64}$/;
export const PIN_IDS = ['engine', 'seal', 'core'];

export function officialRelease(manifest) {
  const record = Number(manifest?.ancora?.registro);
  if (manifest?.esquema !== 'iald.um.conferencia/1' || manifest.provisorio || manifest.exemplo_local ||
      !/^v[1-9]\d*$/.test(manifest.versao) || !Number.isSafeInteger(record) || record < 1 ||
      manifest.doi !== '10.5281/zenodo.' + record || manifest.ancora.tipo !== 'zenodo' ||
      manifest.ancora.api !== 'https://zenodo.org/api/records/' + record) {
    throw new Error('Manifesto oficial com DOI e âncora Zenodo obrigatórios.');
  }
  const entries = [manifest.um_py, manifest.selo, manifest.core];
  if (entries.some(item => !item || !SHA256.test(item.sha256) ||
      !Number.isSafeInteger(item.bytes) || item.bytes < 1)) throw new Error('Pinos oficiais inválidos.');
  const pins = Object.fromEntries(PIN_IDS.map((id, index) => [id, entries[index].sha256]));
  return { version: manifest.versao, record, doi: manifest.doi, sealSha256: pins.seal, pins };
}
