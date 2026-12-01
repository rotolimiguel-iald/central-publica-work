# -*- coding: utf-8 -*-
"""anotar_palavra_do_operador_pergunta_3_v415.py -- (manager c1, 26/11/2026) records in the house board (PROGRAMA_IALD\\eventos.jsonl), with the
board's own tool and its existing type `palavra_do_operador`, the operator's answer to question 3 of RESPONDER_AQUI_um_py_v415.md (the revised
rule of the Bancada synchronizer, R3.7). The speech is read by bytes from work\\cunhagens_13out; the quoted excerpt must be literal in it; the
sha16 is computed here. Never annotates twice (recognizes an equal link). The three acts of the B(n) are recorded by the other tool
(evento_decisao_operador_v415.py), on the speech of 25/11 that names the Bancada. usage: python -I -B -X utf8 anotar_palavra_do_operador_pergunta_3_v415.py"""
import hashlib
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
FALA = os.path.join(DBN.CUNHAGENS_DIR, "OPERADOR_26nov_sim_concordo_em_mudar_a_regra_3_concordo_basta_tudo_sincronizado_com_o_um_py_mais_recente_verbatim.txt")
TRECHO = "sim concordo em mudar a regra (3: concordo)"
raw = open(FALA, "rb").read()
assert TRECHO in raw.decode("utf-8"), "o trecho citado nao e' literal na fala"
dados = {"pendencia": "pergunta 3 de work\\cadeia_de_selo\\v415\\RESPONDER_AQUI_um_py_v415.md: a revisao R3.7 do esboco da Bancada (o residuo fora do manifesto)",
         "decisao": TRECHO, "leitura_da_gerencia": "e' o «3: autorizo» da pergunta: a Bancada passa para a v415 com a ferramenta revisada",
         "fala": FALA, "verbatim_sha16": hashlib.sha256(raw).hexdigest()[:16], "versao": DBN.UM_VERSION_BN, "unidade": "F0.6"}
livro = U.livro_conferido(DBN.QUADRO)
ja = sorted((e for e in livro["eventos"].values() if e.get("quem") == "claude-c1" and e.get("tipo") == "palavra_do_operador" and e.get("dados") == dados), key=lambda e: e["seq"])
if ja:
    print("a palavra ja' esta' no livro (seq %d): nada foi anotado de novo" % ja[-1]["seq"])
    seq, h = ja[-1]["seq"], ja[-1]["hash"]
else:
    r = subprocess.run([DBN.PYTHON, "-B", "-X", "utf8", DBN.IALD_PY, "anotar", "--quem", "claude-c1", "--tipo", "palavra_do_operador", "--unidade", "F0.6",
                        "--dados", json.dumps(dados, ensure_ascii=False)],
                       capture_output=True, text=True, encoding="utf-8", cwd=os.path.dirname(DBN.IALD_PY), stdin=subprocess.DEVNULL)
    print((r.stdout or "").strip()[:400], (r.stderr or "").strip()[-300:])
    assert r.returncode == 0, "o iald.py anotar saiu com rc %d: conferir o livro antes de repetir" % r.returncode
    ret = json.loads([l for l in (r.stdout or "").splitlines() if l.strip().startswith("{")][-1])
    e = U.livro_conferido(DBN.QUADRO)["eventos"].get(ret["evento"]) or {}
    assert e.get("tipo") == "palavra_do_operador" and e.get("quem") == "claude-c1" and e.get("dados") == dados, "o elo anotado nao e' o pedido"
    seq, h = ret["evento"], e["hash"]
print("PALAVRA_EVENTO=%d PALAVRA_HASH=%s" % (seq, h[:16]))
