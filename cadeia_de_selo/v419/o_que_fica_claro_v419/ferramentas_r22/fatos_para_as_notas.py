# -*- coding: utf-8 -*-
"""Reads from disk the numbers the notes of 22/12 (afternoon) need and prints them as a markdown block: the receipts of box 23, the
manager's manifest (the six new modules), the provenance of the five files brought by bytes, the tools changed, the assembly, the
extract and the texts. Nothing is typed: every number and hash is read here. Read only.
usage: python -I -B -X utf8 fatos_para_as_notas.py <folder of the v419 chain> [recibo kernel] [recibo audit]"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = sys.argv[1]
RK = sys.argv[2] if len(sys.argv) > 2 else "RECIBO_KERNEL_CANDIDATO_v419_20261222_101706.json"
RA = sys.argv[3] if len(sys.argv) > 3 else "RECIBO_AUDIT_CANDIDATO_v419_20261222_101706.json"
P = os.path.join(V, "o_que_fica_claro_v419")
G = os.path.join(V, "gerencia_v419")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def tam(p):
    return os.path.getsize(p)


def linha(rot, p):
    if not os.path.isfile(p):
        return "- %s: (nao existe)" % rot
    return "- %s: %d B, sha16 `%s`" % (rot, tam(p), sha(p)[:16])


def j(p):
    with open(p, "rb") as f:
        return json.loads(f.read().decode("utf-8"))


out = []
k, a = j(os.path.join(V, "kernel", RK)), j(os.path.join(V, "kernel", RA))
cob = a.get("cobertura", {})
out.append("**Caixa (recibos `%s` e `%s`).** Construção: rc %s em %s s, %s threads, %d pedras, %d falhas; hash formal previsto `%s…`. "
           "Auditoria: rc %s em %s s (fim %s); declarações %s, teoremas %s, fora do trio %s; novas %s (de terceiros %s), perdidas %s, "
           "não lidas %d, `sorryAx` no log %s."
           % (RK, RA, k.get("rc"), k.get("segundos"), k.get("lean_num_threads"), len(k.get("pedras", [])), len(k.get("falhas", [])),
              str(k.get("hash_formal_previsto"))[:16], a.get("rc"), a.get("segundos"), a.get("quando"), cob.get("decl"), cob.get("thm"),
              cob.get("fora_do_trio"), a.get("novas"), a.get("novas_de_terceiros"), a.get("perdidas"), len(a.get("nao_lidas", [])),
              a.get("sorryAx_no_log")))
out.append("")
m = j(os.path.join(G, "MANIFESTO_GERENCIA_v419.json"))
out.append("**Manifesto do canal** (`gerencia_v419\\MANIFESTO_GERENCIA_v419.json`, %d B, sha16 `%s`, contrato %s, de %s): %d módulos."
           % (tam(os.path.join(G, "MANIFESTO_GERENCIA_v419.json")), sha(os.path.join(G, "MANIFESTO_GERENCIA_v419.json"))[:16],
              m.get("contrato"), m.get("quando"), len(m.get("modulos", []))))
out.append("")
out.append("| módulo | bytes | sha16 | teoremas | compilação | origem |")
out.append("|---|---|---|---|---|---|")
NOVOS = ("ChainMortesS", "ChainMortesSCanonico", "ChainMortesSNaMaquina", "MortesEmTresLados", "AsSetasComOsNomesNaFita",
         "OCustoEAOrdemDasMortes")
for e in m.get("modulos", []):
    nome = e.get("modulo", "")
    if nome.split(".")[-1] not in NOVOS:
        continue
    p = os.path.join(G, e["rel"].replace("/", os.sep))
    comp = e.get("compilacao") or {}
    proc = e.get("procedencia") or {}
    teo = e.get("teoremas")
    n_teo = len(teo) if isinstance(teo, list) else (teo if teo is not None else e.get("n_teoremas"))
    ult = comp.get("ultima_linha")
    axs = ", ".join(comp.get("axiomas") or [])

    out.append("| `%s` | %d | `%s` | %s | %s; axiomas: %s | %s |" % (nome, tam(p), sha(p)[:16], n_teo, ult, axs, str(proc.get("autor", "?"))[:60]))
out.append("")
chaves = sorted({kk for e in m.get("modulos", []) for kk in e.keys()})
out.append("(chaves de cada módulo no manifesto: %s)" % ", ".join(chaves))
out.append("")
pr = j(os.path.join(G, "origem_kimi_22dez", "PROCEDENCIA.json"))
out.append("**Procedência dos cinco arquivos trazidos pelos bytes** (`gerencia_v419\\origem_kimi_22dez\\PROCEDENCIA.json`, %d B, sha16 `%s`):"
           % (tam(os.path.join(G, "origem_kimi_22dez", "PROCEDENCIA.json")), sha(os.path.join(G, "origem_kimi_22dez", "PROCEDENCIA.json"))[:16]))
out.append("")
for nome in sorted(pr):
    e = pr[nome]
    if not isinstance(e, dict):
        continue
    out.append("- `%s`: %s B, sha16 `%s`, data do arquivo na origem %s, trazido em %s"
               % (nome, e.get("bytes"), str(e.get("sha256"))[:16], e.get("mtime_da_origem"), e.get("trazido_em")))
out.append("")
out.append("**Ferramentas, montagem, extrato e textos:**")
out.append("")
out.append(linha("`compilar_gerencia_v419.py`", os.path.join(V, "compilar_gerencia_v419.py")))
out.append(linha("`registrar_gerencia_v419.py`", os.path.join(V, "registrar_gerencia_v419.py")))
out.append(linha("`trocas_dos_novos_v419_r12.py`", os.path.join(V, "trocas_dos_novos_v419_r12.py")))
out.append(linha("`trocas_v419.json`", os.path.join(V, "trocas_v419.json")))
ped = j(os.path.join(V, "PEDRAS_PRS_v419.json"))
n_ped = len(ped) if isinstance(ped, list) else len(ped.get("pedras", ped.get("modulos", [])))
out.append(linha("`PEDRAS_PRS_v419.json` (%d pedras)" % n_ped, os.path.join(V, "PEDRAS_PRS_v419.json")))
ex = j(os.path.join(P, "_extrato.json"))
mods = ex.get("modulos", ex) if isinstance(ex, dict) else ex
n_mod = len(mods)
n_teo = n_def = 0
it = mods.values() if isinstance(mods, dict) else mods
for e in it:
    if isinstance(e, dict):
        t, d = e.get("thms"), e.get("defs")
        n_teo += len(t) if isinstance(t, list) else int(t or 0)
        n_def += len(d) if isinstance(d, list) else int(d or 0)
out.append(linha("`o_que_fica_claro_v419\\_extrato.json` (%d módulos, %d teoremas, %d definições)" % (n_mod, n_teo, n_def),
                 os.path.join(P, "_extrato.json")))
n_limpas = sum(1 for r, _, fs in os.walk(os.path.join(V, "limpas", "TGLExt")) for f in fs if f.endswith(".lean"))
out.append("- formas limpas em `limpas\\TGLExt`: %d arquivos `.lean`" % n_limpas)
for rot, nome in (("página R22 (PT)", "RASCUNHO_O_QUE_FICA_CLARO_v419_R22.md"), ("página R22 (EN)", "RASCUNHO_O_QUE_FICA_CLARO_v419_R22_en.md"),
                  ("registro", "TEXTO_DO_REGISTRO_v419.json"), ("P = nP (PT)", "P_IGUAL_NP_v419.md"), ("P = nP (EN)", "P_IGUAL_NP_v419_en.md")):
    out.append(linha("%s `%s`" % (rot, nome), os.path.join(P, nome)))
reg = j(os.path.join(P, "TEXTO_DO_REGISTRO_v419.json"))
rev = reg.get("revisao") or reg.get("revisão") or "?"
out.append("- registro: revisão %s, %d limites, %d itens no que não diz" % (rev, len(reg.get("limites", [])), len(reg.get("nao_diz", []))))
out.append(linha("proposta do README `PROPOSTA_README_v419_R11_A_ORDEM_E_O_CUSTO_DAS_MORTES.md`",
                 os.path.join(V, "PROPOSTA_README_v419_R11_A_ORDEM_E_O_CUSTO_DAS_MORTES.md")))
txt = "\n".join(out)
assert not re.search(r"[A-Za-z]:\\Users\\", txt), "caminho de conta no bloco"
print(txt)
