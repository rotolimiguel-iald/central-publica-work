# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] o evento da GERENCIA que registra, no quadro, a decisao do operador sobre os tres atos que sao dele no B(n) da v415 (como o 1689 foi para a v413). A fala dele ja' esta' por bytes em
# work\cunhagens_13out (OPERADOR_<...>_verbatim.txt); este script NAO a escreve: confere o arquivo, o sha256 e que o trecho citado e' LITERAL da fala, e anota o evento. Depois, V415_EVENTO_DECISAO=<seq> e V415_EVENTO_DECISAO_HASH=<hash16> alimentam os recibos.
"""uso: python -I -B -X utf8 evento_decisao_operador_v415.py <fala (caminho absoluto)> <trecho literal da fala que autoriza> ; imprime EVENTO=<seq> EVENTO_HASH=<hash16> e as variaveis para os recibos.
O evento (tipo AVISO_DECISAO_DO_OPERADOR_B22, quem claude-c1, unidade F0.6): {versao, aviso, fala, fala_sha16, decisao_do_operador, atos: [parar_pelo_pid, aplicar_B22, religar_com_a_placa]}. Nunca anota duas vezes (reconhece o elo igual)."""
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import autorizacao_bn_v415 as AU  # noqa: E402
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    fala, trecho = os.path.abspath(argv[0]), argv[1].strip()
    nome = os.path.basename(fala)
    assert os.path.isfile(fala) and nome.startswith("OPERADOR_") and nome.endswith("_verbatim.txt") and AU._no_diretorio(fala, DBN.CUNHAGENS_DIR), "a fala tem de ser OPERADOR_<...>_verbatim.txt dentro de %s" % DBN.CUNHAGENS_DIR
    raw = open(fala, "rb").read()
    texto = raw.decode("utf-8")
    assert len(trecho) >= 8 and trecho in texto, "o trecho citado nao e' literal na fala do operador"
    assert "bancada" in U.texto_normalizado(texto), "a fala nao fala da Bancada"
    dados = {"versao": DBN.UM_VERSION_BN, "aviso": "decisao do operador: os tres atos do B%d da v415 (parar a Bancada pelo PID, aplicar B%d, religar com a placa)" % (DBN.N_SEGUINTE, DBN.N_SEGUINTE),
             "fala": fala, "fala_sha16": hashlib.sha256(raw).hexdigest()[:16], "decisao_do_operador": trecho, "atos": list(DBN.ATOS_AUTORIZADOS), "unidade": "F0.6"}
    livro = U.livro_conferido(DBN.QUADRO)
    ja = sorted((e for e in livro["eventos"].values() if e.get("quem") == "claude-c1" and e.get("tipo") == DBN.TIPO_DECISAO and e.get("dados") == dados), key=lambda e: e["seq"])
    if ja:
        print("o evento desta decisao ja' esta' no livro (seq %d): nada foi anotado de novo" % ja[-1]["seq"])
        seq, h = ja[-1]["seq"], ja[-1]["hash"]
    else:
        r = subprocess.run([DBN.PYTHON, "-B", "-X", "utf8", DBN.IALD_PY, "anotar", "--quem", "claude-c1", "--tipo", DBN.TIPO_DECISAO, "--unidade", "F0.6", "--dados", json.dumps(dados, ensure_ascii=False)],
                           capture_output=True, text=True, encoding="utf-8", cwd=os.path.dirname(DBN.IALD_PY), stdin=subprocess.DEVNULL)
        print((r.stdout or "").strip(), (r.stderr or "").strip()[-300:])
        assert r.returncode == 0, "o iald.py anotar saiu com rc %d: conferir o livro antes de repetir" % r.returncode
        ret = json.loads([l for l in (r.stdout or "").splitlines() if l.strip().startswith("{")][-1])
        assert ret.get("ok") is True and isinstance(ret.get("evento"), int) and re.fullmatch(r"[0-9a-f]{16}", str(ret.get("hash"))), ("retorno do iald.py anotar fora do formato", ret)
        e = U.livro_conferido(DBN.QUADRO)["eventos"].get(ret["evento"]) or {}
        assert str(e.get("hash")).startswith(ret["hash"]) and e.get("tipo") == DBN.TIPO_DECISAO and e.get("quem") == "claude-c1" and e.get("dados") == dados, "o elo anotado nao e' o evento pedido"
        seq, h = ret["evento"], e["hash"]
    print("EVENTO=%d EVENTO_HASH=%s" % (seq, h[:16]))
    print("V415_AUTORIZACAO_ARQ=%s V415_AUTORIZACAO_SHA256=%s V415_EVENTO_DECISAO=%d V415_EVENTO_DECISAO_HASH=%s" % (fala, hashlib.sha256(raw).hexdigest(), seq, h[:16]))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
