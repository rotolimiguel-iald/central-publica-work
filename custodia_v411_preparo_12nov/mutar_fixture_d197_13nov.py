# -*- coding: utf-8 -*-
"""Controle da fixture do teste da D197 (13/11/2026, claude-site-custodia; condição da gerência c1): o teste tem de REPROVAR (a) sem a fixture
e (b) com o SEMANTICA regerado no lugar dela, e passar (c) com a fixture verdadeira. Roda CÓPIAS do teste numa pasta temporária (o teste acha
a fixture ao lado de si, em fixtures\\); nada no projeto é tocado. Uso: python -X utf8 <este>"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

T = Path(r"C:\IALD\Central de Patentes\work\custodia_v411_preparo_12nov")
TESTE = T / "testar_d197_sem_pedra_nova_13nov.py"
FIX = T / "fixtures" / "SEMANTICA_CUSTODIA_v411_antes_d197.json"
REGERADO = Path(r"C:\IALD\Central de Patentes\vault\originals_copy\um_unificado_v411\SEMANTICA_CUSTODIA.json")
NOME = "SEMANTICA_CUSTODIA_v411_antes_d197.json"


def rodar(fixture):
    d = Path(tempfile.mkdtemp(prefix="mutar_d197_"))
    shutil.copyfile(TESTE, d / TESTE.name)
    if fixture is not None:
        (d / "fixtures").mkdir()
        shutil.copyfile(fixture, d / "fixtures" / NOME)
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(d / TESTE.name), "20261113_050434"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    shutil.rmtree(d, ignore_errors=True)
    ult = [l for l in r.stdout.splitlines() if l.startswith("RESULTADO")]
    return r.returncode, (ult[-1] if ult else r.stdout[-300:] + r.stderr[-300:])


ok = True
for rot, fx, quer in (("(a) sem a fixture", None, "reprova"), ("(b) o regerado no lugar", REGERADO, "reprova"), ("(c) a fixture verdadeira", FIX, "passa")):
    rc, res = rodar(fx)
    bom = (rc != 0) if quer == "reprova" else (rc == 0)
    ok &= bom
    print("%s %-26s rc %d | %s" % ("ok  " if bom else "FALHA", rot, rc, res[:200]))
print("RESULTADO:", "ok" if ok else "FALHA")
sys.exit(0 if ok else 1)
