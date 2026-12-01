# -*- coding: utf-8 -*-
r"""Poe a guarda privada da G1 sobre site\um nos atos E17 (ensaio) e E18 (subida). claude-site-custodia, 22/11/2026.
Por que: a excecao de 21/11 a L10 (_da_edicao_web_da_interface) deixava a edicao web chegar ao ar sem varredura privada.
So endurece: nenhuma isencao nova, nenhum padrao muda. Backup de bytes, temporario, py_compile e teste dos dois lados."""
import os
import py_compile
import sys
import time
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\site.py")
FUNCAO = '''def _guarda_da_interface_web(ctx, raiz=None):
    r"""[22/11/2026, claude-site-custodia] A guarda privada sobre a edicao web da Interface do Um (um/), antes do ensaio e antes da subida:
    a excecao de 21/11 a L10 so compara bytes, nao varre termo. As isencoes sao so as da decisao do operador para a versao. So `executar` chama."""
    from . import espelho, espelho_pares as EP
    raiz = Path(raiz) if raiz else ctx.c.SITE / "um"
    if not raiz.is_dir():
        return
    priv, isentos = EP.carregar_marcadores_privados(), espelho._termos_isentos(ctx)
    ruins = []
    for p in sorted(x for x in raiz.rglob("*") if x.is_file()):
        n = EP.guarda_conta(p, priv, isentos)
        if n is None or n:
            ruins.append("%s: %s" % (p.relative_to(raiz).as_posix(), "ilegivel" if n is None else "%d ocorrencia(s)" % n))
    if ruins:
        raise Parar("termo-guarda na edicao web da Interface do Um (um/): PARAR; nada sobe", ruins)


'''

antes = ALVO.read_bytes()
t = antes.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "_guarda_da_interface_web" not in t, "ja aplicado"
for cab in ("def _ap_e17(ctx):\n", "def _ap_e18(ctx):\n"):
    assert t.count(cab) == 1, cab
    t = t.replace(cab, cab + "    _guarda_da_interface_web(ctx)\n")
t = t.replace("def _ap_e17(ctx):\n", FUNCAO + "def _ap_e17(ctx):\n", 1)
novo = t.replace("\n", nl).encode("utf-8")
bak = ALVO.with_name(ALVO.name + ".bak_%s_guarda_privada_um" % time.strftime("%Y%m%d_%H%M%S"))
bak.write_bytes(antes)
assert bak.read_bytes() == antes
tmp = ALVO.with_name(ALVO.name + ".tmp")
tmp.write_bytes(novo)
py_compile.compile(str(tmp), cfile=str(tmp) + "c", doraise=True)
os.remove(str(tmp) + "c")
assert tmp.stat().st_size == len(novo) and len(novo) > len(antes)
os.replace(tmp, ALVO)
print("aplicado | backup", bak.name)

sys.dont_write_bytecode = True
sys.path.insert(0, str(ALVO.parent.parent))
from custodia_g1 import motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
from custodia_g1.util import Parar  # noqa: E402

ctx = motor.Ctx(c=Caminhos(), versao="v413", sessao="site", ator="claude-site-custodia")
for rotulo, raiz, deve_parar in (("edicao ainda nao corrigida", r"C:\IALD\um_interface\dist-web", True), ("o que esta em site/um", None, False)):
    try:
        site._guarda_da_interface_web(ctx, raiz)
        parou, det = False, ""
    except Parar as e:
        parou, det = True, str(e)[:120]
    print("teste %-28s parou=%s esperado=%s %s" % (rotulo, parou, deve_parar, det))
    assert parou == deve_parar
