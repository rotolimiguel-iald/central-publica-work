# -*- coding: utf-8 -*-
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a serviço da gerência c1] REESCRITO para a v412 pelos moldes v411 (o corpo: chk/pend/tenta, rc 0/3/1, a guarda de material privado, D135, a marca, o chain do pos-rito, o MEMORY.md) e v410 (o kernel COM modulo novo);
#   a v412 ja' esta' SELADA: o que na v411 era pre-condicao de bytes vira conferencia, SO' LENDO, do estado selado e do B(n) pre-selo (que serve a qualquer caminho: o salto na v413 ou uma R3.7); o delta e' o vigente, delta_v412_r7.py. O corpo subido por rotulo fica em p00_precondicoes_v412.py.bak_20261119_bump.
#   Revisao de 19/11: a via B (o Nos da v411 do cofre como --nos) foi RECUSADA pela revisao da gerencia (R3.6 l.2789-2792); a reconstrucao fica como registro marcada NAO_USAR, e aqui so' se confere que nenhum runner a usa.
# [AUTORAL v411, 12/11/2026, claude-construtor-v411, a servico da gerencia c1] REESCRITO para a v411 (o corpo da v410, subido por rotulo, fica em p00_precondicoes_v411.py.bak_20261112_085148_corpo_v410_bump e em bump\): uma versao sem modulo novo, com UM registro com funcao
"""p00_precondicoes_v412.py -- confere, SO LENDO, o estado da cadeia da v412 depois do selo e o B(n) pre-selo dela. Nada e' escrito fora de PRECONDICOES_v412.json (nesta pasta). Os pinos sao LIDOS dos arquivos, nunca digitados.
Fail-closed: rc 1 se algo FALHA; rc 3 se NENHUMA FALHA mas ha' PENDENTES (o que so' passa a existir depois de outro passo da cadeia, ou e' ato da gerencia); rc 0 so' com TODAS PASSARAM. Uma checagem que levanta excecao vira FALHA visivel.
O que confere: (1) a base v411 selada (copia de bytes); (2) o selo da v412 no Nos: o um.py do Nos == o que o selo pina == o candidato; (3) o kernel COM modulo novo (molde v410): o recibo do kernel (contrato com pedra,
lido do esboco R3.6 pinado; rc 0, sem sorry nem erro; as pedras == o bundle do delta, cada uma com declaracoes; os logs pinados conferem), a escada (a da base + as bandeiras novas, igual no FLAGS, no pos-build e no
candidato) e a conferencia pos-rito enxuta (todas as checagens, deste um.py e deste selo); (4) A GUARDA DE MATERIAL PRIVADO da E03 da G1 sobre os insumos pinados, o candidato e os textos desta pasta (D133), e a guarda de
frases; (5) a via B recusada: se a reconstrucao do Nos da v411 do cofre existe, o MOMENTO_DO_PRE_SELO.json a marca NAO_USAR e nenhum runner do B(n) a usa; (6) o B(n): a Bancada de producao ainda na v411, o recibo
pre_selo pinado (e o instante dele: gerado ANTES da instalacao da v412, como o molde exige, ou depois, e entao FALHA dita), a prova da producao intacta e os pinos do B(n) (PENDENTES ate' rodarem);
(7) D135; (8) a marca de copia mecanica de rotulo (a de adaptar, com a versao entre colchetes; montada em partes mais abaixo, para o proprio p00 nao a trazer por extenso) em arquivo da cadeia e' FALHA; (8b) o chain do
pos-rito, estatico; (9) a preparacao R7, a guarda da conversa (D181) e os artefatos do candidato (ensaio a seco, ESPERADOS, citacoes); o pino do memoria.py e a folga do MEMORY.md (gerencia). uso: python -B -X utf8 p00_precondicoes_v412.py"""
import datetime, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import delta_v412_r7 as DL  # noqa: E402   (o delta VIGENTE, o do candidato selado; o delta_v412.py, do contrato R4, afirma 42 modulos e nao carrega com o bundle de hoje)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
res = []; ok_all = True; PEND = []
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "N\u00f3s")
BANCADA_MAN = os.path.join("C:" + os.sep, "IALD", "Bancada_Um", "canonical_contracts.json")   # so' leitura
BAT = os.path.join(HERE, "bateria_pre_selo")
V411 = os.path.join(os.path.dirname(HERE), "v411")


def chk(nome, cond, det=None):
    global ok_all
    ok_ = bool(cond); ok_all = ok_all and ok_
    res.append({"checagem": nome, "ok": ok_, "detalhe": det}); print(("OK   " if ok_ else "FALHA"), nome, ("" if ok_ else "| %s" % (str(det)[:300])))


def pend(nome, motivo):
    PEND.append({"checagem": nome, "motivo": motivo}); res.append({"checagem": nome, "ok": None, "pendente": motivo}); print("PEND ", nome, "|", motivo[:200])


def J(p):
    p = os.path.join(HERE, p)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def tenta(nome, fn):
    try:
        r_ = fn()
        chk(nome, r_[0] if isinstance(r_, tuple) else r_, r_[1] if isinstance(r_, tuple) else None)
    except Exception as e_:   # noqa: BLE001
        chk(nome, False, "excecao: %r" % (e_,))


def _ts_local(s_):
    """o timestamp do selo (gravado sem fuso, na hora local da maquina do rito) como instante com fuso."""
    return datetime.datetime.strptime(str(s_), "%Y-%m-%d %H:%M:%S").astimezone()


def _ler_nos():
    try:
        p_ = os.path.join(NOS, "um_absoluto_selo.json")
        return sha(os.path.join(NOS, "um.py")), json.load(open(p_, encoding="utf-8")), sha(p_)
    except Exception:   # noqa: BLE001   (a falha de leitura aparece como FALHA na checagem (2))
        return None, {}, None


# (1) a base
BC = J("BASE_V411_COPIA.json")
tenta("base_v411 = a v411 selada do contrato R11 (copia de bytes conferida)", lambda: (BC is not None and BC["base_sha16"] == DL.BASE_SHA16_DA_ORDEM and BC.get("selo_um_version") == "v411" and sha(os.path.join(HERE, DL.BASE_DIR, "um.py"))[:16] == DL.BASE_SHA16_DA_ORDEM, BC and BC.get("base_sha16")))
# (2) o selo da v412 no Nos (o estado SELADO; so' leitura)
CMJ = J(os.path.basename(DL.MANIFESTO_ARQ)) or {}; ESP = J("ESPERADOS_v412.json") or {}
UM_NOS, SELO_NOS, SELO_NOS_SHA = _ler_nos()
tenta("o selo da v412 no Nos (so' leitura): um_version v412; o um.py do Nos == o que o selo pina == o candidato (o arquivo, CANDIDATO_v412.json e ESPERADOS_v412.json)",
      lambda: (UM_NOS is not None and SELO_NOS.get("um_version") == "v412" and (SELO_NOS.get("sha256") or {}).get("um.py") == UM_NOS == CMJ.get("sha256") == ESP.get("candidato_sha256") == sha(DL.CANDIDATO_ARQ),
               {"um_version": SELO_NOS.get("um_version"), "um_py_sha16": (UM_NOS or "")[:16], "timestamp": SELO_NOS.get("timestamp")}))
# (3) o kernel COM modulo novo (molde v410): o recibo, as pedras, os logs, a escada e a conferencia pos-rito
KR = J(os.path.join(DL.KERNEL_DIR, "KERNEL_RECIBO_v412.json")); FL = J(os.path.join(DL.KERNEL_DIR, "FLAGS_v412.json")); POS = J(os.path.join(DL.KERNEL_DIR, "POS_BUILD_v412.json"))


def _contratos_com_pedra():
    """os contratos do recibo do kernel que o esboco R3.6 admite para versao COM pedra nova (os mesmos da R3.5), LIDOS do esboco pinado em v411\\PINOS_BN_v411.json; o KERNEL_RECIBO_R3_6 e' so' o da versao sem pedra."""
    e_ = json.load(open(os.path.join(V411, "PINOS_BN_v411.json"), encoding="utf-8"))["esboco_R3_6"]
    assert sha(e_["path"]) == e_["sha256"], "o esboco R3.6 em disco nao e' o pinado"
    src_ = open(e_["path"], encoding="utf-8").read()
    return (re.search(r'^KERNEL_CONTRATO_R3_2 = "([A-Z0-9_]+)"', src_, re.M).group(1), re.search(r'^KERNEL_CONTRATO = "([A-Z0-9_]+)"', src_, re.M).group(1))


tenta("kernel (versao COM modulo novo): o recibo do kernel e' de um contrato com pedra que o esboco R3.6 admite, da v412, rc 0, sem sorry e sem erro, sem modulo de auditoria e sem a chave da versao sem pedra",
      lambda: (KR is not None and KR["contrato"] in _contratos_com_pedra() and KR["versao"] == "v412" and KR["rc"] == 0 and KR["sorry"] == 0 and KR["erros"] == 0 and not KR.get("modulos_de_auditoria") and "versao_sem_pedra_nova" not in KR,
               KR and {k_: KR.get(k_) for k_ in ("contrato", "versao", "rc", "sorry", "erros")}))
tenta("kernel: as pedras do recibo == os %d modulos do bundle (delta_v412_r7, lidos do kernel_modulos_novos_v412.json), sem repeticao, cada uma com declaracoes nomeadas" % DL.N_BUNDLE,
      lambda: (len(KR["pedras"]) == DL.N_BUNDLE == len({p_["path"] for p_ in KR["pedras"]}) and {p_["path"] for p_ in KR["pedras"]} == set(DL.BUNDLE_RELS) and all(isinstance(p_.get("declaracoes"), list) and p_["declaracoes"] for p_ in KR["pedras"]), len(KR["pedras"])))
tenta("kernel: os logs que o recibo pina (o do build e o do Audit) existem e tem o sha256 do recibo",
      lambda: (all(os.path.exists(KR[k_]["path"]) and sha(KR[k_]["path"]) == KR[k_]["sha256"] for k_ in ("build_full_log", "audit_log")), {k_: os.path.basename(KR[k_]["path"]) for k_ in ("build_full_log", "audit_log")}))
tenta("kernel: a escada sobe exatamente as bandeiras novas (a da base + n_flags == a nova), igual no FLAGS, no pos-build e no candidato; uma serie de bandeiras por modulo do bundle; o pos-build ok",
      lambda: (POS["ok"] is True and FL["n_flags"] == POS["n_flags"] == CMJ.get("n_bandeiras") == DL.ESCADA_NOVA - DL.ESCADA_BASE and list(FL["escada"]) == list(POS["escada"]) == list(CMJ.get("escada") or []) == [DL.ESCADA_BASE, DL.ESCADA_NOVA]
               and len(FL.get("prefixos") or {}) == DL.N_BUNDLE, {"escada": FL.get("escada"), "n_flags": FL.get("n_flags")}))
CPR = J("CONFERENCIA_POS_RITO_v412_FOCO.json")
tenta("a conferencia pos-rito enxuta (conferir_pos_rito_v412_foco.py): ok, todas as checagens, deste um.py e deste selo do Nos",
      lambda: (CPR is not None and CPR["ok"] is True and bool(CPR["checagens"]) and all(c_.get("ok") is True for c_ in CPR["checagens"]) and CPR["um_py_sha16"] == (UM_NOS or "")[:16] and CPR["selo_sha16"] == (SELO_NOS_SHA or "")[:16],
               CPR and "%d/%d" % (sum(1 for c_ in CPR["checagens"] if c_.get("ok") is True), len(CPR["checagens"]))))
# (4) a guarda de material privado (E03 da G1), sobre os insumos pinados, o candidato e os textos desta pasta; a guarda de frases
try:
    import guarda_material_privado_v412_r7 as GMP
    _g = GMP.varrer(GMP.insumos_pinados())
    chk("GUARDA DE MATERIAL PRIVADO (a da E03 da G1: os termos da casa + o conjunto privado de marcadores) sobre os %d insumos pinados: nenhum traz material privado (D133)" % _g["n_arquivos"], _g["limpo"] and _g["n_marcadores_privados"] > 0 and not _g["ilegiveis"],
        {"com_material_privado": _g["com_material_privado"], "n_marcadores": _g["n_marcadores_privados"]})
    _cands = {os.path.normcase(os.path.abspath(x_)) for x_ in glob.glob(os.path.join(HERE, "um_v412_candidato*.py"))}   # (o candidato e as copias dele herdam as ocorrencias do um.py selado: contados abaixo, nao varridos como texto)
    _txt = sorted(glob.glob(os.path.join(HERE, "*.py")) + glob.glob(os.path.join(HERE, "*.md")) + glob.glob(os.path.join(HERE, "*.json")) + glob.glob(os.path.join(HERE, "pos_rito", "*.py")) + glob.glob(os.path.join(HERE, "orquestrador", "*.py")))
    _txt = [p_ for p_ in _txt if ".bak_" not in p_ and not p_.endswith(".tmp") and os.path.normcase(os.path.abspath(p_)) not in _cands]
    _oc = lambda p__: sum(int(a__.get("ocorrencias") or 0) for a__ in (GMP.varrer([p__]).get("arquivos") or []))
    _ob, _occ = _oc(os.path.join(HERE, DL.BASE_DIR, "um.py")), _oc(DL.CANDIDATO_ARQ)
    chk("a guarda de material privado sobre o CANDIDATO (== o um.py do Nos): nenhuma ocorrencia a mais que no um.py da v411 selada", _occ == _ob, {"base": _ob, "candidato": _occ})
    _g2 = GMP.varrer(_txt)
    chk("a mesma guarda sobre os %d scripts, textos e recibos desta pasta (registro da gerencia que possa virar insumo nao nomeia os confidenciais: D135 (5))" % _g2["n_arquivos"], _g2["limpo"], {"com_material_privado": _g2["com_material_privado"]})
except Exception as e_:   # noqa: BLE001
    chk("GUARDA DE MATERIAL PRIVADO carregada (a guarda de 7 termos sozinha e' fraca)", False, "excecao: %r" % (e_,))
GFJ = J("GUARDA_FRASES_v412.json")
tenta("a guarda de frases da v412 (contrato R10, secao 5.3): ok, todos os controles", lambda: (GFJ is not None and GFJ["ok"] is True and GFJ["n_ok"] == GFJ["n_controles"] > 0, GFJ and "%s/%s" % (GFJ.get("n_ok"), GFJ.get("n_controles"))))
# (5) a via B RECUSADA (revisao da gerencia c1, 19/11: R3.6 l.2789-2792): a reconstrucao do Nos da v411 do cofre, se existe, fica marcada NAO_USAR no MOMENTO e nenhum runner do B(n) a usa
MOM_P = os.path.join(BAT, "MOMENTO_DO_PRE_SELO.json"); NOS_B = os.path.join(BAT, "nos_v411_do_cofre")
if os.path.exists(MOM_P) or os.path.exists(NOS_B):
    def _via_b_fora():
        m_ = json.load(open(MOM_P, encoding="utf-8")) if os.path.exists(MOM_P) else {}
        usam_ = sorted(n_ for n_ in ("rodar_bn_pre_selo_v412.sh", "rodar_ensaio_1_pre_selo_v412.sh") if b"nos_v411_do_cofre" in open(os.path.join(BAT, n_), "rb").read())
        return str(m_.get("estado") or "").startswith("NAO_USAR") and not usam_, {"estado": m_.get("estado"), "runners_que_a_usam": usam_}
    tenta("a via B recusada: a reconstrucao do Nos da v411 do cofre (bateria_pre_selo\\nos_v411_do_cofre) esta' marcada NAO_USAR no MOMENTO_DO_PRE_SELO.json e nenhum runner do B(n) a usa", _via_b_fora)
# (6) o B(n): a Bancada ainda na v411, o recibo pre_selo pinado (e o instante dele), a prova da producao intacta, os pinos do B(n)


def _bancada():
    bm_ = json.load(open(BANCADA_MAN, encoding="utf-8")); c_ = bm_.get("canonical") or {}; g_ = re.match(r"^B(\d+)-", str(bm_.get("deployment_id") or ""))
    return (c_.get("version") == "v411" and (c_.get("script") or {}).get("sha256") == sha(os.path.join(HERE, DL.BASE_DIR, "um.py")) and g_ is not None,
            {"deployment_id": bm_.get("deployment_id"), "b_n_seguinte": ("B%d" % (int(g_.group(1)) + 1)) if g_ else None})


tenta("a Bancada de producao AINDA pina a v411 (so' leitura): versao v411 e o um.py pinado == o da base_v411; o B(n) da v412 e' o passo simples para a geracao seguinte", _bancada)
PIN_P = os.path.join(HERE, "PINO_RECIBO_PRE_SELO_v412.json")
if not os.path.exists(PIN_P):
    pend("o recibo pre_selo do B(n), gerado e pinado (PINO_RECIBO_PRE_SELO_v412.json)", "o B(n) pre-selo da v412 nao rodou antes da instalacao, e no R3.6 ele ja' nao tem caminho (lido, nao executado: o Nos canonico esta' na v412; --versao v411 da' SELO_VERSAO_DIFERENTE no ler_nos; o --nos fora do pinado da' NOS_DIFERENTE_DO_PINADO, l.2789-2792): o salto na v413 ou uma R3.7, decisao da gerencia/autor")
else:
    def _pino():
        p_ = json.load(open(PIN_P, encoding="utf-8")); raw_ = open(p_["path"], "rb").read()
        return (hashlib.sha256(raw_).hexdigest() == p_["sha256"] and p_["utilizavel_como_recibo_pre_selo_do_B_n"] is True and str(p_["veredito"]).startswith("JA_SINCRONIZADA__ENSAIO") and p_["versao_nos"] == "v411" and p_["bancada_pina"]["version"] == "v411",
                {"veredito": p_.get("veredito"), "utilizavel": p_.get("utilizavel_como_recibo_pre_selo_do_B_n")})
    tenta("o recibo pre_selo do B(n): arquivo == pino; utilizavel; veredito de 'ja sincronizada'; do um.py da v411 (o que a Bancada pina)", _pino)

    def _recibo_antes_do_selo():
        p_ = json.load(open(PIN_P, encoding="utf-8")); r_ = json.loads(open(p_["path"], "rb").read().decode("utf-8")); t_ = datetime.datetime.fromisoformat(r_["inicio_utc"]); s_ = _ts_local(SELO_NOS.get("timestamp"))
        return t_ < s_, {"inicio_utc_do_recibo": r_.get("inicio_utc"), "selo_v412": SELO_NOS.get("timestamp"), "gerado": "antes do selo da v412" if t_ < s_ else "DEPOIS do selo da v412 (a verdade do momento: o molde exige antes)"}
    tenta("o instante do recibo pre_selo (lido do recibo e do selo; a verdade do momento, nunca presumida): gerado ANTES do selo da v412, como o molde exige (depois = FALHA dita)", _recibo_antes_do_selo)

    def _ainda_pina():
        p_ = json.load(open(PIN_P, encoding="utf-8")); v_ = p_["valido_enquanto"]["bancada_pina"]; bm_ = json.load(open(BANCADA_MAN, encoding="utf-8")); c_ = bm_.get("canonical") or {}
        return (bm_.get("deployment_id") == v_["deployment_id"] and c_.get("version") == v_["version"] and (c_.get("script") or {}).get("sha256") == v_["um_py_sha256"] and (c_.get("seal") or {}).get("sha256") == v_["seal_sha256"]), v_.get("deployment_id")
    tenta("a Bancada de producao AINDA pina o que o recibo pre_selo diz (deployment, versao, um.py, selo): o recibo nao ficou obsoleto", _ainda_pina)
PROVA_P = os.path.join(HERE, "PROVA_PRODUCAO_INTACTA_v412_pre_selo.json")
if not os.path.exists(PROVA_P):
    pend("a prova de que a producao so' foi lida (PROVA_PRODUCAO_INTACTA_v412_pre_selo.json: producao_intacta True)", "o B(n) pre-selo nao rodou")
else:
    tenta("a prova de que a producao so' foi lida (PROVA_PRODUCAO_INTACTA_v412_pre_selo.json: producao_intacta True)", lambda: (J(os.path.basename(PROVA_P)).get("producao_intacta") is True, None))
PBN = J("PINOS_BN_v412.json")
if PBN is None:
    pend("PINOS_BN_v412.json (os pinos do B(n): o recibo do kernel, o esboco R3.6, o candidato, o recibo pre-selo)", "diff_e_pinos_v412.py (o passo 8 do rodar_bn_pre_selo_v412.sh; ainda com a marca de adaptacao)")
else:
    def _pbn():
        kr_ = PBN["kernel_recibo"]; e6_ = PBN.get("esboco_R3_6") or {}; c_ = PBN.get("candidato") or {}
        ok_ = (sha(kr_["path"]) == kr_["sha256"] == sha(os.path.join(HERE, DL.KERNEL_DIR, "KERNEL_RECIBO_v412.json")) and kr_.get("contrato") == (KR or {}).get("contrato")
               and bool(e6_.get("sha256")) and sha(e6_["path"]) == e6_["sha256"] and c_.get("sha256") == UM_NOS)
        if os.path.exists(PIN_P):
            ok_ = ok_ and (PBN.get("recibo_pre_selo") or {}).get("sha256") == json.load(open(PIN_P, encoding="utf-8"))["sha256"]
        return bool(ok_), {"kernel_recibo": kr_.get("contrato"), "esboco_R3_6": bool(e6_)}
    tenta("PINOS_BN_v412.json: o recibo do kernel (contrato com pedra) e o esboco R3.6 conferem com o disco; o candidato pinado == o um.py do Nos; o recibo pre-selo pinado == o do PINO", _pbn)
# (7) D135: os .tmp e as copias do kernel por rodada fora de work\
_tmps = [p_ for p_ in glob.glob(os.path.join(HERE, "**", "*.tmp"), recursive=True)]
chk("D135 (3): nenhum .tmp na pasta da cadeia", not _tmps, _tmps[:5])
_copias = [d_ for d_ in os.listdir(HERE) if re.match(r"^(imp_|dry_|falso_nos|arvore_simulada_|sim_)", d_) and os.path.isdir(os.path.join(HERE, d_))]
chk("D135 (2): nenhuma copia do kernel por rodada (imp_*, dry_*, falso_nos, arvore_simulada_*, sim_*) dentro de work\\ (elas ficam em C:\\t\\k412c)", not _copias, _copias)
# (8) a marca de copia mecanica de rotulo (montada em partes, abaixo: o literal nao pode estar neste arquivo, porque o passo da cadeia que o roda PARA se o achar no script)
_marca = "[A ADAPTAR v" + "412]"
_fora = (os.sep + "bump" + os.sep, os.sep + "revisao_19nov" + os.sep, os.sep + "nos_v411_do_cofre" + os.sep, os.sep + DL.BASE_DIR + os.sep)   # (os diffs, a revisao e as copias de bytes da v411 selada nao sao scripts da cadeia)
_marcados = sorted(os.path.relpath(p_, HERE) for p_ in glob.glob(os.path.join(HERE, "**", "*"), recursive=True) if os.path.isfile(p_) and ".bak_" not in p_ and not any(f_ in p_ for f_ in _fora) and not p_.endswith((".json", ".txt", ".diff", ".log", ".npz", ".lean", ".md"))
                    and os.path.basename(p_) not in ("_bump_copia_v412.py", "p00_precondicoes_v412.py") and _marca in open(p_, "rb").read().decode("utf-8", "replace"))
chk("nenhum arquivo da cadeia com a marca %s (copia mecanica de rotulo nunca adaptada; a Etapa 3 enxuta deixou marcados os que nao rodaram)" % _marca, not _marcados, {"n": len(_marcados), "arquivos": _marcados})
# (8b) (R1, C-01 da v411) a checagem ESTATICA da cadeia do pos-rito, sem rodar nada: (a) `sh -n` passa no chain_pos_rito_v412.sh e no rito_v412.sh; (b) todo $PK/<arquivo> e $SEL/<arquivo> literal da lista do passo 0 e do laco do passo 1
# existe em disco; (c) todo script Python ou shell que o chain invoca (com $PK/ ou $SEL/, fora do que ele proprio guarda com `[ -f ]` por ser opcional) existe e COMPILA (em memoria: nenhum .pyc e' gravado). Controle negativo: uma copia
# do script com um nome inexistente na lista do passo 0, outra no laco do passo 1 e outra com erro de sintaxe sao recusadas.
def _chain_estatico(chain_txt_, chain_path_=None):
    import shutil, subprocess, tempfile
    sh_ = shutil.which("sh") or r"C:\Program Files\Git\usr\bin\sh.exe"
    pk_ = HERE; sel_ = os.path.join(HERE, "pos_rito"); falhas_ = []

    def _sh_n(p_):
        return subprocess.run([sh_, "-n", p_], capture_output=True).returncode == 0
    with tempfile.TemporaryDirectory() as td_:
        pc_ = os.path.join(td_, "chain.sh"); open(pc_, "w", encoding="utf-8", newline="\n").write(chain_txt_.replace("\r\n", "\n"))
        if not _sh_n(pc_):
            falhas_.append("sh -n recusa o chain")
    m0_ = re.search(r'for f in (.*?); do\s*\n\s*\[ -f "\$f" \] \|\| parar "ferramenta/superficie ausente', chain_txt_, re.S)
    m1_ = re.search(r'for q in (.*?); do\s*\n\s*cp -p "\$PK/\$q"', chain_txt_, re.S)
    if not m0_ or not m1_:
        return False, ["a lista do passo 0 ou o laco do passo 1 nao foram achados no chain"]
    lst0_ = re.findall(r'"\$(PK|SEL)/([^"]+)"', m0_.group(1)); lst1_ = [("PK", q_) for q_ in m1_.group(1).split()]
    base_ = lambda v_: pk_ if v_ == "PK" else sel_
    for v_, rel_ in lst0_ + lst1_:
        if not os.path.exists(os.path.join(base_(v_), *rel_.split("/"))):
            falhas_.append("lista obrigatoria: $%s/%s nao existe" % (v_, rel_))
    opc_ = {(v_, r_) for v_, r_ in re.findall(r'\[ -f "\$(PK|SEL)/([^"]+)" \]', chain_txt_)}
    for v_, rel_ in sorted(set(re.findall(r'\$(PK|SEL)/([A-Za-z0-9_./-]+\.(?:py|sh))', chain_txt_)) | set(x_ for x_ in lst1_ if x_[1].endswith((".py", ".sh")))):
        p_ = os.path.join(base_(v_), *rel_.split("/"))
        if not os.path.exists(p_):
            if (v_, rel_) not in opc_:
                falhas_.append("script invocado: $%s/%s nao existe" % (v_, rel_))
            continue
        if rel_.endswith(".py"):
            try:
                compile(open(p_, "rb").read(), p_, "exec")
            except SyntaxError as e_:
                falhas_.append("script nao compila: $%s/%s (%s)" % (v_, rel_, e_.msg))
        elif not _sh_n(p_):
            falhas_.append("sh -n recusa: $%s/%s" % (v_, rel_))
    return not falhas_, falhas_


try:
    _ch_p = os.path.join(HERE, "pos_rito", "chain_pos_rito_v412.sh"); _ch_t = open(_ch_p, "rb").read().decode("utf-8")
    _ok_c1, _f_c1 = _chain_estatico(_ch_t, _ch_p)
    chk("(C-01) o chain_pos_rito_v412.sh: sh -n passa; todo $PK/ e $SEL/ da lista do passo 0 e do laco do passo 1 existe; todo script que ele invoca existe e compila", _ok_c1, _f_c1[:6])
    import tempfile as _tf, shutil as _sh_, subprocess as _sp
    _m0 = re.search(r'for f in (.*?); do\s*\n\s*\[ -f "\$f" \] \|\| parar', _ch_t, re.S); _m1 = re.search(r'for q in (.*?); do\s*\n\s*cp -p "\$PK/\$q"', _ch_t, re.S)
    _v0 = _ch_t.replace(_m0.group(1), _m0.group(1) + ' "$PK/runtime_v412_inexistente.py"', 1); _v1 = _ch_t.replace(_m1.group(1), _m1.group(1) + " runtime_v412_inexistente.py", 1); _v2 = _ch_t + "\nfi\n"
    _neg = {"nome_inexistente_na_lista_do_passo_0": _chain_estatico(_v0)[0], "nome_inexistente_no_laco_do_passo_1": _chain_estatico(_v1)[0], "erro_de_sintaxe_sh_n": _chain_estatico(_v2)[0]}
    chk("(C-01) controle negativo da checagem estatica do chain: uma copia com um nome inexistente na lista do passo 0, outra no laco do passo 1 e outra com erro de sintaxe sao RECUSADAS", all(v_ is False for v_ in _neg.values()) and _ok_c1, _neg)
    _sh = _sh_.which("sh") or r"C:\Program Files\Git\usr\bin\sh.exe"
    chk("(C-01) sh -n passa no rito_v412.sh", _sp.run([_sh, "-n", os.path.join(HERE, "rito_v412.sh")], capture_output=True).returncode == 0)
except Exception as e_:   # noqa: BLE001
    chk("(C-01) a checagem estatica do chain_pos_rito_v412.sh", False, "excecao: %r" % (e_,))
# (9) a preparacao R7, o candidato, o topo e os artefatos dele (conferidos QUANDO existem; senao, PENDENTE com o passo que os produz)
_c16 = sha(DL.CANDIDATO_ARQ)[:16] if os.path.exists(DL.CANDIDATO_ARQ) else None
PR7 = J("PREPARACAO_v412_PRONTA_R7.json")
tenta("a preparacao da v412 fechou pelo contrato R11 (PREPARACAO_v412_PRONTA_R7.json: todas as checagens do fecho), deste candidato",
      lambda: (PR7 is not None and PR7["fechou"] is True and all(c_.get("ok") is True for c_ in PR7["checagens_do_fecho"]) and (PR7.get("candidato") or {}).get("sha16") == _c16,
               PR7 and "%d/%d" % (sum(1 for c_ in PR7["checagens_do_fecho"] if c_.get("ok") is True), len(PR7["checagens_do_fecho"]))))
tenta("o candidato e o manifesto dele: o sha16 e os bytes do arquivo == CANDIDATO_v412.json, gerado pelo contrato do delta vigente",
      lambda: (_c16 is not None and CMJ.get("sha16") == _c16 and CMJ.get("bytes") == os.path.getsize(DL.CANDIDATO_ARQ) and (CMJ.get("contrato") or {}).get("arquivo") == os.path.basename(DL.CONTRATO_ARQ), {"sha16": _c16, "contrato": (CMJ.get("contrato") or {}).get("arquivo")}))
# (D181, como na v411) a GUARDA DA CONVERSA sobre o candidato (as falas da casa: a lista herdada da v411, porque a v412 nao embute falas): 0 ocorrencias no fonte, controle negativo dos dois lados; aqui nada e' gravado
# (a base da regra (b) e' a GUARDA_CONVERSA_BASE_v411.json ja gravada; se ela nao servir, o gerar_base recusa antes de escrever, porque o Nos ja nao esta' na v411, e a checagem vira FALHA)
try:
    import guarda_conversa_v412_r7 as GC
    _al = {"um_py": open(DL.CANDIDATO_ARQ, "rb").read()}
    _gv = GC.verificar(_al); _gn = GC.controle_negativo(_al, limpo_=_gv)
    chk("(D181) a GUARDA DA CONVERSA sobre o CANDIDATO (== o um.py do Nos): as falas da casa tem 0 ocorrencias no fonte (texto inteiro e linhas de 24+), as linhas curtas nao passam da base, os nomes dos arquivos tem 0; controle negativo dos dois lados",
        bool(_gv["ok"] and _gn["ok"]), {"n_achados": len(_gv["achados"]), "controle_negativo_ok": _gn.get("ok"), "n_agulhas": _gv.get("n_agulhas")})
except Exception as e_:   # noqa: BLE001
    chk("(D181) a GUARDA DA CONVERSA sobre o CANDIDATO", False, "excecao: %r" % (e_,))
TOPO_P = os.path.join(HERE, "TOPO_RATIFICADO_v412_DERIVADO.json")
tenta("TOPO_RATIFICADO_v412_DERIVADO.json (o topo ratificado da v411 com os numeros lidos, que o instalador exigiu) existe e e' legivel", lambda: (os.path.exists(TOPO_P) and isinstance(json.load(open(TOPO_P, encoding="utf-8")), dict), sha(TOPO_P)[:16] if os.path.exists(TOPO_P) else None))
_DEPOIS = [("ensaio_a_seco_v412.json", "ensaio_a_seco_v412_r7.py", lambda j_: j_.get("veredito") == "TUDO PASSOU" and j_.get("sha16") == _c16),
           ("ESPERADOS_v412.json", "esperados_v412_foco.py", lambda j_: j_.get("candidato_sha16") == _c16),
           ("conferir_citacoes_v412.json", "conferir_citacoes_v412_r7.py", lambda j_: j_.get("ok_do_um_py") is True)]
for _arq, _passo, _ok in _DEPOIS:
    _p = DL.saida(_arq)
    if os.path.exists(_p):
        tenta("%s (de %s) e' deste candidato e passou" % (_arq, _passo), (lambda p__=_p, ok__=_ok: (bool(ok__(json.load(open(p__, encoding="utf-8")))), os.path.basename(p__))))
    else:
        pend("%s (o passo %s ainda nao rodou para este candidato)" % (_arq, _passo), "passo da cadeia")
_cj = DL.saida("conferir_citacoes_v412.json")
if os.path.exists(_cj) and json.load(open(_cj, encoding="utf-8")).get("ok_do_pos_rito") is False:
    pend("as citacoes em «» do escopo do pos-rito (pos_rito\\*_v412*) nao sao todas fala verbatim do operador", "a frente do pos-rito (o escopo do um.py esta' limpo; o relatorio final exige os dois)")
if not os.path.exists(os.path.join(HERE, "PINO_MEMORIA_PY_v412.json")):
    pend("PINO_MEMORIA_PY_v412.json (o pino do memoria.py)", "ato da GERENCIA (pino_memoria_py_v412.py)")
# (G1) a folga e o pino do MEMORY.md (so' leitura; nada e' escrito na pasta de memoria): OK se (i) `memoria.py verificar` (MEMORIA_GERENCIA=claude-c1, diretorio corrente = fila, rc 0 e "ok": true) e (ii) o indice, com a linha da v412
# (ja presente, ou depois da troca da linha da missao e da linha nova do handoff como pos_rito\textos_v412.py as monta), fica em ate 24.000 B e 195 quebras de linha; senao PENDENTE com os numeros medidos (a gerencia decide).
def _memory_md_conferido(idx_override=None):
    import subprocess, importlib.util as _ilu
    mem = os.path.join("C:" + os.sep, "Users", "rotol", ".claude", "projects", "c--IALD-Central-de-Patentes", "memory"); fila = os.path.join(mem, "fila"); idx = os.path.join(mem, "MEMORY.md")
    idx = idx_override or idx   # (C-05: o controle negativo aponta uma COPIA do indice; nada e' escrito)
    env = dict(os.environ); env["MEMORIA_GERENCIA"] = "claude-c1"
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(fila, "memoria.py"), "verificar"], cwd=fila, env=env, capture_output=True, timeout=300)
    try:
        vj = json.loads(r.stdout.decode("utf-8"))
    except Exception:   # noqa: BLE001
        vj = {}
    ver_ok = bool(r.returncode == 0 and vj.get("ok") is True) or bool(idx_override)   # (no controle so' o limite do indice e' exercitado)
    raw = open(idx, "rb").read()
    if b"\r\n" in raw:
        return False, {"verificar_rc": r.returncode, "motivo": "MEMORY.md com CRLF: o molde das superficies espera LF"}
    s16_ = _c16 or "0" * 16
    lines = raw.decode("utf-8").split("\n")
    if any(("v412 SELADA" in l_ and s16_ in l_) for l_ in lines):
        novo = raw; ja = True   # o indice ja traz a linha da v412 (idempotente, como a superficie): os textos do pos-rito nem sao carregados
    else:
        ja = False
        sp = _ilu.spec_from_file_location("textos_v412_p00", os.path.join(HERE, "pos_rito", "textos_v412.py")); T = _ilu.module_from_spec(sp); sp.loader.exec_module(T)
        Vx = {"data": datetime.date.today().strftime("%d/%m/%Y"), "s16": s16_, "teor": "%d/%d" % (DL.ESCADA_NOVA, DL.ESCADA_NOVA)}
        k_ = [i_ for i_, l_ in enumerate(lines) if "(missao-ultima-flag-um-py.md)" in l_ and l_.startswith("- [")]
        h_ = [i_ for i_, l_ in enumerate(lines) if "(handoff-v411-custodia.md)" in l_ and l_.startswith("- [")]
        assert len(k_) == 1 and len(h_) == 1, ("ancoras do indice (missao, handoff da v411)", len(k_), len(h_))
        lines[k_[0]] = "- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md) — " + T.marca_missao(Vx) + "íntegra anterior no MEMORY_2.md (movida %s)" % Vx["data"][:5]
        lines.insert(h_[0], T.linha_handoff(Vx))
        novo = "\n".join(lines).encode("utf-8")
    med = {"verificar_rc": r.returncode, "verificar_ok": vj.get("ok"), "verificar_violacoes": vj.get("violacoes"), "indice_hoje_linhas_bytes": [raw.count(b"\n"), len(raw)], "indice_projetado_linhas_bytes": [novo.count(b"\n"), len(novo)], "limites_linhas_bytes": [195, 24000], "ja_tem_a_linha_da_v412": ja}
    return bool(ver_ok and len(novo) <= 24000 and novo.count(b"\n") <= 195), med


try:
    _mm_ok, _mm = _memory_md_conferido()
except Exception as e_:   # noqa: BLE001
    _mm_ok, _mm = False, {"excecao": repr(e_)}
if _mm_ok:
    chk("a folga do MEMORY.md para a linha da v412 e o pino do MEMORY.md (CONFERIDOS: memoria.py verificar ok; o indice cabe em 24000 B e 195 linhas)", True, _mm)
else:
    pend("a folga do MEMORY.md para a linha da v412 e o pino do MEMORY.md (a conferencia nao deu OK: medido %s)" % json.dumps(_mm, ensure_ascii=False), "ato da GERENCIA (a fila da memoria; so' a c1 escreve o indice): abrir a folga ou refazer o pino e rodar de novo")
# (C-05) o controle negativo da conferencia do MEMORY.md: uma COPIA do indice com 196 linhas ou mais tem de dar PENDENTE (o limite e' 195 linhas e 24.000 B); nada e' escrito no indice
try:
    import tempfile as _tf2
    _raw_idx = open(os.path.join("C:" + os.sep, "Users", "rotol", ".claude", "projects", "c--IALD-Central-de-Patentes", "memory", "MEMORY.md"), "rb").read()
    with _tf2.TemporaryDirectory() as _td2:
        _p196 = os.path.join(_td2, "MEMORY.md"); open(_p196, "wb").write(_raw_idx + b"- linha de controle (copia do indice; nada e' escrito no real)\n" * (max(0, 196 - _raw_idx.count(b"\n")) + 8))
        _c05_ok, _c05_med = _memory_md_conferido(_p196)
    chk("(C-05) controle negativo da conferencia do MEMORY.md: uma COPIA do indice com 196 linhas ou mais da PENDENTE (o limite e' 195 linhas e 24.000 B)", _c05_ok is False, {"indice_projetado_linhas_bytes": _c05_med.get("indice_projetado_linhas_bytes")})
except Exception as e_:   # noqa: BLE001
    chk("(C-05) controle negativo da conferencia do MEMORY.md", False, "excecao: %r" % (e_,))
_v = "TODAS PASSARAM" if (ok_all and not PEND) else ("NENHUMA FALHA, %d PENDENTE(S)" % len(PEND) if ok_all else "FALHOU")
out = {"contrato": "PRECONDICOES_v412", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "veredito": _v, "n_checagens": len(res), "n_ok": sum(1 for r_ in res if r_.get("ok") is True),
       "n_falhas": sum(1 for r_ in res if r_.get("ok") is False), "n_pendentes": len(PEND), "pendentes": PEND, "checagens": res}
out.update(DL.MARCA_ENSAIO)
p = DL.saida("PRECONDICOES_v412.json")
open(p + ".tmp", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1)); os.replace(p + ".tmp", p)
print(_v, "| %d ok, %d falha(s), %d pendente(s)" % (out["n_ok"], out["n_falhas"], out["n_pendentes"]))
sys.exit(0 if _v == "TODAS PASSARAM" else (3 if ok_all else 1))
