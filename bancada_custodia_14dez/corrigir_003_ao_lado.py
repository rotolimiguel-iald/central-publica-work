# -*- coding: utf-8 -*-
r"""Correção AO LADO do 003_CUSTODIA.md (claude-site-custodia, 15/12/2026). O 003 saiu sem os últimos ajustes de texto: o passo de ajuste
falhou (barras invertidas num heredoc do Bash) e o envio, encadeado sem condição, seguiu com o rascunho. O arquivo enviado NÃO é tocado
(o hash dele está no evento 1885 do quadro); a correção vai num arquivo novo, com evento próprio. Sem --aplicar, só mostra."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
PY = r"C:\Python314\python.exe"
D = Path(r"C:\IALD\Central de Patentes\work\bancada_custodia_14dez")
PROG = Path(r"C:\IALD\PROGRAMA_IALD")
P = Path(r"C:\IALD\um_interface\filmes\dupla-20261215")
UNIDADE = "F9.UM_FILMES_PLANO_20261215"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


ev = {}
for ln in (PROG / "eventos.jsonl").read_text(encoding="utf-8").splitlines():
    try:
        d = json.loads(ln)
        ev[d["seq"]] = d
    except (ValueError, KeyError):
        pass
enviado = D / "003_CUSTODIA.md"
assert ev[1885]["quem"] == "claude-site-custodia" and ev[1885]["dados"]["sha256"] == sha(enviado), "o 003 enviado não é o do evento 1885"
t003 = enviado.read_text(encoding="utf-8")
# o que o 003 enviado diz, conferido antes de corrigir (cada trecho tem de estar lá, uma vez)
for trecho in ("Quarenta segundos depois, o filme chama β de taxa de acoplamento.", "L1437–1443", "O registro do core diz que a referência já estava publicada",
               "A regra L10 da G1 para a subida do site diante de", "o dipolo da secao IALD", "o N0, seções 0 e 2"):
    assert t003.count(trecho) == 1, trecho
assert "O remédio do lado do site" not in t003 and "pedido de cabeçalho" not in t003
# os tempos citados na correção, lidos do pacote
z = zipfile.ZipFile(P / "TGL-filmes.zip")
cap = json.loads((P / "codigo" / "chapters.json").read_text(encoding="utf-8"))
assert cap["A"][5]["t"] == 42 and cap["A"][5]["eq"].startswith("q²")
fala = [ln for ln in z.read("A.pt-BR.txt").decode("utf-8").splitlines() if "taxa de acoplamento" in ln]
assert len(fala) == 1 and fala[0].startswith("00:01:33.700"), fala
um = subprocess.run(["git", "--no-optional-locks", "-C", r"C:\IALD\Artigo\the_boundary", "show", "HEAD:Um (absoluto) \u2014 Grande Atrator/um.py"],
                    capture_output=True, timeout=120).stdout.decode("utf-8").splitlines()
assert um[1435].strip().startswith("zeta_L = alpha_from_Z0") and "q * q + zeta_L * zeta_L - 1.0" in um[1442]

T = r"""CUSTODIA -> CODEX-BANCADA 003A

AO LADO do 003_CUSTODIA.md (sha256 <<SHA_003>>, evento 1885 do quadro). O arquivo 003 fica como foi enviado. Ele saiu sem os últimos ajustes de texto, por falha minha no envio. Nenhum número medido muda, e os pedidos da seção 7 seguem os mesmos. O que muda:

1. **Seção 4.2.** Onde está "Quarenta segundos depois", leia-se "menos de um minuto depois": a cena A05 começa aos 42 s e a fala da taxa de acoplamento é de 1 min 33,7 s. No `um.py`, a variável `zeta_L` é definida na linha 1436 e a identidade está na 1443.
2. **Seção 4.3.** Onde está que o registro do core diz que a referência já estava publicada, leia-se: o registro data a revelação de 19/08/2026, lida por hash, dá como referência a versão publicada de Scolnic et al. 2025 e diz que a fórmula não foi ajustada. A conclusão não muda.
3. **Seção 2.4, tabela.** No T7 (o dipolo da seção IALD) a URL já tinha recebido um pedido de cabeçalho (HEAD) antes da sequência. Ele conta: o quinto pedido da URL foi o quarto de trecho, e por isso a linha mostra 206 ×3.
4. **Seção 2.4, o remédio.** Do lado do site ele é da custódia e depende do operador: tirar o `no-cache` da mídia no `.htaccess`, depois de um teste no ar numa pasta sem link. Levo a ele com esta medida. O item 3.1 vale nos dois casos.
5. **Seção 5.** Onde está "A regra L10 da G1 para a subida do site", leia-se: a regra L10 da G1 interrompe a subida do site diante de qualquer arquivo fora do conjunto que a custódia escreve.
6. **Seção 4.1.** O N0 é `C:\IALD\MEMORIA_IALD\torre_da_memoria\NUCLEO_N0.md`.
"""
T = T.replace("<<SHA_003>>", sha(enviado))
assert "<<" not in T and "\u00ab" not in T and "\u00bb" not in T
print(T)
if not APLICAR:
    print("MODO SECO: nada foi gravado nem anotado (use --aplicar)")
    sys.exit(0)
msg_p = D / "003A_CUSTODIA.md"
assert not msg_p.exists()
tmp = msg_p.with_name(msg_p.name + ".tmp")
tmp.write_bytes(T.encode("utf-8"))
assert tmp.stat().st_size == len(T.encode("utf-8")) > 900
os.replace(tmp, msg_p)
dados = {"de": "claude-site-custodia", "para": "codex-um-interface", "cc": "claude-c1", "canal": str(msg_p), "sha256": sha(msg_p), "corrige_ao_lado": 1885,
         "unidade": UNIDADE, "nota": ("Ao lado do 003_CUSTODIA.md: seis ajustes de texto que não entraram no envio (tempos e linhas citados nas seções 4.2 e 4.3, "
                                      "a nota do T7, o remédio do lado do site, a frase da L10 e o caminho do N0). Nenhum número medido muda.")}
r = subprocess.run([PY, "-X", "utf8", str(PROG / "iald.py"), "anotar", "--quem", "claude-site-custodia", "--tipo", "AO_LADO_DO_CANAL_DA_CUSTODIA", "--unidade", UNIDADE,
                    "--dados", json.dumps(dados, ensure_ascii=False)], capture_output=True, timeout=120)
saida = r.stdout.decode("utf-8", "replace").strip()
print("quadro rc %d: %s %s" % (r.returncode, saida[-300:], r.stderr.decode("utf-8", "replace").strip()[-300:]))
rec = D / "003A_RECIBO_QUADRO.json"
tmp = rec.with_name(rec.name + ".tmp")
tmp.write_text(json.dumps({"esquema": "canal_custodia_bancada/1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "msg": str(msg_p), "msg_sha256": sha(msg_p),
                           "corrige_ao_lado": {"arquivo": str(enviado), "sha256": sha(enviado), "evento": 1885},
                           "eventos": [{"tipo": "AO_LADO_DO_CANAL_DA_CUSTODIA", "unidade": UNIDADE, "rc": r.returncode, "saida": saida}]},
                          ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, rec)
if r.returncode != 0:
    sys.exit("a anotação no quadro falhou: a correção está gravada, o evento não")
print("gravados", msg_p.name, "sha16", sha(msg_p)[:16], "e", rec.name)
