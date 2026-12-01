# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/evento_c1_b3_v413.py (o conjunto fechado de chaves do esboco; a ordem ENSAIO -> evento -> APLICAR imposta; nunca anotar duas vezes; o elo conferido no livro INTEIRO),
# no CAMINHO COMUM: o candidato vem do pino `candidato` do PINOS_BN_v415.json (o um.py da rodada), sem cadeia de selos e sem ESPERADOS.
"""Evento c1 SINCRONIZACAO_BANCADA do B(n) da v415 (B22 sobre a producao que pina o B21 da v413), no conjunto fechado de chaves do esboco R3.6 (versao, acao, bancada, um_py, selo, unidade F0.6; autor quem=claude-c1).
Antes de anotar exige o stdout do ENSAIO pos-selo (passo 10) e o b3_recibo_v415.py dele com rc 0; o um.py do Nos tem de ser o candidato pinado; depois de anotar exige o rc 0 do iald.py, le o JSON {"ok": true, "evento": N, "hash": H},
confere o elo no livro conferido INTEIRO, exige o evento POSTERIOR ao fim do recibo do ensaio e imprime EVENTO=N EVENTO_HASH=H. Grava no quadro SO' o evento (pelo iald.py anotar); nada mais."""
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    ensaio_out = os.path.join(DBN.SAIDAS_BN_DIR, "b3_ensaio_out.txt")
    assert os.path.isfile(ensaio_out), "sem o stdout do ENSAIO pos-selo (%s): a ordem e' ENSAIO -> evento -> APLICAR; nada foi anotado no quadro" % ensaio_out
    rr = subprocess.run([DBN.PYTHON, "-I", "-B", "-X", "utf8", os.path.join(D, "b3_recibo_v415.py"), ensaio_out, "ensaio"], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    assert rr.returncode == 0, ("o recibo do ENSAIO pos-selo nao confere (b3_recibo_v415.py rc %d): nada foi anotado no quadro" % rr.returncode, (rr.stdout or "")[-800:])
    rec_ensaio = json.loads([l_ for l_ in open(ensaio_out, encoding="utf-8", errors="replace").read().splitlines() if l_.strip().startswith("{")][-1])["recibo"]
    pinos = U.ler_json(DBN.PINOS_BN_ARQ)
    cand = (pinos.get("candidato") or {}).get("sha256")
    dados = {"versao": DBN.UM_VERSION_BN, "acao": "sincronizacao", "bancada": DBN.PRODUCAO, "um_py": sha(os.path.join(DBN.NOS, "um.py")), "selo": sha(os.path.join(DBN.NOS, "um_absoluto_selo.json")), "unidade": "F0.6"}
    assert cand and dados["um_py"] == cand, ("o um.py do Nos nao e' o candidato pinado em PINOS_BN_v415.json", dados["um_py"][:16], str(cand)[:16])
    livro0 = U.livro_conferido(DBN.QUADRO)
    fim = U.instante(U.ler_json(rec_ensaio)["fim_utc"])
    ja = sorted((e_ for e_ in livro0["eventos"].values() if e_.get("quem") == "claude-c1" and e_.get("tipo") == "SINCRONIZACAO_BANCADA" and e_.get("dados") == dados and U.instante(e_["quando"]) > fim), key=lambda e_: e_["seq"])
    if ja:
        print("o evento deste ensaio ja esta' no livro (seq %d): nada foi anotado de novo" % ja[-1]["seq"])
        print("EVENTO=%d EVENTO_HASH=%s" % (ja[-1]["seq"], ja[-1]["hash"][:16]))
        return 0
    r = subprocess.run([DBN.PYTHON, "-B", "-X", "utf8", DBN.IALD_PY, "anotar", "--quem", "claude-c1", "--tipo", "SINCRONIZACAO_BANCADA", "--unidade", "F0.6", "--dados", json.dumps(dados, ensure_ascii=False)],
                       capture_output=True, text=True, encoding="utf-8", cwd=os.path.dirname(DBN.IALD_PY), stdin=subprocess.DEVNULL)
    print((r.stdout or "").strip(), (r.stderr or "").strip()[-300:])
    assert r.returncode == 0, "o iald.py anotar saiu com rc %d: nao se sabe se o evento foi anotado; conferir o livro antes de repetir" % r.returncode
    ret = json.loads([l_ for l_ in (r.stdout or "").splitlines() if l_.strip().startswith("{")][-1])
    assert ret.get("ok") is True and isinstance(ret.get("evento"), int) and re.fullmatch(r"[0-9a-f]{16}", str(ret.get("hash"))), ("o retorno do iald.py anotar nao e' {ok, evento, hash}", ret)
    e = U.livro_conferido(DBN.QUADRO)["eventos"].get(ret["evento"]) or {}
    assert str(e.get("hash")).startswith(ret["hash"]) and e.get("quem") == "claude-c1" and e.get("tipo") == "SINCRONIZACAO_BANCADA" and e.get("dados") == dados, "o elo anotado nao e' o evento pedido, no livro conferido inteiro"
    assert U.instante(e["quando"]) > fim, "o evento nao e' posterior ao fim do recibo do ENSAIO pos-selo"
    print("EVENTO=%d EVENTO_HASH=%s" % (ret["evento"], ret["hash"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
