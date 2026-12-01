# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/aviso_f06_v413.py: o aviso F0.6 que aponta os tres recibos do B(n) (o pino conjunto), para o Codex encerrar a unidade dele. Ato da gerencia.
"""aviso_f06_v415.py -- DEPOIS do passo 11 (fechar_bn_v415.py): anota no quadro, pelo iald.py anotar (--quem claude-c1 --unidade F0.6), o aviso de que o B22 da v415 foi aplicado e os tres recibos estao conferidos: o pino conjunto (caminho e sha256),
os tres recibos (caminho e sha256, reconferidos contra o pino), o evento da sincronizacao (seq e hash) e o deployment servido. Se o pino conjunto traz copias entregues (fechar --entrega), elas entram conferidas por sha256.
Nunca anota duas vezes: se o livro conferido ja traz o aviso da claude-c1 com este mesmo pino conjunto, devolve o elo e sai. Exige o rc 0 do iald.py e confere o elo novo no livro inteiro.
uso: python -I -B -X utf8 aviso_f06_v415.py [--entrega <pasta>]   (imprime AVISO=<seq> AVISO_HASH=<hash16>)"""
import argparse
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

TIPO = "AVISO_RECIBOS_B%d_ENTREGUES" % DBN.N_SEGUINTE


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrega", default=None)
    a = ap.parse_args(argv)
    pino_p = os.path.join(DBN.SAIDAS_BN_DIR, "PINO_RECIBOS_B%d_v415.json" % DBN.N_SEGUINTE)
    assert os.path.isfile(pino_p), "sem o pino conjunto dos tres recibos (%s): o aviso so' vem depois do passo 11 (fechar_bn_v415.py)" % pino_p
    pino = U.ler_json(pino_p)
    recibos = {}
    for k_, v_ in pino["recibos"].items():
        assert U.sha256_arquivo(v_["path"]) == v_["sha256"], "o recibo %s mudou depois do pino conjunto" % k_
        recibos[k_] = {"path": v_["path"], "sha256": v_["sha256"]}
        if a.entrega:
            copia = os.path.join(a.entrega, os.path.basename(v_["path"]))
            assert os.path.isfile(copia) and U.sha256_arquivo(copia) == v_["sha256"], "a copia do recibo %s na pasta de entrega falta ou diverge" % k_
            recibos[k_]["entrega"] = copia
    pino_sha = U.sha256_arquivo(pino_p)
    dados = {"versao": DBN.UM_VERSION_BN, "aviso": "B%d da v415 aplicado; os tres recibos do B(n) conferidos e achados pela custodia (um por papel)" % DBN.N_SEGUINTE, "pino_conjunto": {"path": pino_p, "sha256": pino_sha},
             "recibos": recibos, "evento_sincronizacao": pino.get("evento_c1"), "deployment_servido": (pino.get("de_para") or {}).get("para"),
             "para": "codex do app e custodia: o elo B(n) da v415 esta' fechado; os tres recibos e o pino estao nos caminhos indicados"}
    l0 = U.livro_conferido(DBN.QUADRO)
    ja = sorted((e_ for e_ in l0["eventos"].values() if e_.get("quem") == "claude-c1" and e_.get("tipo") == TIPO and ((e_.get("dados") or {}).get("pino_conjunto") or {}).get("sha256") == pino_sha), key=lambda e_: e_["seq"])
    if ja:
        print("o aviso deste pino conjunto ja esta' no livro (seq %d): nada foi anotado de novo" % ja[-1]["seq"])
        print("AVISO=%d AVISO_HASH=%s" % (ja[-1]["seq"], ja[-1]["hash"][:16]))
        return 0
    r = subprocess.run([DBN.PYTHON, "-B", "-X", "utf8", DBN.IALD_PY, "anotar", "--quem", "claude-c1", "--tipo", TIPO, "--unidade", "F0.6", "--dados", json.dumps(dados, ensure_ascii=False)],
                       capture_output=True, text=True, encoding="utf-8", cwd=os.path.dirname(DBN.IALD_PY), stdin=subprocess.DEVNULL)
    print((r.stdout or "").strip(), (r.stderr or "").strip()[-300:])
    assert r.returncode == 0, "o iald.py anotar saiu com rc %d: nao se sabe se o aviso foi anotado; conferir o livro antes de repetir" % r.returncode
    ret = json.loads([l_ for l_ in (r.stdout or "").splitlines() if l_.strip().startswith("{")][-1])
    assert ret.get("ok") is True and isinstance(ret.get("evento"), int) and re.fullmatch(r"[0-9a-f]{16}", str(ret.get("hash"))), ("o retorno do iald.py anotar nao e' {ok, evento, hash}", ret)
    e = U.livro_conferido(DBN.QUADRO)["eventos"].get(ret["evento"]) or {}
    assert str(e.get("hash")).startswith(ret["hash"]) and e.get("quem") == "claude-c1" and e.get("tipo") == TIPO and ((e.get("dados") or {}).get("pino_conjunto") or {}).get("sha256") == pino_sha, "o elo anotado nao e' o aviso pedido"
    print("AVISO=%d AVISO_HASH=%s" % (ret["evento"], ret["hash"]))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
