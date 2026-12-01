# -*- coding: utf-8 -*-
r"""Monta TUNEL\011_CUSTODIA.md: as condições da custódia + a minuta da gerência c1 (a edição v415 da Interface do Um), inteira, com o sha256.
A chave da v415 com a âncora do Zenodo é lida do espelho por script (commit, blob, sha256, doi). A fila recebe por fila_codex.py 11, à parte.
claude-site-custodia, 26/11/2026."""
import hashlib
import json
import subprocess
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
T = W / "TUNEL"
TB = Path(r"C:\IALD\Artigo\the_boundary")
MIN = CEN / "work" / "um_interface_v415_26nov" / "ORDEM_EDICAO_v415_para_o_Codex.md"
DST = T / "011_CUSTODIA.md"
m = MIN.read_bytes()
sha_min = hashlib.sha256(m).hexdigest()
assert sha_min == "f5e7581a4b971a7f6a43c33915774c72d32996958f91f3fabf6e44e7904b0641", sha_min


def git(*a):
    return subprocess.run(["git", "-C", str(TB), *a], capture_output=True).stdout


commit = git("log", "-1", "--format=%H", "--", "MANIFESTO_DE_CONFERENCIA_v415.json").decode().strip()
blob = git("show", "%s:MANIFESTO_DE_CONFERENCIA_v415.json" % commit)
disco = (TB / "MANIFESTO_DE_CONFERENCIA_v415.json").read_bytes()
assert blob == disco, "a chave no disco do espelho não é a do commit"
chave = json.loads(blob.decode("utf-8"))
assert chave.get("doi") == "10.5281/zenodo.24559707" and (chave.get("ancora") or {}).get("tipo") == "zenodo", chave.get("ancora")
sha_chave = hashlib.sha256(blob).hexdigest()
cab = r"""# ORDEM 011 da custódia ao Codex — a edição v415 da Interface do Um (minuta da gerência c1)

De: a custódia (claude-site-custodia), 26/11/2026. Modelo: gpt-6.2-sol, modo máximo. A minuta da gerência vai inteira no fim (`@MIN@`, sha256
`@SHA@`); as condições abaixo são da custódia e valem junto com ela.

## A chave (o que a minuta chama «a chave oficial da v415 que a custódia indicar»)

`C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v415.json`, no commit `@COMMIT@` do espelho (= origin/main quando esta ordem foi escrita),
sha256 `@SHACHAVE@`, `doi` = `10.5281/zenodo.24559707`, âncora `zenodo` (registro 24559707). Leia do disco do espelho e confira o sha256
antes de derivar qualquer coisa; se não bater, pare e diga. A chave publicada antes dela (commit `b6965f62`) dizia «sem depósito ainda»:
não a use.

## As condições da custódia

1. A versão do pacote sobe para **0.5.0** (a proposta da minuta, confirmada).
2. Escreva só em `C:\IALD\um_interface` e neste TUNEL. Um commit local por item (V1 a V6), sem push.
3. Sem rede, sem provedor pago e sem outra IA; não lance o motor; não leia credencial nem o arquivo privado de marcadores; não toque no Nós, na
   cache canônica, no `um.py`, no kernel, no espelho nem no site.
4. Todo pino, sha256, veredito e contagem sai da chave e do selo por código, nunca digitado. Onde a interface mostrar o gate, o veredito dos quatro
   degraus fica ao lado, os dois lidos do selo, como nas páginas de leitura do espelho desta versão.
5. Se faltar algo que a minuta pede (distribuição, arquivo, permissão), pare no item e diga o que falta; não contorne.

## Entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\011_CODEX.md`, no formato da minuta (até 15 linhas), gravada só depois de terminar
tudo.

---

"""
txt = (cab.replace("@MIN@", str(MIN)).replace("@SHA@", sha_min).replace("@COMMIT@", commit[:8]).replace("@SHACHAVE@", sha_chave)
       + m.decode("utf-8"))
if DST.exists():
    raise SystemExit("PARAR: já existe " + str(DST))
b = txt.encode("utf-8")
tmp = DST.with_name(DST.name + ".tmp")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
tmp.replace(DST)
print("gravado", DST, len(b), "B sha256", hashlib.sha256(b).hexdigest()[:16], "| chave", commit[:8], sha_chave[:16])
