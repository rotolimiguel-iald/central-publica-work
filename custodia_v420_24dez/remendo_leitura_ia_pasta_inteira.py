# -*- coding: utf-8 -*-
r"""Remendo de tools/custodia_g1/leitura_ia.py (claude-site-custodia, 24/12/2026, custódia v420): uma pasta da LEITURA/ que a geração já não
produz sai inteira, com as portas.

O caso: o texto público da v420 (TEXTO_PUBLICO_v420.md, 47.252 B) cabe numa leitura e não se corta (PARTE_MAX 80.000); a pasta
LEITURA/textos/texto_publico da v419 perdeu as seis partes, que escrever() removeu, mas ficou com PORTA.md e PORTA.json, que escrever()
poupa de propósito (são do gerar_portas.py). As duas listavam as partes removidas, o pai já não citava a pasta, e o E09 reprovou as portas
(21 erros, work\custodia_v420_24dez\verificar_portas_E09.log). O remendo só alcança pasta sem nenhum arquivo gerado dentro e com nada além
das portas; a porta de pasta que segue gerada continua do gerar_portas.py, como antes.
Sem --aplicar: só mostra o diff. Com --aplicar: backup de bytes ao lado, temporário, troca e conferência."""
import difflib
import hashlib
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
ALVO = CEN / "tools" / "custodia_g1" / "leitura_ia.py"
W = CEN / "work" / "custodia_v420_24dez"
BASE16 = "3769bfaa216653f5"
VELHO = '''    # o que sobrou de uma geração anterior (uma parte a mais) sai: a pasta é inteira gerada
    if saida.is_dir():
        for p in sorted(saida.rglob("*")):
            if p.is_file() and p not in alvo and p.name not in ("PORTA.md", "PORTA.json"):
                p.unlink()
                removidos += 1
    return escritos, iguais, removidos
'''
NOVO = '''    # o que sobrou de uma geração anterior (uma parte a mais) sai: a pasta é inteira gerada
    if saida.is_dir():
        for p in sorted(saida.rglob("*")):
            if p.is_file() and p not in alvo and p.name not in ("PORTA.md", "PORTA.json"):
                p.unlink()
                removidos += 1
        # AO LADO (24/12/2026, claude-site-custodia, custódia v420): uma pasta que a geração já não produz sai inteira, com as portas. O texto
        # público da v420 cabe numa leitura e não se corta; a pasta textos/texto_publico da v419 perdia as partes e ficava só com PORTA.md e
        # PORTA.json, que listavam as partes removidas, e o E09 reprovava as portas. A porta de pasta que segue gerada continua do gerar_portas.py.
        vivas = {q for p in alvo for q in p.parents}
        for d in sorted((x for x in saida.rglob("*") if x.is_dir()), key=lambda x: len(x.parts), reverse=True):
            if d in vivas:
                continue
            resto = list(d.iterdir())
            if all(x.is_file() and x.name in ("PORTA.md", "PORTA.json") for x in resto):
                for x in resto:
                    x.unlink()
                    removidos += 1
                d.rmdir()
    return escritos, iguais, removidos
'''


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    b = ALVO.read_bytes()
    if sha(b)[:16] != BASE16:
        raise SystemExit("PARAR: leitura_ia.py não é a base (sha16 %s)" % sha(b)[:16])
    if b"\r\n" in b:
        raise SystemExit("PARAR: leitura_ia.py tem CRLF; este remendo é LF")
    t = b.decode("utf-8")
    if t.count(VELHO) != 1:
        raise SystemExit("PARAR: o trecho de escrever() não aparece exatamente uma vez (%d)" % t.count(VELHO))
    n = t.replace(VELHO, NOVO, 1).encode("utf-8")
    compile(n.decode("utf-8"), str(ALVO), "exec")
    d = "".join(difflib.unified_diff(t.splitlines(True), n.decode("utf-8").splitlines(True), "a/tools/custodia_g1/leitura_ia.py",
                                     "b/tools/custodia_g1/leitura_ia.py", n=3))
    print(d)
    if "--aplicar" not in sys.argv:
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    stamp = time.strftime("%Y%m%d_%H%M%S")
    bak = ALVO.with_name(ALVO.name + ".bak_%s_pasta_inteira" % stamp)
    bak.write_bytes(b)
    if sha(bak.read_bytes()) != sha(b):
        raise SystemExit("PARAR: o backup não confere")
    tmp = ALVO.with_name(ALVO.name + ".tmp_remendo")
    tmp.write_bytes(n)
    if tmp.stat().st_size != len(n):
        raise SystemExit("PARAR: temporário incompleto")
    os.replace(tmp, ALVO)
    dp = W / "DIFF_LEITURA_IA_PASTA_INTEIRA.patch"
    tmp = dp.with_name(dp.name + ".tmp")
    tmp.write_bytes(d.encode("utf-8"))
    os.replace(tmp, dp)
    print("aplicado: leitura_ia.py %d -> %d B, sha16 %s; backup %s; diff %s (sha16 %s)" % (
        len(b), len(n), sha(ALVO.read_bytes())[:16], bak.name, dp.name, sha(dp.read_bytes())[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
