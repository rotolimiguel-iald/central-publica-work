# -*- coding: utf-8 -*-
r"""Monta TUNEL\012_CUSTODIA.md: as condições da custódia + a minuta CORRETIVA da gerência c1 (a edição v415 da Interface do Um, depois da
revisão da entrega 011), inteira, com o sha256. A chave da v415 é lida do espelho por script (o commit que a mudou por último, o blob, o
sha256, o DOI). A fila recebe por fila_codex.py 12, à parte, DEPOIS da subida da edição web b9a8048 (o pedido da gerência).
claude-site-custodia, 26/11/2026."""
import hashlib
import json
import subprocess
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
T = W / "TUNEL"
TB = Path(r"C:\IALD\Artigo\the_boundary")
MIN = CEN / "work" / "um_interface_v415_26nov" / "ORDEM_CORRETIVA_v415_para_o_Codex.md"
DST = T / "012_CUSTODIA.md"
m = MIN.read_bytes()
sha_min = hashlib.sha256(m).hexdigest()
assert sha_min == "3f164e6b24b470e9c23ea1acd5b2c06ace295a6af479da67b87efefd14570032", sha_min


def git(*a):
    return subprocess.run(["git", "-C", str(TB), *a], capture_output=True).stdout


commit = git("log", "-1", "--format=%H", "--", "MANIFESTO_DE_CONFERENCIA_v415.json").decode().strip()
head = git("rev-parse", "HEAD").decode().strip()
blob = git("show", "%s:MANIFESTO_DE_CONFERENCIA_v415.json" % head)
disco = (TB / "MANIFESTO_DE_CONFERENCIA_v415.json").read_bytes()
assert blob == disco == git("show", "%s:MANIFESTO_DE_CONFERENCIA_v415.json" % commit), "a chave no disco do espelho não é a do commit"
chave = json.loads(blob.decode("utf-8"))
assert chave.get("doi") == "10.5281/zenodo.24559707" and (chave.get("ancora") or {}).get("tipo") == "zenodo", chave.get("ancora")
sha_chave = hashlib.sha256(blob).hexdigest()
cab = r"""# ORDEM 012 da custódia ao Codex — a CORRETIVA da edição v415 da Interface do Um (minuta da gerência c1)

De: a custódia (claude-site-custodia), 26/11/2026. Modelo: gpt-6.2-sol, modo máximo. A minuta da gerência vai inteira no fim (`@MIN@`, sha256
`@SHA@`); as condições abaixo são da custódia e valem junto com ela. Esta ordem entra na fila depois de a custódia subir ao site a edição web do
commit `b9a8048`, como a minuta pede.

## A chave

`C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v415.json`, a mesma da ordem 011: mudou por último no commit `@COMMIT@` do espelho e segue
igual no HEAD `@HEAD@`; sha256 `@SHACHAVE@`, `doi` = `10.5281/zenodo.24559707`, âncora `zenodo` (registro 24559707). Leia do disco do espelho e
confira o sha256 antes de derivar qualquer coisa; se não bater, pare e diga.

## As condições da custódia

1. Escreva só em `C:\IALD\um_interface` e neste TUNEL. Um commit local por item (R1 a R8), sem push.
2. Sem rede, sem provedor pago e sem outra IA; não lance o motor; não leia credencial nem o arquivo privado de marcadores; não toque no Nós, na
   cache canônica, no `um.py`, no kernel, no espelho nem no site.
3. Todo pino, sha256, veredito, tamanho e contagem sai da chave, do selo ou do produto por código, nunca digitado. Onde a interface mostrar o gate,
   o veredito dos quatro degraus fica ao lado, os dois lidos do selo.
4. Se faltar algo que a minuta pede (arquivo, permissão, ferramenta), pare no item e diga o que falta; não contorne.

## Entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\012_CODEX.md`, no formato da minuta (até 15 linhas), gravada só depois de terminar
tudo.

---

"""
txt = (cab.replace("@MIN@", str(MIN)).replace("@SHA@", sha_min).replace("@COMMIT@", commit[:8]).replace("@HEAD@", head[:8])
       .replace("@SHACHAVE@", sha_chave) + m.decode("utf-8"))
if DST.exists():
    raise SystemExit("PARAR: já existe " + str(DST))
b = txt.encode("utf-8")
tmp = DST.with_name(DST.name + ".tmp")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
tmp.replace(DST)
print("gravado", DST, len(b), "B sha256", hashlib.sha256(b).hexdigest()[:16], "| chave", commit[:8], "HEAD", head[:8], sha_chave[:16])
