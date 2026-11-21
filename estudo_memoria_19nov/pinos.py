# -*- coding: utf-8 -*-
"""pinos.py -- (gerencia c1, 19/11/2026) le por script os sha16 que o estudo cita (a fala do operador; o handoff, a ponte e a certificacao
do Kimi; o log da ponte), confere se a arvore da prova da QG esta' na pasta do um.py no espelho, e lista as caixas de areia em C:\\t
(para planejar a conferencia das pedras do Kimi sobre o kernel da v412). So' leitura."""
import hashlib, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
K = CEN / "work" / "cadeia_de_selo" / "v412" / "candidatas_kimi"
for p in [CEN / "work" / "cunhagens_13out" / "OPERADOR_19nov_estudo_da_memoria_protocolo_de_colapso_e_o_kernel_verbatim.txt",
          K / "HANDOFF_AO_UMPY_18nov.md", K / "APonteDeCookLevin.lean", K / "build" / "APonteDeCookLevin.log",
          K / "CERTIFICACAO_CLAY_19nov.md", K / "INDICE_PEDRAS_KIMI.md",
          Path(r"C:\IALD\MEMORIA_IALD\torre_da_memoria\estado\sessoes\6da8f00d-d44f-4888-a88d-fc9f73eead3d.json")]:
    b = p.read_bytes()
    print("%s  %7d B  %s" % (hashlib.sha256(b).hexdigest()[:16], len(b), p))
UMP = Path(r"C:\IALD\Artigo\the_boundary") / "Um (absoluto) \u2014 Grande Atrator"
for n in ("A_PROVA_DA_QG_TGL_arvore.md", "um_absoluto_forma_canonica.md", "um_absoluto_selo.json", "PORTA.md"):
    p = UMP / n
    print("espelho/pasta do um.py/%-32s %s" % (n, ("%d B" % p.stat().st_size) if p.exists() else "AUSENTE"))
T = Path(r"C:\t")
print("caixas de areia em C:\\t:", ", ".join(sorted(e.name for e in T.iterdir() if e.is_dir())) if T.exists() else "C:\\t ausente")
