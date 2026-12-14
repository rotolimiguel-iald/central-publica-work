# -*- coding: utf-8 -*-
"""Instala as ferramentas do README como índice singular (13/12/2026, claude-site-custodia; ordem do operador por bytes, sha16 ce16443033c56c9c).
Da pasta de ensaio (work/readme_ia_13dez/staging) para as ferramentas vivas: G1 (readme_pinado.py, espelho.py) e espelho (gerar_portas.py,
readme_template.md, readme_partes/nucleo.md). Só substitui se o arquivo vivo for ainda o do backup de 13/12 17:39 (o estado que foi copiado ao
ensaio); senão PARA e diz qual mudou. Backup de bytes do vivo antes de trocar. Sem --aplicar, só confere."""
import hashlib
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
ST = CEN / "work" / "readme_ia_13dez" / "staging"
CARIMBO_BAK = "20261213_173922_leitura_ia"
PARES = [   # (vivo, ensaio, backup do vivo feito antes da cópia ao ensaio)
    (CEN / "tools/custodia_g1/readme_pinado.py", ST / "tools/custodia_g1/readme_pinado.py"),
    (CEN / "tools/custodia_g1/espelho.py", ST / "tools/custodia_g1/espelho.py"),
    (TB / "tools/gerar_portas.py", ST / "gerar_portas.py"),
    (TB / "tools/readme_pinado/readme_template.md", ST / "readme_pinado/readme_template.md"),
    (TB / "tools/readme_pinado/readme_partes/nucleo.md", ST / "readme_pinado/readme_partes/nucleo.md"),
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def original_do_ensaio(vivo):
    """O estado vivo que foi copiado ao ensaio: o backup de 17:39 (para nucleo.md, que não teve backup, a cópia do ensaio antes da edição não existe:
    confere-se pelo blob do HEAD do espelho)."""
    bak = vivo.with_name(vivo.name + ".bak_" + CARIMBO_BAK)
    if bak.is_file():
        return sha(bak), bak.name
    import subprocess
    rel = vivo.relative_to(TB).as_posix()
    r = subprocess.run(["git", "-C", str(TB), "show", "HEAD:" + rel], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("PARAR: sem backup nem blob no HEAD para %s" % vivo)
    return hashlib.sha256(r.stdout).hexdigest(), "HEAD:" + rel


falhas = []
for vivo, ens in PARES:
    s_orig, de = original_do_ensaio(vivo)
    s_vivo, s_ens = sha(vivo), sha(ens)
    estado = "igual ao ensaio (já instalado)" if s_vivo == s_ens else ("o vivo é o original (%s): pode instalar" % de if s_vivo == s_orig else "O VIVO MUDOU depois da cópia ao ensaio")
    print("%-60s %s" % (str(vivo)[-60:], estado))
    if s_vivo not in (s_orig, s_ens):
        falhas.append(str(vivo))
if falhas:
    raise SystemExit("PARAR: %d arquivo(s) vivos mudaram depois da cópia ao ensaio; refazer a edição sobre o vivo: %s" % (len(falhas), falhas))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
for vivo, ens in PARES:
    if sha(vivo) == sha(ens):
        continue
    raw = vivo.read_bytes()
    bak = vivo.with_name(vivo.name + ".bak_%s_antes_da_instalacao" % ts)
    bak.write_bytes(raw)
    assert bak.read_bytes() == raw
    novo = ens.read_bytes()
    tmp = vivo.with_name(vivo.name + ".tmp_instala")
    tmp.write_bytes(novo)
    assert tmp.stat().st_size == len(novo)
    os.replace(tmp, vivo)
    assert sha(vivo) == sha(ens)
    print("instalado:", vivo, "| backup:", bak.name)
print("INSTALADO")
