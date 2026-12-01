# -*- coding: utf-8 -*-
"""montar_handoff_e_linhagem_v415.py -- o COMPOSITOR do handoff da v415 (24/11/2026; ensaio LIMPO com a rodada selada da v414 no papel da v415; molde: v413\\montar_handoff_e_linhagem_v413.py, 404 linhas).
ATO DA GERENCIA, DEPOIS da rodada (C:\\t\\k415\\rodada), do conferidor que BATEU (CONFERENCIA_POS_RODADA_v415_*.json, TUDO_BATE), da INSTALACAO no Nos
(os 13 artefatos selados, o selo e o stdout copiados da pasta da rodada), dos diffs (DIFFS_v415_RECIBO.json) e da arvore regerada:
monta (1) o bloco «v415 SELADA» do MEMORIA_DA_LINHAGEM.md do Nos (acrescimo ao fim, com backup de bytes), (2) o ADENDO datado do
DESENHO_DO_FECHAMENTO_QG.md (acrescimo ao fim, com backup de bytes; a regra da linhagem completa) e (3) o HANDOFF_v415_CUSTODIA.md (por ultimo: e' o
gatilho da custodia; o selo nao muda depois dele), no MOLDE QUE A G1 LE (custodia_g1.nos: RE_CAB, RE_OQUEE, marcadores pareados, as secoes «O elo B(n)» e
«Pendencias SO' do operador»).
O QUE MUDA DO MOLDE (a v415 nao tem ESPERADOS nem Etapa 2; a v414 nunca foi instalada e entra inteira):
  * os fatos vem de CANDIDATO_v415.json (e CANDIDATO_v414.json para a parte da v414), do selo/core/manifesto do Nos INSTALADO, conferidos byte a byte
    contra a pasta da rodada, do conferidor congelado da v415, do registro RODADA_v415_<id>.json e do cofre da v413 (a anterior com cofre);
  * os modulos novos, os removidos e os mudados sao lidos dos manifestos do kernel (o do Nos contra o do cofre da v413 e o da rodada selada da v414),
    a mesma conta que a G1 faz (fatos.py: set(fm) - set(fmB)); a escada e as bandeiras, dos dois candidatos (v414: 18498 -> E0; v415: E0 -> E1);
  * a anterior no «O que e'» e' a v413 (a base no Nos e o maior cofre); a v414 entra num paragrafo proprio, com a rodada selada dela e o conferidor 48/48;
  * os textos sao montados das paginas da v415 (O_QUE_FICA_CLARO_v415.md e _en.md, as que o candidato pinou por sha256) e, para a parte da v414 que
    nunca foi publicada, das paginas da v414 que o mesmo um.py carrega (achadas pelo sha256 de CANDIDATO_v414.json); os blocos do README saem das secoes
    dessas paginas (TEXTO_PUBLICO_README_<LG>_<SECAO>_v415 e TEXTO_PUBLICO_README_<LG>_V414_<SECAO>_v415); nao ha --blocos;
  * os textos ratificados (vitrine, README_H0DN) vem VERBATIM dos marcadores _v413 do HANDOFF_v413_CUSTODIA.md, conferidos contra o arquivo ratificado;
  * a guarda de frases herdada e' a do um.py da v413 selada (o do cofre, pinado por CANDIDATO_v415.base_sha256): _v412_guarda_frases e _v392_guarda_texto;
  * guardas novas: nenhum marcador {NOME} de pagina sobra; a regra HISTORY do gerador da v415 (nada de historia nos textos que vao as superficies);
  * tres paragrafos para a custodia: a v414 (validada pela propria rodada selada, nao publicada a parte), a revisao final antes do push (as falas do
    autor de 23/11 e de 25/11, por bytes: a gerencia revisa, sem outro modelo; o parecer REVISAO_FINAL_v415.md, escrito depois da instalacao, e'
    exigido e conferido pelas duas primeiras linhas) e a interface do Um, que le a chave da v415 depois da publicacao.
ANTES DE ESCREVER confere o texto montado com os parsers e as guardas da propria G1 (nos.RE_OQUEE/RE_CAB/RE_MARCADOR, textos.portao,
h0dn.conferir_bloco com o registro aberto e o acervo do core) e com a guarda de frases herdada. Recusa se o conferidor nao bateu, se o selo do Nos nao
for v415, se o um.py nao for o candidato, se o Nos nao for byte a byte a rodada, ou se qualquer conferencia reprovar. Nada de commit nem push.
Uso: montar_handoff_e_linhagem_v415.py [--executar] [--instalacao <recibo da instalacao no Nos>] [--bn-dispensado <fala.txt>]
     montar_handoff_e_linhagem_v415.py --ensaio   (ENSAIO: a rodada selada da v414 faz o papel da v415, rotulada v415; recibos B(n) sinteticos;
                                                 so' compoe e confere; grava a composicao em v415\\ensaio_handoff\\, nunca no Nos)"""
import datetime, glob, hashlib, json, os, re, sys, time
from pathlib import Path
if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O (as guardas sao assert)")
sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes"); sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import nos as NM, h0dn as H0, textos as TX, fatos as FG, util as UT  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
V = Path(__file__).resolve().parent; V413 = V.parent / "v413"; V414 = V.parent / "v414"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"); RUN = Path(r"C:\t\k415\rodada"); RUN414 = Path(r"C:\t\k414c\rodada")
CUN = CEN / "work" / "cunhagens_13out"
EXEC = "--executar" in sys.argv; ENSAIO = "--ensaio" in sys.argv; assert not (EXEC and ENSAIO), "--executar e --ensaio sao exclusivos"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
shb = lambda b: hashlib.sha256(b).hexdigest()
lj = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
arg = lambda k: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv and sys.argv.index(k) + 1 < len(sys.argv) else None)
VER, ANT, MEIO = "v415", "v413", "v414"
PAG = {"pt": V / "o_que_fica_claro_v415" / "O_QUE_FICA_CLARO_v415.md", "en": V / "o_que_fica_claro_v415" / "O_QUE_FICA_CLARO_v415_en.md"}
PAG414_DIR = V414 / "o_que_fica_claro_v414"
COFRE413 = Caminhos({}).cofre(ANT)
H413 = (NOS / "HANDOFF_v413_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
H411 = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
RATP = CEN / "work" / "custodia_G1" / "decisoes" / "retiradas" / "VITRINE_RATIFICADA_v411.json"; RAT = lj(RATP)
# as falas do operador por bytes (nunca parafraseadas como fala): o sha16 e' lido aqui
FALA_REVISAO = CUN / "OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt"
FALA_KIMI = CUN / "OPERADOR_23nov_nada_que_estamos_produzindo_com_o_kimi_fica_de_fora_verbatim.txt"
FALA_CHAVE = CUN / "OPERADOR_22nov_o_um_py_nao_busca_hash_publica_quem_busca_a_chave_e_a_interface_consertar_tudo_v414_completa_verbatim.txt"
ANOT_V415 = V / "anot_v415_inicio_20261123_204901.json"; ANOT_V414 = V / "anot_v414_rodada2_selou_20261124_004731.json"
for _p in (FALA_REVISAO, FALA_KIMI, FALA_CHAVE, ANOT_V415, ANOT_V414):
    assert _p.is_file(), ("falta a fonte por bytes", str(_p))
FALA_REVISAO_TXT = FALA_REVISAO.read_bytes().decode("utf-8").strip()
# 25/11: the final review is made by the manager, not by another model (the author's own bytes)
FALA_REVISAO_FINAL = CUN / "OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt"
assert FALA_REVISAO_FINAL.is_file(), ("falta a fonte por bytes", str(FALA_REVISAO_FINAL))
FALA_REVISAO_FINAL_TXT = FALA_REVISAO_FINAL.read_bytes().decode("utf-8").strip()
# a regra HISTORY do gerador da v415 (gerar_candidato_v415.py): nada de historia nos textos que vao as superficies
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)
PH = re.compile(r"\{[A-Z][A-Z0-9_]*\}")


# ------------------------------------------------------------------ a guarda de frases herdada (por trecho do um.py da v413 selada, o do cofre)
def carregar_guarda(base_sha256):
    um413 = COFRE413 / "um.py"
    assert sha(um413) == base_sha256, "o um.py do cofre da v413 nao e' a base pinada pelo candidato"
    pin = (lj(COFRE413 / "CUSTODY_MANIFEST.json").get("um_py_pin") or "")
    assert pin[:16] == base_sha256[:16], "o CUSTODY_MANIFEST do cofre da v413 nao pina a base"
    src = um413.read_bytes().decode("utf-8")
    NS = {"__name__": "guarda_v413"}

    def trecho(nome):
        for pre in ("\ndef %s(" % nome, "\n%s = " % nome, "\n%s=" % nome):
            i = src.find(pre)
            if i >= 0:
                i += 1; m = re.compile(r"\n(?=[^\s#])").search(src, i + 1)
                return src[i: m.start() + 1 if m else len(src)]
        raise KeyError(nome)
    for n in ("_v392_guarda_texto", "_v412_guarda_frases"):
        exec(compile(trecho(n), "um.py v413 (%s)" % n, "exec"), NS)
    for _ in range(400):
        try:
            NS["_v412_guarda_frases"]("aquecimento: P = nP nas classes do seu dicionario; na maquina de fita nao esta demonstrado. Navier-Stokes condicional.")
            NS["_v392_guarda_texto"]("aquecimento")
            break
        except NameError as e:
            m = re.search(r"name '([A-Za-z_][A-Za-z0-9_]*)' is not defined", str(e)); assert m, e
            exec(compile(trecho(m.group(1)), "um.py v413 (%s)" % m.group(1), "exec"), NS)
    return NS["_v412_guarda_frases"], NS["_v392_guarda_texto"]


# ------------------------------------------------------------------ utilidades
def ultimo(pasta, padrao):
    xs = sorted(p for p in Path(pasta).glob(padrao) if ".bak_" not in p.name)
    return xs[-1] if xs else None


def conf_tudo_bate(pasta, padrao):
    """O conferidor mais novo que BATEU (o nome carrega o carimbo; ordem lexica = ordem de tempo)."""
    for p in sorted((x for x in Path(pasta).glob(padrao) if ".bak_" not in x.name), reverse=True):
        r = lj(p)
        if r.get("veredito") == "TUDO_BATE" and r.get("n") and r.get("n_ok") == r.get("n"):
            return p, r
    return None, None


def mods(lista):
    return [os.path.splitext(os.path.basename(x))[0] for x in lista]


def crases(lista):
    return ", ".join("`%s`" % x for x in lista) or "nenhum"


def secoes(md):
    """{n: (titulo, bloco com o cabecalho, corpo)} das secoes «## n. titulo» da pagina."""
    out = {}
    for m in re.finditer(r"^## (\d+)\. ([^\n]*)\n(.*?)(?=^## \d+\. |\Z)", md, re.M | re.S):
        out[int(m.group(1))] = (m.group(2).strip(), m.group(0).strip(), m.group(3).strip())
    return out


def plano(t):
    """O corpo da pagina em prosa corrida: sem negrito e sem marcador de lista (as crases ficam)."""
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"^- ", "", t, flags=re.M)
    return re.sub(r"\s*\n\s*", " ", t).strip()


def preencher(md, valores, rotulo):
    """Os marcadores {NOME} da pagina. Na rodada real a pagina e' a que o candidato pinou: sobra de marcador = o um.py emitiu o marcador -> RECUSO."""
    if not ENSAIO:
        sobra = sorted(set(PH.findall(md)))
        assert not sobra, ("a pagina %s pinada pelo candidato ainda tem marcadores %s: o artigo emitido os carrega; nao monto o handoff" % (rotulo, sobra))
        return md
    for k, x in valores.items():
        md = md.replace("{%s}" % k, str(x))
    return md


# ------------------------------------------------------------------ os fatos (lidos)
def fatos():
    F = {"ensaio": ENSAIO}
    CAN14 = lj(V414 / "CANDIDATO_v414.json")
    pm413 = lj(COFRE413 / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
    core413 = lj(COFRE413 / "um_absoluto.json")["core"]
    selo414 = lj(RUN414 / "um_absoluto_selo.json"); pm414 = lj(RUN414 / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
    CF414P, CF414 = conf_tudo_bate(V414, "CONFERENCIA_POS_RODADA_v414_*.json")
    assert CF414P, "nao ha conferidor da v414 que BATEU: nao afirmo a v414 validada"
    assert selo414.get("um_version") == MEIO and selo414["sha256"]["um.py"] == CAN14["sha256"] == sha(RUN414 / "um.py"), "a rodada selada da v414 nao e' o candidato v414"
    assert sha(RUN414 / "tgl_kernel_proof_manifest.json") == selo414["sha256"]["tgl_kernel_proof_manifest.json"], "o manifesto do kernel da v414 nao e' o selado"
    assert selo414.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED"
    F.update({"CAN14": CAN14, "U14": CAN14["sha256"][:16], "TS14": selo414["timestamp"], "SELO14": sha(RUN414 / "um_absoluto_selo.json")[:16],
              "CF14": CF414P.name, "CF14_16": sha(CF414P)[:16], "NCF14": CF414["n"]})
    if ENSAIO:
        # a rodada selada da v414 faz o papel da v415 (rotulo v415); a «v414 dentro» e' a mesma rodada, logo a parte propria da v415 sai vazia
        CAN = dict(CAN14, registros_v415=[], pedras=[x["modulo"] for x in lj(V / "PEDRAS_v415.json")["pedras"]], escada=[CAN14["escada"][1], CAN14["escada"][1]], n_bandeiras=0)
        selo, um, core = selo414, RUN414 / "um.py", lj(RUN414 / "um_absoluto.json")["core"]
        pm = pm414; SO = (RUN414 / "rodada_v414_stdout.txt").read_bytes(); CFP, CF = CF414P, CF414
        RR = {"rc_final_do_lancador": 0, "servidor_religado": True}; DIFR = None; APL = "APLICADO_AO_CANONICO_<ensaio>.json"; SEL16 = sha(RUN414 / "um_absoluto_selo.json")[:16]
        INST = {"arquivo": APL, "sha16": "0" * 16, "deriva": {}}
    else:
        CAN = lj(V / "CANDIDATO_v415.json")
        assert CAN.get("base_sha256") == CAN14["base_sha256"] and CAN.get("base_gerador_sha256") == CAN14["sha256"], "o candidato v415 nao foi feito do candidato v414 sobre a v413"
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v415_*.json")
        assert CFP, "o conferidor da v415 nao bateu: nao monto o handoff"
        selo = lj(NOS / "um_absoluto_selo.json"); um = NOS / "um.py"; core = lj(NOS / "um_absoluto.json")["core"]
        assert selo.get("um_version") == VER and selo["sha256"]["um.py"] == sha(um) == CAN["sha256"], "o selo do Nos nao e' v415 ou o um.py nao e' o candidato"
        div = [n for n, h in selo["sha256"].items() if not (NOS / n).is_file() or sha(NOS / n) != h]
        assert not div, ("o Nos nao bate com o selo (artefatos)", div)
        assert sha(NOS / "um_absoluto_selo.json") == sha(RUN / "um_absoluto_selo.json"), "o selo do Nos nao e' o da pasta da rodada"
        for n in selo["sha256"]:
            assert sha(NOS / n) == sha(RUN / n), ("o Nos nao e' byte a byte a rodada", n)
        assert datetime.datetime.fromisoformat(CF["quando"]) >= datetime.datetime.strptime(selo["timestamp"], "%Y-%m-%d %H:%M:%S"), "o conferidor e' anterior ao selo"
        pm = lj(NOS / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
        SO = (NOS / "rodada_v415_stdout.txt").read_bytes(); so_run = (RUN / "rodada_v415_stdout.txt").read_bytes()
        cut = so_run.rstrip(b"\r\n").rfind(b"\n") + 1
        assert SO in (so_run, so_run[:cut]), "o stdout do Nos nao e' o da rodada (inteiro, ou sem a linha do lancador)"
        ml = re.fullmatch(rb"LANCADOR_RC=(\d+) RODADA_ID=([0-9a-f]{32})", so_run[cut:].strip(b"\r\n")); assert ml, "a ultima linha do stdout da rodada nao e' a do lancador"
        RR = lj(V / ("RODADA_v415_%s.json" % ml.group(2).decode()))
        assert RR.get("candidato_sha256") == CAN["sha256"] and RR.get("rc_final_do_lancador") in (0, 18) and RR.get("rc") == 0, "o registro da rodada nao e' este candidato ou nao terminou bem"
        DIFR = lj(V / "DIFFS_v415_RECIBO.json")
        assert DIFR["candidato"]["sha256"] == sha(um) and sha(V / "DIFF_KERNEL_v415.txt") == DIFR["DIFF_KERNEL_v415.txt"]["sha256"] \
            and sha(V / "DIFF_v413_v415.diff") == DIFR["DIFF_v413_v415.diff"]["sha256"], "os diffs nao sao os do recibo"
        tit_arv = (NOS / "A_PROVA_DA_QG_TGL_arvore.md").read_text(encoding="utf-8").split("\n", 1)[0].strip()
        assert tit_arv.endswith("(%s)" % VER), "a arvore da prova nao foi regerada com o rotulo da v415"
        ip = Path(arg("--instalacao")) if arg("--instalacao") else ultimo(V, "APLICADO_AO_CANONICO_*.json")
        assert ip and ip.is_file(), "o recibo da instalacao no Nos nao foi achado (passe --instalacao <recibo>)"
        INST = {"arquivo": ip.name, "sha16": sha(ip)[:16], "deriva": (lj(ip).get("kernel") or {}).get("deriva_conhecida_substituida") or {}}
        SEL16 = sha(NOS / "um_absoluto_selo.json")[:16]
    body = SO.rstrip(b"\r\n").split(b"\n")
    lines = [x.strip(b"\r") for x in body]
    assert b"RITO_RC=0" in lines[-2:], "o stdout do rito nao termina com RITO_RC=0 (antes da linha do lancador)"
    A0, E0 = CAN14["escada"]; E0b, B_ = CAN["escada"]
    assert E0b == E0 and E0 - A0 == CAN14["n_bandeiras"] and B_ - E0 == CAN["n_bandeiras"], "a escada dos dois candidatos nao fecha com as bandeiras"
    esc_so = re.findall(rb"teoremas limpos: (\d+)/(\d+)", SO)
    assert esc_so and esc_so[0] == (str(B_).encode(), str(B_).encode()), ("a escada do stdout nao e' a esperada", esc_so[:1])
    P413 = (core413.get("estatuto_da_prova_v391") or {}).get("prova_1_kernel") or {}
    assert P413.get("n_theorems_clean") == A0, "a escada da v413 no cofre nao e' a base dos candidatos"
    assert selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED"
    lad = core["external_ladder"]; assert [lad.get("n_theorems_clean"), lad.get("n_theorems_expected")] == [B_, B_] and lad.get("all_verified") is True
    kf = core.get("kernel_formalization") or {}; cov = kf.get("axiom_coverage_v392") or {}
    assert cov.get("fora_do_trio") == 0 and (ENSAIO or [cov.get("decl"), cov.get("thm")] == [CAN["cobertura"]["decl"], CAN["cobertura"]["thm"]]), "a cobertura do core nao e' a do candidato"
    REGS15 = sorted(CAN.get("registros_v415") or []); REGS = sorted(CAN["registros"]); REGS14 = [r for r in REGS if r not in REGS15]
    for r_ in REGS:
        assert (core.get(r_) or {}).get("all_verified") is True, ("registro nao verificado", r_)
    NEW_ALL = sorted(set(pm) - set(pm413)); NEW14 = sorted(set(pm414) - set(pm413)); NEW15 = sorted(set(pm) - set(pm414)); REM = sorted(set(pm413) - set(pm))
    MUD = sorted(k for k in set(pm) & set(pm413) if pm[k] != pm413[k] and k not in ("TGLExt.lean", "TGL/Audit.lean"))
    assert set(NEW_ALL) == set(NEW14) | set(NEW15), "os modulos novos nao sao os da v414 mais os da v415"
    assert ENSAIO or sorted(mods(NEW15)) == sorted(CAN["pedras"]), ("os modulos novos da v415 no kernel nao sao as pedras do candidato", mods(NEW15), CAN["pedras"])
    FONTES = sorted({(r_, f.get("chave")) for r_ in REGS for f in ((core.get(r_) or {}).get("fontes") or []) if f.get("chave")})
    F.update({"CAN": CAN, "U16": sha(um)[:16], "BYTES": um.stat().st_size, "ORIG16": CAN14["base_sha256"][:16], "TS": selo["timestamp"], "SELO16": SEL16,
              "GATE": selo["qg_closure_verdict"], "A": A0, "E0": E0, "B": B_, "NB14": CAN14["n_bandeiras"], "NB15": CAN["n_bandeiras"],
              "NB": CAN14["n_bandeiras"] + CAN["n_bandeiras"], "DECL": cov.get("decl"), "THM": cov.get("thm"),
              "CF16": sha(CFP)[:16], "CFN": CFP.name, "NCF": CF["n"], "SO16": shb(SO)[:16], "RCL": RR.get("rc_final_do_lancador"), "SRV": RR.get("servidor_religado"),
              "DIF_U16": DIFR["DIFF_v413_v415.diff"]["sha256"][:16] if DIFR else "1" * 16,
              "DIF_UB": DIFR["DIFF_v413_v415.diff"]["bytes"] if DIFR else 0, "DIF_K16": DIFR["DIFF_KERNEL_v415.txt"]["sha256"][:16] if DIFR else "2" * 16,
              "INST": INST, "selo": selo, "core": core, "um": um, "REGS": REGS, "REGS14": REGS14, "REGS15": REGS15,
              "NEW_ALL": NEW_ALL, "NEW14": NEW14, "NEW15": NEW15, "REM": REM, "MUD": MUD, "FONTES": FONTES,
              "NCHK": {r_: len(core[r_].get("checks") or []) for r_ in REGS}, "VPRE": {r_: str(core[r_]["verdict"]).split("__")[0] for r_ in REGS}})
    return F


# ------------------------------------------------------------------ o elo B(n): os tres recibos pela funcao da G1, ou a decisao do operador (como no molde)
def elo_bn():
    if ENSAIO:
        return {"modo": "ENSAIO", "recibos": {"aplicacao": "a" * 16, "parada": "b" * 16, "religamento": "c" * 16}}
    c = Caminhos({}); res, prob = FG.recibos_bn_resolvidos(c, VER)
    if not prob and len(res) == 3:
        return {"modo": "RECIBOS", "recibos": {p: r["sha16"] for p, r in res.items()}, "caminhos": {p: r["rel"] for p, r in res.items()}}
    dec = CEN / "work" / "custodia_G1" / "decisoes" / ("BN_DISPENSADO_%s.json" % VER)
    if dec.is_file():
        d = lj(dec); o = CEN / d["ordem"]
        assert d.get("versao") == VER and o.is_file() and sha(o) == d.get("ordem_sha256"), "a decisao BN_DISPENSADO_v415.json nao confere (versao ou fala por sha256)"
        return {"modo": "DISPENSADO", "decisao": str(dec), "fala_sha16": d["ordem_sha256"][:16], "problemas": prob}
    fala = arg("--bn-dispensado")
    if fala and Path(fala).is_file():
        return {"modo": "DISPENSADO_NA_ENTREGA", "fala": fala, "fala_sha16": sha(fala)[:16], "problemas": prob}
    raise SystemExit("RECUSO: o B(n) da v415 nao fechou (%s) e nao ha decisao do operador (decisoes\\BN_DISPENSADO_v415.json) nem --bn-dispensado <fala>: feche o B(n) "
                     "ou traga a fala do operador por bytes" % prob)


F = fatos(); BN = elo_bn(); CAN, CAN14 = F["CAN"], F["CAN14"]
g12, g392 = carregar_guarda(CAN14["base_sha256"])
U16, A_, E0, B_, NB = F["U16"], F["A"], F["E0"], F["B"], F["NB"]
N14, N15, NALL = len(F["NEW14"]), len(F["NEW15"]), len(F["NEW_ALL"])
M14, M15, MUDN = mods(F["NEW14"]), mods(F["NEW15"]), mods(F["MUD"])
HOJE = time.strftime("%d/%m/%Y"); BYTES_PT = format(F["BYTES"], ",").replace(",", ".")
kf = F["core"].get("kernel_formalization") or {}
APAG = sorted(k for k, x in kf.items() if k.startswith(("gpf_", "gpi_", "qgf_")) and x is False)
DEP = TX.deposito_zenodo(Caminhos({}))
# ------------------------------------------------------------------ o gate unico: o da rodada, os quatro degraus ao lado e o caminho, lidos do selo e do core
GATE4 = F["selo"].get("qg_closure_verdict_four_degrees") or F["selo"]["qg_closure_verdict"]
PF = F["selo"].get("final_proof_v415") or {}
PATH = PF.get("path")
NSIG = ((F["core"].get("final_proof_v415") or {}).get("nature") or {}).get("n_sigma")
if not ENSAIO:
    assert F["GATE"] == CAN["gate_esperado"] and PATH == CAN["gate_caminho_esperado"] and PF.get("all_verified") is True, \
        ("o gate do selo nao e' o esperado no candidato", F["GATE"], PATH, PF)
FALA_GATE = [CUN / "OPERADOR_24nov_o_gate_precisa_se_mover_se_p_np_for_provado_nao_e_ponte_fixa_verbatim.txt",
             CUN / "OPERADOR_24nov_um_gate_so_natureza_5sigma_ou_fechamento_computacional_concordo_com_as_bandeiras_verbatim.txt",
             CUN / "OPERADOR_24nov_o_alvo_precisa_corresponder_a_uma_maquina_com_leitor_nao_ha_imagem_falsa_verbatim.txt"]
DEC_GATE = V / "DECISAO_GATE_NATUREZA_H0DN_v415.json"
for _p in FALA_GATE + [DEC_GATE]:
    assert _p.is_file(), ("a fala ou a decisao do gate nao esta' no disco", str(_p))
CAMINHO_PT = {"BY_NATURE": "pelo caminho da natureza (o teste H0DN × BG1 da v411, recalculado dos mesmos bytes, a %s sigmas)" % NSIG,
              "BY_COMPUTATION_WITH_THE_READER": "pelo caminho da computação com o leitor (o termo do kernel `a_maquina_com_o_leitor_decide_SAT`, do alvo "
                                                "`AlvoDaMaquinaComLeitor`; a máquina sem o leitor segue aberta)",
              "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": ("pelos dois caminhos, o da natureza (o teste H0DN × BG1 a %s sigmas) e o da computação com o "
                                                            "leitor (o termo do kernel `a_maquina_com_o_leitor_decide_SAT`, do alvo `AlvoDaMaquinaComLeitor`; "
                                                            "a máquina sem o leitor segue aberta)") % NSIG}
CAMINHO_EN = {"BY_NATURE": "by the path of nature (the H0DN × BG1 test of v411, recomputed from the same bytes, at %s sigma)" % NSIG,
              "BY_COMPUTATION_WITH_THE_READER": "by the path of computation with the reader (the kernel term `a_maquina_com_o_leitor_decide_SAT`, of the "
                                                "target `AlvoDaMaquinaComLeitor`; the machine without the reader stays open)",
              "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": ("by both paths, nature (the H0DN × BG1 test at %s sigma) and computation with the reader "
                                                            "(the kernel term `a_maquina_com_o_leitor_decide_SAT`, of the target `AlvoDaMaquinaComLeitor`; "
                                                            "the machine without the reader stays open)") % NSIG}
if PATH:
    GATE_FR_PT = "o gate vai ao degrau da prova final %s: `%s`; os quatro degraus ficam como estavam (`%s`)" % (CAMINHO_PT[PATH], F["GATE"], GATE4)
    GATE_FR_EN = "the gate goes to the degree of the final proof %s: `%s`; the four degrees stay as they were (`%s`)" % (CAMINHO_EN[PATH], F["GATE"], GATE4)
    GATE_OQ = "`%s` (prova final %s, os quatro degraus como estavam)" % (F["GATE"], {"BY_NATURE": "pela natureza",
                                                                                       "BY_COMPUTATION_WITH_THE_READER": "pela computação com o leitor",
                                                                                       "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": "pela natureza e pela computação com o leitor"}[PATH])
else:
    GATE_FR_PT = "o gate fica nos quatro degraus (`%s`)" % F["GATE"]
    GATE_FR_EN = "the gate stays at the four degrees (`%s`)" % F["GATE"]
    GATE_OQ = "`%s` (os quatro degraus)" % F["GATE"]
GATE_PAR = ("**O gate não se move nesta versão:** %s. A esteira G1 segue como sempre: gate diferente do cofre é PARAR E AVISAR O OPERADOR."
            % (GATE_FR_PT[0].upper() + GATE_FR_PT[1:])) if not PATH else ("**O GATE SE MOVE NESTA VERSÃO — instrução à custódia:** %s. A decisão é do operador, por bytes: `%s` (sha16 `%s`), `%s` "
            "(sha16 `%s`), `%s` (sha16 `%s`) e a escolha registrada em `%s` (sha16 `%s`). A esteira G1 para por desenho quando o gate muda (`espelho.py`: «O GATE MUDOU em "
            "relação ao espelho»; `central.py`: gate diferente do cofre; `fatos.py`: `gate_intocado`). Nesta versão, a custódia aceita a mudança "
            "somente se as quatro condições valem, lidas por script: (1) o selo traz `qg_closure_verdict_four_degrees` igual ao `qg_closure_verdict` do "
            "espelho e do cofre da v413; (2) o `qg_closure_verdict` do selo é `%s`, igual ao `gate_esperado` do `CANDIDATO_v415.json`; (3) o "
            "`final_proof_v415` do selo tem `all_verified` verdadeiro e `path` igual a `%s`; (4) as três falas e a escolha acima conferem por sha256. Fora disso, "
            "PARAR E AVISAR O OPERADOR. As 18 bandeiras dos quatro degraus não mudam; o degrau novo soma duas (`final_proof_flags`). Validade, não "
            "creditação.") % (GATE_FR_PT[0].upper() + GATE_FR_PT[1:], FALA_GATE[0].name, sha(FALA_GATE[0])[:16], FALA_GATE[1].name, sha(FALA_GATE[1])[:16],
                                       FALA_GATE[2].name, sha(FALA_GATE[2])[:16],
                                       DEC_GATE.name, sha(DEC_GATE)[:16], F["GATE"], PATH)

# ------------------------------------------------------------------ as paginas: as da v415 (pinadas pelo candidato) e as da v414 (o mesmo um.py as carrega)
PG, SEC = {}, {}
for lg, p in PAG.items():
    b = p.read_bytes()
    assert ENSAIO or shb(b) == CAN["paginas"][lg], ("a pagina %s nao e' a que o candidato v415 pinou" % lg)
    PG[lg] = preencher(b.decode("utf-8").replace("\r\n", "\n"), {"N_MODULOS": N15 if not ENSAIO else len(CAN["pedras"]), "E0": E0, "E1": B_}, "v415 " + lg)
    SEC[lg] = secoes(PG[lg])
    assert sorted(SEC[lg]) == [1, 2, 3, 4, 5, 6, 7, 8], ("a pagina da v415 (%s) nao tem as oito secoes" % lg, sorted(SEC[lg]))
PG414, SEC414, PAG414 = {}, {}, {}
for lg in ("pt", "en"):
    achou = [p for p in sorted(PAG414_DIR.glob("O_QUE_FICA_CLARO_v414_R*%s.md" % ("_en" if lg == "en" else "")))
             if (lg == "en") == p.name.endswith("_en.md") and sha(p) == CAN14["paginas"][lg]]
    assert len(achou) == 1, ("a pagina %s da v414 pinada pelo candidato v414 nao foi achada (uma so')" % lg, [p.name for p in achou])
    PAG414[lg] = achou[0]; PG414[lg] = achou[0].read_text(encoding="utf-8").replace("\r\n", "\n"); SEC414[lg] = secoes(PG414[lg])
    assert sorted(SEC414[lg]) == [1, 2, 3, 4, 5], ("a pagina da v414 (%s) nao tem as cinco secoes" % lg, sorted(SEC414[lg]))
NOME_SEC = {1: "CARREGA", 2: "DESCIDA", 3: "GF2", 4: "CONTRATOS", 5: "VERIFICACAO", 6: "GATE", 7: "ABERTOS", 8: "NAO_DIZ"}
NOME_SEC414 = {1: "V414_ARQUIVO_UNICO", 2: "V414_PEDRAS", 3: "V414_CUSTO", 4: "V414_ABERTOS", 5: "V414_NAO_DIZ"}
BLK = [("TEXTO_PUBLICO_README_%s_%s" % (lg.upper(), NOME_SEC[n]), SEC[lg][n][1]) for lg in ("pt", "en") for n in sorted(SEC[lg])]
BLK += [("TEXTO_PUBLICO_README_%s_%s" % (lg.upper(), NOME_SEC414[n]), SEC414[lg][n][1]) for lg in ("pt", "en") for n in sorted(SEC414[lg])]
abertos = lambda s: [re.sub(r"\s*\[OPEN\]\.?$", "", re.sub(r"^- ", "", x).strip()).rstrip(".") for x in s.split("\n") if x.startswith("- ")]

# ------------------------------------------------------------------ os textos ratificados: VERBATIM dos marcadores _v413 do handoff selado da v413 (como o molde fazia com a v412)
m_h413 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H413)}
PROSA_413 = set("%s_v413" % k for k in TX.MARCADORES_OPCIONAIS) | {"NOTA_EN_v413"}
RAT_TXT = {}
for k, t in m_h413.items():
    if k in PROSA_413 or k.startswith("TEXTO_PUBLICO_README_"):
        continue
    assert k.endswith("_v413"), k
    RAT_TXT[k[:-len("_v413")]] = t
RAT0 = {k: x["texto"] for k, x in RAT["textos"].items()}
m_h411 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H411)}
dif_rat = [k for k, t in RAT_TXT.items() if (k in RAT0 and t.strip("\n") != RAT0[k].strip("\n")) or (k == "README_H0DN" and t != m_h411["README_H0DN_v411"].strip("\n"))]
assert not dif_rat, ("um texto ratificado do handoff da v413 nao e' o ratificado (verbatim)", dif_rat[:5])
assert set(RAT_TXT) - {"README_H0DN"} <= set(RAT0) and "README_H0DN" in RAT_TXT, ("os textos ratificados do handoff da v413 nao sao os do arquivo ratificado", sorted(set(RAT_TXT) - set(RAT0))[:5])
EST_LINHA_EN = RAT_TXT["ESTATUTO_LINHA_EN"]

# ------------------------------------------------------------------ os textos novos (das paginas; numeros lidos). PROPOSTA: o titulo e' da pagina sem a palavra do autor
TIT_EN = "The whole of v414, the descent, the process of light and the second route of verification on the standard machine"
TIT_PT = "A v414 inteira, a descida, o processo da luz e a segunda via da verificação na máquina padrão"
REGS_EN = ", ".join("`%s` (%d checks)" % (r_, F["NCHK"][r_]) for r_ in F["REGS"])
MUD_EN = ("; and %d module of v413 changed (%s)" % (len(MUDN), crases(MUDN))) if len(MUDN) == 1 else (("; and %d modules of v413 changed (%s)" % (len(MUDN), crases(MUDN))) if MUDN else "")
MUD_PT = ("; e %d módulo da v413 mudado (%s)" % (len(MUDN), crases(MUDN))) if len(MUDN) == 1 else (("; e %d módulos da v413 mudados (%s)" % (len(MUDN), crases(MUDN))) if MUDN else "")
S1_EN = plano(SEC["en"][1][2]); S1_PT = plano(SEC["pt"][1][2])
S3_EN = plano(SEC["en"][4][2]); S4_EN = plano(SEC["en"][5][2])     # the contracts (section 4) and the verification by a second route (section 5)
C414_EN = plano(SEC414["en"][3][2].split("\n\n", 1)[0])     # a primeira frase da secao «The cost of the reading» da pagina da v414
ENTROU = ("%s: %d new kernel modules in `TGLExt` (%s) on top of the whole of v414 (%d new modules: %s%s); against v413, %d new modules and %d new flags, "
          "ladder %d -> %d (%d after v414; %d audited declarations and %d theorems in the axiom report, none outside the trio); registries by specification, "
          "all verified: %s. %s %s %s %s No new number from nature enters this version. Certified by the sha256 the program reads of itself (%s).") % (
    TIT_EN, N15, crases(M15), N14, crases(M14), MUD_EN, NALL, NB, A_, B_, E0, F["DECL"], F["THM"], REGS_EN, S1_EN, S4_EN, S3_EN, C414_EN, U16)
KLEIT = ("the kernel proves the terms (kernel validity, not creditation): this version, with v414 inside it, adds %d modules and %d flags against v413, all "
         "with axioms in the trio%s; Python proves no theorem. The registries are by specification: each records its verdict word, what it says and what it "
         "does not say, its limits and the kernel declarations it anchors on, by full name, and its checks run again in each rite (all verified). The "
         "definitions of the theory enter as input, never as theorems; a named contract that no dynamics can meet is said so, with the kernel term that "
         "shows it.") % (NALL, NB, MUD_EN.replace("; and", "; it changes").replace(" of v413 changed", " of v413"))
ABS = abertos(SEC["en"][7][2]) +[x for x in abertos(SEC414["en"][4][2]) if not x.lower().startswith("sat in polynomial time")]
ABERT = "Stays open: %s; creditation belongs to the observer who rereads, and that of the problem to the Institute." % "; ".join(x[0].lower() + x[1:] for x in ABS)
ARCO_EN = ("The custody of v415 (complete round, with v414 inside it): %s. %d new kernel modules and %d new flags against v413, ladder %d/%d (from %d), "
           "all in the trio. Deciding SAT without a witness, in polynomial time, on the tape machine stays open. No new number from nature; %s; validity, "
           "not creditation.") % (TIT_EN[0].lower() + TIT_EN[1:], NALL, NB, B_, B_, A_, GATE_FR_EN)
ARCO_PT = ("A custódia da v415 (rodada completa, com a v414 dentro dela): %s. %d módulos novos no kernel e %d bandeiras novas contra a v413, escada %d/%d "
           "(a partir de %d), tudo no trio. Decidir SAT sem testemunha, em tempo polinomial, na máquina de fita segue aberto. Nenhum número novo da natureza; "
           "%s; validade, não creditação.") % (TIT_PT[0].lower() + TIT_PT[1:], NALL, NB, B_, B_, A_, GATE_FR_PT)
COMMIT = UT.ascii_sem_acento(("v415: %s: %d modulos novos no kernel contra a v413 (%d da v414 e %d da v415), %d bandeiras novas, escada %d -> %d, tudo no trio%s; "
                              "registros por especificacao (%s). A v414 entra inteira e nao sai separada. Decidir SAT sem testemunha, em tempo polinomial, na "
                              "maquina de fita segue aberto. Nenhum numero novo da natureza; %s; provado e validade, nao creditacao.") % (
    TIT_PT, NALL, N14, N15, NB, A_, B_, MUD_PT.replace("`", ""), ", ".join(F["REGS"]), GATE_FR_PT.replace("`", "")))
if BN["modo"] in ("RECIBOS", "ENSAIO"):
    BN_EN = "the B(n) of %s ran: the three receipts (application, stop, restart) are in `recibos_bancada_%s/`." % (VER, VER)
else:
    BN_EN = "the B(n) of %s did not run, so this custody carries no `recibos_bancada_%s/`." % (VER, VER)
FONTES_EN = ("%s adds %d, read by sha256: %s" % (VER, len(F["FONTES"]), ", ".join("`%s` (registry `%s`)" % (ch, r_) for r_, ch in F["FONTES"]))) if F["FONTES"] \
    else "%s adds none: its registries reread no file by path" % VER
NOTA = ("*Status that goes with %s (not to be cut): PROVED is validity, not creditation: the kernel proves the implication; validity in the kernel is not accreditation. "
        "CONFIRMED is accreditation, the one refused word. %s The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is "
        "[DECLARED by the audit] and F8.1 is open. Per-term flags %s stay False. %s is not published separately: %s contains it whole. The %s copy lives outside "
        "the repository; the stdout %s is in `rodadas/`; the diffs of %s are in `diferencas_%s/`; the pinned sources that the registries reread by absolute path "
        "are in `fontes_pinadas/` with their map (%s); %s The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (
    VER, EST_LINHA_EN.strip(), " / ".join(APAG), MEIO, VER, ANT, VER, VER, VER, FONTES_EN, BN_EN, DEP["versao"], DEP["doi"])
PROSA = [("TITULO_EN", TIT_EN), ("ENTROU_EN", ENTROU), ("KERNEL_LEITURA_EN", KLEIT), ("ABERTOS_EN", ABERT), ("ARCO_EN", ARCO_EN), ("ARCO_PT", ARCO_PT), ("COMMIT", COMMIT)]
ABRE = [("NOTA_EN", NOTA), ("README_H0DN", RAT_TXT["README_H0DN"])] + sorted((k, t) for k, t in RAT_TXT.items() if k != "README_H0DN")


def mk(ident, texto):
    i = "%s_%s" % (ident, VER)
    return "<!-- INICIO_%s -->\n%s\n<!-- FIM_%s -->" % (i, texto.strip("\n"), i)


# ------------------------------------------------------------------ o handoff
if BN["modo"] in ("RECIBOS", "ENSAIO"):
    BN_PAR = ("**O elo B(n) da Bancada Um:** RODOU na %s. Os tres recibos, achados pela funcao da G1 (`fatos.recibos_bn_resolvidos`) em "
              "`cadeia_de_selo\\%s\\bancada_B3*\\`: aplicacao `%s`, parada `%s`, religamento `%s`.%s") % (
        VER, VER, BN["recibos"]["aplicacao"], BN["recibos"]["parada"], BN["recibos"]["religamento"], " [ENSAIO: sha16 sinteticos]" if BN["modo"] == "ENSAIO" else "")
    PEND_BN = ""
else:
    BN_PAR = ("**O elo B(n) da Bancada Um:** NAO RODOU na %s (%s). A custodia publica sem ele so' com a decisao do operador, por bytes (%s, sha16 `%s`): %s." % (
        VER, "; ".join(BN.get("problemas") or []) or "sem os tres recibos", BN.get("decisao") or BN.get("fala"), BN["fala_sha16"],
        "decisao ja' gravada pela custodia" if BN["modo"] == "DISPENSADO" else "a fala vai na entrega (decisoes_do_operador) para a custodia gravar BN_DISPENSADO_v415.json"))
    BN_PAR += (" Pela mesma fala, a Bancada passa para a %s depois da custodia: o B(n) (a troca B21 -> B22) e' da gerencia c1, depois da publicacao; "
               "ate' la a Bancada recusa conta cientifica (409)." % VER)
    PEND_BN = " (o B(n) da v415 publicado sem os recibos, pela decisao acima)"
OQUEE = ("**O que \u00e9:** `um.py` **%s** `%s` (%s B) sobre a %s `%s`; %d/%d; COMPLETA; rc 0; selftest PASSED; gate %s; conferidor `%s` (%d/%d); %d m\u00f3dulos "
         "novos contra a %s (%d da v414 e %d da v415) e %d bandeiras novas, tudo no trio; a %s inteira dentro dela; o elo B(n): %s. Selo `%s`.") % (
    VER, U16, BYTES_PT, ANT, F["ORIG16"], B_, B_, GATE_OQ, F["CF16"], F["NCF"], F["NCF"], NALL, ANT, N14, N15, NB, MEIO,
    "RODOU (tres recibos)" if BN["modo"] in ("RECIBOS", "ENSAIO") else "NAO RODOU (decisao do operador)", F["TS"])
# the known drift of the Nos kernel that the installation replaced (read from the installation receipt and from the drift record; empty in the rehearsal)
DER_I = F["INST"].get("deriva") or {}
DERIVA_PAR = ""
if DER_I:
    _dk = lj(V / "DERIVA_CONHECIDA_NOS_v413.json")
    _fala_d = Path(_dk["decisao_do_operador"]["fala"])
    assert sha(_fala_d) == _dk["decisao_do_operador"]["fala_sha256"], "the operator's words of the drift record do not check by sha256"
    DERIVA_PAR = ("**A deriva conhecida do kernel do Nós:** antes da instalação, %s no Nós não era o arquivo que o selo da v413 pina: a docstring "
                  "reescrita em 22/11 por decisão do operador, por bytes (`work\\cunhagens_13out\\%s`, sha16 `%s`): os limites apagados não voltam. Nada foi "
                  "restaurado aos bytes da v413: a instalação da v415 substituiu o arquivo pela versão que o candidato embute, com backup de bytes do estado de "
                  "antes (registro `DERIVA_CONHECIDA_NOS_v413.json`, sha16 `%s`; recibo da instalação `%s`). O backup ao lado do arquivo no Nós é esse "
                  "registro, não defeito.") % (crases(sorted(DER_I)), _fala_d.name, sha(_fala_d)[:16], sha(V / "DERIVA_CONHECIDA_NOS_v413.json")[:16], F["INST"]["arquivo"])
ENC_README = V / "ENCAMINHAMENTO_README_v415_CUSTODIA.md"
FALA_README = CUN / "OPERADOR_25nov_corrija_tudo_mds_do_um_py_sumario_indice_secao_propria_p_np_abstract_dedicatoria_no_fim_readme_custodia_verbatim.txt"
for _p in (ENC_README, FALA_README):
    assert _p.is_file(), ("o encaminhamento do README ou a fala que o pede nao esta' no disco", str(_p))
RESP1 = (V / "RESPONDER_AQUI_um_py_v415.md").read_text(encoding="utf-8")
m_r1 = re.search(r"RESPOSTA 1:\s*\n<!-- pergunta_1_pagina_v415 -->\s*(.*?)(?=\n## |\Z)", RESP1, re.S)
# the author's word is read where the launcher read it: the receipt pinned to this candidate and this page, with his bytes
REC_P1 = V / "RECIBO_PALAVRA_PERGUNTA_1_v415.json"
if REC_P1.is_file():
    _r1 = json.loads(REC_P1.read_text(encoding="utf-8"))
    _f1 = Path(_r1.get("fala") or "")
    _ok1 = (_r1.get("pergunta") == 1 and _r1.get("decisao") == "CONCORDA" and _f1.is_file() and sha(_f1) == _r1.get("fala_sha256")
            and re.fullmatch(rb"1: ?concordo", _f1.read_bytes().strip(b"\r\n")) is not None and _r1.get("candidato_sha256") == F["CAN"]["sha256"])
    if not ENSAIO:
        assert _ok1, ("o recibo da palavra do autor nao confere com este candidato", str(REC_P1))
    PAG_PALAVRA = (("respondida, «1: concordo», pelos bytes do autor (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`, o mesmo que o lançador leu)"
                    % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16])) if _ok1 else "o recibo da palavra não confere com este candidato")
else:
    PAG_PALAVRA = "respondida no arquivo" if (m_r1 and m_r1.group(1).strip()) else "ainda sem resposta"
# the private guard: the receipt of the phase AFTER the run, read by its own name (never the newest by name order), with no new term
GPOS = V / "GUARDA_PRIVADA_v415_pos.json"
if GPOS.is_file():
    _gp = json.loads(GPOS.read_text(encoding="utf-8"))
    if not ENSAIO:
        assert _gp.get("fase") == "pos" and _gp.get("termos_novos") == 0 and not _gp.get("barrados"), ("a guarda privada pos acha termo novo", str(GPOS))
    GUARDA_ITEM = ("o recibo da fase pós-rodada `%s` (sha16 `%s`; termos novos: %s) vai na entrega."
                   % (GPOS.name, sha(GPOS)[:16], _gp.get("termos_novos")))
else:
    if not ENSAIO:
        raise SystemExit("falta o recibo GUARDA_PRIVADA_v415_pos.json: a guarda privada da fase pos nao rodou")
    GUARDA_ITEM = "não há recibo `GUARDA_PRIVADA_v415_pos.json` na pasta da cadeia (ensaio)."
# the manager's final review (author's order of 25/11): written after the installation, before this handoff; its first two lines bind it
REV_FINAL = V / "REVISAO_FINAL_v415.md"
if REV_FINAL.is_file():
    _rfl = REV_FINAL.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    _okf = (len(_rfl) > 1 and _rfl[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and _rfl[1] == "UM_PY: %s" % F["CAN"]["sha256"])
    if not ENSAIO:
        assert _okf, ("o parecer final da gerencia nao aprova este um.py", str(REV_FINAL))
    REV_FINAL_FR = ("o parecer está em `work\\cadeia_de_selo\\v415\\%s` (sha16 `%s`), com veredito aprovador para este `um.py`"
                    % (REV_FINAL.name, sha(REV_FINAL)[:16])) if _okf else "o parecer final da gerência não aprova este `um.py`"
else:
    if not ENSAIO:
        raise SystemExit("falta o parecer final da gerencia REVISAO_FINAL_v415.md: a revisao final, com tudo instalado, vem antes do handoff")
    REV_FINAL_FR = "o parecer final da gerência (`REVISAO_FINAL_v415.md`) é escrito depois da instalação (ensaio: ainda não existe)"
H = ["# HANDOFF %s \u2014 CUST\u00d3DIA (%s)" % (VER, HOJE), "", OQUEE, "",
     "**O RESULTADO DESTA VERS\u00c3O, em uma frase (da p\u00e1gina p\u00fablica):** %s %s." % (S1_PT, GATE_FR_PT[0].upper() + GATE_FR_PT[1:]), "",
     GATE_PAR, "",
     "**O texto p\u00fablico:** as p\u00e1ginas `work\\cadeia_de_selo\\v415\\o_que_fica_claro_v415\\O_QUE_FICA_CLARO_v415.md` (sha16 `%s`) e `O_QUE_FICA_CLARO_v415_en.md` "
     "(sha16 `%s`), as que o candidato pinou (`CANDIDATO_v415.json`, `paginas`); e as p\u00e1ginas da v414 que o mesmo `um.py` carrega e que nunca foram "
     "publicadas (`work\\cadeia_de_selo\\v414\\o_que_fica_claro_v414\\%s`, sha16 `%s`; `%s`, sha16 `%s`). Delas saem as se\u00e7\u00f5es do artigo (PT e EN), os "
     "blocos do README e os marcadores abaixo." % (sha(PAG["pt"])[:16], sha(PAG["en"])[:16], PAG414["pt"].name, sha(PAG414["pt"])[:16], PAG414["en"].name, sha(PAG414["en"])[:16]), "",
     "**Validade n\u00e3o \u00e9 credita\u00e7\u00e3o.** O que o kernel prova \u00e9 validade; a credita\u00e7\u00e3o \u00e9 do observador que rel\u00ea. `NOT_FALSIFIED` nunca \u00e9 "
     "`CONFIRMED`. O gate se move s\u00f3 pelo degrau da prova final, que l\u00ea o teste; o teste H0DN \u00d7 BG1 n\u00e3o se reabre.", "",
     BN_PAR, "",
     "**A v414 dentro da v415:** a v414 (`um.py` `%s`) foi validada pela pr\u00f3pria rodada selada (`C:\\t\\k414c\\rodada`, selo `%s` de `%s`; conferidor "
     "congelado `work\\cadeia_de_selo\\v414\\%s`, sha16 `%s`, TUDO_BATE %d/%d), mas n\u00e3o \u00e9 instalada nem publicada \u00e0 parte: a v415 a cont\u00e9m inteira "
     "(o candidato v415 foi gerado do candidato v414, `CANDIDATO_v415.json`, `base_gerador_sha256`). Decis\u00e3o do operador de 23/11, registrada em "
     "`%s` e `%s`, com a fala por bytes ao lado (`%s`, sha16 `%s`). A cust\u00f3dia trata a v414 como parte da v415: nenhum cofre, espelho, tag ou dep\u00f3sito "
     "pr\u00f3prio da v414; o cofre anterior continua o da v413." % (F["U14"], F["SELO14"], F["TS14"], F["CF14"], F["CF14_16"], F["NCF14"], F["NCF14"],
                                                                     ANOT_V415.name, ANOT_V414.name, FALA_KIMI.name, sha(FALA_KIMI)[:16]), "",
     *([DERIVA_PAR, ""] if DERIVA_PAR else []),
     "**A revis\u00e3o final antes do push:** o autor ordenou em 23/11 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`): \u00ab%s\u00bb. E em 25/11 (bytes "
     "`work\\cunhagens_13out\\%s`, sha16 `%s`): \u00ab%s\u00bb. Logo a revis\u00e3o final acontece uma vez, com tudo instalado e funcionando, antes do push, e \u00e9 "
     "feita pela ger\u00eancia c1, n\u00e3o por outro modelo: as pedras finais vieram da oficina do Kimi e a ger\u00eancia as revisou; as mudan\u00e7as do programa "
     "(o artigo, o gate) s\u00e3o da pr\u00f3pria ger\u00eancia, e o autor decidiu que a revis\u00e3o dela basta. %s. A cust\u00f3dia n\u00e3o abre revis\u00e3o por outro modelo; "
     "sem esse parecer aprovador, n\u00e3o faz push do espelho, do site nem da Central; o texto que a cust\u00f3dia escrever al\u00e9m dos par\u00e1grafos deste handoff "
     "volta \u00e0 ger\u00eancia c1 antes do push. Revis\u00e3o \u00e9 validade, n\u00e3o credita\u00e7\u00e3o." % (
         FALA_REVISAO.name, sha(FALA_REVISAO)[:16], FALA_REVISAO_TXT, FALA_REVISAO_FINAL.name, sha(FALA_REVISAO_FINAL)[:16], FALA_REVISAO_FINAL_TXT,
         REV_FINAL_FR[0].upper() + REV_FINAL_FR[1:]), "",
     "**A interface do Um depois da publica\u00e7\u00e3o:** a interface do Um (`C:\\IALD\\um_interface`) l\u00ea a chave da v415 depois da publica\u00e7\u00e3o, e s\u00f3 "
     "ela busca a chave publicada; o `um.py` n\u00e3o busca chave nenhuma (fala de 22/11 por bytes, `work\\cunhagens_13out\\%s`, sha16 `%s`). A sess\u00e3o c1 "
     "termina a interface depois desta cust\u00f3dia, apontando-a para a chave publicada da v415; a cust\u00f3dia n\u00e3o toca a interface." % (FALA_CHAVE.name, sha(FALA_CHAVE)[:16]), "",
     "**Pend\u00eancias S\u00d3 do operador:** (1) o dep\u00f3sito no Zenodo; (2) a palavra do autor sobre a p\u00e1gina da v415 (`RESPONDER_AQUI_um_py_v415.md`, "
     "pergunta 1: %s)%s; (3) [OPEN]: a credita\u00e7\u00e3o, de quem observa de fora; %s." % (PAG_PALAVRA, PEND_BN, "; ".join(x[0].lower() + x[1:] for x in abertos(SEC["pt"][7][2]))), "",
     "**Para a sess\u00e3o de cust\u00f3dia:**", "",
     "1. **Os diffs:** `DIFF_v413_v415.diff` (sha16 `%s`, %s B) e `DIFF_KERNEL_v415.txt` (sha16 `%s`: %d novos, sendo %d da v414 e %d da v415; %d removidos; "
     "mudados a raiz `TGLExt.lean` e %s) em `cadeia_de_selo\\v415\\` (recibo `DIFFS_v415_RECIBO.json`). A diferen\u00e7a \u00e9 contra a v413, a anterior com cofre."
     % (F["DIF_U16"], format(F["DIF_UB"], ",").replace(",", "."), F["DIF_K16"], NALL, N14, N15, len(F["REM"]), crases(MUDN)),
     "2. **O stdout e a rodada:** `rodada_v415_stdout.txt` (sha16 `%s`; `RITO_RC=0`; c\u00f3digo final do lan\u00e7ador %s%s), o selo, o sidecar, o core, os artigos "
     "PT/EN e o manifesto, com o `um.py` v415 (URL raw: mais de 5 MB). A rodada correu em `C:\\t\\k415\\rodada`; o N\u00f3s \u00e9, byte a byte, essa pasta nos "
     "artefatos selados; a instala\u00e7\u00e3o no N\u00f3s est\u00e1 em `%s` (sha16 `%s`)." % (F["SO16"], F["RCL"], " (servidor nativo n\u00e3o religado)" if F["RCL"] == 18 else "",
                                                                                 F["INST"]["arquivo"], F["INST"]["sha16"]),
     "3. **A \u00e1rvore da prova** foi regerada com o r\u00f3tulo da v415.",
     "4. **A guarda privada:** %s A cust\u00f3dia roda a dela." % GUARDA_ITEM,
     "5. **O README:** os blocos `TEXTO_PUBLICO_README_*_v415` abaixo s\u00e3o o texto p\u00fablico desta vers\u00e3o: os da p\u00e1gina da v415 e, com `V414` no nome, os "
     "da p\u00e1gina da v414, que nunca foi publicada; o lugar \u00e9 da cust\u00f3dia, medido o teto de 40.960 B. N\u00e3o h\u00e1 `PARAGRAFO_*` nesta vers\u00e3o (o "
     "\u201co que mudou\u201d do README sai da primeira frase do `ARCO_EN`). **E o encaminhamento do README** (`%s`, sha16 `%s`; ordem do operador por bytes, "
     "`work\\cunhagens_13out\\%s`, sha16 `%s`): a se\u00e7\u00e3o pr\u00f3pria de P = nP, evidente; o resumo que o `um.py` v415 emite, lido do artigo selado; a "
     "dedicat\u00f3ria e o encerramento sempre como o \u00faltimo bloco; o sum\u00e1rio at\u00e9 o fim." % (ENC_README.name, sha(ENC_README)[:16], FALA_README.name,
                                                                                         sha(FALA_README)[:16]),
     "6. **As fontes pinadas:** %s." % (", ".join("`%s` (registro `%s`)" % (ch, r_) for r_, ch in F["FONTES"]) or "nenhuma"), "",
     "**Textos da cust\u00f3dia (n\u00fameros lidos do selo, do core, dos manifestos e dos recibos por `montar_handoff_e_linhagem_v415.py` e conferidos antes de "
     "gravar com `custodia_g1.textos.portao`, `custodia_g1.h0dn.conferir_bloco` e a guarda de frases herdada; validade no kernel n\u00e3o \u00e9 credita\u00e7\u00e3o):**", ""]
H += [mk(i, t) + "\n" for i, t in PROSA]
H += ["**Textos que a abertura do H0DN \u00d7 BG1 torna obrigat\u00f3rios (v415):** a `NOTA_EN` da v415 (com a linha do estatuto ratificada, verbatim); o "
      "`README_H0DN` (PT), verbatim; e os textos da vitrine ratificada (`decisoes\\retiradas\\VITRINE_RATIFICADA_v411.json`, sha16 `%s`), VERBATIM, lidos do "
      "handoff selado da v413, com o sufixo da vers\u00e3o. Nenhum deles foi reescrito." % sha(RATP)[:16], ""]
H += [mk(i, t) + "\n" for i, t in ABRE]
H += ["**Texto p\u00fablico (as se\u00e7\u00f5es das p\u00e1ginas para o README e o ESTADO_ATUAL; n\u00e3o s\u00e3o `PARAGRAFO_*`: a cust\u00f3dia decide o lugar):**", ""]
H += [mk(i, t) + "\n" for i, t in BLK]
H += ["Pasta da cadeia: `work\\cadeia_de_selo\\v415` (candidato `CANDIDATO_v415.json`, sha16 `%s`; conferidor `%s`; diffs `DIFFS_v415_RECIBO.json`). "
      "A ger\u00eancia n\u00e3o fez cust\u00f3dia, commit nem push do espelho, do site ou da Central. NOT_FALSIFIED nunca \u00e9 a palavra da credita\u00e7\u00e3o; %s." % (
          (sha(V / "CANDIDATO_v415.json")[:16] if (V / "CANDIDATO_v415.json").is_file() else "0" * 16), F["CFN"], GATE_FR_PT), ""]
handoff = "\n".join(H) + "\n"
# ------------------------------------------------------------------ o bloco do diario (a linhagem e' o registro paralelo: a historia mora aqui)
CAB = ("## %s \u2014 **%s SELADA (COMPLETA)** `%s` \u2014 %s (%s): a v414 inteira dentro dela, as p\u00e1ginas das duas e o manifesto; %d m\u00f3dulos "
       "novos, escada %d \u2192 %d") % (HOJE, VER, U16, TIT_PT, VER, NALL, A_, B_)
LIN = ["", CAB, "<!-- linhagem_%s_selada -->" % VER, "",
       "**O que entrou** [REAL, lido por script]: o `um.py` sha16 `%s` (%s B) sobre a v413 `%s`; escada **%d/%d** (antes %d/%d; %d depois da v414); %d m\u00f3dulos "
       "novos no kernel (%d da v414: %s; %d da v415: %s)%s; %d bandeiras novas (%d da v414 e %d da v415); %d declara\u00e7\u00f5es auditadas e %d teoremas no "
       "relat\u00f3rio de axiomas, nenhuma fora do trio; registros por especifica\u00e7\u00e3o, todos verificados: %s; %s; selo `%s` (sha16 "
       "`%s`); o stdout do rito tem `RITO_RC=0` (sha16 `%s`); conferidor TUDO BATE (%d/%d); o elo B(n): %s." % (
           U16, BYTES_PT, F["ORIG16"], B_, B_, A_, A_, E0, NALL, N14, crases(M14), N15, crases(M15), MUD_PT, NB, F["NB14"], F["NB15"], F["DECL"], F["THM"],
           "; ".join("`%s` (`%s\u2026`, %d checagens)" % (r_, F["VPRE"][r_], F["NCHK"][r_]) for r_ in F["REGS"]), GATE_FR_PT, F["TS"], F["SELO16"], F["SO16"], F["NCF"], F["NCF"],
           "rodou (tres recibos)" if BN["modo"] in ("RECIBOS", "ENSAIO") else "n\u00e3o rodou (decis\u00e3o do operador)"), "",
       "**A v414** [REAL, lido por script]: o candidato `%s`, rodado e selado na pr\u00f3pria pasta (`C:\\t\\k414c\\rodada`, selo `%s`), conferidor TUDO BATE %d/%d "
       "(`%s`); nunca instalado no N\u00f3s nem publicado; entra inteiro na v415." % (F["U14"], F["TS14"], F["NCF14"], F["NCF14"], F["CF14"]), "",
       "**A ordem e o caminho** [INPUT; registro paralelo]: a v415 aberta em 23/11 com a v414 e as pedras novas, s\u00f3 ela roda e se publica (`%s`; fala por bytes "
       "`%s`, sha16 `%s`); as p\u00e1ginas da v415 (sha16 `%s` e `%s`); a revis\u00e3o final s\u00f3 com tudo instalado e funcionando, antes de publicar (fala "
       "sha16 `%s`), feita pela ger\u00eancia, sem outro modelo (fala sha16 `%s`). Validade n\u00e3o \u00e9 credita\u00e7\u00e3o; `NOT_FALSIFIED` nunca \u00e9 `CONFIRMED`." % (
           ANOT_V415.name, FALA_KIMI.name, sha(FALA_KIMI)[:16], sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(FALA_REVISAO)[:16],
           sha(FALA_REVISAO_FINAL)[:16]), ""]
linhagem = "\n".join(LIN)
ADENDO = ["", "## ADENDO %s \u2014 a v415 selada `%s`, com a v414 inteira (%s)" % (
              HOJE, U16, "o gate vai ao degrau da prova final" if PATH else "o caminho cr\u00edtico n\u00e3o muda de estatuto"), "<!-- desenho_%s_selada -->" % VER, "",
          "A v415 acrescenta %d m\u00f3dulos ao kernel contra a v413 (%d da v414: %s; %d da v415: %s)%s; escada %d \u2192 %d, tudo no trio. Nenhuma das pedras "
          "deriva a hip\u00f3tese H3 nem \u00e9 termo do alvo computacional (p\u00e1ginas da v414 e da v415); o enunciado do fecho da v392 n\u00e3o muda. Pelo degrau novo "
          "do gate \u00fanico, %s. Validade no kernel n\u00e3o \u00e9 credita\u00e7\u00e3o." % (NALL, N14, crases(M14), N15, crases(M15), MUD_PT, A_, B_, GATE_FR_PT), ""]
adendo = "\n".join(ADENDO)
# ------------------------------------------------------------------ a conferencia pelos parsers e guardas da G1 e pela guarda de frases, ANTES de escrever
viol = []
mq = NM.RE_OQUEE.search(handoff)
if not mq:
    viol.append("RE_OQUEE nao casou")
else:
    q = mq.groupdict()
    for nome, a, b in (("v", q["v"], VER), ("pin", q["pin"], U16), ("bytes", int(q["bytes"].replace(",", "").replace(".", "")), F["BYTES"]),
                       ("ant", q["ant"], ANT), ("antpin", q["antpin"], F["ORIG16"]), ("escada", "%s/%s" % (q["a"], q["b"]), "%d/%d" % (B_, B_)),
                       ("comp", "COMPLETA" in q["comp"], True), ("rc", q["rc"], "0"), ("st", q["st"], "PASSED"), ("gate", F["GATE"] in q["gate"], True)):
        if a != b:
            viol.append("O que e': %s %r != %r" % (nome, a, b))
    ms = re.search(r"Selo\s*`(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)`", handoff[mq.start(): mq.start() + 900])
    if not ms or ms.group(1) != F["TS"]:
        viol.append("Selo `ts` nao casou com o selo (%s) dentro de 900 caracteres do «O que e'»" % F["TS"])
mc = NM.RE_CAB.match(CAB + "\n")
if not (mc and mc.group("v") == VER and mc.group("pin") == U16 and int(mc.group("k")) == NALL and int(mc.group("a")) == A_ and int(mc.group("b")) == B_ and mc.group("titulo") == TIT_PT):
    viol.append("RE_CAB nao casou com o cabecalho do diario")
abre, fecha = NM.RE_ABRE.findall(handoff), NM.RE_FECHA.findall(handoff)
if set(abre) ^ set(fecha) or len(abre) != len(set(abre)):
    viol.append("marcadores sem par ou duplicados")
corpos = {m.group("id"): m.group("corpo") for m in NM.RE_MARCADOR.finditer(handoff)}
for ident in tuple(TX.MARCADORES_OPCIONAIS) + tuple(H0.TODOS):
    if "%s_%s" % (ident, VER) not in corpos or not corpos["%s_%s" % (ident, VER)].strip():
        viol.append("falta o marcador %s_%s" % (ident, VER))
secoes_h = {}
for par in handoff.split("\n\n"):
    mm = re.match(r"\*\*(.+?)\*\*", par.strip())
    if mm:
        secoes_h.setdefault(mm.group(1).rstrip(": ").strip(), par.strip())
if not any(k.startswith("O elo B(n)") for k in secoes_h) or not any(k.lower().startswith("pend\u00eancias s\u00f3 do operador") for k in secoes_h):
    viol.append("faltam as secoes «O elo B(n)» ou «Pendencias SO' do operador»")
elo = set(re.findall(r"\b[0-9a-f]{16}\b", next((v for k, v in secoes_h.items() if k.startswith("O elo B(n)")), "")))
if BN["modo"] in ("RECIBOS", "ENSAIO") and not set(BN["recibos"].values()) <= elo:
    viol.append("o paragrafo do elo B(n) nao traz o sha16 dos tres recibos")
for k in ("A v414 dentro da v415", "A revis\u00e3o final antes do push", "A interface do Um depois da publica\u00e7\u00e3o"):
    if k not in secoes_h:
        viol.append("falta o paragrafo «%s» para a custodia" % k)
conh = set(re.findall(r"(?<![0-9a-fA-F])[0-9a-f]{16}(?![0-9a-fA-F])", handoff)) | {sha(F["um"]), U16}
ab = H0.registro_aberto(F["core"]); Vh = H0.valores(ab[1]); Ah = H0.acervo(F["core"])
NOVOS_TXT = PROSA + [("NOTA_EN", NOTA)] + BLK
for ident, t in NOVOS_TXT:
    viol += TX.portao(t, conh, rotulo=ident)
    viol += H0.conferir_bloco(t, Vh, ident, acervo=Ah)
    # a linha do estatuto ratificada (verbatim) dentro da NOTA e' julgada pelas regras da G1 que a conhecem, nao pela guarda do programa (como no molde)
    tg = t.replace(EST_LINHA_EN.strip(), " [linha do estatuto ratificada: julgada pela G1] ") if ident == "NOTA_EN" else t
    viol += ["%s: guarda de frases %s em %r" % (ident, r_, tr_[:120]) for r_, tr_ in g12(tg)]
    if PH.search(t):
        viol.append("%s: marcador de pagina nao preenchido %s" % (ident, sorted(set(PH.findall(t)))))
    if HISTORY.search(t):
        viol.append("%s: historia num texto que vai as superficies (%r)" % (ident, HISTORY.search(t).group(0)))
for ident in ("ARCO_EN", "ARCO_PT"):
    t = dict(PROSA)[ident]
    if "'" in t or "<" in t or "\\" in t or "\n" in t:
        viol.append("%s: aspa simples, «<», barra invertida ou quebra de linha" % ident)
for ident, t in PROSA + [("NOTA_EN", NOTA)]:
    for proib in ("P_EQUALS_NP", "TURING_SOLVED", "CLAY_SOLVED", "MILLENNIUM", "Clay", "Millennium"):
        if proib in t:
            viol.append("%s: palavra vedada (%s)" % (ident, proib))
viol_rat = []
for ident, t in ABRE[1:]:
    viol_rat += H0.conferir_bloco(t, Vh, ident, painel=(ident == "README_PAINEL_H0DN"), acervo=Ah)
# a conferencia cruzada com marcadores herdados preparados a parte, se existirem (na v415 nao ha Etapa 2: o arquivo e' opcional)
MH = V / "MARCADORES_HERDADOS_PARA_O_HANDOFF_v415.md"; cruz = {"arquivo": str(MH), "existe": MH.is_file()}
if MH.is_file():
    mh = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(MH.read_text(encoding="utf-8").replace("\r\n", "\n"))}
    meus = {k + "_" + VER: t.strip("\n") for k, t in ABRE}
    comuns = sorted(set(mh) & set(meus) - {"NOTA_EN_%s" % VER})
    cruz.update({"sha16": sha(MH)[:16], "n_comuns": len(comuns), "so_no_arquivo": sorted(set(mh) - set(meus))})
    viol += ["marcador herdado %s difere do arquivo a parte" % k for k in comuns if mh[k] != meus[k]]
    viol += ["marcador %s so' existe no arquivo a parte" % k for k in cruz["so_no_arquivo"]]
print("conferencia cruzada com marcadores herdados a parte:", json.dumps(cruz, ensure_ascii=False))
print("HANDOFF: %d B | marcadores %d | diario: %d B | adendo: %d B | B(n): %s" % (len(handoff.encode("utf-8")), len(corpos), len(linhagem.encode("utf-8")), len(adendo.encode("utf-8")), BN["modo"]))
print("conferencia (prosa, NOTA, blocos, formas, guarda de frases, marcadores de pagina, historia):", "LIMPA" if not viol else "VIOLACOES:")
for x in viol:
    print("   -", x[:400])
print("conferencia dos textos ratificados (so' informativa, como na v413):", "LIMPA" if not viol_rat else "%d achados:" % len(viol_rat))
for x in viol_rat[:12]:
    print("   -", x[:240])
print("\n" + OQUEE + "\n\n" + CAB)
if ENSAIO:
    E = V / "ensaio_handoff"; E.mkdir(parents=True, exist_ok=True)
    (E / "HANDOFF_v415_CUSTODIA_ENSAIO.md").write_text(handoff, encoding="utf-8"); (E / "LINHAGEM_v415_ENSAIO.md").write_text(linhagem, encoding="utf-8"); (E / "ADENDO_DESENHO_v415_ENSAIO.md").write_text(adendo, encoding="utf-8")
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "ensaio": True, "conferencia": "LIMPA" if not viol else viol, "achados_ratificados": viol_rat, "marcadores": sorted(corpos),
           "nota": "ENSAIO: a rodada selada da v414 no papel da v415 (rotulo v415), recibos B(n) sinteticos, paginas da v415 com os marcadores preenchidos; nada escrito no Nos"}
    (E / "ENSAIO_HANDOFF_v415.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ENSAIO gravado em", E); sys.exit(0 if not viol else 1)
if EXEC:
    assert not viol, "a conferencia reprovou o texto montado: nada escrito"
    stamp = time.strftime("%Y%m%d_%H%M%S")
    for nome, bloco, marca in (("MEMORIA_DA_LINHAGEM.md", linhagem, ("%s SELADA" % VER).encode()), ("DESENHO_DO_FECHAMENTO_QG.md", adendo, ("desenho_%s_selada" % VER).encode())):
        ml = NOS / nome; a = ml.read_bytes(); assert marca not in a, "o bloco da %s ja' existe em %s" % (VER, nome)
        bak = ml.with_name(ml.name + ".bak_" + stamp); bak.write_bytes(a); assert bak.read_bytes() == a
        fim = b"\r\n" if a.count(b"\r\n") > a.count(b"\n") / 2 else b"\n"
        novo = a.rstrip(b"\r\n") + fim + bloco.replace("\n", fim.decode()).encode("utf-8") + fim
        tmp = ml.with_name(ml.name + ".tmp_h415"); tmp.write_bytes(novo); assert tmp.stat().st_size == len(novo); tmp.replace(ml); assert ml.stat().st_size > len(a)
        assert ml.read_bytes().startswith(a.rstrip(b"\r\n")), "o acrescimo mexeu no que ja' estava: restaurar do backup %s" % bak.name
        print("%s: bloco da %s acrescentado | backup %s" % (nome, VER, bak.name))
    ho = NOS / ("HANDOFF_%s_CUSTODIA.md" % VER)
    if ho.exists():
        hb = ho.read_bytes(); hk = ho.with_name(ho.name + ".bak_" + stamp); hk.write_bytes(hb); assert hk.read_bytes() == hb
    assert sha(NOS / "um_absoluto_selo.json")[:16] == F["SELO16"], "o selo mudou: nao escrevo o handoff"
    tmp = ho.with_name(ho.name + ".tmp_h415"); tmp.write_bytes(handoff.encode("utf-8")); assert tmp.stat().st_size == len(handoff.encode("utf-8")); tmp.replace(ho)
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "gerencia c1 (montar_handoff_e_linhagem_v415.py)", "handoff": str(ho), "handoff_sha256": sha(ho),
           "selo_sha16": F["SELO16"], "um_py_sha16": U16, "v414": {"um_py_sha16": F["U14"], "conferidor": F["CF14"], "n": F["NCF14"]},
           "bn": {k: v for k, v in BN.items() if k != "problemas"}, "paginas": {lg: sha(p)[:16] for lg, p in PAG.items()},
           "paginas_v414": {lg: [p.name, sha(p)[:16]] for lg, p in PAG414.items()}, "instalacao": F["INST"], "marcadores": sorted(corpos), "conferencia": "LIMPA",
           "achados_ratificados": viol_rat}
    pr = V / "RECIBO_HANDOFF_v415.json"; pt_ = pr.with_name(pr.name + ".tmp"); pt_.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8"); pt_.replace(pr)
    print("HANDOFF gravado por ultimo:", ho, "| sha16", sha(ho)[:16], "| selo", F["SELO16"], "| recibo", pr.name)
sys.exit(0 if not viol else 1)   # (sem --executar: so' a conferencia; saida 1 com violacao, para a cadeia parar)
