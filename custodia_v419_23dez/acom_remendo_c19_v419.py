# -*- coding: utf-8 -*-
r"""Transição ACOM (claude-site-custodia, 23/12/2026, 22:5x): o remendo estreito do C19 (lição 13 da custódia v419) aplicado ao vivo em
tools\custodia_g1\quadro.py, sem commit: vai no commit de ferramentas da custódia da v420, depois da leitura do diff pela gerência c1 (que o
convidou: “pode entrar no seu próximo push de ferramentas, eu leio o diff”). E o termo privado da v420 conferido. Hashes lidos dos arquivos;
revisão esperada lida do get; handles preservados. Sem --aplicar: só mostra."""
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
EVENTO = "custodia-v419-remendo-c19-torre-jev-23dez"
F = {
    "quadro": CEN / "tools" / "custodia_g1" / "quadro.py",
    "quadro_bak": CEN / "tools" / "custodia_g1" / "quadro.py.bak_20261223_224920_c19_torre_jev",
    "diff": W / "DIFF_C19_TORRE_JEV_quadro_py.patch",
    "remendo": W / "remendo_c19_torre_jev.py",
    "teste": W / "teste_remendo_c19_torre_jev.py",
    "termo_v420": CEN / "work" / "custodia_G1" / "decisoes" / "TERMO_PRIVADO_ISENTO_v420.json",
    "termo_v419": CEN / "work" / "custodia_G1" / "decisoes" / "TERMO_PRIVADO_ISENTO_v419.json",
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
    if h["quadro_bak"][:16] != "d6df72da7da6c7ff" or h["quadro"][:16] != "31f3c60a62c304db":
        raise SystemExit("PARAR: o quadro.py ou o backup não são os do remendo")
    t20 = json.loads(F["termo_v420"].read_bytes().decode("utf-8"))
    t19 = json.loads(F["termo_v419"].read_bytes().decode("utf-8"))
    iguais = all(t20.get(k) == t19.get(k) for k in ("marcadores", "nomes_exatos", "alcance", "ordem", "ordem_sha256", "schema"))
    if not iguais or (t20.get("derivado_de") or {}).get("sha256") != h["termo_v419"]:
        raise SystemExit("PARAR: o termo da v420 não é a lista da v419")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "g1_remendo_c19_torre_jev_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Remendo estreito do C19 da G1 aplicado ao vivo em tools\\custodia_g1\\quadro.py (base sha16 %s, backup de bytes ao lado; novo "
                  "sha16 %s), SEM commit: a função torre_regenerar_se_so_o_jev regenera o contrato da Torre só quando ele tem os dois pinos do "
                  "JEV em None, o ensaio torre.py medir não tem FALHA nem código fora de 0/1 e os pinos mudados são exatamente os dois do JEV; "
                  "depois do gerar, confere que o contrato novo fixa o arquivo do JEV que a Torre escolheu, senão Parar. Teste de 8 casos sobre "
                  "Torres sintéticas: 8 de 8, na cópia temporária e no pacote real; na Torre real da v419 (JEV já fixado) devolve None sem rodar "
                  "nada. Diff sha16 %s.") % (h["quadro_bak"][:16], h["quadro"][:16], h["diff"][:16]),
         "sources": art("quadro", "quadro_bak", "diff", "remendo", "teste")},
        {"id": "termo_privado_v420_conferido_23dez", "kind": "fact", "statute": "REAL",
         "text": ("A gerência c1 avisou que a ferramenta dela gravou work\\custodia_G1\\decisoes\\TERMO_PRIVADO_ISENTO_v420.json (sha16 %s). "
                  "Conferido pela custódia: marcadores, nomes exatos, alcance, ordem e schema iguais aos da v419; derivado_de cita o termo da "
                  "v419 pelo sha256; mudam só a versão, a data e a frase do rito.") % h["termo_v420"][:16],
         "sources": art("termo_v420", "termo_v419")},
        {"id": "g1_remendo_c19_pendente_commit_23dez", "kind": "pending", "statute": "OPEN",
         "text": ("O remendo do C19 está vivo e sem commit. Vai no commit de ferramentas da custódia da v420, por caminho (só "
                  "tools/custodia_g1/quadro.py; há outros arquivos de tools/ modificados por outras sessões, que não são da custódia), depois "
                  "de a gerência c1 ler o diff (%s)." % F["diff"].name),
         "sources": art("diff")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = [dict(x) for x in flow0["handles"]]
    if not handles:
        raise SystemExit("PARAR: handles vazios")
    novo = {"id": "remendo-c19-torre-jev-20261223_2249", "cmd": "work\\custodia_v419_23dez\\remendo_c19_torre_jev.py --aplicar",
            "recibo": str(F["diff"]), "recibo_sha256": h["diff"], "resultado": "quadro.py remendado ao vivo; 8 de 8 casos; sem commit (vai na custódia da v420)",
            "started": "2026-12-23T22:49:20-03:00", "status": "returned", "no_repeat": True}
    if novo["id"] not in {x.get("id") for x in handles}:
        handles.append(novo)
    flow = {"phase": "custodia_v419_fechada",
            "next_action": ("nada da custódia v419 em aberto; o remendo do C19 vai no commit de ferramentas da custódia da v420, depois da leitura "
                            "do diff pela gerência c1; o Zenodo quando o operador depositar a v419 (depois o rito do Zenodo, molde "
                            "work\\zenodo_v418_17dez); filmes do Um só com a palavra direta do operador; a próxima custódia quando o handoff "
                            "da v420 aparecer (em obra no Nós)"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:4000])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_remendo_c19_v419_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
