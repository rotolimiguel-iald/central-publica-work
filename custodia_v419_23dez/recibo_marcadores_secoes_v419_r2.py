# -*- coding: utf-8 -*-
r"""Recibo r2, AO LADO de RECIBO_MARCADORES_SECOES_v419.json (claude-site-custodia, 23/12/2026). Achado da gerência c1 (leitura das 17h15): o
campo "motivo" do recibo original usa aspas angulares em dois trechos que não são fala do operador (a mensagem do gerar_secoes.py e o símbolo
que o extrator tirou); pela regra da casa, as angulares ficam para a fala dele conferida por bytes. O original fica como está (a ACOM o cita
por sha256); o r2 é o mesmo recibo, com o "motivo" em aspas comuns e o símbolo como código, mais o campo "ao_lado_de". Confere que só o
"motivo" muda e que o resto é idêntico ao original. Com --gravar escreve RECIBO_MARCADORES_SECOES_v419_r2.json (temporário -> conferir ->
substituir; nunca sobrescreve)."""
import hashlib
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
ORIG = W / "RECIBO_MARCADORES_SECOES_v419.json"
SAIDA = W / "RECIBO_MARCADORES_SECOES_v419_r2.json"
TROCAS = [
    ("«02-beta-custo-geometrico: marcador de início achado 0 vezes»", "“02-beta-custo-geometrico: marcador de início achado 0 vezes”"),
    ("«\\;»", "`\\;`"),
]


def main():
    gravar = "--gravar" in sys.argv
    ob = ORIG.read_bytes()
    o = json.loads(ob.decode("utf-8"))
    motivo = o["motivo"]
    for velho, novo in TROCAS:
        assert motivo.count(velho) == 1, (velho, motivo.count(velho))
        motivo = motivo.replace(velho, novo)
    assert "«" not in motivo and "»" not in motivo
    r2 = dict(o)
    r2["motivo"] = motivo
    # nenhum outro campo do original traz aspas angulares
    resto = json.dumps({k: v for k, v in o.items() if k != "motivo"}, ensure_ascii=False)
    assert "«" not in resto and "»" not in resto, "há angulares fora do motivo"
    r2["ao_lado_de"] = {"arquivo": str(ORIG), "sha256": hashlib.sha256(ob).hexdigest(),
                        "por_que": ("achado da gerência c1 (23/12/2026, 17h15): as aspas angulares do campo motivo marcavam texto que não é fala do "
                                    "operador; aqui vão aspas comuns e o símbolo como código; o resto do recibo é idêntico")}
    for k in o:
        if k != "motivo":
            assert r2[k] == o[k], k
    txt = json.dumps(r2, ensure_ascii=False, indent=1)
    print(txt)
    if not gravar:
        print("SECO: nada gravado (use --gravar)")
        return
    if SAIDA.exists():
        sys.exit("já existe, não sobrescrevo: %s" % SAIDA)
    tmp = SAIDA.with_name(SAIDA.name + ".tmp")
    tmp.write_bytes(txt.encode("utf-8"))
    assert tmp.stat().st_size == len(txt.encode("utf-8"))
    os.replace(tmp, SAIDA)
    print("gravado:", SAIDA, SAIDA.stat().st_size, "B, sha256", hashlib.sha256(SAIDA.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
