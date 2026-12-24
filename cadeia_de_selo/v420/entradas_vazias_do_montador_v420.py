# -*- coding: utf-8 -*-
"""entradas_vazias_do_montador_v420.py -- (by hand) the inputs the assembler (montar_prs_v420.py) reads besides the manager's channel,
written for a version that has NO frozen pull request:
  * congelado_prs_20261223_vazio\\MANIFESTO_PRS.json and LEVANTAMENTO_UNIAO.json: an empty instant (no pull request, no module), with a
    note that says why (the three modules of the v420 come by the manager's channel);
  * RECEITA_COLISOES_v420.json: the recipe of the collisions with nothing to rename, nothing left out and no import changed. Its two
    counts are MEASURED here, not typed: the names each module of the channel declares (read from its source: the namespace and the
    declarations at the start of a line) against the names of the sealed kernel (the axiom report of the sealed core in Nos, read only)
    and against the names of the other modules of the channel. Any collision: nothing is written.
The build and the audit of the sandbox are the authoritative check (Lean refuses a name declared twice); this is the same count the
recipe of the v419 carried, measured by the reading of the sources.
usage: python -I -B -X utf8 entradas_vazias_do_montador_v420.py"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "gerencia_v420")
NOS_CORE = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"
CONG = os.path.join(HERE, "congelado_prs_20261223_vazio")
rd = lambda p: open(p, "rb").read()  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
DECL = re.compile(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:private[ \t]+|protected[ \t]+)?(?:noncomputable[ \t]+)?"
                  r"(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)[ \t]+([A-Za-z_][A-Za-z0-9_.'!?]*)")


def escrever(p, obj):
    b = (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.isfile(p) and rd(p) != b:
        open("%s.bak_%s" % (p, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(rd(p))
    with open(p + ".tmp", "wb") as fh:
        fh.write(b)
    assert rd(p + ".tmp") == b
    os.replace(p + ".tmp", p)
    return sha(b)


def main():
    core = json.loads(rd(NOS_CORE))["core"]
    kf = core["kernel_formalization"]
    base = set(kf["axiom_report"])
    assert len(base) > 100000, len(base)
    gm = json.loads(rd(os.path.join(G, "MANIFESTO_GERENCIA_v420.json")))
    nomes = {}
    for m in gm["modulos"]:
        b = rd(os.path.join(G, *m["rel"].split("/")))
        assert sha(b) == m["sha256"], ("a channel source changed after its manifest", m["rel"])
        src = b.decode("utf-8")
        nss = re.findall(r"(?m)^namespace[ \t]+(\S+)", src)
        assert len(nss) == 1, ("this count reads modules with exactly one namespace", m["rel"], nss)
        ds = DECL.findall(src)
        assert len(ds) >= m["teoremas"], (m["rel"], len(ds), m["teoremas"])
        nomes[m["modulo"]] = sorted({"%s.%s" % (nss[0], d) for d in ds})
    com_o_selado = {k: sorted(set(v) & base) for k, v in nomes.items()}
    entre = {}
    ks = sorted(nomes)
    for i, a in enumerate(ks):
        for b_ in ks[i + 1:]:
            inter = sorted(set(nomes[a]) & set(nomes[b_]))
            if inter:
                entre["%s x %s" % (a, b_)] = inter
    # the module paths too: no file of the channel has the path of a file of the sealed kernel
    caminhos = sorted(m["rel"] for m in gm["modulos"] if m["rel"] in kf["formal_files_sha256"])
    n_sel, n_ent = sum(len(v) for v in com_o_selado.values()), sum(len(v) for v in entre.values())
    print("nomes lidos: %s" % {k: len(v) for k, v in nomes.items()})
    print("colisoes com o kernel selado: %d | entre os modulos do canal: %d | caminhos repetidos: %d" % (n_sel, n_ent, len(caminhos)))
    if n_sel or n_ent or caminhos:
        print(json.dumps({"com_o_selado": com_o_selado, "entre_novos": entre, "caminhos": caminhos}, ensure_ascii=False, indent=1)[:3000])
        raise SystemExit("ha' colisao: nada foi escrito")
    nota = ("a v420 nao tem canal de pull requests congelados: os dois modulos do pull request 15 e a pedra da frase do autor de 23/12 "
            "entram pelo canal da gerencia (gerencia_v420, MANIFESTO_GERENCIA_v420.json); este instante vazio existe para o montador, "
            "derivado do da v419, ler o que le")
    h1 = escrever(os.path.join(CONG, "MANIFESTO_PRS.json"), {"contrato": "MANIFESTO_PRS_VAZIO_v420_R1", "prs": {}, "nota": nota})
    h2 = escrever(os.path.join(CONG, "LEVANTAMENTO_UNIAO.json"), {"contrato": "LEVANTAMENTO_UNIAO_VAZIO_v420_R1", "modulos": {}, "uniao": 0, "fecho": [], "nota": nota})
    h3 = escrever(os.path.join(HERE, "RECEITA_COLISOES_v420.json"), {
        "contrato": "RECEITA_COLISOES_v420_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"),
        "medido_por": "entradas_vazias_do_montador_v420.py",
        "como": ("os nomes que cada modulo do canal declara (o namespace e as declaracoes no comeco de linha, lidos da fonte) contra as "
                 "%d declaracoes do relatorio de axiomas do nucleo selado em Nos, e contra os dos outros modulos do canal; o build e a "
                 "auditoria da caixa sao a conferencia que manda" % len(base)),
        "base": {"versao": core.get("um_version") or json.loads(rd(os.path.join(os.path.dirname(NOS_CORE), "um_absoluto_selo.json")))["um_version"],
                 "declaracoes": len(base), "hash_formal": kf["formal_source_hash"]},
        "manifesto_do_canal_sha256": sha(rd(os.path.join(G, "MANIFESTO_GERENCIA_v420.json"))),
        "nomes_lidos_por_modulo": {k: len(v) for k, v in nomes.items()},
        "erros": [], "colisoes_restantes": {"com_o_selado": n_sel, "entre_novos": n_ent},
        "fora_do_candidato": {}, "imports": {}, "namespaces": {}, "renomeacoes_contadas": {}})
    print("MANIFESTO_PRS.json %s | LEVANTAMENTO_UNIAO.json %s | RECEITA_COLISOES_v420.json %s" % (h1[:16], h2[:16], h3[:16]))


if __name__ == "__main__":
    main()
