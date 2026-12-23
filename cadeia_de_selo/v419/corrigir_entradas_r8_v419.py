# -*- coding: utf-8 -*-
"""corrigir_entradas_r8_v419.py -- (gerencia c1, 21/12/2026, 03h0x; by hand) copies the reviewed module or register draft of the r8
drafting into V/entradas_r8_<kind>.json, after the manager's review corrections: exact substring changes that must occur exactly once
in the named field of the named entry, and, for the register, added suffix changes (fail-closed). The draft is read only; the output is
written temp -> verify -> replace, and an existing output is never overwritten.
usage: python -I -B -X utf8 corrigir_entradas_r8_v419.py modulos|registro <draft.json>"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))

# (list key, entry index, field, old, new, why) -- types read in limpas/ and in the Nos kernel, 21/12
TROCAS = {
    "modulos": [
        ("trocas", 52, "para", "`em_sem_descida_toda_morte_sobe_o_peso` (selados).",
         "`em_sem_descida_toda_morte_sobe_o_peso`, no módulo `Escolha418.Relay` (selados).",
         "os dois termos do exemplo dos 12 estão em Escolha418/Relay.lean (namespace OPesoEOGradienteNegativo.Escolha418); "
         "em_sem_descida_toda_morte_sobe_o_peso não existe no kernel selado"),
        ("trocas", 53, "para", "`em_sem_descida_toda_morte_sobe_o_peso` (selados).",
         "`em_sem_descida_toda_morte_sobe_o_peso`, no módulo `Escolha418.Relay` (selados).",
         "idem, na docstring do teorema"),
    ],
    "registro": [],
}
# register only: suffix changes added by the manager (same keys as the drafter's suffix entries)
SUFIXO_NOVO = [
    ("THE_COMPLETE_DECIDER_IS_THE_FRONTIER_ITSELF", "HAVING_THE_COMPLETE_DECIDER_IS_THE_FRONTIER_ITSELF",
     "revisão da gerência (21/12): a_fronteira_equivale_a_rodada diz AFronteira ↔ Nonempty DecisorCompleto; o que é a fronteira é "
     "haver o decisor completo, como no limite 11 (o redator deixou a decisão à gerência)"),
]


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in TROCAS:
        sys.exit(__doc__)
    tipo, arq = sys.argv[1], sys.argv[2]
    saida = os.path.join(V, "entradas_r8_%s.json" % tipo)
    if os.path.exists(saida):
        sys.exit("RECUSA: %s já existe; não sobrescrevo" % saida)
    b = open(arq, "rb").read()
    E = json.loads(b.decode("utf-8"))
    for (lista, i, campo, de, para, por) in TROCAS[tipo]:
        e = E[lista][i]
        n = e[campo].count(de)
        if n != 1:
            sys.exit("FALHA: %s#%d %s: o trecho velho aparece %d vezes" % (lista, i, campo, n))
        e[campo] = e[campo].replace(de, para)
        e["achado"] = e.get("achado", "") + " | revisão da gerência (21/12): " + por
        print("corrigido %s#%d %s" % (lista, i, campo))
    if tipo == "registro":
        suf = E["sufixo"]
        modelo = suf[0]
        for (de, para, por) in SUFIXO_NOVO:
            if any(s["de"] == de for s in suf):
                sys.exit("FALHA: o sufixo %s já tem troca" % de)
            novo = {k: "" for k in modelo}
            novo.update({"de": de, "para": para})
            if "achado" in modelo or True:
                novo["achado"] = por
            suf.append(novo)
            print("sufixo acrescentado: %s -> %s" % (de, para))
    E.setdefault("origem", {})
    E["origem"] = {"rascunho": os.path.basename(arq), "sha16": hashlib.sha256(b).hexdigest()[:16],
                   "correcoes_da_gerencia": len(TROCAS[tipo]) + (len(SUFIXO_NOVO) if tipo == "registro" else 0)}
    txt = json.dumps(E, ensure_ascii=False, indent=1) + "\n"
    tmp = saida + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(txt.encode("utf-8"))
    if json.loads(open(tmp, "rb").read().decode("utf-8")) != E:
        os.remove(tmp)
        sys.exit("FALHA: o temporário não relê igual")
    os.replace(tmp, saida)
    print("escrito %s: %d B, sha16 %s" % (os.path.basename(saida), os.path.getsize(saida),
                                           hashlib.sha256(open(saida, "rb").read()).hexdigest()[:16]))


if __name__ == "__main__":
    main()
