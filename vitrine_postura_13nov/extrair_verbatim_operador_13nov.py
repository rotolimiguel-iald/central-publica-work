# -*- coding: utf-8 -*-
"""Extrai do transcrito desta sessão, por script (nunca redigitado), as duas falas do operador de 13/11/2026 e grava cada uma como veio:
  1. a ordem da vitrine (a postura do README e de toda a vitrine diante do resultado; a auditoria de seleção);
  2. o aviso do depósito da v411 no Zenodo (o DOI).
Arquivo novo ('xb'); imprime bytes e sha256. Não toca o transcrito. 13/11/2026, claude-site-custodia."""
import hashlib, json, sys
from pathlib import Path

TR = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\f50b1d05-8292-4283-87ca-6534734053b5.jsonl")
ALVOS = [
    ("veja o que podemos melhorar", Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt")),
    ("publicado no nosso zenodo", Path(r"C:\IALD\Central de Patentes\work\zenodo_v411_13nov\OPERADOR_13nov_publicado_no_nosso_zenodo_v411_verbatim.txt")),
]


def textos(o):
    """todos os textos de uma linha do transcrito que sejam fala de usuário (string ou blocos de texto)"""
    out = []
    m = o.get("message") if isinstance(o, dict) else None
    if isinstance(m, dict) and m.get("role") == "user":
        c = m.get("content")
        if isinstance(c, str):
            out.append(c)
        elif isinstance(c, list):
            out += [b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
    for k in ("content", "text", "prompt"):                      # mensagens enfileiradas no meio do turno
        v = o.get(k) if isinstance(o, dict) else None
        if isinstance(v, str):
            out.append(v)
    att = o.get("attachment") if isinstance(o, dict) else None
    if isinstance(att, dict):
        for k in ("prompt", "text", "content"):
            v = att.get(k)
            if isinstance(v, str):
                out.append(v)
            elif isinstance(v, list):
                out += [b.get("text", "") for b in v if isinstance(b, dict) and b.get("type") == "text"]
    return out


achados = {a: [] for a, _ in ALVOS}
with TR.open("r", encoding="utf-8") as f:
    for n, ln in enumerate(f, 1):
        if not any(a in ln for a, _ in ALVOS):
            continue
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        for t in textos(o):
            for a, _ in ALVOS:
                if a in t and "<system-reminder" not in t.split(a)[0][-400:]:
                    achados[a].append((n, o.get("type"), t))
for a, dst in ALVOS:
    cands = achados[a]
    # a fala do operador é o texto MAIS CURTO que contém a marca (as outras ocorrências são citações dentro de textos maiores)
    cands = sorted(cands, key=lambda x: len(x[2]))
    assert cands, "fala não achada no transcrito: %r - PARAR" % a
    n, tipo, t = cands[0]
    print("---- %r: %d ocorrência(s); a mais curta na linha %d (tipo %s), %d caracteres" % (a, len(cands), n, tipo, len(t)))
    print(t[:160].replace("\n", " ⏎ "), "…", t[-110:].replace("\n", " ⏎ "))
    if "--gravar" in sys.argv:
        b = t.encode("utf-8")
        dst.parent.mkdir(parents=True, exist_ok=True)
        with dst.open("xb") as fh:
            fh.write(b)
        print("gravado:", dst, "|", len(b), "B | sha256", hashlib.sha256(b).hexdigest())
