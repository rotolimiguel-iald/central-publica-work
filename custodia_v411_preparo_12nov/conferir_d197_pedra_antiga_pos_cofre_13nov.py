# -*- coding: utf-8 -*-
"""O caso «a pedra anterior na v411 reproduz a parada (S14 e S15)» do testar_d197 foi escrito ANTES de a C3 regerar o cofre com o
SEMANTICA do contrato (par_igual_zero). Aqui ele é medido dos dois jeitos, só leitura (13/11/2026, claude-site-custodia):
  (a) a pedra anterior com o SEMANTICA de ANTES (o cofre movido para C:\\t): S14 e S15 reprovam, como na parada da C4;
  (b) a pedra anterior com o SEMANTICA regerado: a pedra anterior não conhece par_igual_zero, então só o S14 reprova (esperado).
Uso: python -X utf8 <este>"""
import importlib.util, json, shutil, sys, tempfile
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
OC = CEN / "vault" / "originals_copy"
GEN = CEN / "tools" / "custodia_g1" / "generico"
T = Path(tempfile.mkdtemp())
shutil.copyfile(GEN / "custodia_generica.py.bak_20261113_050434_d197", T / "cg_antes.py")
sp = importlib.util.spec_from_file_location("cg_antes", T / "cg_antes.py"); CG_A = importlib.util.module_from_spec(sp); sp.loader.exec_module(CG_A)
S0 = json.loads((Path(r"C:\t\custodia_v411_cofre_antes_d197") / "um_unificado_v411" / "SEMANTICA_CUSTODIA.json").read_text(encoding="utf-8"))
falhas = lambda r: sorted(k for k, x in (r.get("checks") or {}).items() if not x["ok"])
ra = CG_A.medir_custodia_generica(OC, "v411", "v410", semantica_dada=S0)
rb = CG_A.medir_custodia_generica(OC, "v411", "v410")
print("(a) pedra anterior + SEMANTICA de antes:", falhas(ra), "| pass", ra.get("pass"))
print("(b) pedra anterior + SEMANTICA regerado:", falhas(rb), "| pass", rb.get("pass"))
okk = falhas(ra) == ["S14_cunhagens", "S15_semantica"] and falhas(rb) == ["S14_cunhagens"] and rb.get("pass") is False
shutil.rmtree(T, ignore_errors=True)
print("RESULTADO:", "ok (a parada se reproduz com o SEMANTICA de antes; a pedra anterior segue reprovando na v411)" if okk else "FALHA")
sys.exit(0 if okk else 1)
