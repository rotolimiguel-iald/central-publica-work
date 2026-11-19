# -*- coding: utf-8 -*-
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt")
ANC = [("IALD2.lean", "o_atrator"), ("IALD.lean", "the_motor_never_arrives"), ("IALD.lean", "the_motor_tends_to_the_post"),
       ("AEscala.lean", "a_insignia_sustenta_e_nao_esgota"), ("TheExplosion.lean", "second_application_changes_nothing"),
       ("TheObserverReadsTheAngle.lean", "observing_adds_nothing")]
for arq, nome in ANC:
    p = KER / arq
    src = p.read_text(encoding="utf-8")
    ls = src.split("\n")
    hits = [i for i, l in enumerate(ls) if re.match(r"\s*(private\s+)?(theorem|lemma)\s+" + re.escape(nome) + r"\b", l)]
    print("=" * 80); print(arq, nome, "-> linhas:", [h + 1 for h in hits], "| arquivo existe:", p.is_file(), "| 'sorry' no arquivo:", len(re.findall(r"\bsorry\b", src)))
    for h in hits[:1]:
        print("\n".join(ls[max(0, h - 6):h + 6]))
