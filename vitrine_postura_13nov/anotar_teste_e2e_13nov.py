# -*- coding: utf-8 -*-
"""A nota AO LADO do quarto teste envelhecido (testar_h0dn_estado_e2e.py começa pela docstring, sem a linha de codificação): a nota entra como
comentário ANTES da docstring. Backup de bytes; idempotente pela marca."""
import time
from pathlib import Path

p = Path(r"C:\IALD\Central de Patentes\work\custodia_v411_preparo_12nov\testar_h0dn_estado_e2e.py")
MARCA = "AO LADO (13/11/2026, tarde, claude-site-custodia; a errata da vitrine)"
b = p.read_bytes()
s = b.decode("utf-8")
if MARCA in s:
    print("já anotado")
else:
    nl = "\r\n" if b"\r\n" in b else "\n"
    nota = ("# " + MARCA + ": o teste copia o espelho e roda «o gerador original» antes do E04; desde a custódia da v411 o\n"
            "# estatuto_tres_apoios.py do espelho já traz o gancho do H0DN (e, desde a errata da vitrine, o gancho v2), e na cópia sem o estatuto_h0dn.json\n"
            "# o gerador FALHA fechado, como deve. O pressuposto (um espelho ainda sem gancho) envelheceu com a publicação; o caminho de ponta a ponta foi\n"
            "# exercitado no espelho real em 13/11 (work\\vitrine_postura_13nov\\regerar_vitrine_v411.py) e é conferido em testar_vitrine_13nov.py.\n").replace("\n", nl)
    s2 = nota + s
    compile(s2, str(p), "exec")
    bak = p.with_name(p.name + ".bak_%s_nota_vitrine" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    p.write_bytes(s2.encode("utf-8"))
    print("anotado (%d -> %d B)" % (len(b), len(s2.encode("utf-8"))))
