# -*- coding: utf-8 -*-
"""Guarda os testes da identidade, registra a errata de 2253 no Mapa, a transicao ACOM e o deposito na fila. claude-site-custodia, 22/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
SCR = Path(r"C:\Users\rotol\AppData\Local\Temp\claude\b4ca26c934d2167f\f50b1d05-8292-4283-87ca-6534734053b5\scratchpad")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
PARECER = W / "PARECER_IDENTIDADE_v413_22nov.md"


def novo(p, b):
    if p.exists() and p.read_bytes() != b:
        sys.exit("ja existe com outros bytes, nao sobrescrevo: %s" % p)
    t = p.with_name(p.name + ".tmp")
    t.write_bytes(b)
    if t.stat().st_size != len(b):
        sys.exit("tamanho divergente: %s" % t)
    t.replace(p)
    return p


def roda(args, entrada=None):
    r = subprocess.run(args, input=entrada, capture_output=True, timeout=600)
    if r.returncode != 0:
        sys.exit("falhou (%d): %s\n%s" % (r.returncode, args[1:4], (r.stdout + r.stderr).decode("utf-8", "replace")[-900:]))
    return r.stdout


def sessao(req):
    d = json.loads(roda([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], json.dumps(req, ensure_ascii=False).encode("utf-8")).decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
if g["revision"] != 13:
    sys.exit("revisao inesperada %s: conciliar antes" % g["revision"])

art = [PARECER]
for origem, nome in (("identidade_v413.py", "custodia_identidade_v413.py"), ("ponte_recusa.mjs", "custodia_ponte_recusa.mjs"),
                     ("fontes_registros.py", "custodia_fontes_registros.py")):
    art.append(novo(W / nome, (SCR / origem).read_bytes()))
saida = roda([PY, "-I", "-B", "-X", "utf8", str(art[1])])
for esperado in (b"igual ao result_hash: True", b"92a5a4031fc0628a", b"b943ce7887dded6c", b"('tamanho_igual', 'arvore', True, False, True)"):
    if esperado not in saida:
        sys.exit("a saida guardada nao traz %r" % esperado)
saida += b"\n=== fontes dos registros\n" + roda([PY, "-I", "-B", "-X", "utf8", str(art[3])])
art.append(novo(W / "custodia_identidade_v413_saida.txt", saida))

TXT = ("Errata da custodia, em nome proprio, ao lado de 2253: a ponte nao esta pronta para uma rodada inteira passar. Refeito por conta propria, so lendo: "
       "o um.py v413 sozinho materializa 1940 fontes e o selo conta 1941 (_check_damming.lean); hash formal 92a5a4031fc0628a contra 19cafe13c17bd3ad; "
       "result_hash refeito exato fa4bc45c5dcf04df e, trocado so o formal, b943ce7887dded6c; a ponte recusa. Tambem reprova o k8 de "
       "kh_n1_cobertura_v413; 68 de 81 registros dependem de arquivo externo. A pasta Lean/tgl_kernel publicada tem o hash formal selado, mas o motor "
       "nao a le nesse lugar. Defeito de reprodutibilidade; nao e teste da natureza, nao falsifica a TGL, nao move selo nem gate. Frases publicas de "
       "reproducao esperam a palavra do operador.")
errata = {"tipo": "ERRATA", "rota_id": "interface_um.ponte_modo_completo_22nov", "corrige": 2253, "estatuto": "REAL",
          "titulo": "a ponte revista nao passa na identidade a partir so do um.py", "veredito": "REPRODUZIDO__UM_PY_SOZINHO_NAO_DEVOLVE_O_RESULT_HASH_SELADO_DA_V413",
          "nota": TXT, "artefatos": [str(p) for p in art]}
jf = novo(W / "rota_errata_identidade_22nov.json", json.dumps(errata, ensure_ascii=False, indent=1).encode("utf-8"))
m = roda([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"])
print("mapa:", " ".join(m.decode("utf-8", "replace").split())[:300])

fontes = [{"kind": "artifact", "ref": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in art]
mud = {"records": [{"id": "interface_um.errata_identidade_v413", "kind": "fact", "statute": "REAL", "text": TXT, "sources": fontes}],
       "flow": {"phase": "Interface do Um: identidade da rodada inteira conferida; modo completo da v413 parado",
                "next_action": ("Aguardar o operador: creditacao no site; frases de reproducao (release, espelho e site); arabe; instalador novo. "
                                "Nada enfileirar, subir nem editar antes."),
                "handles": g["p"].get("handles", [])}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-errata-identidade-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM: %s -> %s" % (g["revision"], t.get("revision")))

txt = novo(W / "texto_deposito_identidade_v413_22nov.md",
           ("A rodada do zero da v413 nao devolve a identidade selada (conferencia independente da custodia, 22/11/2026)\n\n" + TXT + "\n").encode("utf-8"))
d = roda([PY, "-B", "-X", "utf8", str(MEM / "fila" / "memoria.py"), "depositar", "--quem", "claude-site", "--tipo", "project", "--estatuto", "REAL",
          "--alvo", "a-interface-do-um-21nov.md", "--texto-arquivo", str(txt), "--slug", "identidade-v413-rodada-do-zero", "--fonte", str(PARECER)])
print("fila:", " ".join(d.decode("utf-8", "replace").split())[:300])
for p in art:
    print(hashlib.sha256(p.read_bytes()).hexdigest()[:16], p.name)
