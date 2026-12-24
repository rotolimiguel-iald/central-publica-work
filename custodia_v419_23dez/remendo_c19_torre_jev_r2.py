# -*- coding: utf-8 -*-
r"""Remendo r2 do C19 (claude-site-custodia, 23/12/2026), sobre o r1 (quadro.py sha16 31f3c60a62c304db), pela leitura da gerência c1 do diff
do r1: “a decisão lê MEDIDA_ULTIMA.json sem conferir que foi este medir que o escreveu … conferir a data do arquivo contra o começo da chamada
(ou um carimbo dentro dele) fecha isso”. O r2: a decisão só se apoia numa medida DESTE ensaio: o carimbo medido_em (relógio local, segundos)
não pode ser anterior ao começo da chamada; carimbo ausente ou ilegível também não serve. Fora disso, regenerou False com o motivo.

Sem --aplicar: mostra o diff e roda o teste (agora 10 casos) numa cópia temporária do pacote. Com --aplicar: backup de bytes, temporário,
conferência, substituição e o teste de novo no pacote real. Fim de linha CRLF preservado."""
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
BASE_SHA16 = "31f3c60a62c304db"

TROCAS = [
    ('''    (2) o ensaio `torre.py medir` não tem FALHA nem código fora de 0/1; (3) os pinos mudados são EXATAMENTE os dois do JEV. Depois de
''',
     '''    (2) o ensaio `torre.py medir` não tem FALHA nem código fora de 0/1, e a MEDIDA_ULTIMA.json lida é DESTE ensaio (o carimbo medido_em não
    é anterior ao começo da chamada; leitura da gerência c1, 23/12/2026); (3) os pinos mudados são EXATAMENTE os dois do JEV. Depois de
'''),
    ('''    r = rodar([str(python), "-X", "utf8", os.path.join(torre_dir, "torre.py"), "medir"], cwd=torre_dir, timeout=300)
    itens = util.ler_json(os.path.join(torre_dir, "MEDIDA_ULTIMA.json")).get("itens") or []
''',
     '''    t0 = int(time.time())
    r = rodar([str(python), "-X", "utf8", os.path.join(torre_dir, "torre.py"), "medir"], cwd=torre_dir, timeout=300)
    med = util.ler_json(os.path.join(torre_dir, "MEDIDA_ULTIMA.json"))
    try:
        carimbo = int(time.mktime(time.strptime(str(med.get("medido_em")), "%Y-%m-%d %H:%M:%S")))
    except (TypeError, ValueError, OverflowError):
        carimbo = None
    if carimbo is None or carimbo < t0:
        return {"regenerou": False, "motivo": "a MEDIDA_ULTIMA.json não é deste ensaio (medido_em %s; o ensaio começou em %s): a Torre fica como está"
                % (med.get("medido_em"), time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t0)))}
    itens = med.get("itens") or []
'''),
]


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
    if "import time\n" not in t:
        raise SystemExit("PARAR: quadro.py não importa time")
    n = t
    for velho, novo in TROCAS:
        if n.count(velho) != 1:
            raise SystemExit("PARAR: âncora não única: %r" % velho[:80])
        n = n.replace(velho, novo, 1)
    nb = n.replace("\n", "\r\n").encode("utf-8")
    print("".join(difflib.unified_diff(t.splitlines(True), n.splitlines(True), "quadro.py (r1 %s)" % BASE_SHA16, "quadro.py (r2)", n=1)))
    print("r1 %d B sha16 %s -> r2 %d B sha16 %s; CRLF %d = LF %d" % (len(b), BASE_SHA16, len(nb), sha(nb)[:16], nb.count(b"\r\n"), nb.count(b"\n")))
    tmp = Path(tempfile.mkdtemp(prefix="g1_remendo_c19_r2_"))
    try:
        shutil.copytree(TOOLS / "custodia_g1", tmp / "custodia_g1", ignore=shutil.ignore_patterns("*.bak*", "*.tmp*", "__pycache__"))
        (tmp / "custodia_g1" / "quadro.py").write_bytes(nb)
        print("--- teste na cópia temporária ---")
        if testar(tmp) != 0:
            raise SystemExit("PARAR: o teste falhou na cópia temporária; nada gravado")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if "--aplicar" not in sys.argv:
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    bak = Q.with_name("quadro.py.bak_%s_c19_torre_jev_r1" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    if sha(bak.read_bytes()) != sha(b):
        raise SystemExit("PARAR: o backup não confere")
    tq = Q.with_name("quadro.py.tmp_remendo_r2")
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
