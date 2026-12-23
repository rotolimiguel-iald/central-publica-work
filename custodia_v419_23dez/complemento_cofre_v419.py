# -*- coding: utf-8 -*-
r"""O complemento do cofre da v419, AO LADO de um_unificado_v419 (que não se sobrescreve), em vault\originals_copy\complemento_v419\
(claude-site-custodia, 23/12/2026; molde: complemento_v415 e o achado V415-P08; a lista é a da gerência c1, mensagem das 15h11, com o RELATO
acrescentado com o acordo dela, mensagem das 15h15).

Entram: as NOTAS_DA_MONTAGEM_v419.md finais (a c1 as fechou neste estado), as pastas revisao_da_semantica_da_custodia (7) e
revisao_do_readme_da_custodia (10), e o RELATO_DA_GERENCIA_AO_OPERADOR_SOBRE_O_BN_23dez.txt, que o BN_DISPENSADO_v419.json cita.
Cada arquivo é conferido contra o tamanho e o sha16 da lista da c1; pasta com arquivo a mais ou a menos PARA. As cópias .bak_ das NOTAS
não entram. Varredura de confidenciais antes de copiar. Cópia por temporário, conferida por sha256; nada sobrescreve.
Uso: python complemento_cofre_v419.py [--gravar]"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
ORIG = CEN / "work" / "cadeia_de_selo" / "v419"
DEST = CEN / "vault" / "originals_copy" / "complemento_v419"
LISTA = {   # caminho relativo à cadeia_de_selo\v419 -> (bytes, sha16), da lista da c1
    "NOTAS_DA_MONTAGEM_v419.md": (272777, "c34fb146814f45d9"),
    "RELATO_DA_GERENCIA_AO_OPERADOR_SOBRE_O_BN_23dez.txt": (854, "96c2ffbf2a8811f2"),
    "revisao_da_semantica_da_custodia/comparar_rev1_com_proposta.py": (1806, "52ba77a45d3a12e7"),
    "revisao_da_semantica_da_custodia/comparar_rev1_com_proposta_saida.txt": (6054, "a029c3422b00eebc"),
    "revisao_da_semantica_da_custodia/conferir_proposta_semantica.py": (4810, "20cda131a9971af1"),
    "revisao_da_semantica_da_custodia/conferir_proposta_semantica_saida.txt": (1326, "8d86778c029794ad"),
    "revisao_da_semantica_da_custodia/ver_registro_pilar.py": (1719, "6f7dac8a6ab3ec39"),
    "revisao_da_semantica_da_custodia/ver_registro_pilar_saida.txt": (4189, "931112e024d34be3"),
    "revisao_da_semantica_da_custodia/ver_veredito_dois_cores.py": (1484, "3f8a8e93af0da5e4"),
    "revisao_do_readme_da_custodia/anotar_ao_lado_central_lorentz.py": (5943, "1e8a2a88ca0d9729"),
    "revisao_do_readme_da_custodia/anotar_ao_lado_central_lorentz_ensaio.txt": (2900, "680ac4ffd81a98a6"),
    "revisao_do_readme_da_custodia/anotar_ao_lado_central_lorentz_real.txt": (3001, "1ec954db032e367c"),
    "revisao_do_readme_da_custodia/conferir_marcadores_secoes.py": (4600, "bf0201187cd59c53"),
    "revisao_do_readme_da_custodia/conferir_marcadores_secoes_saida.txt": (7039, "68c1d88dac050a6f"),
    "revisao_do_readme_da_custodia/conferir_proposta_readme.py": (5372, "562fd08319e49676"),
    "revisao_do_readme_da_custodia/conferir_proposta_readme_saida.txt": (2930, "0a9061a1ecf77203"),
    "revisao_do_readme_da_custodia/conferir_readme_aplicado_saida.txt": (2761, "b6827cdef4fe31d1"),
    "revisao_do_readme_da_custodia/ler_diff_readme_renderizado.py": (6422, "257f7e9da41a8643"),
    "revisao_do_readme_da_custodia/ler_diff_readme_renderizado_saida.txt": (36539, "0c77d8980f82097e"),
}
CONFIDENCIAIS = re.compile(r"iald_stack|psion_state|BEGIN [A-Z ]*PRIVATE KEY|\.env\b|api[_-]?key\s*[:=]|password\s*[:=]|senha\s*[:=]|token\s*[:=]", re.I)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    gravar = "--gravar" in sys.argv
    erros, itens = [], []
    for pasta in ("revisao_da_semantica_da_custodia", "revisao_do_readme_da_custodia"):
        na_pasta = {pasta + "/" + p.name for p in (ORIG / pasta).iterdir() if p.is_file()}
        da_lista = {k for k in LISTA if k.startswith(pasta + "/")}
        if na_pasta != da_lista:
            erros.append("%s: a mais %s; a menos %s" % (pasta, sorted(na_pasta - da_lista), sorted(da_lista - na_pasta)))
    for rel, (n, s16) in LISTA.items():
        p = ORIG / rel
        if not p.is_file():
            erros.append("ausente: " + rel)
            continue
        b = p.read_bytes()
        if len(b) != n or sha(b)[:16] != s16:
            erros.append("%s: %d B sha16 %s (a lista da c1 diz %d B sha16 %s)" % (rel, len(b), sha(b)[:16], n, s16))
            continue
        achados = sorted({m.group(0).lower() for m in CONFIDENCIAIS.finditer(b.decode("utf-8", "replace"))})
        itens.append({"arquivo": rel, "bytes": len(b), "sha256": sha(b), "origem": "work\\cadeia_de_selo\\v419\\" + rel.replace("/", "\\"),
                      "_varredura": achados})
    for i in itens:
        print("  %-75s %7d B  %s%s" % (i["arquivo"], i["bytes"], i["sha256"][:16], ("  VARREDURA: %s" % i["_varredura"]) if i["_varredura"] else ""))
    total = sum(i["bytes"] for i in itens)
    print("arquivos conferidos: %d de %d; %d B" % (len(itens), len(LISTA), total))
    if erros:
        for e in erros:
            print("ERRO:", e)
        raise SystemExit("PARAR: a lista não confere")
    graves = [i for i in itens if any(x.startswith(("iald_stack", "psion_state", "begin")) for x in i["_varredura"])]
    if graves:
        raise SystemExit("PARAR: confidencial na varredura: %s" % [g["arquivo"] for g in graves])
    man = {
        "schema": "iald.custodia.complemento_ao_lado/v1",
        "versao": "v419",
        "quando": "2026-12-23",
        "por": "claude-site-custodia",
        "o_que": ("o que a cadeia de selo da v419 produziu depois da cópia do cofre (C3, 12h43) e o cofre um_unificado_v419 não guardou: as "
                  "NOTAS_DA_MONTAGEM_v419.md finais, fechadas pela gerência c1 às 15h11 (a cópia de 12h42 segue no cofre, intacta), as duas "
                  "pastas das revisões da gerência c1 nesta custódia (a da semântica da custódia e a do README) e o relato da gerência ao "
                  "operador sobre o B(n), que o BN_DISPENSADO_v419.json cita; AO LADO do cofre, que não se sobrescreve"),
        "lista_de": ("gerência c1, mensagens de 23/12/2026 perto das 15h11 (tamanhos e sha16) e das 15h15 (acordo com o RELATO); cada arquivo "
                     "conferido por script contra a lista"),
        "fora": "as cópias .bak_ das NOTAS na mesma pasta (da gerência c1; não vão ao cofre)",
        "arquivos": [{k: v for k, v in i.items() if not k.startswith("_")} for i in itens],
        "bytes_total": total,
    }
    mb = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if not gravar:
        print("SECO: nada gravado (use --gravar); o manifesto teria %d B" % len(mb))
        return 0
    if DEST.exists():
        raise SystemExit("PARAR: %s já existe (nada sobrescreve)" % DEST)
    for i in itens:
        src = ORIG / i["arquivo"]
        dst = DEST / i["arquivo"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        b = src.read_bytes()
        tmp = dst.with_name(dst.name + ".tmp")
        tmp.write_bytes(b)
        os.replace(tmp, dst)
        if sha(dst.read_bytes()) != i["sha256"]:
            raise SystemExit("PARAR: a cópia de %s não confere" % i["arquivo"])
    mp = DEST / "MANIFESTO_COMPLEMENTO_v419.json"
    tmp = mp.with_name(mp.name + ".tmp")
    tmp.write_bytes(mb)
    os.replace(tmp, mp)
    print("gravado: %s (%d arquivos + manifesto %d B, sha16 %s)" % (DEST, len(itens), len(mb), sha(mb)[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
