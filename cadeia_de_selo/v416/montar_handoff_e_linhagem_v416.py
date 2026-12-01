# -*- coding: utf-8 -*-
"""montar_handoff_e_linhagem_v416.py -- o COMPOSITOR do handoff da v416 (molde: v415\\montar_handoff_e_linhagem_v415.py, sem a versao que vivia dentro dela).
ATO DA GERENCIA, DEPOIS da rodada (C:\\t\\k416\\rodada), do conferidor que BATEU (CONFERENCIA_POS_RODADA_v416_*.json, TUDO_BATE), da INSTALACAO no Nos, dos diffs
(DIFFS_v416_RECIBO.json), da guarda privada da fase pos, da arvore regerada e do parecer final da gerencia: monta (1) o bloco «v416 SELADA» do
MEMORIA_DA_LINHAGEM.md do Nos (acrescimo ao fim, com backup de bytes), (2) o ADENDO datado do DESENHO_DO_FECHAMENTO_QG.md (idem) e (3) o
HANDOFF_v416_CUSTODIA.md (por ultimo: e' o gatilho da custodia; o selo nao muda depois dele), no MOLDE QUE A G1 LE (custodia_g1.nos: RE_CAB, RE_OQUEE,
marcadores pareados, as secoes «O elo B(n)» e «Pendencias SO' do operador»).
O QUE MUDA DO MOLDE: a v416 e' um passo so' sobre a v415 (a anterior, com cofre): os modulos novos sao o manifesto do Nos menos o do cofre da v415; o gate
NAO se move (e' o da v415, lido de novo na rodada, e a conferencia exige que seja o do cofre); a pagina tem treze secoes; os textos ratificados vem
VERBATIM dos marcadores _v415 do HANDOFF_v415_CUSTODIA.md; a lingua do leitor e' a desta versao (a maquina de fita que recebe so' a formula); o elo
B(n) e o app ficam com o executor, pela palavra do autor por bytes (--bn-dispensado <fala>).
ANTES DE ESCREVER confere o texto montado com os parsers e as guardas da propria G1 (nos.RE_OQUEE/RE_CAB/RE_MARCADOR, textos.portao,
h0dn.conferir_bloco com o registro aberto e o acervo do core) e com a guarda de frases herdada (a do um.py da v415 selada, o do cofre). Recusa se o
conferidor nao bateu, se o selo do Nos nao for v416, se o um.py nao for o candidato, se o Nos nao for byte a byte a rodada, se o gate nao for o do
cofre, ou se qualquer conferencia reprovar. Nada de commit nem push.
Uso: montar_handoff_e_linhagem_v416.py [--executar] [--instalacao <recibo da instalacao no Nos>] [--bn-dispensado <fala.txt>]
     montar_handoff_e_linhagem_v416.py --ensaio   (ENSAIO: a rodada CURTA da v416, com o selo retido, faz o papel da rodada selada; so' compoe e
                                                 confere; grava a composicao em v416\\ensaio_handoff\\, nunca no Nos)"""
import datetime, glob, hashlib, json, os, re, sys, time
from pathlib import Path
if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O (as guardas sao assert)")
sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes"); sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import nos as NM, h0dn as H0, textos as TX, fatos as FG, util as UT  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
V = Path(__file__).resolve().parent
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"); RUN = Path(r"C:\t\k416\rodada"); CURTA = Path(r"C:\t\k416\curta")
CUN = CEN / "work" / "cunhagens_13out"
EXEC = "--executar" in sys.argv; ENSAIO = "--ensaio" in sys.argv; assert not (EXEC and ENSAIO), "--executar e --ensaio sao exclusivos"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
shb = lambda b: hashlib.sha256(b).hexdigest()
lj = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
arg = lambda k: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv and sys.argv.index(k) + 1 < len(sys.argv) else None)
VER, ANT = "v416", "v415"
PAG = {"pt": V / "o_que_fica_claro_v416" / "O_QUE_FICA_CLARO_v416.md", "en": V / "o_que_fica_claro_v416" / "O_QUE_FICA_CLARO_v416_en.md"}
PNP = {"pt": V / "o_que_fica_claro_v416" / "P_IGUAL_NP_v416.md", "en": V / "o_que_fica_claro_v416" / "P_IGUAL_NP_v416_en.md"}
COFRE415 = Caminhos({}).cofre(ANT)
H415 = (NOS / "HANDOFF_v415_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
H411 = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
RATP = CEN / "work" / "custodia_G1" / "decisoes" / "retiradas" / "VITRINE_RATIFICADA_v411.json"; RAT = lj(RATP)
# as falas do autor por bytes (nunca parafraseadas como fala): o sha16 e' lido aqui
FALA_REVISAO = CUN / "OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt"
FALA_REVISAO_FINAL = CUN / "OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt"
FALA_CHAVE = CUN / "OPERADOR_22nov_o_um_py_nao_busca_hash_publica_quem_busca_a_chave_e_a_interface_consertar_tudo_v414_completa_verbatim.txt"
FALA_ORDEM = CUN / "OPERADOR_30nov_vamos_comecar_a_montar_a_v416_a_outra_face_polinomial_no_tm2_verbatim.txt"
FALA_LEITOR = CUN / "OPERADOR_30nov_o_teorema_do_leitor_nao_existe_maquina_sem_leitor_nao_existe_objeto_sem_observador_incorporar_tudo_o_que_apresentei_ao_kimi_verbatim.txt"
FALA_FECHAR = CUN / "OPERADOR_30nov_pode_fechar_ratifico_o_nome_rodada_completa_ou_simples_reaproveitando_a_v415_verbatim.txt"
FALA_CODEX = CUN / "OPERADOR_30nov_vou_dormir_ao_acabar_de_rodar_emita_o_handoff_de_custodia_e_ative_a_sessao_irma_app_e_bancada_com_o_codex_verbatim.txt"
FRASES = V / "FRASES_NOVAS_DA_LINGUA_DO_LEITOR_v416.md"
for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_ORDEM, FALA_LEITOR, FALA_FECHAR, FALA_CODEX, FRASES, PNP["pt"], PNP["en"]):
    assert _p.is_file(), ("falta a fonte por bytes", str(_p))
FALA_REVISAO_TXT = FALA_REVISAO.read_bytes().decode("utf-8").strip()
FALA_REVISAO_FINAL_TXT = FALA_REVISAO_FINAL.read_bytes().decode("utf-8").strip()
# a regra HISTORY do gerador (nada de historia nos textos que vao as superficies)
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)
PH = re.compile(r"\{[A-Z][A-Z0-9_:a-z]*\}")


# ------------------------------------------------------------------ a guarda de frases herdada (por trecho do um.py da v415 selada, o do cofre)
def carregar_guarda(base_sha256):
    um415 = COFRE415 / "um.py"
    assert sha(um415) == base_sha256, "o um.py do cofre da v415 nao e' a base pinada pelo candidato"
    pin = (lj(COFRE415 / "CUSTODY_MANIFEST.json").get("um_py_pin") or "")
    assert pin[:16] == base_sha256[:16], "o CUSTODY_MANIFEST do cofre da v415 nao pina a base"
    src = um415.read_bytes().decode("utf-8")
    NS = {"__name__": "guarda_v415"}

    def trecho(nome):
        for pre in ("\ndef %s(" % nome, "\n%s = " % nome, "\n%s=" % nome):
            i = src.find(pre)
            if i >= 0:
                i += 1; m = re.compile(r"\n(?=[^\s#])").search(src, i + 1)
                return src[i: m.start() + 1 if m else len(src)]
        raise KeyError(nome)
    for n in ("_v392_guarda_texto", "_v412_guarda_frases"):
        exec(compile(trecho(n), "um.py v415 (%s)" % n, "exec"), NS)
    for _ in range(400):
        try:
            NS["_v412_guarda_frases"]("aquecimento: P = nP nas classes do seu dicionario; na maquina de fita nao esta demonstrado. Navier-Stokes condicional.")
            NS["_v392_guarda_texto"]("aquecimento")
            break
        except NameError as e:
            m = re.search(r"name '([A-Za-z_][A-Za-z0-9_]*)' is not defined", str(e)); assert m, e
            exec(compile(trecho(m.group(1)), "um.py v415 (%s)" % m.group(1), "exec"), NS)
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


# ------------------------------------------------------------------ os fatos (lidos)
def fatos():
    F = {"ensaio": ENSAIO}
    CAN = lj(V / "CANDIDATO_v416.json")
    assert CAN.get("base_versao") == ANT, "o candidato v416 nao foi feito sobre a v415"
    pm415 = lj(COFRE415 / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
    core415 = lj(COFRE415 / "um_absoluto.json")["core"]
    selo415 = lj(COFRE415 / "um_absoluto_selo.json")
    assert selo415.get("um_version") == ANT and selo415["sha256"]["um.py"] == CAN["base_sha256"] == sha(COFRE415 / "um.py"), "o cofre da v415 nao e' a base do candidato"
    if ENSAIO:
        # a rodada CURTA faz o papel da rodada selada: o selo e' o retido, o autoteste foi pulado, e o conferidor e' o da curta
        rr_c = sorted((p for p in V.glob("RODADA_CURTA_v416_*.json") if re.search(r"_[0-9a-f]{32}\.json$", p.name) and lj(p).get("candidato_sha256") == CAN["sha256"]),
                      key=lambda p: p.stat().st_mtime)
        assert rr_c, "nao ha rodada curta deste candidato para o ensaio"
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_RODADA_CURTA_v416_*.json")
        assert CFP, "o conferidor da rodada curta nao bateu"
        selo = lj(CURTA / "um_absoluto_selo.provisorio.json"); um = CURTA / "um.py"; core = lj(CURTA / "um_absoluto.json")["core"]
        assert sha(um) == CAN["sha256"], "o um.py da rodada curta nao e' o candidato"
        pm = lj(CURTA / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]; SO = (CURTA / "rodada_v416_stdout.txt").read_bytes()
        RR = {"rc_final_do_lancador": 0, "servidor_religado": True}; DIFR = None; SEL16 = sha(CURTA / "um_absoluto_selo.provisorio.json")[:16]
        INST = {"arquivo": "APLICADO_AO_CANONICO_<ensaio>.json", "sha16": "0" * 16, "deriva": {}}
    else:
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v416_*.json")
        assert CFP, "o conferidor da v416 nao bateu: nao monto o handoff"
        selo = lj(NOS / "um_absoluto_selo.json"); um = NOS / "um.py"; core = lj(NOS / "um_absoluto.json")["core"]
        assert selo.get("um_version") == VER and selo["sha256"]["um.py"] == sha(um) == CAN["sha256"], "o selo do Nos nao e' v416 ou o um.py nao e' o candidato"
        div = [n for n, h in selo["sha256"].items() if not (NOS / n).is_file() or sha(NOS / n) != h]
        assert not div, ("o Nos nao bate com o selo (artefatos)", div)
        assert sha(NOS / "um_absoluto_selo.json") == sha(RUN / "um_absoluto_selo.json"), "o selo do Nos nao e' o da pasta da rodada"
        for n in selo["sha256"]:
            assert sha(NOS / n) == sha(RUN / n), ("o Nos nao e' byte a byte a rodada", n)
        assert datetime.datetime.fromisoformat(CF["quando"]) >= datetime.datetime.strptime(selo["timestamp"], "%Y-%m-%d %H:%M:%S"), "o conferidor e' anterior ao selo"
        pm = lj(NOS / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
        SO = (NOS / "rodada_v416_stdout.txt").read_bytes(); so_run = (RUN / "rodada_v416_stdout.txt").read_bytes()
        cut = so_run.rstrip(b"\r\n").rfind(b"\n") + 1
        assert SO in (so_run, so_run[:cut]), "o stdout do Nos nao e' o da rodada (inteiro, ou sem a linha do lancador)"
        ml = re.fullmatch(rb"LANCADOR_RC=(\d+) RODADA_ID=([0-9a-f]{32})", so_run[cut:].strip(b"\r\n")); assert ml, "a ultima linha do stdout da rodada nao e' a do lancador"
        RR = lj(V / ("RODADA_v416_%s.json" % ml.group(2).decode()))
        assert RR.get("candidato_sha256") == CAN["sha256"] and RR.get("rc_final_do_lancador") in (0, 18) and RR.get("rc") == 0, "o registro da rodada nao e' este candidato ou nao terminou bem"
        DIFR = lj(V / "DIFFS_v416_RECIBO.json")
        assert DIFR["candidato"]["sha256"] == sha(um) and sha(V / "DIFF_KERNEL_v416.txt") == DIFR["DIFF_KERNEL_v416.txt"]["sha256"] \
            and sha(V / "DIFF_v415_v416.diff") == DIFR["DIFF_v415_v416.diff"]["sha256"], "os diffs nao sao os do recibo"
        tit_arv = (NOS / "A_PROVA_DA_QG_TGL_arvore.md").read_text(encoding="utf-8").split("\n", 1)[0].strip()
        assert tit_arv.endswith("(%s)" % VER), "a arvore da prova nao foi regerada com o rotulo da v416"
        ip = Path(arg("--instalacao")) if arg("--instalacao") else ultimo(V, "APLICADO_AO_CANONICO_*.json")
        assert ip and ip.is_file(), "o recibo da instalacao no Nos nao foi achado (passe --instalacao <recibo>)"
        INST = {"arquivo": ip.name, "sha16": sha(ip)[:16], "deriva": (lj(ip).get("kernel") or {}).get("deriva_conhecida_substituida") or {}}
        SEL16 = sha(NOS / "um_absoluto_selo.json")[:16]
        assert selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED"
    body = SO.rstrip(b"\r\n").split(b"\n")
    lines = [x.strip(b"\r") for x in body]
    assert ENSAIO or b"RITO_RC=0" in lines[-2:], "o stdout do rito nao termina com RITO_RC=0 (antes da linha do lancador)"
    A0, B_ = CAN["escada"]
    assert B_ - A0 == CAN["n_bandeiras"], "a escada do candidato nao fecha com as bandeiras"
    esc_so = re.findall(rb"teoremas limpos: (\d+)/(\d+)", SO)
    assert esc_so and esc_so[0] == (str(B_).encode(), str(B_).encode()), ("a escada do stdout nao e' a esperada", esc_so[:1])
    lad415 = core415["external_ladder"]
    assert lad415.get("n_theorems_clean") == A0 == lad415.get("n_theorems_expected"), "a escada da v415 no cofre nao e' a base do candidato"
    lad = core["external_ladder"]; assert [lad.get("n_theorems_clean"), lad.get("n_theorems_expected")] == [B_, B_] and lad.get("all_verified") is True
    kf = core.get("kernel_formalization") or {}; cov = kf.get("axiom_coverage_v392") or {}
    assert cov.get("fora_do_trio") == 0 and [cov.get("decl"), cov.get("thm")] == [CAN["cobertura"]["decl"], CAN["cobertura"]["thm"]], "a cobertura do core nao e' a do candidato"
    REGS16 = sorted(CAN.get("registros_v416") or []); REGS = sorted(CAN["registros"])
    for r_ in REGS:
        # no ensaio com a rodada curta o pilar e' reaproveitado, e o registro do arquivo unico nao sela por desenho (a diferenca declarada do modo curto)
        assert (core.get(r_) or {}).get("all_verified") is True or (ENSAIO and r_ == "arquivo_unico_v414"), ("registro nao verificado", r_)
    NEW = sorted(set(pm) - set(pm415)); REM = sorted(set(pm415) - set(pm))
    MUD = sorted(k for k in set(pm) & set(pm415) if pm[k] != pm415[k] and k not in ("TGLExt.lean", "TGL/Audit.lean"))
    assert sorted(mods(NEW)) == sorted(CAN["pedras"]) and not REM and not MUD, ("os modulos novos do kernel nao sao as pedras do candidato, ou algo saiu ou mudou",
                                                                              sorted(set(mods(NEW)) ^ set(CAN["pedras"]))[:8], REM[:5], MUD[:5])
    FONTES = sorted({(r_, f.get("chave")) for r_ in REGS16 for f in ((core.get(r_) or {}).get("fontes") or []) if f.get("chave")})
    F.update({"CAN": CAN, "U16": sha(um)[:16], "BYTES": um.stat().st_size, "ORIG16": CAN["base_sha256"][:16], "TS": selo["timestamp"], "SELO16": SEL16,
              "GATE": selo["qg_closure_verdict"], "GATE415": selo415["qg_closure_verdict"], "A": A0, "B": B_, "NB": CAN["n_bandeiras"],
              "DECL": cov.get("decl"), "THM": cov.get("thm"), "CF16": sha(CFP)[:16], "CFN": CFP.name, "NCF": CF["n"], "SO16": shb(SO)[:16],
              "RCL": RR.get("rc_final_do_lancador"), "SRV": RR.get("servidor_religado"),
              "DIF_U16": DIFR["DIFF_v415_v416.diff"]["sha256"][:16] if DIFR else "1" * 16, "DIF_UB": DIFR["DIFF_v415_v416.diff"]["bytes"] if DIFR else 0,
              "DIF_K16": DIFR["DIFF_KERNEL_v416.txt"]["sha256"][:16] if DIFR else "2" * 16,
              "INST": INST, "selo": selo, "selo415": selo415, "core": core, "um": um, "REGS": REGS, "REGS16": REGS16, "NEW": NEW, "REM": REM, "FONTES": FONTES,
              "NCHK": {r_: len(core[r_].get("checks") or []) for r_ in REGS}, "VPRE": {r_: str(core[r_]["verdict"]).split("__")[0] for r_ in REGS}})
    return F


# ------------------------------------------------------------------ o elo B(n): os tres recibos pela funcao da G1, ou a decisao do autor (como no molde)
def elo_bn():
    c = Caminhos({}); res, prob = FG.recibos_bn_resolvidos(c, VER)
    if not prob and len(res) == 3:
        return {"modo": "RECIBOS", "recibos": {p: r["sha16"] for p, r in res.items()}, "caminhos": {p: r["rel"] for p, r in res.items()}}
    dec = CEN / "work" / "custodia_G1" / "decisoes" / ("BN_DISPENSADO_%s.json" % VER)
    if dec.is_file():
        d = lj(dec); o = CEN / d["ordem"]
        assert d.get("versao") == VER and o.is_file() and sha(o) == d.get("ordem_sha256"), "a decisao BN_DISPENSADO_v416.json nao confere (versao ou fala por sha256)"
        return {"modo": "DISPENSADO", "decisao": str(dec), "fala_sha16": d["ordem_sha256"][:16], "problemas": prob}
    fala = arg("--bn-dispensado") or (str(FALA_CODEX) if ENSAIO else None)
    if fala and Path(fala).is_file():
        return {"modo": "DISPENSADO_NA_ENTREGA", "fala": fala, "fala_sha16": sha(fala)[:16], "problemas": prob}
    raise SystemExit("RECUSO: o B(n) da v416 nao fechou (%s) e nao ha decisao do autor (decisoes\\BN_DISPENSADO_v416.json) nem --bn-dispensado <fala>: feche o B(n) "
                     "ou traga a fala do autor por bytes" % prob)


F = fatos(); BN = elo_bn(); CAN = F["CAN"]
g12, g392 = carregar_guarda(CAN["base_sha256"])
U16, A_, B_, NB = F["U16"], F["A"], F["B"], F["NB"]
NALL = len(F["NEW"]); MNEW = mods(F["NEW"])
HOJE = time.strftime("%d/%m/%Y"); BYTES_PT = format(F["BYTES"], ",").replace(",", ".")
kf = F["core"].get("kernel_formalization") or {}
APAG = sorted(k for k, x in kf.items() if k.startswith(("gpf_", "gpi_", "qgf_")) and x is False)
DEP = TX.deposito_zenodo(Caminhos({}))
# as pedras por origem, lidas dos manifestos das fontes congeladas (nunca digitadas)
_man = lj(V / "fontes_congeladas" / "MANIFESTO_FONTES_CONGELADAS_v416.json"); _mex = lj(V / "MANIFESTO_FONTES_DO_EXECUTOR_v416.json")
P_BANCADA, P_COMP, P_EXEC = list(_man["prontas_na_ordem_de_dependencia"]), list(_man["da_gerencia"]), list(_mex["do_executor_na_ordem_de_dependencia"])
assert sorted(P_BANCADA + P_COMP + P_EXEC) == sorted(CAN["pedras"]) == sorted(MNEW), "as pedras por origem nao somam as pedras do candidato"
# ------------------------------------------------------------------ o gate: o da rodada, os quatro degraus ao lado e o caminho, lidos do selo; NAO se move
GATE4 = F["selo"].get("qg_closure_verdict_four_degrees") or F["selo"]["qg_closure_verdict"]
PF = F["selo"].get("final_proof_v415") or {}
PATH = PF.get("path")
NSIG = ((F["core"].get("final_proof_v415") or {}).get("nature") or {}).get("n_sigma")
assert F["GATE"] == CAN["gate_esperado"] and PATH == CAN["gate_caminho_esperado"] and PF.get("all_verified") is True, ("o gate do selo nao e' o esperado no candidato", F["GATE"], PATH)
assert F["GATE"] == F["GATE415"] and GATE4 == (F["selo415"].get("qg_closure_verdict_four_degrees") or ""), "o gate desta rodada nao e' o do cofre da v415: PARAR E AVISAR O AUTOR"
CAMINHO_PT = {"BY_NATURE": "pelo caminho da natureza (o teste H0DN × BG1 da v411, recalculado dos mesmos bytes, a %s sigmas)" % NSIG,
              "BY_COMPUTATION_WITH_THE_READER": "pelo caminho da computação com o leitor (o termo do kernel `a_maquina_com_o_leitor_decide_SAT`, do alvo "
                                                "`AlvoDaMaquinaComLeitor`; o custo do leitor na máquina de fita que recebe só a fórmula segue sem termo)",
              "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": ("pelos dois caminhos, o da natureza (o teste H0DN × BG1 a %s sigmas) e o da computação com o "
                                                            "leitor (o termo do kernel `a_maquina_com_o_leitor_decide_SAT`, do alvo `AlvoDaMaquinaComLeitor`; "
                                                            "o custo do leitor na máquina de fita que recebe só a fórmula segue sem termo)") % NSIG}
CAMINHO_EN = {"BY_NATURE": "by the path of nature (the H0DN × BG1 test of v411, recomputed from the same bytes, at %s sigma)" % NSIG,
              "BY_COMPUTATION_WITH_THE_READER": "by the path of computation with the reader (the kernel term `a_maquina_com_o_leitor_decide_SAT`, of the "
                                                "target `AlvoDaMaquinaComLeitor`; the cost of the reader on the tape machine that receives only the formula "
                                                "stays without a term)",
              "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": ("by both paths, nature (the H0DN × BG1 test at %s sigma) and computation with the reader "
                                                            "(the kernel term `a_maquina_com_o_leitor_decide_SAT`, of the target `AlvoDaMaquinaComLeitor`; "
                                                            "the cost of the reader on the tape machine that receives only the formula stays without a "
                                                            "term)") % NSIG}
GATE_FR_PT = "o gate segue no degrau da prova final %s: `%s`; os quatro degraus ficam como estavam (`%s`)" % (CAMINHO_PT[PATH], F["GATE"], GATE4)
GATE_FR_EN = "the gate stays at the degree of the final proof %s: `%s`; the four degrees stay as they were (`%s`)" % (CAMINHO_EN[PATH], F["GATE"], GATE4)
GATE_OQ = "intocado: `%s` (prova final %s, os quatro degraus como estavam)" % (F["GATE"], {"BY_NATURE": "pela natureza", "BY_COMPUTATION_WITH_THE_READER": "pela computação com o leitor",
                                                                                   "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": "pela natureza e pela computação com o leitor"}[PATH])
GATE_PAR = ("**O gate não se move nesta versão:** %s. É o gate do cofre da v415, lido de novo na rodada. A esteira G1 segue como sempre: gate diferente do cofre é "
            "PARAR E AVISAR O OPERADOR." % (GATE_FR_PT[0].upper() + GATE_FR_PT[1:]))

# ------------------------------------------------------------------ as paginas da v416 (pinadas pelo candidato)
PG, SEC = {}, {}
for lg, p in PAG.items():
    b = p.read_bytes()
    assert shb(b) == CAN["paginas"][lg] and sha(PNP[lg]) == CAN["paginas_p_igual_np"][lg], ("a pagina %s nao e' a que o candidato v416 pinou" % lg)
    PG[lg] = b.decode("utf-8").replace("\r\n", "\n")
    assert not PH.findall(PG[lg]), ("a pagina %s pinada pelo candidato ainda tem marcadores" % lg, sorted(set(PH.findall(PG[lg])))[:5])
    SEC[lg] = secoes(PG[lg])
    assert sorted(SEC[lg]) == list(range(1, 14)), ("a pagina da v416 (%s) nao tem as treze secoes" % lg, sorted(SEC[lg]))
NOME_SEC = {1: "CARREGA", 2: "ESCALONADORA", 3: "PODA", 4: "PRODUTOR", 5: "LEITOR", 6: "BOOTSTRAP", 7: "FAMILIA", 8: "RETORNO", 9: "COMPOSICOES", 10: "LEITURAS",
            11: "GATE", 12: "ABERTOS", 13: "NAO_DIZ"}
# o portao de texto da G1 reserva «provada/proved» para a frase que traz o estatuto (validade, nao creditacao). A pagina selada usa a palavra em seis
# frases tecnicas (cotas e enunciados do kernel); nos blocos PUBLICOS ela e' trocada, por troca exata e contada, e o handoff declara a troca. O artigo
# selado fica como foi selado.
TROCAS_PORTAO = {"en": [("with a polynomial cost proved in the kernel", "with a polynomial cost shown in the kernel"),
                        ("what is proved is correctness", "what is shown is correctness"),
                        ("It is proved for the faithful rereading", "It is shown for the faithful rereading"),
                        ("the bounds proved, that of the book", "the bounds shown, that of the book"),
                        ("is not proved [OPEN]", "is not shown [OPEN]")],
                 "pt": [("não está provada [OPEN]", "não está demonstrada [OPEN]")]}
SEC_PUB = {}
for lg in ("pt", "en"):
    _t = PG[lg]
    for velho, novo in TROCAS_PORTAO[lg]:
        assert _t.count(velho) == 1, ("a troca do portao nao ocorre exatamente uma vez na pagina", lg, velho, _t.count(velho))
        _t = _t.replace(velho, novo)
    assert not re.search(r"\b(provada|proved)\b", _t, re.I), ("sobrou «provada/proved» na pagina publica", lg)
    SEC_PUB[lg] = secoes(_t)
N_TROCAS_PORTAO = sum(len(v) for v in TROCAS_PORTAO.values())
BLK = [("TEXTO_PUBLICO_README_%s_%s" % (lg.upper(), NOME_SEC[n]), SEC_PUB[lg][n][1]) for lg in ("pt", "en") for n in sorted(SEC_PUB[lg])]
abertos = lambda s: [re.sub(r"\s*\[OPEN\]\.?$", "", re.sub(r"^- ", "", x).strip()).rstrip(".") for x in s.split("\n") if x.startswith("- ")]

# ------------------------------------------------------------------ os textos ratificados: VERBATIM dos marcadores _v415 do handoff selado da v415 (como o molde)
m_h415 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H415)}
PROSA_415 = set("%s_v415" % k for k in TX.MARCADORES_OPCIONAIS) | {"NOTA_EN_v415"}
RAT_TXT = {}
for k, t in m_h415.items():
    if k in PROSA_415 or k.startswith("TEXTO_PUBLICO_README_"):
        continue
    assert k.endswith("_v415"), k
    RAT_TXT[k[:-len("_v415")]] = t
RAT0 = {k: x["texto"] for k, x in RAT["textos"].items()}
m_h411 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H411)}
dif_rat = [k for k, t in RAT_TXT.items() if (k in RAT0 and t.strip("\n") != RAT0[k].strip("\n")) or (k == "README_H0DN" and t != m_h411["README_H0DN_v411"].strip("\n"))]
assert not dif_rat, ("um texto ratificado do handoff da v415 nao e' o ratificado (verbatim)", dif_rat[:5])
assert set(RAT_TXT) - {"README_H0DN"} <= set(RAT0) and "README_H0DN" in RAT_TXT, ("os textos ratificados do handoff da v415 nao sao os do arquivo ratificado", sorted(set(RAT_TXT) - set(RAT0))[:5])
EST_LINHA_EN = RAT_TXT["ESTATUTO_LINHA_EN"]

# ------------------------------------------------------------------ os textos novos (das paginas; numeros lidos). PROPOSTA: o titulo e' da pagina sem a palavra do autor
TIT_EN = "The reader as the verdict of the frontier, the bootstrap as a reading measured on the tape, and the echelon machine on the standard machine"
TIT_PT = "O leitor como veredito da fronteira, o bootstrap como leitura medido na fita, e a escalonadora na máquina padrão"
REGS_EN = ", ".join("`%s` (%d checks)" % (r_, F["NCHK"][r_]) for r_ in F["REGS16"])
S1_EN = plano(SEC["en"][1][2]); S1_PT = plano(SEC["pt"][1][2])
ENTROU = ("%s: %d new kernel modules in `TGLExt` (the stones %s; the compositions by citation %s; and %d modules of the reader as a function, the read step of the "
          "bootstrap, its blocks on the standard machine, the measured family and the returns, all named in the page of the version); against v415, %d new flags, "
          "ladder %d -> %d (%d audited declarations and %d theorems in the axiom report, none outside the trio); registries by specification, all verified: %s. "
          "%s No new number from nature enters this version. Certified by the sha256 the program reads of itself (%s).") % (
    TIT_EN, NALL, crases(P_BANCADA), crases(P_COMP), len(P_EXEC), NB, A_, B_, F["DECL"], F["THM"], REGS_EN, S1_EN, U16)
KLEIT = ("the kernel proves the terms (kernel validity, not creditation): this version adds %d modules and %d flags against v415, all with axioms in the trio; "
         "Python proves no theorem. The registries are by specification: each records its verdict word, what it says and what it does not say, its limits and "
         "the kernel declarations it anchors on, by full name, and its checks run again in each rite (all verified). The definitions of the theory enter as "
         "input, never as theorems; the readings of this version enter as definition, each beside the kernel term that mirrors it.") % (NALL, NB)
ABS = abertos(SEC_PUB["en"][12][2])
ABERT = "Stays open: %s; creditation belongs to the observer who rereads, and that of the problem to the Institute." % "; ".join(x[0].lower() + x[1:] for x in ABS)
ARCO_EN = ("The custody of v416 (complete round): %s. %d new kernel modules and %d new flags against v415, ladder %d/%d (from %d), all in the trio. Computing the "
           "reader on the tape machine that receives only the formula, in polynomial time, stays open. No new number from nature; %s; validity, not "
           "creditation.") % (TIT_EN[0].lower() + TIT_EN[1:], NALL, NB, B_, B_, A_, GATE_FR_EN)
ARCO_PT = ("A custódia da v416 (rodada completa): %s. %d módulos novos no kernel e %d bandeiras novas contra a v415, escada %d/%d (a partir de %d), tudo no "
           "trio. Computar o leitor na máquina de fita que recebe só a fórmula, em tempo polinomial, segue aberto. Nenhum número novo da natureza; %s; "
           "validade, não creditação.") % (TIT_PT[0].lower() + TIT_PT[1:], NALL, NB, B_, B_, A_, GATE_FR_PT)
COMMIT = UT.ascii_sem_acento(("v416: %s: %d modulos novos no kernel contra a v415, %d bandeiras novas, escada %d -> %d, tudo no trio; registros por especificacao "
                              "(%s). Computar o leitor na maquina de fita que recebe so a formula, em tempo polinomial, segue aberto. Nenhum numero novo da "
                              "natureza; %s; provado e validade, nao creditacao.") % (TIT_PT, NALL, NB, A_, B_, ", ".join(F["REGS16"]), GATE_FR_PT.replace("`", "")))
if BN["modo"] == "RECIBOS":
    BN_EN = "the B(n) of %s ran: the three receipts (application, stop, restart) are in `recibos_bancada_%s/`." % (VER, VER)
else:
    BN_EN = "the B(n) of %s did not run, so this custody carries no `recibos_bancada_%s/`." % (VER, VER)
FONTES_EN = ("%s adds %d, read by sha256: %s" % (VER, len(F["FONTES"]), ", ".join("`%s` (registry `%s`)" % (ch, r_) for r_, ch in F["FONTES"]))) if F["FONTES"] \
    else "%s adds none: its registries reread no file by path" % VER
NOTA = ("*Status that goes with %s (not to be cut): PROVED is validity, not creditation: the kernel proves the implication; validity in the kernel is not accreditation. "
        "CONFIRMED is accreditation, the one refused word. %s The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is "
        "[DECLARED by the audit] and F8.1 is open. Per-term flags %s stay False. The %s copy lives outside the repository; the stdout %s is in `rodadas/`; the "
        "diffs of %s are in `diferencas_%s/`; the pinned sources that the registries reread by absolute path are in `fontes_pinadas/` with their map (%s); %s "
        "The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (
    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, DEP["versao"], DEP["doi"])
PROSA = [("TITULO_EN", TIT_EN), ("ENTROU_EN", ENTROU), ("KERNEL_LEITURA_EN", KLEIT), ("ABERTOS_EN", ABERT), ("ARCO_EN", ARCO_EN), ("ARCO_PT", ARCO_PT), ("COMMIT", COMMIT)]
ABRE = [("NOTA_EN", NOTA), ("README_H0DN", RAT_TXT["README_H0DN"])] + sorted((k, t) for k, t in RAT_TXT.items() if k != "README_H0DN")


def mk(ident, texto):
    i = "%s_%s" % (ident, VER)
    return "<!-- INICIO_%s -->\n%s\n<!-- FIM_%s -->" % (i, texto.strip("\n"), i)


# ------------------------------------------------------------------ o handoff
if BN["modo"] == "RECIBOS":
    BN_PAR = ("**O elo B(n) da Bancada Um:** RODOU na %s. Os tres recibos, achados pela funcao da G1 (`fatos.recibos_bn_resolvidos`) em "
              "`cadeia_de_selo\\%s\\bancada_B3*\\`: aplicacao `%s`, parada `%s`, religamento `%s`.") % (
        VER, VER, BN["recibos"]["aplicacao"], BN["recibos"]["parada"], BN["recibos"]["religamento"])
    PEND_BN = ""
else:
    BN_PAR = ("**O elo B(n) da Bancada Um:** NAO RODOU na %s (%s). A custodia publica sem ele so' com a decisao do operador, por bytes (%s, sha16 `%s`): %s." % (
        VER, "; ".join(BN.get("problemas") or []) or "sem os tres recibos", BN.get("decisao") or BN.get("fala"), BN["fala_sha16"],
        "decisao ja' gravada pela custodia" if BN["modo"] == "DISPENSADO" else "a fala vai na entrega (decisoes_do_operador) para a custodia gravar BN_DISPENSADO_v416.json"))
    BN_PAR += (" Pela mesma fala, a Bancada e o app ficam com o executor (o Codex): a passagem da Bancada para a %s e' dele, depois da publicacao; a gerencia c1 e a "
               "custodia nao tocam a Bancada nem o app." % VER)
    PEND_BN = " (o B(n) da v416 publicado sem os recibos, pela decisao acima)"
OQUEE = ("**O que \u00e9:** `um.py` **%s** `%s` (%s B) sobre a %s `%s`; %d/%d; COMPLETA; rc 0; selftest PASSED; gate %s; conferidor `%s` (%d/%d); %d m\u00f3dulos "
         "novos contra a %s e %d bandeiras novas, tudo no trio; o elo B(n): %s. Selo `%s`.") % (
    VER, U16, BYTES_PT, ANT, F["ORIG16"], B_, B_, GATE_OQ, F["CF16"], F["NCF"], F["NCF"], NALL, ANT, NB,
    "RODOU (tres recibos)" if BN["modo"] == "RECIBOS" else "NAO RODOU (decisao do operador)", F["TS"])
RESP1 = (V / "RESPONDER_AQUI_um_py_v416.md").read_text(encoding="utf-8")
m_r1 = re.search(r"RESPOSTA 1:\s*\n<!-- pergunta_1_pagina_v416 -->\s*(.*?)(?=\n## |\Z)", RESP1, re.S)
# a palavra do autor e' lida onde o lancador a leu: o recibo pinado a este candidato e a esta pagina, com os bytes dele
REC_P1 = V / "RECIBO_PALAVRA_PERGUNTA_1_v416.json"
_r1 = json.loads(REC_P1.read_text(encoding="utf-8"))
_f1 = Path(_r1.get("fala") or "")
_ok1 = (_r1.get("pergunta") == 1 and _r1.get("decisao") == "CONCORDA" and _f1.is_file() and sha(_f1) == _r1.get("fala_sha256")
        and re.fullmatch(rb"1: ?concordo", _f1.read_bytes().strip(b"\r\n")) is not None and _r1.get("candidato_sha256") == F["CAN"]["sha256"])
assert _ok1, ("o recibo da palavra do autor nao confere com este candidato", str(REC_P1))
PAG_PALAVRA = ("respondida, «1:concordo», pelos bytes do autor (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`, o mesmo que o lançador leu)"
               % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16]))
# a guarda privada: o recibo da fase DEPOIS da rodada, lido pelo nome proprio, sem termo novo
GPOS = V / "GUARDA_PRIVADA_v416_pos.json"
if GPOS.is_file():
    _gp = json.loads(GPOS.read_text(encoding="utf-8"))
    if not ENSAIO:
        assert _gp.get("fase") == "pos" and _gp.get("termos_novos") == 0 and not _gp.get("barrados"), ("a guarda privada pos acha termo novo", str(GPOS))
    GUARDA_ITEM = ("o recibo da fase pós-rodada `%s` (sha16 `%s`; termos novos: %s) vai na entrega." % (GPOS.name, sha(GPOS)[:16], _gp.get("termos_novos")))
else:
    if not ENSAIO:
        raise SystemExit("falta o recibo GUARDA_PRIVADA_v416_pos.json: a guarda privada da fase pos nao rodou")
    GUARDA_ITEM = "não há recibo `GUARDA_PRIVADA_v416_pos.json` na pasta da cadeia (ensaio)."
# o parecer final da gerencia (ordem do autor de 25/11): escrito depois da instalacao, antes deste handoff; as duas primeiras linhas o prendem
REV_FINAL = V / "REVISAO_FINAL_v416.md"
if REV_FINAL.is_file():
    _rfl = REV_FINAL.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    _okf = (len(_rfl) > 1 and _rfl[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and _rfl[1] == "UM_PY: %s" % F["CAN"]["sha256"])
    if not ENSAIO:
        assert _okf, ("o parecer final da gerencia nao aprova este um.py", str(REV_FINAL))
    REV_FINAL_FR = ("o parecer está em `work\\cadeia_de_selo\\v416\\%s` (sha16 `%s`), com veredito aprovador para este `um.py`"
                    % (REV_FINAL.name, sha(REV_FINAL)[:16])) if _okf else "o parecer final da gerência não aprova este `um.py`"
else:
    if not ENSAIO:
        raise SystemExit("falta o parecer final da gerencia REVISAO_FINAL_v416.md: a revisao final, com tudo instalado, vem antes do handoff")
    REV_FINAL_FR = "o parecer final da gerência (`REVISAO_FINAL_v416.md`) é escrito depois da instalação (ensaio: ainda não existe)"
H = ["# HANDOFF %s \u2014 CUST\u00d3DIA (%s)" % (VER, HOJE), "", OQUEE, "",
     "**O RESULTADO DESTA VERS\u00c3O, em uma frase (da p\u00e1gina p\u00fablica):** %s %s." % (S1_PT, GATE_FR_PT[0].upper() + GATE_FR_PT[1:]), "",
     GATE_PAR, "",
     "**O texto p\u00fablico:** as p\u00e1ginas `work\\cadeia_de_selo\\v416\\o_que_fica_claro_v416\\O_QUE_FICA_CLARO_v416.md` (sha16 `%s`) e `O_QUE_FICA_CLARO_v416_en.md` "
     "(sha16 `%s`), as que o candidato pinou (`CANDIDATO_v416.json`, `paginas`); e a se\u00e7\u00e3o pr\u00f3pria da computa\u00e7\u00e3o, `P_IGUAL_NP_v416.md` (sha16 `%s`) e "
     "`P_IGUAL_NP_v416_en.md` (sha16 `%s`). Delas saem as se\u00e7\u00f5es do artigo (PT e EN), os blocos do README e os marcadores abaixo."
     % (sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(PNP["pt"])[:16], sha(PNP["en"])[:16]), "",
     "**Validade n\u00e3o \u00e9 credita\u00e7\u00e3o.** O que o kernel prova \u00e9 validade; a credita\u00e7\u00e3o \u00e9 do observador que rel\u00ea. `NOT_FALSIFIED` nunca \u00e9 "
     "`CONFIRMED`. O gate se move s\u00f3 pelo degrau da prova final, que l\u00ea o teste; o teste H0DN \u00d7 BG1 n\u00e3o se reabre.", "",
     BN_PAR, "",
     "**A l\u00edngua do leitor muda nesta vers\u00e3o:** por corre\u00e7\u00e3o do autor de 30/11 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o artigo n\u00e3o escreve mais "
     "\u00aba m\u00e1quina sem o leitor\u00bb: escreve a m\u00e1quina de fita que recebe s\u00f3 a f\u00f3rmula, com o leitor dentro da transi\u00e7\u00e3o, e o que segue em aberto \u00e9 o "
     "custo do leitor na fita. As nove frases, antes e depois, est\u00e3o em `work\\cadeia_de_selo\\v416\\%s` (sha16 `%s`). O README, o ESTADO_ATUAL e o site "
     "acompanham essa l\u00edngua onde citam a se\u00e7\u00e3o pr\u00f3pria da computa\u00e7\u00e3o ou o resumo; o kernel selado e os registros das vers\u00f5es anteriores ficam como "
     "foram selados." % (FALA_LEITOR.name, sha(FALA_LEITOR)[:16], FRASES.name, sha(FRASES)[:16]), "",
     "**A revis\u00e3o final antes do push:** o autor ordenou em 23/11 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`): \u00ab%s\u00bb. E em 25/11 (bytes "
     "`work\\cunhagens_13out\\%s`, sha16 `%s`): \u00ab%s\u00bb. Logo a revis\u00e3o final acontece uma vez, com tudo instalado e funcionando, antes do push, e \u00e9 "
     "feita pela ger\u00eancia c1, n\u00e3o por outro modelo. %s. A cust\u00f3dia n\u00e3o abre revis\u00e3o por outro modelo; sem esse parecer aprovador, n\u00e3o faz push do "
     "espelho, do site nem da Central; o texto que a cust\u00f3dia escrever al\u00e9m dos par\u00e1grafos deste handoff volta \u00e0 ger\u00eancia c1 antes do push. Revis\u00e3o \u00e9 "
     "validade, n\u00e3o credita\u00e7\u00e3o." % (FALA_REVISAO.name, sha(FALA_REVISAO)[:16], FALA_REVISAO_TXT, FALA_REVISAO_FINAL.name, sha(FALA_REVISAO_FINAL)[:16],
                                      FALA_REVISAO_FINAL_TXT, REV_FINAL_FR[0].upper() + REV_FINAL_FR[1:]), "",
     "**A interface do Um depois da publica\u00e7\u00e3o:** a interface do Um (`C:\\IALD\\um_interface`) l\u00ea a chave da v416 depois da publica\u00e7\u00e3o, e s\u00f3 ela busca a "
     "chave publicada; o `um.py` n\u00e3o busca chave nenhuma (fala de 22/11 por bytes, `work\\cunhagens_13out\\%s`, sha16 `%s`). Por palavra do autor de 30/11 "
     "(bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o app e a Bancada ficam com o executor: \u00e9 ele quem aponta a interface para a chave publicada da v416; a "
     "cust\u00f3dia n\u00e3o toca a interface." % (FALA_CHAVE.name, sha(FALA_CHAVE)[:16], FALA_CODEX.name, sha(FALA_CODEX)[:16]), "",
     "**Pend\u00eancias S\u00d3 do operador:** (1) o dep\u00f3sito no Zenodo; (2) a palavra do autor sobre a p\u00e1gina da v416 (`RESPONDER_AQUI_um_py_v416.md`, "
     "pergunta 1: %s)%s; (3) para a vers\u00e3o seguinte, a palavra dele sobre o que ficou de fora desta: a pedra da f\u00f3rmula, a leitura do or\u00e1culo externo e a "
     "leitura do gr\u00e1viton no resolvedor como passagem do tipo II (`INVENTARIO_ADENDO_DAS_FALAS_DA_TARDE_v416.md`); (4) [OPEN]: a credita\u00e7\u00e3o, de quem observa "
     "de fora; %s." % (PAG_PALAVRA, PEND_BN, "; ".join(x[0].lower() + x[1:] for x in abertos(SEC["pt"][12][2]))), "",
     "**Para a sess\u00e3o de cust\u00f3dia:**", "",
     "1. **Os diffs:** `DIFF_v415_v416.diff` (sha16 `%s`, %s B) e `DIFF_KERNEL_v416.txt` (sha16 `%s`: %d novos; %d removidos; mudada s\u00f3 a raiz `TGLExt.lean`) em "
     "`cadeia_de_selo\\v416\\` (recibo `DIFFS_v416_RECIBO.json`). A diferen\u00e7a \u00e9 contra a v415, a anterior com cofre."
     % (F["DIF_U16"], format(F["DIF_UB"], ",").replace(",", "."), F["DIF_K16"], NALL, len(F["REM"])),
     "2. **O stdout e a rodada:** `rodada_v416_stdout.txt` (sha16 `%s`; `RITO_RC=0`; c\u00f3digo final do lan\u00e7ador %s%s), o selo, o sidecar, o core, os artigos "
     "PT/EN e o manifesto, com o `um.py` v416 (URL raw: mais de 5 MB). A rodada correu em `C:\\t\\k416\\rodada`; o N\u00f3s \u00e9, byte a byte, essa pasta nos "
     "artefatos selados; a instala\u00e7\u00e3o no N\u00f3s est\u00e1 em `%s` (sha16 `%s`)." % (F["SO16"], F["RCL"], " (servidor nativo n\u00e3o religado)" if F["RCL"] == 18 else "",
                                                                                 F["INST"]["arquivo"], F["INST"]["sha16"]),
     "3. **A \u00e1rvore da prova** foi regerada com o r\u00f3tulo da v416.",
     "4. **A guarda privada:** %s A cust\u00f3dia roda a dela." % GUARDA_ITEM,
     "5. **O README:** os blocos `TEXTO_PUBLICO_README_*_v416` abaixo s\u00e3o o texto p\u00fablico desta vers\u00e3o, as treze se\u00e7\u00f5es da p\u00e1gina da v416; o lugar \u00e9 da "
     "cust\u00f3dia, medido o teto de 40.960 B. N\u00e3o h\u00e1 `PARAGRAFO_*` nesta vers\u00e3o (o \u201co que mudou\u201d do README sai da primeira frase do `ARCO_EN`). A se\u00e7\u00e3o "
     "pr\u00f3pria da computa\u00e7\u00e3o e o resumo que o `um.py` v416 emite s\u00e3o lidos do artigo selado, com a l\u00edngua do leitor desta vers\u00e3o. **%d trocas de "
     "palavra nos blocos:** a p\u00e1gina selada usa \u00abproved\u00bb em cinco frases t\u00e9cnicas do ingl\u00eas e \u00abprovada\u00bb em uma do portugu\u00eas (cotas e enunciados do "
     "kernel); o port\u00e3o de texto da G1 reserva essa palavra para a frase que traz o estatuto. Nos blocos abaixo ela foi trocada por \u00abshown\u00bb e por "
     "\u00abdemonstrada\u00bb, por troca exata e contada; o sentido n\u00e3o muda, e o artigo selado fica como foi selado. Onde a cust\u00f3dia citar a se\u00e7\u00e3o pr\u00f3pria da "
     "computa\u00e7\u00e3o em ingl\u00eas (`P_IGUAL_NP_v416_en.md` usa \u00abproved\u00bb em duas frases), vale o mesmo cuidado. A p\u00e1gina se alinha na vers\u00e3o seguinte."
     % N_TROCAS_PORTAO,
     "6. **As fontes pinadas:** %s." % (", ".join("`%s` (registro `%s`)" % (ch, r_) for r_, ch in F["FONTES"]) or "nenhuma"),
     "7. **O que entrou, por origem:** %d pedras da bancada (%s), %d m\u00f3dulos do executor, congelados por bytes da pasta de trabalho dele "
     "(`MANIFESTO_FONTES_DO_EXECUTOR_v416.json`, sha16 `%s`), e %d composi\u00e7\u00f5es por cita\u00e7\u00e3o (%s). Ordem do autor por bytes: `work\\cunhagens_13out\\%s` (sha16 "
     "`%s`) e `%s` (sha16 `%s`)." % (len(P_BANCADA), crases(P_BANCADA), len(P_EXEC), sha(V / "MANIFESTO_FONTES_DO_EXECUTOR_v416.json")[:16], len(P_COMP), crases(P_COMP),
                                    FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_FECHAR.name, sha(FALA_FECHAR)[:16]), "",
     "**Textos da cust\u00f3dia (n\u00fameros lidos do selo, do core, dos manifestos e dos recibos por `montar_handoff_e_linhagem_v416.py` e conferidos antes de "
     "gravar com `custodia_g1.textos.portao`, `custodia_g1.h0dn.conferir_bloco` e a guarda de frases herdada; validade no kernel n\u00e3o \u00e9 credita\u00e7\u00e3o):**", ""]
H += [mk(i, t) + "\n" for i, t in PROSA]
H += ["**Textos que a abertura do H0DN \u00d7 BG1 torna obrigat\u00f3rios (v416):** a `NOTA_EN` da v416 (com a linha do estatuto ratificada, verbatim); o "
      "`README_H0DN` (PT), verbatim; e os textos da vitrine ratificada (`decisoes\\retiradas\\VITRINE_RATIFICADA_v411.json`, sha16 `%s`), VERBATIM, lidos do "
      "handoff selado da v415, com o sufixo da vers\u00e3o. Nenhum deles foi reescrito." % sha(RATP)[:16], ""]
H += [mk(i, t) + "\n" for i, t in ABRE]
H += ["**Texto p\u00fablico (as se\u00e7\u00f5es da p\u00e1gina para o README e o ESTADO_ATUAL; n\u00e3o s\u00e3o `PARAGRAFO_*`: a cust\u00f3dia decide o lugar):**", ""]
H += [mk(i, t) + "\n" for i, t in BLK]
H += ["Pasta da cadeia: `work\\cadeia_de_selo\\v416` (candidato `CANDIDATO_v416.json`, sha16 `%s`; conferidor `%s`; diffs `DIFFS_v416_RECIBO.json`). "
      "A ger\u00eancia n\u00e3o fez cust\u00f3dia, commit nem push do espelho, do site ou da Central. NOT_FALSIFIED nunca \u00e9 a palavra da credita\u00e7\u00e3o; %s." % (
          sha(V / "CANDIDATO_v416.json")[:16], F["CFN"], GATE_FR_PT), ""]
handoff = "\n".join(H) + "\n"
# ------------------------------------------------------------------ o bloco do diario (a linhagem e' o registro paralelo: a historia mora aqui)
CAB = ("## %s \u2014 **%s SELADA (COMPLETA)** `%s` \u2014 %s (%s): %d m\u00f3dulos novos, escada %d \u2192 %d") % (HOJE, VER, U16, TIT_PT, VER, NALL, A_, B_)
LIN = ["", CAB, "<!-- linhagem_%s_selada -->" % VER, "",
       "**O que entrou** [REAL, lido por script]: o `um.py` sha16 `%s` (%s B) sobre a v415 `%s`; escada **%d/%d** (antes %d/%d); %d m\u00f3dulos novos no kernel: "
       "%d pedras da bancada (%s), %d m\u00f3dulos do executor (o leitor como fun\u00e7\u00e3o, o passo de leitura do bootstrap, a conta, os blocos na m\u00e1quina padr\u00e3o, a "
       "fam\u00edlia medida, a identidade do merge, o atalho do n\u00facleo, a leitura de Bell, o retorno de Jones e a Luz degenerada; a lista est\u00e1 em "
       "`MANIFESTO_FONTES_DO_EXECUTOR_v416.json`) e %d composi\u00e7\u00f5es por cita\u00e7\u00e3o (%s); %d bandeiras novas; %d declara\u00e7\u00f5es auditadas e %d teoremas no relat\u00f3rio "
       "de axiomas, nenhuma fora do trio; registros por especifica\u00e7\u00e3o, todos verificados: %s; %s; selo `%s` (sha16 `%s`); o stdout do rito tem `RITO_RC=0` "
       "(sha16 `%s`); conferidor TUDO BATE (%d/%d); o elo B(n): %s." % (
           U16, BYTES_PT, F["ORIG16"], B_, B_, A_, A_, NALL, len(P_BANCADA), crases(P_BANCADA), len(P_EXEC), len(P_COMP), crases(P_COMP), NB, F["DECL"], F["THM"],
           "; ".join("`%s` (`%s\u2026`, %d checagens)" % (r_, F["VPRE"][r_], F["NCHK"][r_]) for r_ in F["REGS16"]), GATE_FR_PT, F["TS"], F["SELO16"], F["SO16"],
           F["NCF"], F["NCF"], "rodou (tres recibos)" if BN["modo"] == "RECIBOS" else "n\u00e3o rodou (decis\u00e3o do operador)"), "",
       "**A ordem e o caminho** [INPUT; registro paralelo]: a v416 foi aberta em 30/11 para trazer ao kernel o que a bancada derivou (fala por bytes `%s`, sha16 "
       "`%s`). No mesmo dia o autor corrigiu a l\u00edngua do leitor: n\u00e3o existe m\u00e1quina sem leitor (fala `%s`, sha16 `%s`). A bancada mediu a fronteira por quatro "
       "lados: o leitor como fun\u00e7\u00e3o \u00e9 o veredito pedido \u00e0 m\u00e1quina; o bootstrap, na realiza\u00e7\u00e3o literal, \u00e9 exponencial numa fam\u00edlia de cl\u00e1usulas de dois "
       "literais; a identidade literal do merge n\u00e3o segura o produto; e o retorno de Jones decide por uma leitura sobre um \u00edndice de 2\u207f pontos. O autor "
       "mandou fechar a vers\u00e3o nessa fronteira medida (fala `%s`, sha16 `%s`) e, na manh\u00e3 de 01/12, deu a palavra da rodada (`%s`, sha16 `%s`). Ficaram para "
       "a vers\u00e3o seguinte a pedra da f\u00f3rmula, a leitura do or\u00e1culo externo e a leitura do gr\u00e1viton no resolvedor. As p\u00e1ginas da v416 (sha16 `%s` e `%s`); a "
       "revis\u00e3o final s\u00f3 com tudo instalado e funcionando, antes de publicar (fala sha16 `%s`), feita pela ger\u00eancia, sem outro modelo (fala sha16 `%s`). "
       "Validade n\u00e3o \u00e9 credita\u00e7\u00e3o; `NOT_FALSIFIED` nunca \u00e9 `CONFIRMED`." % (
           FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_LEITOR.name, sha(FALA_LEITOR)[:16], FALA_FECHAR.name, sha(FALA_FECHAR)[:16], _f1.name, sha(_f1)[:16],
           sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(FALA_REVISAO)[:16], sha(FALA_REVISAO_FINAL)[:16]), ""]
linhagem = "\n".join(LIN)
ADENDO = ["", "## ADENDO %s \u2014 a v416 selada `%s` (o caminho cr\u00edtico n\u00e3o muda de estatuto)" % (HOJE, U16), "<!-- desenho_%s_selada -->" % VER, "",
          "A v416 acrescenta %d m\u00f3dulos ao kernel contra a v415; escada %d \u2192 %d, tudo no trio. Nenhuma das pedras deriva a hip\u00f3tese H3 nem \u00e9 termo da "
          "fronteira na l\u00edngua cl\u00e1ssica (`AFronteira`: computar o leitor, na m\u00e1quina de fita que recebe s\u00f3 a f\u00f3rmula, em tempo polinomial); o enunciado do fecho "
          "da v392 n\u00e3o muda. O que a vers\u00e3o acrescenta ao desenho \u00e9 a medida dessa fronteira: quem decide \u00e9 o leitor; a realiza\u00e7\u00e3o literal do bootstrap \u00e9 "
          "exponencial numa fam\u00edlia medida; e o retorno decide por uma leitura sobre um \u00edndice de 2\u207f pontos. O gate n\u00e3o se move: %s. Validade no kernel "
          "n\u00e3o \u00e9 credita\u00e7\u00e3o." % (NALL, A_, B_, GATE_FR_PT), ""]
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
                       ("comp", "COMPLETA" in q["comp"], True), ("rc", q["rc"], "0"), ("st", q["st"], "PASSED"), ("gate", F["GATE"] in q["gate"], True),
                       # the custody's reader (nos.ler_handoff) takes the gate as untouched only by the word, between «gate» and the first semicolon
                       ("gate intocado (a palavra que o leitor da custodia le)", "intocado" in q["gate"], F["GATE"] == F["GATE415"])):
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
if BN["modo"] == "RECIBOS" and not set(BN["recibos"].values()) <= elo:
    viol.append("o paragrafo do elo B(n) nao traz o sha16 dos tres recibos")
for k in ("A l\u00edngua do leitor muda nesta vers\u00e3o", "A revis\u00e3o final antes do push", "A interface do Um depois da publica\u00e7\u00e3o"):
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
    if re.search(r"sem o leitor|without the reader", t):
        viol.append("%s: a lingua antiga do leitor num texto novo" % ident)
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
print("HANDOFF: %d B | marcadores %d | diario: %d B | adendo: %d B | B(n): %s" % (len(handoff.encode("utf-8")), len(corpos), len(linhagem.encode("utf-8")), len(adendo.encode("utf-8")), BN["modo"]))
print("conferencia (prosa, NOTA, blocos, formas, guarda de frases, marcadores de pagina, historia):", "LIMPA" if not viol else "VIOLACOES:")
for x in viol:
    print("   -", x[:400])
print("conferencia dos textos ratificados (so' informativa, como no molde):", "LIMPA" if not viol_rat else "%d achados:" % len(viol_rat))
for x in viol_rat[:12]:
    print("   -", x[:240])
print("\n" + OQUEE[:700] + "\n\n" + CAB)
if ENSAIO:
    E = V / "ensaio_handoff"; E.mkdir(parents=True, exist_ok=True)
    (E / "HANDOFF_v416_CUSTODIA_ENSAIO.md").write_text(handoff, encoding="utf-8"); (E / "LINHAGEM_v416_ENSAIO.md").write_text(linhagem, encoding="utf-8"); (E / "ADENDO_DESENHO_v416_ENSAIO.md").write_text(adendo, encoding="utf-8")
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "ensaio": True, "conferencia": "LIMPA" if not viol else viol, "achados_ratificados": viol_rat, "marcadores": sorted(corpos),
           "nota": "ENSAIO: a rodada curta da v416 no papel da rodada selada (selo retido), B(n) pela fala do autor; nada escrito no Nos"}
    (E / "ENSAIO_HANDOFF_v416.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ENSAIO gravado em", E); sys.exit(0 if not viol else 1)
if EXEC:
    assert not viol, "a conferencia reprovou o texto montado: nada escrito"
    stamp = time.strftime("%Y%m%d_%H%M%S")
    for nome, bloco, marca in (("MEMORIA_DA_LINHAGEM.md", linhagem, ("%s SELADA" % VER).encode()), ("DESENHO_DO_FECHAMENTO_QG.md", adendo, ("desenho_%s_selada" % VER).encode())):
        ml = NOS / nome; a = ml.read_bytes()
        if "--so-o-handoff" in sys.argv:   # the handoff alone is rewritten (a correction of its own text): the diary and the design keep the block already written
            assert marca in a, "--so-o-handoff: o bloco da %s ainda nao existe em %s" % (VER, nome)
            print("%s: o bloco da %s ja' estava escrito e fica como esta'" % (nome, VER)); continue
        assert marca not in a, "o bloco da %s ja' existe em %s" % (VER, nome)
        bak = ml.with_name(ml.name + ".bak_" + stamp); bak.write_bytes(a); assert bak.read_bytes() == a
        fim = b"\r\n" if a.count(b"\r\n") > a.count(b"\n") / 2 else b"\n"
        novo = a.rstrip(b"\r\n") + fim + bloco.replace("\n", fim.decode()).encode("utf-8") + fim
        tmp = ml.with_name(ml.name + ".tmp_h416"); tmp.write_bytes(novo); assert tmp.stat().st_size == len(novo); tmp.replace(ml); assert ml.stat().st_size > len(a)
        assert ml.read_bytes().startswith(a.rstrip(b"\r\n")), "o acrescimo mexeu no que ja' estava: restaurar do backup %s" % bak.name
        print("%s: bloco da %s acrescentado | backup %s" % (nome, VER, bak.name))
    ho = NOS / ("HANDOFF_%s_CUSTODIA.md" % VER)
    if ho.exists():
        hb = ho.read_bytes(); hk = ho.with_name(ho.name + ".bak_" + stamp); hk.write_bytes(hb); assert hk.read_bytes() == hb
    assert sha(NOS / "um_absoluto_selo.json")[:16] == F["SELO16"], "o selo mudou: nao escrevo o handoff"
    tmp = ho.with_name(ho.name + ".tmp_h416"); tmp.write_bytes(handoff.encode("utf-8")); assert tmp.stat().st_size == len(handoff.encode("utf-8")); tmp.replace(ho)
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "gerencia c1 (montar_handoff_e_linhagem_v416.py)", "handoff": str(ho), "handoff_sha256": sha(ho),
           "selo_sha16": F["SELO16"], "um_py_sha16": U16, "bn": {k: v for k, v in BN.items() if k != "problemas"}, "paginas": {lg: sha(p)[:16] for lg, p in PAG.items()},
           "instalacao": F["INST"], "marcadores": sorted(corpos), "conferencia": "LIMPA", "achados_ratificados": viol_rat}
    pr = V / "RECIBO_HANDOFF_v416.json"; pt_ = pr.with_name(pr.name + ".tmp"); pt_.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8"); pt_.replace(pr)
    print("HANDOFF gravado por ultimo:", ho, "| sha16", sha(ho)[:16], "| selo", F["SELO16"], "| recibo", pr.name)
sys.exit(0 if not viol else 1)   # (sem --executar: so' a conferencia; saida 1 com violacao, para a cadeia parar)
