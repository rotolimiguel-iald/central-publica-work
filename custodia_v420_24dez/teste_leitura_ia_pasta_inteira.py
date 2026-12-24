# -*- coding: utf-8 -*-
r"""Teste de leitura_ia.escrever() numa LEITURA/ sintética (claude-site-custodia, 24/12/2026). Uso: python teste_leitura_ia_pasta_inteira.py
<arquivo leitura_ia.py>. Nada fora de uma pasta temporária é tocado."""
import importlib.util
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def carregar(p):
    spec = importlib.util.spec_from_file_location("leitura_ia_teste", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    m = carregar(sys.argv[1])
    with tempfile.TemporaryDirectory() as td:
        s = Path(td) / "LEITURA"
        for rel in ("PORTA.md", "textos/PORTA.md", "textos/vivo/PORTA.md", "textos/vivo/PORTA.json", "textos/vivo/parte_09.md",
                    "textos/morto/PORTA.md", "textos/morto/PORTA.json", "textos/morto/parte_01.md",
                    "textos/morto2/sub/PORTA.md", "textos/vivo2/PORTA.md", "textos/estranho/PORTA.md", "textos/estranho/nota.tmp"):
            p = s / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"x")
        arqs = {"LEITURA/LEITURA.json": b"{}", "LEITURA/textos/vivo/parte_01.md": b"a", "LEITURA/textos/vivo2/sub/parte_01.md": b"b"}
        e, i, r = m.escrever(s, arqs)
        existe = lambda rel: (s / rel).exists()
        casos = [
            ("a parte gerada foi escrita", existe("textos/vivo/parte_01.md") and existe("textos/vivo2/sub/parte_01.md")),
            ("a parte a mais da pasta viva saiu", not existe("textos/vivo/parte_09.md")),
            ("as portas da pasta viva ficaram", existe("textos/vivo/PORTA.md") and existe("textos/vivo/PORTA.json")),
            ("a porta da pasta mãe de pasta viva ficou", existe("textos/vivo2/PORTA.md")),
            ("as portas da raiz e de textos ficaram", existe("PORTA.md") and existe("textos/PORTA.md")),
            ("a pasta morta saiu inteira, portas incluídas", not existe("textos/morto")),
            ("a pasta morta aninhada saiu inteira", not existe("textos/morto2")),
            ("a pasta sem arquivo gerado sai mesmo com um arquivo a mais (que sai primeiro)", not existe("textos/estranho")),
        ]
        ok = 0
        for nome, v in casos:
            print("%s  %s" % ("PASSA" if v else "FALHA", nome))
            ok += bool(v)
        print("escritos %d, iguais %d, removidos %d" % (e, i, r))
        print("%d de %d casos passam" % (ok, len(casos)))
        return 0 if ok == len(casos) else 1


if __name__ == "__main__":
    sys.exit(main())
