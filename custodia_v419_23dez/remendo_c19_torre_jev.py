# -*- coding: utf-8 -*-
r"""Remendo estreito do C19 da G1 (claude-site-custodia, 23/12/2026; lição 13 da custódia v419; sugestão aceita pela gerência c1 para o
próximo push de ferramentas, “eu leio o diff”).

O defeito: `_ap_c19` gera TORRE_<vNNN>.json só quando ele falta. Se o contrato nasce antes do contrato do JEV da versão, fica com os pinos do
JEV em None; quando o JEV chega, a Torre pede “regenerar” e o C19 para (v419: rodada v419_20261223_221638).
O remendo: `torre_regenerar_se_so_o_jev` regenera SÓ quando (1) o contrato tem os dois pinos do JEV em None, (2) o ensaio `torre.py medir` não
tem FALHA nem código fora de 0/1, e (3) os pinos mudados são EXATAMENTE os dois do JEV; depois de `torre.py gerar` confere que o contrato
novo fixa o arquivo do JEV que a própria Torre escolheu (sha256 lido do disco); se não fixar, Parar. Fora disso não regenera e o C19 mostra o
motivo junto do quadro.

Sem --aplicar: monta o texto novo, mostra o diff e roda o teste numa cópia temporária do pacote. Com --aplicar: backup de bytes, temporário,
conferência do tamanho e do sha256, substituição, e o teste de novo contra o pacote real. Fim de linha CRLF preservado."""
import difflib
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
TOOLS = CEN / "tools"
Q = TOOLS / "custodia_g1" / "quadro.py"
W = CEN / "work" / "custodia_v419_23dez"
TESTE = W / "teste_remendo_c19_torre_jev.py"
BASE_SHA16 = "d6df72da7da6c7ff"

ANCORA_DEF = "\n\ndef _ap_c19(ctx):\n"
HELPER = '''

TORRE_DIR = "C:/IALD/TORRE_IALD"
PINOS_DO_JEV = ("jev.contrato.sha256", "jev.release")


def _pino_mudado(item):
    m = re.match(r"pino (\\S+) igual ao contrato", item.get("item") or "")
    return m.group(1) if m else "?"


def torre_regenerar_se_so_o_jev(versao, python, torre_dir=TORRE_DIR, rodar=None):
    """[23/12/2026, claude-site-custodia; lição 13 da custódia v419, recibo work\\\\custodia_v419_23dez\\\\RECIBO_TORRE_REGENERADA_v419.json]
    O C19 gera TORRE_<vNNN>.json só quando ele falta. Se o contrato nasceu ANTES do contrato do JEV da versão, os dois pinos do JEV ficam em
    None e, quando o JEV chega, a medida da Torre pede “regenerar”. Regenera SÓ neste caso: (1) o contrato tem os dois pinos do JEV em None;
    (2) o ensaio `torre.py medir` não tem FALHA nem código fora de 0/1; (3) os pinos mudados são EXATAMENTE os dois do JEV. Depois de
    `torre.py gerar` (que guarda os bytes do contrato anterior), confere que o contrato novo fixa o arquivo do JEV que a própria Torre
    escolheu; se não fixar, Parar. Devolve None quando não há o que fazer (pinos já fixados, ou o JEV da versão ainda não chegou);
    {"regenerou": False, "motivo": ...} quando há mudança que não é só do JEV (a Torre fica como está e o quadro mostra o resto)."""
    rodar = rodar or util.rodar
    cp = os.path.join(torre_dir, "TORRE_%s.json" % versao)
    pin = util.ler_json(cp)["pinos"]["pinados"]
    if any(pin.get(k) is not None for k in PINOS_DO_JEV):
        return None
    r = rodar([str(python), "-X", "utf8", os.path.join(torre_dir, "torre.py"), "medir"], cwd=torre_dir, timeout=300)
    itens = util.ler_json(os.path.join(torre_dir, "MEDIDA_ULTIMA.json")).get("itens") or []
    falhas = [i for i in itens if i.get("estado") == "FALHA"]
    mudados = sorted({_pino_mudado(i) for i in itens if i.get("superficie") == "Pinos" and i.get("estado") == "DEFASADO"})
    if not mudados and not falhas and r.get("rc") in (0, 1):
        return None
    if r.get("rc") not in (0, 1) or falhas or mudados != sorted(PINOS_DO_JEV):
        return {"regenerou": False, "motivo": "ensaio torre.py medir (código %s): %d FALHA, pinos mudados %s; não é só o JEV: a Torre fica como está"
                % (r.get("rc"), len(falhas), mudados)}
    antes = util.sha256_arquivo(cp)
    g = rodar([str(python), "-X", "utf8", os.path.join(torre_dir, "torre.py"), "gerar"], cwd=torre_dir, timeout=300)
    novo = util.ler_json(cp)
    pn = novo["pinos"]["pinados"]
    arq = ((novo.get("jev") or {}).get("contrato") or {}).get("arquivo")
    if not arq or not os.path.isfile(arq) or pn.get("jev.release") != versao or pn.get("jev.contrato.sha256") != util.sha256_arquivo(arq):
        raise Parar("torre.py gerar (código %s) não fixou o contrato do JEV da versão em TORRE_%s.json" % (g.get("rc"), versao))
    return {"regenerou": True, "ensaio_rc": r.get("rc"), "gerar_rc": g.get("rc"), "contrato_anterior_sha256": antes,
            "contrato_novo_sha256": util.sha256_arquivo(cp), "jev_contrato": arq, "jev_sha256": pn.get("jev.contrato.sha256")}
'''

VELHO_FIM = '''            raise Parar("torre.py gerar não criou %s" % os.path.basename(torre))
    q = remedir(ctx)
    defas, falhas, ops = classificar(q)
    if falhas:
        raise Parar("o quadro tem %d FALHA(s) de leitura em superfícies de G1" % len(falhas), [_txt_item(i) for i in falhas[:12]])
    if defas:
        raise Parar("o quadro tem %d itens DEFASADOS (fora os do operador): a custódia não está completa" % len(defas), [_txt_item(i) for i in defas[:12]])
    return {"resumo": q.get("resumo", {}), "pendente_do_operador": [_txt_item(i) for i in ops]}
'''
NOVO_FIM = '''            raise Parar("torre.py gerar não criou %s" % os.path.basename(torre))
    # 23/12/2026 (claude-site-custodia; lição 13 da custódia v419): o contrato pode ter nascido antes do contrato do JEV da versão
    torre_jev = torre_regenerar_se_so_o_jev(ctx.versao, c.PYTHON)
    q = remedir(ctx)
    defas, falhas, ops = classificar(q)
    nota = ["Torre: %s" % torre_jev["motivo"]] if torre_jev and not torre_jev.get("regenerou") else []
    if falhas:
        raise Parar("o quadro tem %d FALHA(s) de leitura em superfícies de G1" % len(falhas), [_txt_item(i) for i in falhas[:12]] + nota)
    if defas:
        raise Parar("o quadro tem %d itens DEFASADOS (fora os do operador): a custódia não está completa" % len(defas), [_txt_item(i) for i in defas[:12]] + nota)
    saida = {"resumo": q.get("resumo", {}), "pendente_do_operador": [_txt_item(i) for i in ops]}
    if torre_jev:
        saida["torre_jev"] = torre_jev
    return saida
'''


def sha(b):
    return hashlib.sha256(b).hexdigest()


def testar(raiz):
    r = subprocess.run([PY, "-X", "utf8", str(TESTE), str(raiz)], capture_output=True, timeout=300)
    print(r.stdout.decode("utf-8", "replace").rstrip())
    if r.stderr:
        print(r.stderr.decode("utf-8", "replace").rstrip()[-2000:])
    return r.returncode


def main():
    b = Q.read_bytes()
    if sha(b)[:16] != BASE_SHA16:
        raise SystemExit("PARAR: quadro.py não é a base esperada (%s, esperado %s)" % (sha(b)[:16], BASE_SHA16))
    if b.count(b"\r\n") != b.count(b"\n"):
        raise SystemExit("PARAR: quadro.py tem fim de linha misto")
    t = b.decode("utf-8").replace("\r\n", "\n")
    if t.count(ANCORA_DEF) != 1 or t.count(VELHO_FIM) != 1 or "torre_regenerar_se_so_o_jev" in t:
        raise SystemExit("PARAR: âncoras não únicas ou remendo já aplicado")
    n = t.replace(ANCORA_DEF, HELPER + ANCORA_DEF, 1).replace(VELHO_FIM, NOVO_FIM, 1)
    nb = n.replace("\n", "\r\n").encode("utf-8")
    diff = "".join(difflib.unified_diff(t.splitlines(True), n.splitlines(True), "quadro.py (base %s)" % BASE_SHA16, "quadro.py (remendo)", n=2))
    print(diff)
    print("base %d B sha16 %s -> novo %d B sha16 %s; CRLF %d = LF %d" % (len(b), BASE_SHA16, len(nb), sha(nb)[:16], nb.count(b"\r\n"), nb.count(b"\n")))
    tmp = Path(tempfile.mkdtemp(prefix="g1_remendo_c19_"))
    try:
        shutil.copytree(TOOLS / "custodia_g1", tmp / "custodia_g1", ignore=shutil.ignore_patterns("*.bak*", "__pycache__"))
        (tmp / "custodia_g1" / "quadro.py").write_bytes(nb)
        print("--- teste na cópia temporária ---")
        if testar(tmp) != 0:
            raise SystemExit("PARAR: o teste falhou na cópia temporária; nada gravado")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if "--aplicar" not in sys.argv:
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    bak = Q.with_name("quadro.py.bak_%s_c19_torre_jev" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    if sha(bak.read_bytes()) != sha(b):
        raise SystemExit("PARAR: o backup não confere")
    tq = Q.with_name("quadro.py.tmp_remendo")
    tq.write_bytes(nb)
    if tq.stat().st_size != len(nb) or sha(tq.read_bytes()) != sha(nb):
        raise SystemExit("PARAR: o temporário não confere")
    os.replace(tq, Q)
    if sha(Q.read_bytes()) != sha(nb):
        shutil.copyfile(bak, Q)
        raise SystemExit("PARAR: o arquivo gravado não confere; restaurado do backup")
    print("aplicado: %s (backup %s)" % (Q, bak.name))
    print("--- teste no pacote real ---")
    if testar(TOOLS) != 0:
        shutil.copyfile(bak, Q)
        raise SystemExit("PARAR: o teste falhou no pacote real; restaurado do backup")
    print("quadro.py %d B sha256 %s" % (Q.stat().st_size, sha(Q.read_bytes())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
