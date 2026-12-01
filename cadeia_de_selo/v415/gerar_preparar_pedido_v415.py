# -*- coding: utf-8 -*-
"""gerar_preparar_pedido_v415.py -- derives preparar_pedido_de_lancamento_v415.py from the v414 one (anchored replacements,
each count asserted): the v415 names, the page with fixed names, the author's word in the fixed form «1: concordo» (question 1
of RESPONDER_AQUI_um_py_v415.md), the frozen review manifest in revisao\\<REV>\\, the order pin read from rodada_v415.py."""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\preparar_pedido_de_lancamento_v414.py"
OUT = os.path.join(HERE, "preparar_pedido_de_lancamento_v415.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""preparar_pedido_de_lancamento_v414.py -- builds the author\'s receipt (question 10)',
    '"""preparar_pedido_de_lancamento_v415.py -- builds the author\'s receipt (question 1 of RESPONDER_AQUI_um_py_v415.md)')
rep('exists: the author\'s own bytes (exactly «10: concordo»', 'exists: the author\'s own bytes (exactly «1: concordo»')
rep('usage: python -X utf8 preparar_pedido_de_lancamento_v414.py', 'usage: python -X utf8 preparar_pedido_de_lancamento_v415.py')
rep('PAGE = [os.path.join(HERE, "o_que_fica_claro_v414", n) for n in ("O_QUE_FICA_CLARO_v414_R10.md", "O_QUE_FICA_CLARO_v414_R10_en.md")]',
    'PAGE = [os.path.join(HERE, "o_que_fica_claro_v415", n) for n in ("O_QUE_FICA_CLARO_v415.md", "O_QUE_FICA_CLARO_v415_en.md")]')
rep('ap.add_argument("--revisao", required=True, help="the frozen revision folder name, e.g. REV14")',
    'ap.add_argument("--revisao", required=True, help="the frozen revision folder name, e.g. R1")')
rep('man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v414.json")))', 'man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v415.json")))')
rep('if fala.strip(b"\\r\\n") != "10: concordo".encode("utf-8"):', 'if re.fullmatch(rb"1: ?concordo", fala.strip(b"\\r\\n")) is None:')
rep('refuse("the author\'s bytes are not exactly «10: concordo» (only line ends around it); nothing is written")',
    'refuse("the author\'s bytes are not «1: concordo» (only line ends around them; the space after «1:» is optional); nothing is written")')
rep('mp = os.path.join(HERE, "revisao_codex", a.revisao, "MANIFESTO_%s.json" % a.revisao)',
    'mp = os.path.join(HERE, "revisao", a.revisao, "MANIFESTO_%s.json" % a.revisao)')
rep('rd(os.path.join(HERE, "rodada_v414.py")).decode("utf-8"), re.M)', 'rd(os.path.join(HERE, "rodada_v415.py")).decode("utf-8"), re.M)')
rep('    pp = os.path.join(HERE, "revisao_codex", "PARECER_CODEX_%s.md" % a.revisao)', '    pp = os.path.join(HERE, "revisao", "PARECER_CODEX_%s.md" % a.revisao)   # the name the launcher reads (not used before the run)')
rep('if [m["arquivos"].get("o_que_fica_claro_v414\\\\" + os.path.basename(p)) for p in PAGE] != page_sha:',
    'if [m["arquivos"].get("o_que_fica_claro_v415\\\\" + os.path.basename(p)) for p in PAGE] != page_sha:')
rep('rec_p = os.path.join(HERE, "RECIBO_PALAVRA_PERGUNTA_10_v414.json")', 'rec_p = os.path.join(HERE, "RECIBO_PALAVRA_PERGUNTA_1_v415.json")')
rep('rev_p = os.path.join(HERE, "REVISAO_APROVADA_v414.json")', 'rev_p = os.path.join(HERE, "REVISAO_APROVADA_v415.json")')
rep('receipt = {"quando": now, "pergunta": 10, "decisao": "CONCORDA"', 'receipt = {"quando": now, "pergunta": 1, "decisao": "CONCORDA"')
assert "v414" not in t and "10: concordo" not in t, [ln for ln in t.splitlines() if "v414" in ln or "10: concordo" in ln]
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("preparar_pedido_de_lancamento_v415.py", len(out), hashlib.sha256(out).hexdigest())
