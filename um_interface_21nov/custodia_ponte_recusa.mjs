// A ponte real contra dois selos descartaveis: o publicado (controle) e o de uma rodada limpa, so com o result_hash refeito.
// Nao lanca motor. Escreve so na pasta temporaria ao lado deste arquivo e apaga no fim.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { pathToFileURL, fileURLToPath } from 'node:url';

const limpo = process.argv[2];
if (!/^[0-9a-f]{16,64}$/.test(limpo || '')) throw new Error('hash limpo ausente');
const UI = 'C:/IALD/um_interface', E = `${UI}/native/engine`;
const { identityOf, verifyRunIdentity } = await import(pathToFileURL(`${UI}/scripts/run-identity.mjs`).href);
const selo = JSON.parse(fs.readFileSync(`${E}/um_absoluto_selo.json`, 'utf8'));
const nucleo = JSON.parse(fs.readFileSync(`${E}/um_absoluto.json`, 'utf8')).core;
const pub = identityOf(selo, nucleo, crypto.createHash('sha256').update(fs.readFileSync(`${E}/um.py`)).digest('hex'));
const T = fs.realpathSync.native(fs.mkdtempSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'ponte-')));
try {
  for (const n of ['um.py', 'um_absoluto.json']) fs.copyFileSync(`${E}/${n}`, path.join(T, n));
  for (const [rotulo, rh] of [['controle (selo publicado)', selo.result_hash], ['rodada limpa (hash refeito)', limpo.padEnd(64, '0')]]) {
    fs.writeFileSync(path.join(T, 'um_absoluto_selo.json'), JSON.stringify({ ...selo, result_hash: rh }));
    try {
      verifyRunIdentity(T, pub);
      console.log(rotulo, '-> aceita');
    } catch (e) {
      console.log(rotulo, '-> recusa', JSON.stringify(e.fields || e.message));
    }
  }
} finally {
  fs.rmSync(T, { recursive: true, force: true });
}
