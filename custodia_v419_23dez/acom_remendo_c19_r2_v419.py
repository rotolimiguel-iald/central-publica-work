# -*- coding: utf-8 -*-
r"""Transição ACOM (claude-site-custodia, 23/12/2026, 23:1x): o r2 do remendo do C19, pela leitura da gerência c1 do diff do r1 (sem achado
que impeça; sugestão: conferir que a MEDIDA_ULTIMA.json é deste medir). Ao lado de g1_remendo_c19_torre_jev_23dez (revisão 47). Hashes lidos
dos arquivos; revisão esperada lida do get; handles preservados. Sem --aplicar: só mostra."""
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
EVENTO = "custodia-v419-remendo-c19-r2-carimbo-23dez"
F = {
    "quadro": CEN / "tools" / "custodia_g1" / "quadro.py",
    "quadro_bak_r1": CEN / "tools" / "custodia_g1" / "quadro.py.bak_20261223_231004_c19_torre_jev_r1",
    "diff_r1_r2": W / "DIFF_C19_TORRE_JEV_r1_para_r2.patch",
    "diff_total_r2": W / "DIFF_C19_TORRE_JEV_quadro_py_r2.patch",
    "remendo_r2": W / "remendo_c19_torre_jev_r2.py",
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
    if h["quadro_bak_r1"][:16] != "31f3c60a62c304db" or h["quadro"][:16] != "a791977b38ccb63d":
        raise SystemExit("PARAR: o quadro.py ou o backup do r1 não são os do r2")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "g1_remendo_c19_r2_carimbo_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Ao lado de g1_remendo_c19_torre_jev_23dez (revisão 47). A gerência c1 leu o diff do r1: sem achado que impeça; sugestão, sem "
                  "travar: a decisão lia a MEDIDA_ULTIMA.json sem conferir que foi aquele medir que a escreveu. O teste ganhou dois casos (medida "
                  "velha; medida sem carimbo), que FALHAVAM no r1 (8 de 10). O r2: a decisão só se apoia numa medida deste ensaio (o carimbo "
                  "medido_em, relógio local, não anterior ao começo da chamada; ausente ou ilegível também não serve). quadro.py sha16 %s "
                  "(backup do r1 ao lado, sha16 %s); 10 de 10 casos na cópia temporária e no pacote real; na Torre real da v419 devolve None "
                  "sem rodar nada. Diff r1 -> r2 sha16 %s; diff total contra o HEAD sha16 %s. Segue sem commit.")
                 % (h["quadro"][:16], h["quadro_bak_r1"][:16], h["diff_r1_r2"][:16], h["diff_total_r2"][:16]),
         "sources": art("quadro", "quadro_bak_r1", "diff_r1_r2", "diff_total_r2", "remendo_r2", "teste")},
        {"id": "g1_remendo_c19_pendente_commit_23dez_r2", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de g1_remendo_c19_pendente_commit_23dez. O remendo do C19 (agora r2) está vivo e sem commit. Vai no commit de "
                  "ferramentas da custódia da v420, por caminho (só tools/custodia_g1/quadro.py), depois de a gerência c1 reler só o trecho do "
                  "r2 (%s), como ela ofereceu." % F["diff_r1_r2"].name),
         "sources": art("diff_r1_r2", "diff_total_r2")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = [dict(x) for x in flow0["handles"]]
    if not handles:
        raise SystemExit("PARAR: handles vazios")
    novo = {"id": "remendo-c19-torre-jev-r2-20261223_2310", "cmd": "work\\custodia_v419_23dez\\remendo_c19_torre_jev_r2.py --aplicar",
            "recibo": str(F["diff_r1_r2"]), "recibo_sha256": h["diff_r1_r2"],
            "resultado": "r2 aplicado ao vivo (o carimbo da medida); 10 de 10 casos; sem commit", "started": "2026-12-23T23:10:04-03:00",
            "status": "returned", "no_repeat": True}
    if novo["id"] not in {x.get("id") for x in handles}:
        handles.append(novo)
    flow = {"phase": flow0.get("phase"), "next_action": flow0.get("next_action"), "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:3000])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_remendo_c19_r2_v419_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
