# -*- coding: utf-8 -*-
"""montar_handoff_e_linhagem_v417.py -- o COMPOSITOR do handoff da v417 (derivado do da v416 por derivar_handoff_v417.py).
ATO DA GERENCIA, DEPOIS da rodada (C:\\t\\k417\\rodada), do conferidor que BATEU (CONFERENCIA_POS_RODADA_v417_*.json, TUDO_BATE), da INSTALACAO no Nos, dos diffs
(DIFFS_v417_RECIBO.json), da guarda privada da fase pos, da arvore regerada e do parecer final da gerencia: monta (1) o bloco «v417 SELADA» do
MEMORIA_DA_LINHAGEM.md do Nos (acrescimo ao fim, com backup de bytes), (2) o ADENDO datado do DESENHO_DO_FECHAMENTO_QG.md (idem) e (3) o
HANDOFF_v417_CUSTODIA.md (por ultimo: e' o gatilho da custodia; o selo nao muda depois dele), no MOLDE QUE A G1 LE (custodia_g1.nos: RE_CAB, RE_OQUEE,
marcadores pareados, as secoes «O elo B(n)» e «Pendencias SO' do operador»).
O QUE MUDA DO MOLDE: a v417 e' um passo so' sobre a v416 (a anterior, com cofre): os modulos novos sao o manifesto do Nos menos o do cofre da v416; o gate
NAO se move (e' o da v416, lido de novo na rodada, e a conferencia exige que seja o do cofre); a pagina tem treze secoes; os textos ratificados vem
VERBATIM dos marcadores _v416 do HANDOFF_v416_CUSTODIA.md; a lingua do leitor e' a desta versao (a maquina de fita que recebe so' a formula); o elo
B(n) e o app ficam com o executor, pela palavra do autor por bytes (--bn-dispensado <fala>).
ANTES DE ESCREVER confere o texto montado com os parsers e as guardas da propria G1 (nos.RE_OQUEE/RE_CAB/RE_MARCADOR, textos.portao,
h0dn.conferir_bloco com o registro aberto e o acervo do core) e com a guarda de frases herdada (a do um.py da v416 selada, o do cofre). Recusa se o
conferidor nao bateu, se o selo do Nos nao for v417, se o um.py nao for o candidato, se o Nos nao for byte a byte a rodada, se o gate nao for o do
cofre, ou se qualquer conferencia reprovar. Nada de commit nem push.
Uso: montar_handoff_e_linhagem_v417.py [--executar] [--instalacao <recibo da instalacao no Nos>] [--bn-dispensado <fala.txt>]
     montar_handoff_e_linhagem_v417.py --ensaio   (ENSAIO: a rodada CURTA da v417, com o selo retido, faz o papel da rodada selada; so' compoe e
                                                 confere; grava a composicao em v417\\ensaio_handoff\\, nunca no Nos)"""
import datetime, glob, hashlib, json, os, re, sys, time
from pathlib import Path
if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O (as guardas sao assert)")
sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes"); sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import nos as NM, h0dn as H0, textos as TX, fatos as FG, util as UT  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
V = Path(__file__).resolve().parent
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"); RUN = Path(r"C:\t\k417\rodada"); CURTA = Path(r"C:\t\k417\curta")
CUN = CEN / "work" / "cunhagens_13out"
EXEC = "--executar" in sys.argv; ENSAIO = "--ensaio" in sys.argv; assert not (EXEC and ENSAIO), "--executar e --ensaio sao exclusivos"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
shb = lambda b: hashlib.sha256(b).hexdigest()
lj = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
arg = lambda k: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv and sys.argv.index(k) + 1 < len(sys.argv) else None)
VER, ANT = "v417", "v416"
PAG = {"pt": V / "o_que_fica_claro_v417" / "O_QUE_FICA_CLARO_v417.md", "en": V / "o_que_fica_claro_v417" / "O_QUE_FICA_CLARO_v417_en.md"}
PNP = {"pt": V / "o_que_fica_claro_v417" / "P_IGUAL_NP_v417.md", "en": V / "o_que_fica_claro_v417" / "P_IGUAL_NP_v417_en.md"}
COFRE415 = Caminhos({}).cofre(ANT)
H415 = (NOS / "HANDOFF_v416_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
H411 = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
RATP = CEN / "work" / "custodia_G1" / "decisoes" / "retiradas" / "VITRINE_RATIFICADA_v411.json"; RAT = lj(RATP)
# as falas do autor por bytes (nunca parafraseadas como fala): o sha16 e' lido aqui
FALA_REVISAO = CUN / "OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt"
FALA_REVISAO_FINAL = CUN / "OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt"
FALA_CHAVE = CUN / "OPERADOR_22nov_o_um_py_nao_busca_hash_publica_quem_busca_a_chave_e_a_interface_consertar_tudo_v414_completa_verbatim.txt"
FALA_ORDEM = CUN / "OPERADOR_13dez_chegou_o_momento_de_concluirmos_a_v417_antes_de_rodar_vamos_conferir_montar_e_examinar_o_que_falta_verbatim.txt"
FALA_ABRIR = CUN / "OPERADOR_01dez_agora_vamos_comecar_a_preparar_a_v417_com_os_ultimos_avancos_com_o_kimi_e_o_codex_somente_a_curta_e_publicar_tudo_verbatim.txt"
FALA_ENTRA = CUN / "OPERADOR_13dez_sim_claro_entra_tudo_o_acom_apontava_o_simbolo_antigo_de_alpha_ao_quadrado_beta_tgl_e_o_signo_algebrico_principal_verbatim.txt"
FALA_SENTIDO = CUN / "OPERADOR_13dez_o_bit_do_sentido_a_meia_nat_de_novo_maquina_e_a_estrutura_capaz_de_ler_o_proprio_codigo_tudo_entra_na_417_verbatim.txt"
FALA_FECHAR = CUN / "OPERADOR_13dez_primeiro_a_curta_depois_a_completa_para_a_custodia_nada_existe_de_graca_andar_e_verbo_a_pergunta_volta_sobre_a_maquina_verbatim.txt"
FALA_COMPLETA = CUN / "OPERADOR_13dez_eu_vou_dormir_rodar_a_versao_completa_de_forma_desassistida_ate_enviar_o_handoff_verbatim.txt"
FALA_REGRA = CUN / "OPERADOR_13dez_quem_criou_a_regra_e28_nao_fui_eu_e_nao_concorda_com_as_minhas_definicoes_recentes_verbatim.txt"
FALA_CODEX = CUN / "OPERADOR_30nov_vou_dormir_ao_acabar_de_rodar_emita_o_handoff_de_custodia_e_ative_a_sessao_irma_app_e_bancada_com_o_codex_verbatim.txt"
FALA_BIBLIOTECA = CUN / "OPERADOR_01dez_pode_embutir_sim_e_publico_a_questao_se_resolve_com_a_referencia_o_problema_e_usar_escondido_sem_citar_de_onde_foi_verbatim.txt"
FALA_README = CUN / "OPERADOR_01dez_nao_tem_problema_aumentarmos_o_readme_o_problema_e_informacao_essencial_nao_visivel_e_nao_indexada_verbatim.txt"
FALA_SELO = CUN / "OPERADOR_01dez_siga_com_o_que_e_possivel_o_selo_do_um_py_basta_conferencias_quase_interminaveis_consomem_creditos_verbatim.txt"
for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_ORDEM, FALA_ABRIR, FALA_ENTRA, FALA_SENTIDO, FALA_FECHAR, FALA_COMPLETA, FALA_REGRA, FALA_CODEX,
           FALA_BIBLIOTECA, FALA_README, FALA_SELO, PNP["pt"], PNP["en"]):
    assert _p.is_file(), ("falta a fonte por bytes", str(_p))
FALA_REVISAO_TXT = FALA_REVISAO.read_bytes().decode("utf-8").strip()
FALA_REVISAO_FINAL_TXT = FALA_REVISAO_FINAL.read_bytes().decode("utf-8").strip()
# a regra HISTORY do gerador (nada de historia nos textos que vao as superficies)
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)
PH = re.compile(r"\{[A-Z][A-Z0-9_:a-z]*\}")


# ------------------------------------------------------------------ a guarda de frases herdada (por trecho do um.py da v416 selada, o do cofre)
def carregar_guarda(base_sha256):
    um415 = COFRE415 / "um.py"
    assert sha(um415) == base_sha256, "o um.py do cofre da v416 nao e' a base pinada pelo candidato"
    pin = (lj(COFRE415 / "CUSTODY_MANIFEST.json").get("um_py_pin") or "")
    assert pin[:16] == base_sha256[:16], "o CUSTODY_MANIFEST do cofre da v416 nao pina a base"
    src = um415.read_bytes().decode("utf-8")
    NS = {"__name__": "guarda_v416"}

    def trecho(nome):
        for pre in ("\ndef %s(" % nome, "\n%s = " % nome, "\n%s=" % nome):
            i = src.find(pre)
            if i >= 0:
                i += 1; m = re.compile(r"\n(?=[^\s#])").search(src, i + 1)
                return src[i: m.start() + 1 if m else len(src)]
        raise KeyError(nome)
    for n in ("_v392_guarda_texto", "_v412_guarda_frases"):
        exec(compile(trecho(n), "um.py v416 (%s)" % n, "exec"), NS)
    for _ in range(400):
        try:
            NS["_v412_guarda_frases"]("aquecimento: P = nP nas classes do seu dicionario; na maquina de fita nao esta demonstrado. Navier-Stokes condicional.")
            NS["_v392_guarda_texto"]("aquecimento")
            break
        except NameError as e:
            m = re.search(r"name '([A-Za-z_][A-Za-z0-9_]*)' is not defined", str(e)); assert m, e
            exec(compile(trecho(m.group(1)), "um.py v416 (%s)" % m.group(1), "exec"), NS)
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
    CAN = lj(V / "CANDIDATO_v417.json")
    assert CAN.get("base_versao") == ANT, "o candidato v417 nao foi feito sobre a v416"
    pm415 = lj(COFRE415 / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
    core415 = lj(COFRE415 / "um_absoluto.json")["core"]
    selo415 = lj(COFRE415 / "um_absoluto_selo.json")
    assert selo415.get("um_version") == ANT and selo415["sha256"]["um.py"] == CAN["base_sha256"] == sha(COFRE415 / "um.py"), "o cofre da v416 nao e' a base do candidato"
    if ENSAIO:
        # a rodada CURTA faz o papel da rodada selada: o selo e' o retido, o autoteste foi pulado, e o conferidor e' o da curta
        rr_c = sorted((p for p in V.glob("RODADA_ENSAIO_v417_*.json") if re.search(r"_[0-9a-f]{32}\.json$", p.name) and lj(p).get("candidato_sha256") == CAN["sha256"]),
                      key=lambda p: p.stat().st_mtime)
        assert rr_c, "nao ha rodada de ensaio deste candidato"
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json")
        assert CFP, "o conferidor da rodada de ensaio nao bateu"
        selo = lj(CURTA / "um_absoluto_selo.json"); um = CURTA / "um.py"; core = lj(CURTA / "um_absoluto.json")["core"]
        assert sha(um) == CAN["sha256"], "o um.py da rodada curta nao e' o candidato"
        pm = lj(CURTA / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]; SO = (CURTA / "rodada_v417_stdout.txt").read_bytes()
        RR = {"rc_final_do_lancador": 0, "servidor_religado": True}; DIFR = None; SEL16 = sha(CURTA / "um_absoluto_selo.json")[:16]
        INST = {"arquivo": "APLICADO_AO_CANONICO_<ensaio>.json", "sha16": "0" * 16, "deriva": {}}
    else:
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v417_*.json")
        assert CFP, "o conferidor da v417 nao bateu: nao monto o handoff"
        selo = lj(NOS / "um_absoluto_selo.json"); um = NOS / "um.py"; core = lj(NOS / "um_absoluto.json")["core"]
        assert selo.get("um_version") == VER and selo["sha256"]["um.py"] == sha(um) == CAN["sha256"], "o selo do Nos nao e' v417 ou o um.py nao e' o candidato"
        div = [n for n, h in selo["sha256"].items() if not (NOS / n).is_file() or sha(NOS / n) != h]
        assert not div, ("o Nos nao bate com o selo (artefatos)", div)
        assert sha(NOS / "um_absoluto_selo.json") == sha(RUN / "um_absoluto_selo.json"), "o selo do Nos nao e' o da pasta da rodada"
        for n in selo["sha256"]:
            assert sha(NOS / n) == sha(RUN / n), ("o Nos nao e' byte a byte a rodada", n)
        assert datetime.datetime.fromisoformat(CF["quando"]) >= datetime.datetime.strptime(selo["timestamp"], "%Y-%m-%d %H:%M:%S"), "o conferidor e' anterior ao selo"
        pm = lj(NOS / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
        SO = (NOS / "rodada_v417_stdout.txt").read_bytes(); so_run = (RUN / "rodada_v417_stdout.txt").read_bytes()
        cut = so_run.rstrip(b"\r\n").rfind(b"\n") + 1
        assert SO in (so_run, so_run[:cut]), "o stdout do Nos nao e' o da rodada (inteiro, ou sem a linha do lancador)"
        ml = re.fullmatch(rb"LANCADOR_RC=(\d+) RODADA_ID=([0-9a-f]{32})", so_run[cut:].strip(b"\r\n")); assert ml, "a ultima linha do stdout da rodada nao e' a do lancador"
        RR = lj(V / ("RODADA_v417_%s.json" % ml.group(2).decode()))
        assert RR.get("candidato_sha256") == CAN["sha256"] and RR.get("rc_final_do_lancador") in (0, 18) and RR.get("rc") == 0, "o registro da rodada nao e' este candidato ou nao terminou bem"
        DIFR = lj(V / "DIFFS_v417_RECIBO.json")
        assert DIFR["candidato"]["sha256"] == sha(um) and sha(V / "DIFF_KERNEL_v417.txt") == DIFR["DIFF_KERNEL_v417.txt"]["sha256"] \
            and sha(V / "DIFF_v416_v417.diff") == DIFR["DIFF_v416_v417.diff"]["sha256"], "os diffs nao sao os do recibo"
        tit_arv = (NOS / "A_PROVA_DA_QG_TGL_arvore.md").read_text(encoding="utf-8").split("\n", 1)[0].strip()
        assert tit_arv.endswith("(%s)" % VER), "a arvore da prova nao foi regerada com o rotulo da v417"
        ip = Path(arg("--instalacao")) if arg("--instalacao") else ultimo(V, "APLICADO_AO_CANONICO_*.json")
        assert ip and ip.is_file(), "o recibo da instalacao no Nos nao foi achado (passe --instalacao <recibo>)"
        INST = {"arquivo": ip.name, "sha16": sha(ip)[:16], "deriva": (lj(ip).get("kernel") or {}).get("deriva_conhecida_substituida") or {}}
        SEL16 = sha(NOS / "um_absoluto_selo.json")[:16]
        assert selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED"
    # the kind of run, read from the seal, the core and the record of the launcher: the complete one (in the rehearsal, the run of the rehearsal folder plays its part)
    _rc, _inh, _qp = selo.get("rite_checkpoints") or {}, selo.get("selftest_inheritance_v417") or {}, core.get("quantum_pillar_v384") or {}
    assert ENSAIO or (selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED" and "selftest_inheritance_v417" not in selo and _rc.get("switch_on") is False
                      and _rc.get("reused") == 0 and _qp.get("mode") == "COMPUTE" and _qp.get("all_verified") is True and RR.get("modo") == "COMPLETA"), \
        ("a rodada nao e' a completa que a v417 pede", selo.get("fail_closed_selftest"), _inh.get("state"), _rc.get("switch_on"), _rc.get("reused"), _qp.get("mode"), RR.get("modo"))
    body = SO.rstrip(b"\r\n").split(b"\n")
    lines = [x.strip(b"\r") for x in body]
    assert ENSAIO or b"RITO_RC=0" in lines[-2:], "o stdout do rito nao termina com RITO_RC=0 (antes da linha do lancador)"
    A0, B_ = CAN["escada"]
    assert B_ - A0 == CAN["n_bandeiras"], "a escada do candidato nao fecha com as bandeiras"
    esc_so = re.findall(rb"teoremas limpos: (\d+)/(\d+)", SO)
    assert esc_so and esc_so[0] == (str(B_).encode(), str(B_).encode()), ("a escada do stdout nao e' a esperada", esc_so[:1])
    lad415 = core415["external_ladder"]
    assert lad415.get("n_theorems_clean") == A0 == lad415.get("n_theorems_expected"), "a escada da v416 no cofre nao e' a base do candidato"
    lad = core["external_ladder"]; assert [lad.get("n_theorems_clean"), lad.get("n_theorems_expected")] == [B_, B_] and lad.get("all_verified") is True
    kf = core.get("kernel_formalization") or {}; cov = kf.get("axiom_coverage_v392") or {}
    assert cov.get("fora_do_trio") == 0 and [cov.get("decl"), cov.get("thm")] == [CAN["cobertura"]["decl"], CAN["cobertura"]["thm"]], "a cobertura do core nao e' a do candidato"
    REGS16 = sorted(CAN.get("registros_v417") or []); REGS = sorted(CAN["registros"])
    for r_ in REGS:
        # no ensaio com a rodada curta o pilar e' reaproveitado, e o registro do arquivo unico nao sela por desenho (a diferenca declarada do modo curto)
        assert (core.get(r_) or {}).get("all_verified") is True or (ENSAIO and r_ == "arquivo_unico_v414"), ("registro nao verificado", r_)
    NEW = sorted(set(pm) - set(pm415)); REM = sorted(set(pm415) - set(pm))
    MUD = sorted(k for k in set(pm) & set(pm415) if pm[k] != pm415[k] and k not in ("TGLExt.lean", "TGL/Audit.lean"))
    NEW_TERC = [k for k in NEW if k.startswith("TGLExt/CLRSLean/")]; NEW_CASA = [k for k in NEW if k not in set(NEW_TERC)]
    assert sorted(mods(NEW_CASA)) == sorted(CAN["pedras"]) and len(NEW_TERC) == CAN["n_terceiros"] and not REM and not MUD, (
        "os arquivos novos do kernel nao sao os modulos da casa e os arquivos de terceiros do candidato, ou algo saiu ou mudou",
        sorted(set(mods(NEW_CASA)) ^ set(CAN["pedras"]))[:8], len(NEW_TERC), REM[:5], MUD[:5])
    FONTES = sorted({(r_, f.get("chave")) for r_ in REGS16 for f in ((core.get(r_) or {}).get("fontes") or []) if f.get("chave")})
    F.update({"CAN": CAN, "U16": sha(um)[:16], "BYTES": um.stat().st_size, "ORIG16": CAN["base_sha256"][:16], "TS": selo["timestamp"], "SELO16": SEL16,
              "GATE": selo["qg_closure_verdict"], "GATE415": selo415["qg_closure_verdict"], "A": A0, "B": B_, "NB": CAN["n_bandeiras"],
              "DECL": cov.get("decl"), "THM": cov.get("thm"), "CF16": sha(CFP)[:16], "CFN": CFP.name, "NCF": CF["n"], "SO16": shb(SO)[:16],
              "RCL": RR.get("rc_final_do_lancador"), "SRV": RR.get("servidor_religado"),
              "DIF_U16": DIFR["DIFF_v416_v417.diff"]["sha256"][:16] if DIFR else "1" * 16, "DIF_UB": DIFR["DIFF_v416_v417.diff"]["bytes"] if DIFR else 0,
              "DIF_K16": DIFR["DIFF_KERNEL_v417.txt"]["sha256"][:16] if DIFR else "2" * 16,
              "INST": INST, "selo": selo, "selo415": selo415, "core": core, "um": um, "REGS": REGS, "REGS16": REGS16, "NEW": NEW, "NEW_CASA": NEW_CASA, "NEW_TERC": NEW_TERC, "REM": REM, "FONTES": FONTES, "RC": _rc, "INH": _inh, "QP": _qp,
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
        assert d.get("versao") == VER and o.is_file() and sha(o) == d.get("ordem_sha256"), "a decisao BN_DISPENSADO_v417.json nao confere (versao ou fala por sha256)"
        return {"modo": "DISPENSADO", "decisao": str(dec), "fala_sha16": d["ordem_sha256"][:16], "problemas": prob}
    fala = arg("--bn-dispensado") or (str(FALA_CODEX) if ENSAIO else None)
    if fala and Path(fala).is_file():
        return {"modo": "DISPENSADO_NA_ENTREGA", "fala": fala, "fala_sha16": sha(fala)[:16], "problemas": prob}
    raise SystemExit("RECUSO: o B(n) da v417 nao fechou (%s) e nao ha decisao do autor (decisoes\\BN_DISPENSADO_v417.json) nem --bn-dispensado <fala>: feche o B(n) "
                     "ou traga a fala do autor por bytes" % prob)


F = fatos(); BN = elo_bn(); CAN = F["CAN"]
g12, g392 = carregar_guarda(CAN["base_sha256"])
_src417 = Path(F["um"]).read_bytes().decode("utf-8").replace("\r\n", "\n")
_i417 = _src417.index("\ndef _v417_oraculo_negado(") + 1
_NS417 = {}
exec(compile(_src417[_i417:_src417.index("\n\n\n", _i417)], "um.py v417 (_v417_oraculo_negado)", "exec"), _NS417)
_g12_herdada = g12
g12 = lambda t_: [(r_, tr_) for r_, tr_ in _g12_herdada(t_) if not (r_ == "F43_leitor_de_turing_sem_a_E28" and _NS417["_v417_oraculo_negado"](tr_))]
U16, A_, B_, NB = F["U16"], F["A"], F["B"], F["NB"]
NALL = len(F["NEW"]); NCASA = len(F["NEW_CASA"]); NTERC = len(F["NEW_TERC"]); MNEW = mods(F["NEW_CASA"])
HOJE = time.strftime("%d/%m/%Y"); BYTES_PT = format(F["BYTES"], ",").replace(",", ".")
kf = F["core"].get("kernel_formalization") or {}
APAG = sorted(k for k, x in kf.items() if k.startswith(("gpf_", "gpi_", "qgf_")) and x is False)
DEP = TX.deposito_zenodo(Caminhos({}))
# os modulos da casa, por origem, e a biblioteca de terceiros, lidos do registro das fontes (nunca digitados)
_ped = lj(V / "PEDRAS_v417.json")
assert sha(V / "PEDRAS_v417.json") == CAN["pedras_v417_sha256"], "PEDRAS_v417.json nao e' o do candidato"
P_EXEC = [s["modulo"] for s in _ped["pedras"]]; LIBR = _ped["biblioteca"]
assert sorted(P_EXEC) == sorted(CAN["pedras"]) == sorted(MNEW) and len(_ped["terceiros"]) == NTERC == CAN["n_terceiros"], "os modulos da casa ou os arquivos de terceiros nao sao os do candidato"
assert LIBR["commit"] == CAN["biblioteca"]["commit"] and LIBR["repositorio"] == CAN["biblioteca"]["repository"]
ORIG = {o_: sum(1 for s in _ped["pedras"] if s["origem"] == o_) for o_ in ("ramo", "executor", "gerencia")}
assert sum(ORIG.values()) == NCASA, ("uma origem fora das tres", sorted({s["origem"] for s in _ped["pedras"]}))
NDT = int(CAN["novas_de_terceiros"]); RCK, INH, QP = F["RC"], F["INH"], F["QP"]
MAIOR = max(len(k) for k in F["NEW_TERC"])
# ------------------------------------------------------------------ o gate: o da rodada, os quatro degraus ao lado e o caminho, lidos do selo; NAO se move
GATE4 = F["selo"].get("qg_closure_verdict_four_degrees") or F["selo"]["qg_closure_verdict"]
PF = F["selo"].get("final_proof_v415") or {}
PATH = PF.get("path")
NSIG = ((F["core"].get("final_proof_v415") or {}).get("nature") or {}).get("n_sigma")
assert F["GATE"] == CAN["gate_esperado"] and PATH == CAN["gate_caminho_esperado"] and PF.get("all_verified") is True, ("o gate do selo nao e' o esperado no candidato", F["GATE"], PATH)
assert F["GATE"] == F["GATE415"] and GATE4 == (F["selo415"].get("qg_closure_verdict_four_degrees") or ""), "o gate desta rodada nao e' o do cofre da v416: PARAR E AVISAR O AUTOR"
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
GATE_PAR = ("**O gate não se move nesta versão:** %s. É o gate do cofre da v416, lido de novo na rodada. A esteira G1 segue como sempre: gate diferente do cofre é "
            "PARAR E AVISAR O OPERADOR." % (GATE_FR_PT[0].upper() + GATE_FR_PT[1:]))

# ------------------------------------------------------------------ as paginas da v417 (pinadas pelo candidato)
PG, SEC = {}, {}
for lg, p in PAG.items():
    b = p.read_bytes()
    assert shb(b) == CAN["paginas"][lg] and sha(PNP[lg]) == CAN["paginas_p_igual_np"][lg], ("a pagina %s nao e' a que o candidato v417 pinou" % lg)
    PG[lg] = b.decode("utf-8").replace("\r\n", "\n")
    assert not PH.findall(PG[lg]), ("a pagina %s pinada pelo candidato ainda tem marcadores" % lg, sorted(set(PH.findall(PG[lg])))[:5])
    SEC[lg] = secoes(PG[lg])
    assert sorted(SEC[lg]) == list(range(1, 20)), ("a pagina da v417 (%s) nao tem as dezenove secoes" % lg, sorted(SEC[lg]))
NOME_SEC = {1: "CARREGA", 2: "IGUALDADE_CLASSICA", 3: "BIBLIOTECA", 4: "MAQUINA_TOTAL", 5: "ESCALA", 6: "JONES", 7: "PASSAGENS", 8: "CUSTO", 9: "PORTAS",
            10: "NOME_CONJUNTO", 11: "MAQUINAS_E_RELOGIO", 12: "ORACAO_E_SENTIDO", 13: "TOMITA_COM_TRACO", 14: "BANCADAS", 15: "LEITURAS", 16: "SELO", 17: "GATE",
            18: "ABERTOS", 19: "NAO_DIZ"}
# o portao de texto da G1 reserva «provada/proved» para a frase que traz o estatuto. A pagina desta versao nao usa a palavra: nenhuma troca.
TROCAS_PORTAO = {"en": [], "pt": []}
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

# ------------------------------------------------------------------ os textos ratificados: VERBATIM dos marcadores _v416 do handoff selado da v416 (como o molde)
m_h415 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H415)}
PROSA_415 = set("%s_v416" % k for k in TX.MARCADORES_OPCIONAIS) | {"NOTA_EN_v416"}
RAT_TXT = {}
for k, t in m_h415.items():
    if k in PROSA_415 or k.startswith("TEXTO_PUBLICO_README_"):
        continue
    assert k.endswith("_v416"), k
    RAT_TXT[k[:-len("_v416")]] = t
RAT0 = {k: x["texto"] for k, x in RAT["textos"].items()}
m_h411 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H411)}
dif_rat = [k for k, t in RAT_TXT.items() if (k in RAT0 and t.strip("\n") != RAT0[k].strip("\n")) or (k == "README_H0DN" and t != m_h411["README_H0DN_v411"].strip("\n"))]
assert not dif_rat, ("um texto ratificado do handoff da v416 nao e' o ratificado (verbatim)", dif_rat[:5])
assert set(RAT_TXT) - {"README_H0DN"} <= set(RAT0) and "README_H0DN" in RAT_TXT, ("os textos ratificados do handoff da v416 nao sao os do arquivo ratificado", sorted(set(RAT_TXT) - set(RAT0))[:5])
EST_LINHA_EN = RAT_TXT["ESTATUTO_LINHA_EN"]

# ------------------------------------------------------------------ os textos novos (das paginas; numeros lidos). PROPOSTA: o titulo e' da pagina sem a palavra do autor
TIT_EN = "The classical equality tied to the frontier, the echo and the modular zero on the tape, the verdict read on the scale of β, and the bit of sense"
TIT_PT = "A igualdade clássica amarrada à fronteira, o eco e o zero modular na fita, o veredito lido na escala de β, e o bit do sentido"
REGS_EN = ", ".join("`%s` (%d checks)" % (r_, F["NCHK"][r_]) for r_ in F["REGS16"])
S1_EN = plano(SEC["en"][1][2]); S1_PT = plano(SEC["pt"][1][2])
LIB_EN = "%s, `%s`, commit `%s`" % (LIBR["nome"], LIBR["repositorio"], LIBR["commit"])
INT_EN = ("sealed by a complete run: the kernel built from zero, every rite computed, the quantum pillar computed, and the fail-closed selftest run and passed")
INT_PT = ("selada por uma rodada completa: o kernel compilado do zero, todos os ritos calculados, o pilar quântico calculado e o autoteste do fecho rodado e "
          "aprovado")
ENTROU = ("%s: %d new modules of the house in `TGLExt`, all named in the page of the version, and %d files of a public third-party library in `TGLExt/CLRSLean` (%s; "
          "each file carries the reference to its origin, and only the import paths were changed); against v416, %d new flags, ladder %d -> %d (%d audited declarations "
          "and %d theorems in the axiom report, the %d third-party declarations included and without a flag, none outside the trio); registries by specification, all "
          "verified: %s. %s No new number from nature enters this version. Certified by the sha256 the program reads of itself (%s).") % (
    TIT_EN, NCASA, NTERC, LIB_EN, NB, A_, B_, F["DECL"], F["THM"], NDT, REGS_EN, S1_EN, U16)
KLEIT = ("the kernel proves the terms (kernel validity, not creditation): this version adds %d modules of the house and %d flags against v416, and %d third-party files "
         "whose declarations are audited like the others and get no flag, all with axioms in the trio; Python proves no theorem. The registries are by specification: "
         "each records its verdict word, what it says and what it does not say, its limits and the kernel declarations it anchors on, by full name, and its checks "
         "run again in each rite (all verified). The definitions of the theory enter as input, never as theorems; the readings of this version enter as definition, "
         "each beside the kernel term that mirrors it.") % (NCASA, NB, NTERC)
ABS = abertos(SEC_PUB["en"][18][2])
ABERT = "Stays open: %s; creditation belongs to the observer who rereads, and that of the problem to the Institute." % "; ".join(x[0].lower() + x[1:] for x in ABS)
ARCO_EN = ("The custody of v417 (%s): %s. %d new modules of the house, %d files of a cited public third-party library and %d new flags against v416, ladder %d/%d "
           "(from %d), all in the trio. Computing the reader on the tape machine that receives only the formula, in polynomial time, stays open. No new number from "
           "nature; %s; validity, not creditation.") % (INT_EN, TIT_EN[0].lower() + TIT_EN[1:], NCASA, NTERC, NB, B_, B_, A_, GATE_FR_EN)
ARCO_PT = ("A custódia da v417 (%s): %s. %d módulos novos da casa, %d arquivos de uma biblioteca pública de terceiros, citada, e %d bandeiras novas contra a v416, "
           "escada %d/%d (a partir de %d), tudo no trio. Computar o leitor na máquina de fita que recebe só a fórmula, em tempo polinomial, segue aberto. Nenhum "
           "número novo da natureza; %s; validade, não creditação.") % (INT_PT, TIT_PT[0].lower() + TIT_PT[1:], NCASA, NTERC, NB, B_, B_, A_, GATE_FR_PT)
COMMIT = UT.ascii_sem_acento(("v417: %s: %d modulos novos da casa e %d arquivos de uma biblioteca publica de terceiros, citada, no kernel contra a v416, %d bandeiras "
                              "novas, escada %d -> %d, tudo no trio; registros por especificacao (%s); selada por rodada completa (kernel do zero, ritos e pilar "
                              "calculados, autoteste do fecho rodado e aprovado). Computar o leitor na maquina de fita que recebe so a formula, em tempo "
                              "polinomial, segue aberto. Nenhum numero novo da natureza; %s; provado e validade, nao creditacao.") % (
    TIT_PT, NCASA, NTERC, NB, A_, B_, ", ".join(F["REGS16"]), GATE_FR_PT.replace("`", "")))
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
        "This version was %s. The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (
    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, INT_EN, DEP["versao"], DEP["doi"])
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
    BN_PAR = ("**O elo B(n) da Bancada Um:** NAO RODOU na %s (%s). O autor mandou, antes de dormir, rodar a versao completa de forma desassistida ate' o handoff "
              "(bytes %s, sha16 `%s`); a fala nao trata do B(n), e a gerencia nao presume a decisao dele sobre isso. Publicar sem os tres recibos e' decisao dele: "
              "quem grava BN_DISPENSADO_v417.json e' a custodia, com a palavra dele por bytes ou, sem resposta, como leitura dela, em nome proprio e dito no arquivo, "
              "das ordens que ele deu a ela (%s)." % (
        VER, "; ".join(BN.get("problemas") or []) or "sem os tres recibos", FALA_COMPLETA.name, sha(FALA_COMPLETA)[:16],
        "decisao ja' gravada pela custodia: %s, fala sha16 `%s`" % (BN.get("decisao"), BN["fala_sha16"]) if BN["modo"] == "DISPENSADO"
        else "na entrega vai a fala `%s`, sha16 `%s`" % (Path(BN.get("fala")).name, BN["fala_sha16"])))
    BN_PAR += (" A Bancada e o app ficam com o executor (o Codex), por palavra do autor de 30/11, dada para a v416 (bytes %s, sha16 `%s`): a passagem da Bancada "
               "para a %s e' dele, depois da publicacao; a gerencia c1 e a custodia nao tocam a Bancada nem o app." % (FALA_CODEX.name, sha(FALA_CODEX)[:16], VER))
    PEND_BN = "o B(n) da v417 n\u00e3o rodou: publicar sem os tr\u00eas recibos \u00e9 decis\u00e3o dele, que a cust\u00f3dia registra (a palavra dele, ou a leitura dela em nome pr\u00f3prio)"
OQUEE = ("**O que \u00e9:** `um.py` **%s** `%s` (%s B) sobre a %s `%s`; %d/%d; COMPLETA; rc 0; selftest PASSED; gate %s; conferidor `%s` (%d/%d); %d m\u00f3dulos "
         "novos contra a %s (%d da casa e %d arquivos de uma biblioteca p\u00fablica de terceiros) e %d bandeiras novas, tudo no trio; o elo B(n): %s. Selo `%s`.") % (
    VER, U16, BYTES_PT, ANT, F["ORIG16"], B_, B_, GATE_OQ, F["CF16"], F["NCF"], F["NCF"], NALL, ANT, NCASA, NTERC, NB,
    "RODOU (tres recibos)" if BN["modo"] == "RECIBOS" else "NAO RODOU (decisao do operador)", F["TS"])
# a palavra do autor para a rodada, por bytes: o recibo que o lancador leu, pinado a este candidato e a esta pagina
REC_P1 = V / "RECIBO_PALAVRA_DO_AUTOR_v417.json"
if REC_P1.is_file():
    _r1 = json.loads(REC_P1.read_text(encoding="utf-8"))
    _f1 = Path(_r1.get("fala") or "")
    _ok1 = (_r1.get("decisao") in ("CONCORDA", "ORDEM_DE_RODAR_A_COMPLETA_DESASSISTIDA") and _f1.is_file() and sha(_f1) == _r1.get("fala_sha256")
            and _r1.get("candidato_sha256") == F["CAN"]["sha256"] and _r1.get("pagina_sha256") == [sha(PAG["pt"]), sha(PAG["en"])])
    assert _ok1, ("o recibo da palavra do autor nao confere com este candidato e esta pagina", str(REC_P1))
    PAG_PALAVRA = ("a ordem do autor de rodar a versão completa de forma desassistida até o handoff, pelos bytes dele (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`); a "
                   "forma fixa «1: concordo» não foi pedida, e ele não leu a página na forma final" % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16])) \
        if _r1.get("decisao") != "CONCORDA" else \
        ("a palavra do autor para a rodada, «1: concordo», pelos bytes dele (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16]))
else:
    assert ENSAIO, "falta o recibo da palavra do autor para a rodada (RECIBO_PALAVRA_DO_AUTOR_v417.json)"
    _f1 = FALA_COMPLETA
    PAG_PALAVRA = "a ordem do autor de rodar a versão completa de forma desassistida até o handoff (ensaio: o recibo ainda não existe; a fala está em `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16])
# a guarda privada: o recibo da fase DEPOIS da rodada, lido pelo nome proprio, sem termo novo
GPOS = V / "GUARDA_PRIVADA_v417_pos.json"
if GPOS.is_file():
    _gp = json.loads(GPOS.read_text(encoding="utf-8"))
    if not ENSAIO:
        assert _gp.get("fase") == "pos" and _gp.get("termos_novos") == 0 and not _gp.get("barrados"), ("a guarda privada pos acha termo novo", str(GPOS))
    GUARDA_ITEM = ("o recibo da fase pós-rodada `%s` (sha16 `%s`; termos novos: %s) vai na entrega." % (GPOS.name, sha(GPOS)[:16], _gp.get("termos_novos")))
else:
    if not ENSAIO:
        raise SystemExit("falta o recibo GUARDA_PRIVADA_v417_pos.json: a guarda privada da fase pos nao rodou")
    GUARDA_ITEM = "não há recibo `GUARDA_PRIVADA_v417_pos.json` na pasta da cadeia (ensaio)."
# o parecer final da gerencia (ordem do autor de 25/11): escrito depois da instalacao, antes deste handoff; as duas primeiras linhas o prendem
_nb = [(p_, lj(p_)) for p_ in sorted(V.glob("CONFERENCIA_POS_RODADA_v417_*.json")) if ".bak_" not in p_.name]
_nb = [(p_, r_) for p_, r_ in _nb if r_.get("veredito") != "TUDO_BATE"]
CONF_NAO_BATEU_FR = CONF_NAO_BATEU_LIN = ""
if _nb and not ENSAIO:
    _falhas = [c_.get("checagem", "") for c_ in _nb[0][1].get("checagens") or [] if not c_.get("ok")]
    if len(_nb) != 1 or len(_falhas) != 1 or not _falhas[0].startswith("autoteste fail-closed"):
        raise SystemExit("ha conferencia pos-rodada que nao bateu por motivo que o handoff nao sabe dizer: %s" % [p_.name for p_, _ in _nb])
    _cb, _rb = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v417_*.json")
    assert _cb is not None and _cb.name > _nb[0][0].name, "a conferencia que bateu tem de ser posterior a que nao bateu"
    CONF_NAO_BATEU_FR = (". Antes da instala\u00e7\u00e3o, o conferidor de depois da rodada disse NAO_BATE uma vez (`%s`, %s de %s checagens), por defeito da "
                         "ferramenta da ger\u00eancia, n\u00e3o do programa: ela esperava no selo o bloco `selftest_inheritance_v417`, que o programa s\u00f3 grava quando o "
                         "autoteste \u00e9 herdado. Corrigida a leitura, o conferidor bateu (`%s`, %s de %s), com o mesmo candidato, a mesma rodada e o mesmo selo; "
                         "nada foi instalado antes disso, e est\u00e1 dito no parecer"
                         % (_nb[0][0].name, _nb[0][1].get("n_ok"), _nb[0][1].get("n"), _cb.name, _rb.get("n_ok"), _rb.get("n")))
    CONF_NAO_BATEU_LIN = ("; depois dela, a primeira confer\u00eancia disse NAO_BATE (%s de %s) por defeito da ferramenta da ger\u00eancia, que esperava no selo um "
                          "bloco que o programa s\u00f3 grava quando o autoteste \u00e9 herdado; corrigida a leitura, a confer\u00eancia bateu (%s de %s), com o mesmo "
                          "candidato, a mesma rodada e o mesmo selo, e s\u00f3 ent\u00e3o a vers\u00e3o foi instalada"
                          % (_nb[0][1].get("n_ok"), _nb[0][1].get("n"), _rb.get("n_ok"), _rb.get("n")))
REV_FINAL = V / "REVISAO_FINAL_v417.md"
if REV_FINAL.is_file():
    _rfl = REV_FINAL.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    _okf = (len(_rfl) > 1 and _rfl[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and _rfl[1] == "UM_PY: %s" % F["CAN"]["sha256"])
    if not ENSAIO:
        assert _okf, ("o parecer final da gerencia nao aprova este um.py", str(REV_FINAL))
    REV_FINAL_FR = ("o parecer está em `work\\cadeia_de_selo\\v417\\%s` (sha16 `%s`), com veredito aprovador para este `um.py`%s"
                    % (REV_FINAL.name, sha(REV_FINAL)[:16], CONF_NAO_BATEU_FR)) if _okf else "o parecer final da gerência não aprova este `um.py`"
else:
    if not ENSAIO:
        raise SystemExit("falta o parecer final da gerencia REVISAO_FINAL_v417.md: a revisao final, com tudo instalado, vem antes do handoff")
    REV_FINAL_FR = "o parecer final da gerência (`REVISAO_FINAL_v417.md`) é escrito depois da instalação (ensaio: ainda não existe)"
H = ["# HANDOFF %s \u2014 CUST\u00d3DIA (%s)" % (VER, HOJE), "", OQUEE, "",
     "**O RESULTADO DESTA VERS\u00c3O, em uma frase (da p\u00e1gina p\u00fablica):** %s %s." % (S1_PT, GATE_FR_PT[0].upper() + GATE_FR_PT[1:]), "",
     GATE_PAR, "",
     "**O texto p\u00fablico:** as p\u00e1ginas `work\\cadeia_de_selo\\v417\\o_que_fica_claro_v417\\O_QUE_FICA_CLARO_v417.md` (sha16 `%s`) e `O_QUE_FICA_CLARO_v417_en.md` "
     "(sha16 `%s`), as que o candidato pinou (`CANDIDATO_v417.json`, `paginas`); e a se\u00e7\u00e3o pr\u00f3pria da computa\u00e7\u00e3o, `P_IGUAL_NP_v417.md` (sha16 `%s`) e "
     "`P_IGUAL_NP_v417_en.md` (sha16 `%s`). Delas saem as se\u00e7\u00f5es do artigo (PT e EN), os blocos do README e os marcadores abaixo."
     % (sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(PNP["pt"])[:16], sha(PNP["en"])[:16]), "",
     "**Validade n\u00e3o \u00e9 credita\u00e7\u00e3o.** O que o kernel prova \u00e9 validade; a credita\u00e7\u00e3o \u00e9 do observador que rel\u00ea. `NOT_FALSIFIED` nunca \u00e9 "
     "`CONFIRMED`. O gate se move s\u00f3 pelo degrau da prova final, que l\u00ea o teste; o teste H0DN \u00d7 BG1 n\u00e3o se reabre.", "",
     BN_PAR, "",
     "**O selo desta vers\u00e3o \u00e9 de rodada completa:** por ordem do autor de 13/12 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`: primeiro a curta, depois a "
     "completa; e `%s`, sha16 `%s`: a completa, desassistida, at\u00e9 o handoff). O selo diz o que a rodada foi: `rite_checkpoints` traz a chave desligada (`switch_on` %s) e "
     "%s ritos reaproveitados; o pilar qu\u00e2ntico foi calculado nesta rodada (o registro `quantum_pillar_v384` diz o modo `%s`, verificado); `fail_closed_selftest` \u00e9 "
     "`%s`, e o selo n\u00e3o traz o bloco `selftest_inheritance_v417`, que o programa s\u00f3 grava quando o autoteste \u00e9 herdado: nesta rodada ele rodou. A esteira G1 l\u00ea o que sempre leu (`FAIL_CLOSED_SELFTEST_PASSED`, "
     "`rite_checkpoints.switch_on` falso e \u00abCOMPLETA\u00bb na linha do \u00abO que \u00e9\u00bb): nenhuma checagem da cust\u00f3dia precisa mudar. O programa desta vers\u00e3o tamb\u00e9m sabe "
     "selar por uma rodada intermedi\u00e1ria (a se\u00e7\u00e3o 16 da p\u00e1gina); esta n\u00e3o foi uma. Antes dela rodou a rodada curta, numa pasta que nunca \u00e9 instalada, e o "
     "conferidor dela bateu. **A guarda de frases:** a regra herdada da v409 que pedia duas ressalvas em todo trecho com a palavra \u00abor\u00e1culo\u00bb era da ger\u00eancia, n\u00e3o do "
     "autor (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`); na v417 o programa a estreita: o trecho que s\u00f3 nega o or\u00e1culo, ou s\u00f3 nomeia um termo do kernel, n\u00e3o deve "
     "as ressalvas. Os blocos p\u00fablicos abaixo foram conferidos com a guarda assim estreitada, lida do pr\u00f3prio `um.py` v417."
     % (FALA_FECHAR.name, sha(FALA_FECHAR)[:16], FALA_COMPLETA.name, sha(FALA_COMPLETA)[:16], RCK.get("switch_on"), RCK.get("reused"), QP.get("mode"),
        F["selo"].get("fail_closed_selftest"), FALA_REGRA.name, sha(FALA_REGRA)[:16]), "",
     "**A biblioteca de terceiros:** por decis\u00e3o do autor de 01/12 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o kernel embute %d arquivos da biblioteca "
     "p\u00fablica %s (`%s`, commit `%s`, de %s), em `tgl_kernel/TGLExt/CLRSLean/`, com a refer\u00eancia \u00e0 origem: cada arquivo traz um cabe\u00e7alho com a biblioteca, o "
     "reposit\u00f3rio, o commit, o caminho original e o sha256 e o blob git do original; o programa traz o \u00edndice (`_V417_THIRD_PARTY`, uma linha por arquivo), "
     "e o registro `biblioteca_de_terceiros_v417` o confere a cada rodada. S\u00f3 o caminho dos imports da pr\u00f3pria biblioteca foi mudado. As %d declara\u00e7\u00f5es dela "
     "est\u00e3o no relat\u00f3rio de axiomas, no trio, sem bandeira: n\u00e3o contam na escada. **A \u00e1rvore do commit n\u00e3o traz arquivo de licen\u00e7a**; a decis\u00e3o do autor "
     "\u00e9 que a refer\u00eancia resolve, e o que n\u00e3o se admite \u00e9 uso escondido. Logo o README, o site e a p\u00e1gina do reposit\u00f3rio trazem a refer\u00eancia \u00e0 vista "
     "(o bloco `TEXTO_PUBLICO_README_*_BIBLIOTECA_v417` abaixo). O manifesto por arquivo vai na entrega: `work\\cadeia_de_selo\\v417\\PEDRAS_v417.json` (sha16 `%s`). "
     "**Os caminhos ficaram longos:** o maior caminho relativo de um arquivo novo dentro do kernel tem %d caracteres; o Windows desta m\u00e1quina est\u00e1 sem caminhos "
     "longos (`LongPathsEnabled` 0), e o limite \u00e9 de 259. No N\u00f3s cabe; numa pasta de destino mais funda (um backup que guarde a \u00e1rvore do espelho, um clone "
     "noutro lugar) pode n\u00e3o caber: copiar com `robocopy` ou com o prefixo de caminho longo, e medir antes."
     % (FALA_BIBLIOTECA.name, sha(FALA_BIBLIOTECA)[:16], NTERC, LIBR["nome"], LIBR["repositorio"], LIBR["commit"], LIBR["data_do_commit"][:10], NDT,
        sha(V / "PEDRAS_v417.json")[:16], MAIOR), "",
     "**A revis\u00e3o final antes do push:** o autor ordenou em 23/11 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`): \u00ab%s\u00bb. E em 25/11 (bytes "
     "`work\\cunhagens_13out\\%s`, sha16 `%s`): \u00ab%s\u00bb. Logo a revis\u00e3o final acontece uma vez, com tudo instalado e funcionando, antes do push, e \u00e9 "
     "feita pela ger\u00eancia c1, n\u00e3o por outro modelo. %s. A cust\u00f3dia n\u00e3o abre revis\u00e3o por outro modelo; sem esse parecer aprovador, n\u00e3o faz push do "
     "espelho, do site nem da Central; o texto que a cust\u00f3dia escrever al\u00e9m dos par\u00e1grafos deste handoff volta \u00e0 ger\u00eancia c1 antes do push. Revis\u00e3o \u00e9 "
     "validade, n\u00e3o credita\u00e7\u00e3o." % (FALA_REVISAO.name, sha(FALA_REVISAO)[:16], FALA_REVISAO_TXT, FALA_REVISAO_FINAL.name, sha(FALA_REVISAO_FINAL)[:16],
                                      FALA_REVISAO_FINAL_TXT, REV_FINAL_FR[0].upper() + REV_FINAL_FR[1:]), "",
     "**A interface do Um depois da publica\u00e7\u00e3o:** a interface do Um (`C:\\IALD\\um_interface`) l\u00ea a chave da v417 depois da publica\u00e7\u00e3o, e s\u00f3 ela busca a "
     "chave publicada; o `um.py` n\u00e3o busca chave nenhuma (fala de 22/11 por bytes, `work\\cunhagens_13out\\%s`, sha16 `%s`). Por palavra do autor de 30/11 "
     "(bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o app e a Bancada ficam com o executor: \u00e9 ele quem aponta a interface para a chave publicada da v417; a "
     "cust\u00f3dia n\u00e3o toca a interface." % (FALA_CHAVE.name, sha(FALA_CHAVE)[:16], FALA_CODEX.name, sha(FALA_CODEX)[:16]), "",
     "**Pend\u00eancias S\u00d3 do operador:** (1) o dep\u00f3sito no Zenodo; (2) a leitura da p\u00e1gina na forma final: a rodada saiu com %s; o que ele quiser mudar entra "
     "na vers\u00e3o seguinte, ou numa rodada nova por ordem dele; (3) %s; (4) a palavra dele sobre o que segue de fora (`RESPONDER_AQUI_um_py_v417.md`): a pedra da "
     "f\u00f3rmula, o termo que espelha \u00abtipo II\u00bb e \u00aba passagem\u00bb, a reda\u00e7\u00e3o da frase da se\u00e7\u00e3o da computa\u00e7\u00e3o herdada da v409 e a ponte como tor\u00e7\u00e3o de "
     "Cartan, que entrou como leitura dele e n\u00e3o tem termo no kernel; (5) [OPEN]: a credita\u00e7\u00e3o, de quem observa de fora; %s."
     % (PAG_PALAVRA, PEND_BN or "o B(n) rodou: nada a decidir sobre ele", "; ".join(x[0].lower() + x[1:] for x in abertos(SEC["pt"][18][2]))), "",
     "**Para a sess\u00e3o de cust\u00f3dia:**", "",
     "1. **Os diffs:** `DIFF_v416_v417.diff` (sha16 `%s`, %s B) e `DIFF_KERNEL_v417.txt` (sha16 `%s`: %d novos; %d removidos; mudada s\u00f3 a raiz `TGLExt.lean`) em "
     "`cadeia_de_selo\\v417\\` (recibo `DIFFS_v417_RECIBO.json`). A diferen\u00e7a \u00e9 contra a v416, a anterior com cofre."
     % (F["DIF_U16"], format(F["DIF_UB"], ",").replace(",", "."), F["DIF_K16"], NALL, len(F["REM"])),
     "2. **O stdout e a rodada:** `rodada_v417_stdout.txt` (sha16 `%s`; `RITO_RC=0`; c\u00f3digo final do lan\u00e7ador %s%s), o selo, o sidecar, o core, os artigos "
     "PT/EN e o manifesto, com o `um.py` v417 (URL raw: mais de 5 MB). A rodada correu em `C:\\t\\k417\\rodada`; o N\u00f3s \u00e9, byte a byte, essa pasta nos "
     "artefatos selados; a instala\u00e7\u00e3o no N\u00f3s est\u00e1 em `%s` (sha16 `%s`)." % (F["SO16"], F["RCL"], " (servidor nativo n\u00e3o religado)" if F["RCL"] == 18 else "",
                                                                                 F["INST"]["arquivo"], F["INST"]["sha16"]),
     "3. **A \u00e1rvore da prova** foi regerada com o r\u00f3tulo da v417.",
     "4. **A guarda privada:** %s A cust\u00f3dia roda a dela." % GUARDA_ITEM,
     "5. **O README:** os blocos `TEXTO_PUBLICO_README_*_v417` abaixo s\u00e3o o texto p\u00fablico desta vers\u00e3o, as dezenove se\u00e7\u00f5es da p\u00e1gina da v417; o lugar \u00e9 da "
     "cust\u00f3dia. Por decis\u00e3o do autor de 01/12 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o README pode crescer: o defeito \u00e9 informa\u00e7\u00e3o essencial "
     "n\u00e3o vis\u00edvel e n\u00e3o indexada. N\u00e3o h\u00e1 `PARAGRAFO_*` nesta vers\u00e3o (o \u201co que mudou\u201d do README sai da primeira frase do `ARCO_EN`). A p\u00e1gina desta vers\u00e3o, a "
     "se\u00e7\u00e3o pr\u00f3pria da computa\u00e7\u00e3o e o resumo que o `um.py` v417 emite j\u00e1 n\u00e3o usam \u00abprovada/proved\u00bb fora da frase do estatuto: nenhuma troca de palavra "
     "nos blocos (%d). A se\u00e7\u00e3o da v416, que o artigo selado carrega, fica como foi selada."
     % (FALA_README.name, sha(FALA_README)[:16], N_TROCAS_PORTAO),
     "6. **As fontes pinadas:** %s." % (", ".join("`%s` (registro `%s`)" % (ch, r_) for r_, ch in F["FONTES"]) or "nenhuma"),
     "7. **O que entrou, por origem:** %d m\u00f3dulos da casa, congelados por bytes: %d do ramo que o autor publicou (`MANIFESTO_RAMO_v417.json`, sha16 `%s`), %d da "
     "pasta de trabalho do executor (`MANIFESTO_FONTES_v417.json`, sha16 `%s`) e %d da ger\u00eancia (`PEDRAS_C1_v417.json`, sha16 `%s`); e %d arquivos de terceiros, lidos "
     "dos objetos do commit citado (o id de cada blob conferido). Ordem do autor por bytes: `work\\cunhagens_13out\\%s` (sha16 `%s`), `%s` (sha16 `%s`) e `%s` (sha16 "
     "`%s`). A d\u00edvida que o autor apontou em 01/12 (bytes `%s`, sha16 `%s`): depois do selo, s\u00f3 o transporte; a cust\u00f3dia n\u00e3o empilha confer\u00eancia al\u00e9m das da "
     "esteira." % (NCASA, ORIG["ramo"], sha(V / "MANIFESTO_RAMO_v417.json")[:16], ORIG["executor"], sha(V / "MANIFESTO_FONTES_v417.json")[:16], ORIG["gerencia"],
                  sha(V / "PEDRAS_C1_v417.json")[:16], NTERC, FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_ENTRA.name, sha(FALA_ENTRA)[:16], FALA_SENTIDO.name,
                  sha(FALA_SENTIDO)[:16], FALA_SELO.name, sha(FALA_SELO)[:16]), "",
     "**Textos da cust\u00f3dia (n\u00fameros lidos do selo, do core, dos manifestos e dos recibos por `montar_handoff_e_linhagem_v417.py` e conferidos antes de "
     "gravar com `custodia_g1.textos.portao`, `custodia_g1.h0dn.conferir_bloco` e a guarda de frases herdada; validade no kernel n\u00e3o \u00e9 credita\u00e7\u00e3o):**", ""]
H += [mk(i, t) + "\n" for i, t in PROSA]
H += ["**Textos que a abertura do H0DN \u00d7 BG1 torna obrigat\u00f3rios (v417):** a `NOTA_EN` da v417 (com a linha do estatuto ratificada, verbatim); o "
      "`README_H0DN` (PT), verbatim; e os textos da vitrine ratificada (`decisoes\\retiradas\\VITRINE_RATIFICADA_v411.json`, sha16 `%s`), VERBATIM, lidos do "
      "handoff selado da v416, com o sufixo da vers\u00e3o. Nenhum deles foi reescrito." % sha(RATP)[:16], ""]
H += [mk(i, t) + "\n" for i, t in ABRE]
H += ["**Texto p\u00fablico (as se\u00e7\u00f5es da p\u00e1gina para o README e o ESTADO_ATUAL; n\u00e3o s\u00e3o `PARAGRAFO_*`: a cust\u00f3dia decide o lugar):**", ""]
H += [mk(i, t) + "\n" for i, t in BLK]
H += ["Pasta da cadeia: `work\\cadeia_de_selo\\v417` (candidato `CANDIDATO_v417.json`, sha16 `%s`; conferidor `%s`; diffs `DIFFS_v417_RECIBO.json`). "
      "A ger\u00eancia n\u00e3o fez cust\u00f3dia, commit nem push do espelho, do site ou da Central. NOT_FALSIFIED nunca \u00e9 a palavra da credita\u00e7\u00e3o; %s." % (
          sha(V / "CANDIDATO_v417.json")[:16], F["CFN"], GATE_FR_PT), ""]
handoff = "\n".join(H) + "\n"
# ------------------------------------------------------------------ o bloco do diario (a linhagem e' o registro paralelo: a historia mora aqui)
CAB = ("## %s \u2014 **%s SELADA (COMPLETA)** `%s` \u2014 %s (%s): %d m\u00f3dulos novos, escada %d \u2192 %d") % (HOJE, VER, U16, TIT_PT, VER, NALL, A_, B_)
LIN = ["", CAB, "<!-- linhagem_%s_selada -->" % VER, "",
       "**O que entrou** [REAL, lido por script]: o `um.py` sha16 `%s` (%s B) sobre a v416 `%s`; escada **%d/%d** (antes %d/%d); %d arquivos novos no kernel: %d "
       "m\u00f3dulos da casa (%d do ramo que o autor publicou, %d da pasta do executor e %d da ger\u00eancia; a lista est\u00e1 em `PEDRAS_v417.json`) e %d arquivos da "
       "biblioteca p\u00fablica %s (`%s`, commit `%s`), em `TGLExt/CLRSLean/`, com a refer\u00eancia no cabe\u00e7alho de cada um e s\u00f3 o caminho dos imports mudado; %d "
       "bandeiras novas; %d declara\u00e7\u00f5es auditadas e %d teoremas no relat\u00f3rio de axiomas (as %d de terceiros inclu\u00eddas, sem bandeira), nenhuma fora do trio; "
       "registros por especifica\u00e7\u00e3o, todos verificados: %s; %s; selo `%s` (sha16 `%s`); o stdout do rito tem `RITO_RC=0` (sha16 `%s`); conferidor TUDO BATE "
       "(%d/%d); o elo B(n): %s." % (
           U16, BYTES_PT, F["ORIG16"], B_, B_, A_, A_, NALL, NCASA, ORIG["ramo"], ORIG["executor"], ORIG["gerencia"], NTERC, LIBR["nome"], LIBR["repositorio"],
           LIBR["commit"], NB, F["DECL"], F["THM"], NDT,
           "; ".join("`%s` (`%s\u2026`, %d checagens)" % (r_, F["VPRE"][r_], F["NCHK"][r_]) for r_ in F["REGS16"]), GATE_FR_PT, F["TS"], F["SELO16"], F["SO16"],
           F["NCF"], F["NCF"], "rodou (tres recibos)" if BN["modo"] == "RECIBOS" else "n\u00e3o rodou (decis\u00e3o do operador)"), "",
       "**A rodada** [REAL, lido do selo]: completa. O kernel compilado do zero; a chave dos pontos de controle desligada e %s ritos reaproveitados; o pilar "
       "qu\u00e2ntico no modo `%s`; o autoteste do fecho `%s`, rodado nesta rodada (o selo n\u00e3o traz bloco de heran\u00e7a); c\u00f3digo final do lan\u00e7ador %s. O registro `arquivo_unico_v414` "
       "passou a dizer os dois modos do pilar e o autoteste da rodada ou herdado; o programa sabe selar tamb\u00e9m por rodada intermedi\u00e1ria, e esta n\u00e3o foi uma." % (
           RCK.get("reused"), QP.get("mode"), F["selo"].get("fail_closed_selftest"), F["RCL"]), "",
       "**A ordem e o caminho** [INPUT; registro paralelo]: a v417 foi aberta em 01/12 para trazer ao kernel o que a bancada derivou depois do congelamento da v416 "
       "(fala por bytes `%s`, sha16 `%s`); no mesmo dia o autor decidiu que a biblioteca p\u00fablica pode ser embutida com a refer\u00eancia indexada (fala `%s`, sha16 "
       "`%s`). Em 13/12 ele mandou concluir a vers\u00e3o com tudo o que derivou no per\u00edodo, conferindo antes se tudo tinha subido (fala `%s`, sha16 `%s`); disse que "
       "tudo entra, com os m\u00f3dulos da ger\u00eancia e os nomes dados a eles (falas `%s`, sha16 `%s`, e `%s`, sha16 `%s`); fixou a ordem das rodadas, primeiro a curta "
       "e depois a completa (fala `%s`, sha16 `%s`); e, antes de dormir, mandou rodar a completa de forma desassistida at\u00e9 o handoff (fala `%s`, sha16 `%s`). A "
       "primeira rodada curta terminou com c\u00f3digo 0 e o conferidor achou dois defeitos da montagem (a contagem do livro-raz\u00e3o da v389 somava os arquivos de "
       "terceiros; a lista de chaves novas do conferidor); consertados, a segunda bateu, e s\u00f3 ent\u00e3o saiu a completa%s. A bancada amarrou a igualdade cl\u00e1ssica "
       "das duas classes \u00e0 fronteira, com o teorema de Cook\u2013Levin tomado da biblioteca; construiu a m\u00e1quina total, que decide por enumera\u00e7\u00e3o; leu o eco e o "
       "zero modular na fita; leu o veredito num d\u00edgito na escala de \u03b2; e mediu que as realiza\u00e7\u00f5es constru\u00eddas t\u00eam custo exponencial. A ger\u00eancia trouxe ao "
       "kernel o bit do sentido, a m\u00e1quina que l\u00ea o pr\u00f3prio c\u00f3digo, a busca que l\u00ea os c\u00f3digos e o n\u00e3o como rel\u00f3gio. A fronteira segue sem termo. A palavra "
       "da rodada: %s. As p\u00e1ginas da v417 (sha16 `%s` e `%s`); a revis\u00e3o final s\u00f3 com tudo instalado e funcionando, antes de publicar (fala sha16 `%s`), feita "
       "pela ger\u00eancia, sem outro modelo (fala sha16 `%s`). Validade n\u00e3o \u00e9 credita\u00e7\u00e3o; `NOT_FALSIFIED` nunca \u00e9 `CONFIRMED`." % (
           FALA_ABRIR.name, sha(FALA_ABRIR)[:16], FALA_BIBLIOTECA.name, sha(FALA_BIBLIOTECA)[:16], FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_ENTRA.name,
           sha(FALA_ENTRA)[:16], FALA_SENTIDO.name, sha(FALA_SENTIDO)[:16], FALA_FECHAR.name, sha(FALA_FECHAR)[:16], FALA_COMPLETA.name, sha(FALA_COMPLETA)[:16],
           CONF_NAO_BATEU_LIN, PAG_PALAVRA, sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(FALA_REVISAO)[:16], sha(FALA_REVISAO_FINAL)[:16]), ""]
linhagem = "\n".join(LIN)
ADENDO = ["", "## ADENDO %s \u2014 a v417 selada `%s` (o caminho cr\u00edtico n\u00e3o muda de estatuto)" % (HOJE, U16), "<!-- desenho_%s_selada -->" % VER, "",
          "A v417 acrescenta %d m\u00f3dulos da casa e %d arquivos de uma biblioteca p\u00fablica de terceiros ao kernel contra a v416; escada %d \u2192 %d, tudo no trio. "
          "Nenhum dos m\u00f3dulos deriva a hip\u00f3tese H3 nem \u00e9 termo da fronteira na l\u00edngua cl\u00e1ssica (`AFronteira`: computar o leitor, na m\u00e1quina de fita que "
          "recebe s\u00f3 a f\u00f3rmula, em tempo polinomial); o enunciado do fecho da v392 n\u00e3o muda. O que a vers\u00e3o acrescenta ao desenho: a fronteira equivale, por termo "
          "do kernel, \u00e0 igualdade cl\u00e1ssica das duas classes escrita com as defini\u00e7\u00f5es do livro-texto (com o teorema de Cook\u2013Levin tomado da biblioteca) e \u00e0 "
          "exist\u00eancia de um leitor de unidade fixa; a m\u00e1quina total decide por enumera\u00e7\u00e3o; as realiza\u00e7\u00f5es constru\u00eddas do leitor t\u00eam custo exponencial nas "
          "fam\u00edlias medidas; e, com um rel\u00f3gio do sim, o veredito falso \u00e9 o sil\u00eancio da busca dentro dele (`ONaoEORelogio`), sem que nenhum rel\u00f3gio polinomial "
          "esteja provado. O selo \u00e9 de rodada completa. O gate \u00e9 o da v416, lido de novo na rodada: %s. Validade no kernel n\u00e3o \u00e9 credita\u00e7\u00e3o."
          % (NCASA, NTERC, A_, B_, GATE_FR_PT), ""]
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
for k in ("O selo desta vers\u00e3o \u00e9 de rodada completa", "A biblioteca de terceiros", "A revis\u00e3o final antes do push", "A interface do Um depois da publica\u00e7\u00e3o"):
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
    (E / "HANDOFF_v417_CUSTODIA_ENSAIO.md").write_text(handoff, encoding="utf-8"); (E / "LINHAGEM_v417_ENSAIO.md").write_text(linhagem, encoding="utf-8"); (E / "ADENDO_DESENHO_v417_ENSAIO.md").write_text(adendo, encoding="utf-8")
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "ensaio": True, "conferencia": "LIMPA" if not viol else viol, "achados_ratificados": viol_rat, "marcadores": sorted(corpos),
           "nota": "ENSAIO: a rodada de ensaio da v417 (C:\\t\\k417\\curta) no papel da rodada que sela, B(n) pela fala do autor; nada escrito no Nos"}
    (E / "ENSAIO_HANDOFF_v417.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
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
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "gerencia c1 (montar_handoff_e_linhagem_v417.py)", "handoff": str(ho), "handoff_sha256": sha(ho),
           "selo_sha16": F["SELO16"], "um_py_sha16": U16, "bn": {k: v for k, v in BN.items() if k != "problemas"}, "paginas": {lg: sha(p)[:16] for lg, p in PAG.items()},
           "instalacao": F["INST"], "marcadores": sorted(corpos), "conferencia": "LIMPA", "achados_ratificados": viol_rat}
    pr = V / "RECIBO_HANDOFF_v417.json"; pt_ = pr.with_name(pr.name + ".tmp"); pt_.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8"); pt_.replace(pr)
    print("HANDOFF gravado por ultimo:", ho, "| sha16", sha(ho)[:16], "| selo", F["SELO16"], "| recibo", pr.name)
sys.exit(0 if not viol else 1)   # (sem --executar: so' a conferencia; saida 1 com violacao, para a cadeia parar)
