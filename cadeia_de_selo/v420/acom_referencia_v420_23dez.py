# -*- coding: utf-8 -*-
"""acom_referencia_v420_23dez.py -- (gerencia c1, 23/12/2026) a child ACOM reference for the mission «the v420»
(molde: v419\\acom_referencia_v419_20dez.py).

The reference of the mission: init with the authorised original source (the author's message of 23/12, by bytes) and the
v419 reference as parent (constraints inherited). This script: (1) init (idempotent: the same request id is reused from the
reference file once it exists); (2) one transition with the state of the mission; (3) project, to show that the projection works.
usage: python -I -B -X utf8 acom_referencia_v420_23dez.py "<state text>" "<next action>"
"""
import hashlib
import json
import os
import subprocess
import sys
import uuid

PY = r"C:\Python314\python.exe"
CLI = r"C:\IALD\MEMORIA_IALD\session_memory.py"
FONTE = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_23dez_ja_esta_no_git_pull_15_o_final_para_fecharmos_a_v420_"
         r"a_fronteira_custo_existencial_do_feixo_referencial_do_nome_verbatim.txt")
MAE = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\SESSION_REFERENCE_c1_v419_20dez.json"
REF = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v420\SESSION_REFERENCE_c1_v420_23dez.json"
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
    eid = "c1-23dez-v420-estado-" + hashlib.sha256((estado + proxima).encode("utf-8")).hexdigest()[:10]
    t = acom({"operation": "transition", "reference": REF, "actor": ATOR, "expected_revision": rev, "event_id": eid,
              "changes": {"records": [{"id": eid, "kind": "fact", "statute": "REAL", "text": estado,
                                       "sources": [{"kind": "artifact", "ref": "%s#sha256:%s" % (FONTE, sha)}]}],
                          "flow": {"phase": "v420_preparacao_23dez", "next_action": proxima}}})
    print("transition: revisao esperada %s | ok %s %s" % (rev, t.get("ok"), t.get("error") or t.get("message") or ""), flush=True)
    assert t.get("ok"), t
    p = acom({"operation": "project", "reference": REF})
    print("project: ok %s | budget %s %s | chars %s" % (p.get("ok"), achar(p, "budget_chars"), achar(p, "budget_mode"), len(achar(p, "text") or "")), flush=True)
    assert p.get("ok"), p
    print("referencia:", REF)
    return 0


if __name__ == "__main__":
    sys.exit(main())
