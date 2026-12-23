# -*- coding: utf-8 -*-
# PORTED by hand (not GENERATED) from v418\pacote_revisao_v418.py (itself by hand from v417\pacote_revisao_v417.py) -- to be reviewed by the manager before use.
"""pacote_revisao_v419.py -- freezes the review package of the v419 launch (the complete run, the one that seals):
revisao\\<REV>\\MANIFESTO_<REV>.json pins, by sha256, the candidate, the sealed v418 seal (the base the launcher's TeX probe reads; the key
the launcher reads is selo_v418_sha256), the launch chain (CANDIDATO_v419.json, MANIFESTO_DADO_DA_RODADA_v419.json,
rodada_completa_v419.py, conferir_pos_rodada_v419.py), the page (both languages) and the supporting files of the chain (the derived tools,
the receipts of the sandbox, the flags, the manager's own modules and their manifest, the catalogue of the pull requests, the pages of
P = nP, the rehearsals).
Modelled on v418\\pacote_revisao_v418.py. What changed from the mold: the names of the version (v418 -> v419, v417 -> v418, selo_v417 -> selo_v418);
the files the v419 does not have are no longer asked for (REVISAO_PROPOSTA_COMENTARIOS_v418.json, PROPOSTA_TROCAS_COMENTARIOS_v418.json,
gerencia_v418\\TGLExt\\OPisoDoCusto.lean: the manager's modules of the v419 come from the list of MANIFESTO_GERENCIA_v419.json, as in the mold);
the field of the condition of the short run is named condicao_da_curta (the order of 13/12/2026: the short run first, then the complete one);
the manager's manifest must carry its «contrato»; the recipe of the collisions (RECEITA_COLISOES_v419.json) is pinned and checked against the
catalogue. Refuses when the newest receipt of the short (rehearsal) run of THIS candidate does not
say TUDO_BATE, and when a file the chain writes is not there yet (a missing file is a refusal, never a silent skip). Never overwrites.
usage: python -I -B -X utf8 pacote_revisao_v419.py <REV>"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

if sys.flags.optimize:
    raise SystemExit("REFUSED: run without -O (the guards are assert)")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
assert len(sys.argv) == 2, __doc__
REV = sys.argv[1]
assert REV.replace("_", "").isalnum()
D = os.path.join(HERE, "revisao", REV)
MP = os.path.join(D, "MANIFESTO_%s.json" % REV)
assert not os.path.exists(MP), "a frozen manifest is never overwritten"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
js = lambda p: json.loads(open(p, "rb").read())
at = lambda rel: os.path.join(HERE, *rel.split("\\"))
is0 = lambda x: type(x) is int and x == 0          # an exact integer zero: False, 0.0 or "0" are not zero

# 1. the candidate and the base: the sealed v418 of Nós is the one the candidate was made from
man = js(at("CANDIDATO_v419.json"))
assert sha(man["candidato"]) == man["sha256"], "the candidate on disk is not the one of CANDIDATO_v419.json"
seal = os.path.join(NOS, "um_absoluto_selo.json")
S0 = js(seal)
assert S0["um_version"] == "v418", "the seal in Nós is not the sealed v418"
assert S0["sha256"]["um.py"] == man["base_sha256"] == sha(os.path.join(NOS, "um.py")), "the sealed v418 of Nós is not the base the candidate pins"

# 2. the short run first (the order of 13/12/2026): the newest rehearsal run of THIS candidate ended clean, and the
# newest checker receipt of the rehearsal, written after it and bound to it by the run id it names, says TUDO_BATE
rods = [p for p in glob.glob(os.path.join(HERE, "RODADA_ENSAIO_v419_*.json")) if re.search(r"_[0-9a-f]{32}\.json$", p)]
mine = [p for p in rods if js(p).get("candidato_sha256") == man["sha256"]]
assert mine, "there is no rehearsal run of this candidate: the short run comes first (the order of 13/12/2026)"
rod_p = max(mine, key=os.path.getmtime)
RR = js(rod_p)
assert (RR.get("modo") == "INTERMEDIARIA" and is0(RR.get("rc")) and is0(RR.get("rc_final_do_lancador")) and RR.get("falha_terminal") == []
        and RR.get("falha_interna") == [] and RR.get("encerramentos_forcados") == []), "the newest rehearsal run of this candidate did not end clean"
assert RR.get("selo_v418_sha256") == sha(seal), "the sealed v418 of Nós is not the one the rehearsal run read"
cfs = sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_POS_RODADA_ENSAIO_v419_*.json")))
assert cfs, "there is no checker receipt of the rehearsal run"
cf_p = cfs[-1]
CF = js(cf_p)
assert (CF.get("modo") == "INTERMEDIARIA_ENSAIO" and CF.get("veredito") == "TUDO_BATE" and type(CF.get("n")) is int and CF["n"] > 0
        and CF.get("n_ok") == CF["n"] and len(CF.get("checagens") or []) == CF["n"] and all(c.get("ok") is True for c in CF["checagens"])), \
    "the newest checker receipt of the rehearsal does not say TUDO_BATE"
assert os.path.getmtime(cf_p) >= os.path.getmtime(rod_p), "the newest checker receipt is older than the newest rehearsal run of this candidate"
assert any(isinstance(c.get("detalhe"), dict) and c["detalhe"].get("registro") == os.path.basename(rod_p) for c in CF["checagens"]), \
    "the newest checker receipt is not of the newest rehearsal run of this candidate"

# 3. the files: the chain and the page are pinned for the launcher; the supporting files are required (a file the chain writes and that is
# not there yet is a refusal, listed below, never a silent skip)
CHAIN = ["CANDIDATO_v419.json", "MANIFESTO_DADO_DA_RODADA_v419.json", "rodada_completa_v419.py", "conferir_pos_rodada_v419.py"]
PAGE = ["o_que_fica_claro_v419\\O_QUE_FICA_CLARO_v419.md", "o_que_fica_claro_v419\\O_QUE_FICA_CLARO_v419_en.md"]
PNP = ["o_que_fica_claro_v419\\P_IGUAL_NP_v419.md", "o_que_fica_claro_v419\\P_IGUAL_NP_v419_en.md"]
files, missing = {}, []


def want(rel):
    rel = rel.replace("/", "\\")
    if os.path.isfile(at(rel)):
        files.setdefault(rel, sha(at(rel)))
    else:
        missing.append(rel)


def want_glob(pat, rx=None, required=True):
    hits = sorted(p for p in glob.glob(os.path.join(HERE, pat)) if os.path.isfile(p) and (rx is None or re.search(rx, os.path.basename(p))))
    if required and not hits:
        missing.append(pat if rx is None else "%s (%s)" % (pat, rx))
    for p in hits:
        files.setdefault(os.path.relpath(p, HERE), sha(p))


optjs = lambda rel: js(at(rel)) if os.path.isfile(at(rel)) else {}
DIF, P, MG = optjs("CADEIA_v419_DIFERENCAS.json"), optjs("PEDRAS_PRS_v419.json"), optjs("gerencia_v419\\MANIFESTO_GERENCIA_v419.json")
assert isinstance(MG.get("contrato"), str) and MG["contrato"], "the manager's manifest (gerencia_v419\\MANIFESTO_GERENCIA_v419.json) is not there or carries no «contrato»"
SUPPORT = (["CADEIA_v419_DIFERENCAS.json", "CAIXA_v419_DIFERENCAS.json", "PEDRAS_PRS_v419.json", "trocas_v419.json", "RECEITA_COLISOES_v419.json",
            "NADA_SE_PERDEU_v419.json", "GUARDA_PRIVADA_v419_pre.json",
            "MANIFESTO_DADO_DA_RODADA_ENSAIO_v419.json", "kernel\\FLAGS_v419.json", "gerencia_v419\\MANIFESTO_GERENCIA_v419.json",
            "o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json", "derivar_cadeia_v419.py",
            "kernel\\" + man["recibos_do_sandbox"]["build"], "kernel\\" + man["recibos_do_sandbox"]["audit"]]
           + [k.replace("/", "\\") for k in DIF.get("ferramentas", {})]                                     # the derived tools, as CADEIA_v419_DIFERENCAS.json lists them
           + ["gerencia_v419\\" + m["rel"].replace("/", "\\") for m in MG.get("modulos", [])]                  # the manager's own modules
           + ([P["instantaneo"] + "\\MANIFESTO_PRS.json"] if P.get("instantaneo") else [])                   # the freeze of the pull requests
           + (["TROCAS_DO_ARTIGO_v419.json"] if man.get("trocas_do_artigo_sha256") else []))
for rel in CHAIN + PAGE + PNP + SUPPORT:
    want(rel)
for pat, rx in (("PREPARO_DA_PASTA_v419_*.json", None), ("PREPARO_DA_PASTA_ENSAIO_v419_*.json", None), ("ENSAIO_A_SECO_v419_*.json", None),
                ("RODADA_ENSAIO_v419_*.json", None), ("CONFERENCIA_POS_RODADA_ENSAIO_v419_*.json", None),
                ("kernel\\RECIBO_KERNEL_CANDIDATO_v419_*.json", None), ("kernel\\RECIBO_AUDIT_CANDIDATO_v419_*.json", None),
                ("o_que_fica_claro_v419\\RASCUNHO_O_QUE_FICA_CLARO_v419_R*.md", r"_R\d+\.md$"),             # the page drafts, Portuguese
                ("o_que_fica_claro_v419\\RASCUNHO_O_QUE_FICA_CLARO_v419_R*.md", r"_R\d+_en\.md$")):         # and English
    want_glob(pat, rx)
for pat in ("*.py", "kernel\\*.json", "kernel\\*.py", "o_que_fica_claro_v419\\*.md", "o_que_fica_claro_v419\\*.json",
            "PINO_RECIBO_PRE_SELO_v419.json", "PROVA_PRODUCAO_INTACTA_v419_pre_selo.json"):
    want_glob(pat, required=False)
assert not missing, "the package refuses: %d file(s) the chain writes are not there yet: %s" % (len(missing), "; ".join(sorted(set(missing))))

# 4. the pins the candidate carries must be the files on disk
assert [files[p] for p in PAGE] == [man["paginas"]["pt"], man["paginas"]["en"]], "the pages on disk are not the ones the candidate pinned"
assert [files[p] for p in PNP] == [man["paginas_p_igual_np"]["pt"], man["paginas_p_igual_np"]["en"]], "the P = nP pages on disk are not the ones the candidate pinned"
assert files["PEDRAS_PRS_v419.json"] == man["pedras_v419_sha256"], "PEDRAS_PRS_v419.json is not the one the candidate was generated from"
assert files[P["instantaneo"] + "\\MANIFESTO_PRS.json"] == P["manifesto_sha256"], "the freeze of the pull requests is not the one PEDRAS_PRS_v419.json names"
assert files["gerencia_v419\\MANIFESTO_GERENCIA_v419.json"] == P["gerencia"]["sha256"], "the manager's manifest is not the one PEDRAS_PRS_v419.json names"
assert files["RECEITA_COLISOES_v419.json"] == P["receita"]["sha256"], "the recipe of the collisions is not the one PEDRAS_PRS_v419.json names"
if man.get("trocas_do_artigo_sha256"):
    assert files["TROCAS_DO_ARTIGO_v419.json"] == man["trocas_do_artigo_sha256"], "TROCAS_DO_ARTIGO_v419.json is not the one the candidate was generated from"
AUD, FL = js(at("kernel\\" + man["recibos_do_sandbox"]["audit"])), js(at("kernel\\FLAGS_v419.json"))
assert FL["log_sha256"] == AUD["log_sha256"] and all(FL["checagens"].values()), "the flags are not of the audit of the sandbox pass the candidate pins"
ens = [p for p in glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v419_*.json")) if js(p).get("candidato_sha256") == man["sha256"]]
assert ens and js(max(ens, key=os.path.getmtime)).get("passou") is True, "the dry rehearsal of this candidate did not pass"

rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "candidato": man["candidato"], "candidato_sha256": man["sha256"],
       "selo_v418": seal, "selo_v418_sha256": sha(seal), "rodada_de_ensaio": os.path.basename(rod_p), "conferencia_do_ensaio": os.path.basename(cf_p),
       "condicao_da_curta": "a curta primeiro e tudo bater (ordem de 13/12/2026): %s, %d de %d" % (CF["veredito"], CF["n_ok"], CF["n"]),
       "arquivos": dict(sorted(files.items()))}
os.makedirs(D, exist_ok=True)
with open(MP + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(MP + ".tmp", MP)
print("MANIFESTO", MP, sha(MP)[:16], len(files), "arquivos; candidato", man["sha256"][:16], "| curta:", CF["veredito"], CF["n_ok"], "de", CF["n"])
