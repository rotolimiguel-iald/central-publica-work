# -*- coding: utf-8 -*-
"""acom_referencia_v419_20dez.py -- (gerencia c1, 20/12/2026) a child ACOM reference for the mission «the v419: the closing of P = nP» (molde: v418\\acom_referencia_v418_16dez.py).

Why: the c1's reference of 27/10 can no longer be projected (ProjectionOverflow: its mandatory state passed the automatic ceiling of
1 000 000 characters); get and transition still work there, and nothing in it changes. The protocol's answer is a reference of the
mission: init with the authorised original source (the operator's order of 16/12, by bytes) and the old context as parent (constraints
inherited). This script: (1) init (idempotent: the same request id is reused from the reference file once it exists); (2) one transition
with the state of the mission; (3) project, to show that the projection works.
usage: python -I -B -X utf8 acom_referencia_v418_16dez.py "<state text>" "<next action>"
"""
import hashlib
import json
import os
import subprocess
import sys
import uuid

PY = r"C:\Python314\python.exe"
CLI = r"C:\IALD\MEMORIA_IALD\session_memory.py"
FONTE = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_"
         r"incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt")
MAE = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418\SESSION_REFERENCE_c1_v418_16dez.json"
REF = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\SESSION_REFERENCE_c1_v419_20dez.json"
ATOR = {"id": "claude-c1", "kind": "agent"}


def acom(req):
    r = subprocess.run([PY, "-X", "utf8", CLI], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=600)
    out = r.stdout.decode("utf-8", "replace")
    try:
        return json.loads(out)
    except Exception:
        return {"ok": False, "raw": out[:500], "stderr": r.stderr.decode("utf-8", "replace")[:500]}


def achar(x, k):
    if isinstance(x, dict):
        if k in x:
            return x[k]
        for v in x.values():
            y = achar(v, k)
            if y is not None:
                return y
    elif isinstance(x, list):
        for v in x:
            y = achar(v, k)
            if y is not None:
                return y
    return None


def main():
    estado, proxima = sys.argv[1], sys.argv[2]
    mae = json.load(open(MAE, encoding="utf-8"))
    raw = open(FONTE, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    rid = json.load(open(REF, encoding="utf-8"))["request_id"] if os.path.exists(REF) else str(uuid.uuid4())
    ini = acom({"operation": "init", "objective_file": FONTE, "objective_sha256": sha, "request_id": rid, "scope": mae["scope"],
                "actor": ATOR, "parent_id": mae["context_id"], "write_reference": REF})
    print("init: ok %s %s" % (ini.get("ok"), ini.get("error") or ""), flush=True)
    assert ini.get("ok"), ini
    g = acom({"operation": "get", "reference": REF})
    rev = achar(g, "revision")
    eid = "c1-20dez-v419-estado-" + hashlib.sha256((estado + proxima).encode("utf-8")).hexdigest()[:10]
    t = acom({"operation": "transition", "reference": REF, "actor": ATOR, "expected_revision": rev, "event_id": eid,
              "changes": {"records": [{"id": eid, "kind": "fact", "statute": "REAL", "text": estado,
                                       "sources": [{"kind": "artifact", "ref": "%s#sha256:%s" % (FONTE, sha)}]}],
                          "flow": {"phase": "v419_preparacao_20dez", "next_action": proxima}}})
    print("transition: revisao esperada %s | ok %s %s" % (rev, t.get("ok"), t.get("error") or t.get("message") or ""), flush=True)
    assert t.get("ok"), t
    p = acom({"operation": "project", "reference": REF})
    print("project: ok %s | budget %s %s | chars %s" % (p.get("ok"), achar(p, "budget_chars"), achar(p, "budget_mode"), len(achar(p, "text") or "")), flush=True)
    assert p.get("ok"), p
    print("referencia:", REF)
    return 0


if __name__ == "__main__":
    sys.exit(main())
