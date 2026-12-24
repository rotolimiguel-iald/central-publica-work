# -*- coding: utf-8 -*-
r"""Transição ACOM (claude-site-custodia, 23/12/2026, 23:1x): o r3 do remendo do C19 (nota 1, opcional, da leitura da gerência c1 do r2: o
código de saída do medir no motivo da medida velha) e a nota 2 da mesma leitura registrada sem mudança. Ao lado de g1_remendo_c19_r2_carimbo_23dez
(revisão 48). Hashes lidos dos arquivos; revisão esperada lida do get; handles preservados. Sem --aplicar: só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-remendo-c19-r3-codigo-do-medir-23dez"
F = {
    "quadro": CEN / "tools" / "custodia_g1" / "quadro.py",
    "quadro_bak_r2": CEN / "tools" / "custodia_g1" / "quadro.py.bak_20261223_231454_c19_torre_jev_r2",
    "diff_total_r3": W / "DIFF_C19_TORRE_JEV_quadro_py_r3.patch",
    "remendo_r3": W / "remendo_c19_torre_jev_r3.py",
    "teste": W / "teste_remendo_c19_torre_jev.py",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def acom(req):
    r = subprocess.run([PY, "-X", "utf8", str(ACOM_CLI)], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    d = json.loads(r.stdout.decode("utf-8"))
    if d.get("ok") is not True:
        raise SystemExit("ACOM %s falhou: %s %s" % (req["operation"], d.get("error"), str(d.get("message"))[:300]))
    return d["result"]


def main():
    for k, p in F.items():
        if not p.is_file():
            raise SystemExit("PARAR: fonte ausente %s (%s)" % (k, p))
    h = {k: sha(p) for k, p in F.items()}
    if h["quadro_bak_r2"][:16] != "a791977b38ccb63d" or h["quadro"][:16] != "bf8fe40ac9cf1c5f":
        raise SystemExit("PARAR: o quadro.py ou o backup do r2 não são os do r3")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "g1_remendo_c19_r3_codigo_do_medir_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Ao lado de g1_remendo_c19_r2_carimbo_23dez (revisão 48). A gerência c1 leu o r2: sem achado que impeça, com duas notas que não "
                  "travam. Nota 1 (opcional), acolhida como r3: o motivo da medida que não é deste ensaio passa a trazer o código de saída do "
                  "medir; os casos 7a e 7b do teste passaram a exigi-lo (falhavam no r2, 8 de 10; 10 de 10 no r3, na cópia temporária e no "
                  "pacote real). Nota 2, sem mudança: a tarefa de hora em hora da Torre pode gravar a medida na janela da chamada; o carimbo "
                  "passa com uma medida posterior a t0 e do mesmo estado; a gerência não vê dano e não pediu mudança. quadro.py sha16 %s "
                  "(backup do r2 ao lado, sha16 %s); diff total contra o HEAD sha16 %s (+61 -3). Segue sem commit; vai no commit de "
                  "ferramentas da custódia da v420, cujo diff a gerência lê antes do push.")
                 % (h["quadro"][:16], h["quadro_bak_r2"][:16], h["diff_total_r3"][:16]),
         "sources": art("quadro", "quadro_bak_r2", "diff_total_r3", "remendo_r3", "teste")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = [dict(x) for x in flow0["handles"]]
    if not handles:
        raise SystemExit("PARAR: handles vazios")
    novo = {"id": "remendo-c19-torre-jev-r3-20261223_2314", "cmd": "work\\custodia_v419_23dez\\remendo_c19_torre_jev_r3.py --aplicar",
            "recibo": str(F["diff_total_r3"]), "recibo_sha256": h["diff_total_r3"],
            "resultado": "r3 aplicado ao vivo (o código do medir no motivo); 10 de 10 casos; sem commit", "started": "2026-12-23T23:14:54-03:00",
            "status": "returned", "no_repeat": True}
    if novo["id"] not in {x.get("id") for x in handles}:
        handles.append(novo)
    flow = {"phase": flow0.get("phase"), "next_action": flow0.get("next_action"), "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:2500])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_remendo_c19_r3_v419_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
