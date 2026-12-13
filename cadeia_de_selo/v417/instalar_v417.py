# -*- coding: utf-8 -*-
"""instalar_v417.py -- (derivado do instalador da v416 por derivar_instalar_v417.py; ato da gerencia c1 depois do TUDO_BATE).
Instala no canonico (Nos) as saidas SELADAS da rodada da v417 feita FORA do Nos (C:\\t\\k417\\rodada), com backup de BYTES de tudo o que substitui.
Molde: v416\\instalar_v416.py (o corpo, as travas e o registro). O que muda na v417, e so' isso:
  * a v417, como a v416, rodou em
    C:\\t\\k417\\rodada sem a arvore Lean do Nos: o instalador COPIA para o Nos o que a rodada selou (os 14 arquivos pinados pelo selo, um.py incluso),
    o selo, o sidecar um_absoluto_selo_acom.json, os textos declarados um_absoluto_pt.txt / um_absoluto_en.txt, o rodada_v417_stdout.txt, as
    capturas tgl_kernel_*capture*.txt e os subprodutos do LaTeX (.aux/.log/.out/.toc) -- o que um rito dentro do Nos teria deixado --, e o kernel:
    todo arquivo formal do manifesto NOVO (pinado pelo selo da v417) que no Nos esta' ausente (NOVO) ou com outro sha (SUBSTITUIDO);
  * sai o ESPERADOS/TOPO_RATIFICADO da Etapa 2 da v416 (a v417 nao os tem); entram como travas: o CANDIDATO_v417.json, a ULTIMA
    CONFERENCIA_POS_RODADA_v417_*.json (TUDO_BATE, n_ok == n, ligada a esta rodada pelo RODADA_ID da linha do lancador, gravada depois do selo
    e do stdout) e o registro RODADA_v417_<id>.json do lancador;
  * sai a copia do cache do pilar (a rodada nao tocou o cache do Nos); o pilar novo entra pelo um_absoluto_pilar_quantico.json pinado.
Fail-closed (para na primeira falha, ANTES de qualquer escrita no Nos):
  * recusa -O; nenhum processo um.py nem trabalhador do pilar rodando;
  * a conferencia pos-rodada: a mais nova CONFERENCIA_POS_RODADA_v417_*.json diz TUDO_BATE, todas as checagens ok, e a sua primeira checagem traz
    a mesma linha LANCADOR_RC=.. RODADA_ID=.. que fecha o stdout desta rodada; foi gravada depois do selo e do stdout da rodada;
  * o registro do lancador: RODADA_v417_<id>.json e' deste candidato, da rodada intermediaria (nunca do ensaio), codigo 0, sem falha, e pina o
    stdout sem a linha do lancador e o selo-base da v416 que esta' no Nos;
  * o selo da rodada diz um_version v417, pina o um.py do CANDIDATO_v417.json (sha256 e bytes), pina o MESMO conjunto de arquivos do selo da v416,
    cada pino bate com o disco da rodada (recalculado aqui), o hash formal e' o previsto, o gate dos quatro degraus e' o da v416, o gate da
    rodada e' o esperado no CANDIDATO (o degrau da prova final, com o seu registro verificado) e a rodada foi a INTERMEDIARIA que a v417 pede: a chave
    dos pontos de controle ligada, NENHUM rito reaproveitado, o pilar reaproveitado pela chave e verificado, e o autoteste HERDADO da rodada completa
    selada da v416, com o selo-base que esta' no Nos nomeado no selo;
  * o Nos ainda guarda a v416 selada: selo v416, um.py com o pino do selo == CANDIDATO.base_sha256, todo arquivo pinado pelo selo da v416 com o
    sha do selo, e o kernel do Nos == o manifesto pinado pelo selo da v416, arquivo por arquivo;
  * o kernel da rodada == o manifesto novo, arquivo por arquivo (entradas == CANDIDATO.entradas_do_hash); os modulos NOVOS nao estao no Nos;
  * o PRE-SELO do B(n) rodou com o Nos ainda na v416 (PINO_RECIBO_PRE_SELO_v417.json utilizavel e do um.py que esta' no Nos); sem ele, so' com
    --sem-pre-selo-bn "<motivo>" (DESVIO DECLARADO, gravado no registro: o B(n) da v417 vira decisao do operador).
Escrita (regra da casa): backup de BYTES de cada arquivo que sera' substituido (<arquivo>.bak_<ts>, conferido byte a byte; os pinados pelo selo da
v416 conferidos contra o sha do selo); o registro APLICADO_AO_CANONICO_<ts>.json e' gravado ANTES da primeira troca (estado
BACKUPS_FEITOS__TROCA_EM_CURSO) e de novo no fim (APLICADO); cada arquivo entra por temporario na mesma pasta -> confere tamanho e sha256 ->
confere que o alvo nao mudou desde a leitura -> os.replace. Ordem: kernel, acompanhantes, textos declarados, pinados (menos o um.py), stdout, um.py,
e o SELO POR ULTIMO (enquanto o selo do Nos for o da v416, a custodia le EM_OBRA, nunca PRONTA). Depois confere o Nos inteiro contra o selo novo.
O que o instalador NAO faz: nao escreve o bloco «v417 SELADA» no MEMORIA_DA_LINHAGEM.md nem o HANDOFF_v417_CUSTODIA.md (as duas outras marcas da
custodia); nao apaga arquivo nenhum (o que saiu do manifesto fica no Nos, intocado, e vai listado); nao toca o cache do Nos.
ENSAIO (so' para testes): V417_ENSAIO_DIR=<pasta> troca o Nos por <pasta>\\Nós, a rodada por <pasta>\\rodada, le os insumos de <pasta> e grava o
registro em <pasta>\\registro. Uso: instalar_v417.py [--sem-pre-selo-bn "<motivo>"]"""
import glob, hashlib, json, os, re, subprocess, sys, time
if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O / PYTHONOPTIMIZE")
V, VB = "v417", "v416"                       # a versao instalada; a base selada que o Nos ainda guarda
HERE = os.path.dirname(os.path.abspath(__file__))
NOS_REAL = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
RUN_REAL = os.path.join("C:" + os.sep, "t", "k417", "rodada")
ENSAIO = os.environ.get("V417_ENSAIO_DIR")
if ENSAIO:
    W = os.path.abspath(ENSAIO)
    assert os.path.isdir(W) and os.path.normcase(W) != os.path.normcase(HERE) and not os.path.normcase(W).startswith(os.path.normcase(NOS_REAL)) \
        and not os.path.normcase(W).startswith(os.path.normcase(RUN_REAL)), "pasta de ensaio invalida"
    NOS, RUN, REG, E2 = os.path.join(W, "Nós"), os.path.join(W, "rodada"), os.path.join(W, "registro"), W
    os.makedirs(REG, exist_ok=True)
else:
    NOS, RUN, REG, E2 = NOS_REAL, RUN_REAL, HERE, HERE
h16 = lambda b: hashlib.sha256(b).hexdigest()[:16]
h256 = lambda b: hashlib.sha256(b).hexdigest()
rb = lambda p: open(p, "rb").read()
jl = lambda p: json.loads(rb(p))
is0 = lambda x: type(x) is int and x == 0
SEM_PRE = None
if "--sem-pre-selo-bn" in sys.argv:
    i_ = sys.argv.index("--sem-pre-selo-bn"); SEM_PRE = (sys.argv[i_ + 1] if i_ + 1 < len(sys.argv) else "").strip()
    assert len(SEM_PRE) >= 20, "--sem-pre-selo-bn exige o MOTIVO por extenso (o desvio fica gravado no registro)"
CM_P = os.path.join(E2, "CANDIDATO_%s.json" % V); CM = jl(CM_P)
for k_ in ("sha256", "bytes", "base_sha256", "hash_formal_previsto", "entradas_do_hash"):
    assert CM.get(k_) not in (None, ""), ("o CANDIDATO_%s.json nao traz o campo" % V, k_)
# --- trava de processo: nenhum um.py nem trabalhador do pilar vivo (igual a' v416)
ps = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                     "$ErrorActionPreference='Stop'; Get-CimInstance Win32_Process -Filter \"Name='python.exe' OR Name='pythonw.exe' OR Name='py.exe'\" | "
                     "Where-Object { $_.CommandLine -ne $null -and ($_.CommandLine -match '(^|[\\\\ \"])um\\.py\"?(\\s|$)' -or $_.CommandLine -match 'pilar_quantico_worker\\.py') } | ForEach-Object { $_.ProcessId }; Write-Output 'VIGIA_OK'"],
                    capture_output=True, text=True, timeout=60)
assert ps.returncode == 0 and "VIGIA_OK" in ps.stdout, "o vigia de processos FALHOU -- nao instalo"
assert not [x for x in ps.stdout.split() if x.strip().isdigit()], "ha processo um.py ou trabalhador do pilar rodando -- nao instalo"
# --- a rodada: o stdout, a linha do lancador e o registro do lancador
STDOUT_N = "rodada_%s_stdout.txt" % V
out_b = rb(os.path.join(RUN, STDOUT_N))
cut = out_b.rstrip(b"\r\n").rfind(b"\n") + 1
body_b, last_b = out_b[:cut], out_b[cut:].strip(b"\r\n")
m_l = re.fullmatch(rb"LANCADOR_RC=(\d+) RODADA_ID=([0-9a-f]{32})", last_b)
prev = body_b.rstrip(b"\r\n").split(b"\n")[-1].strip(b"\r") if body_b else b""
assert m_l and prev == b"RITO_RC=0" and m_l.group(1) == b"0", ("o stdout da rodada nao fecha com RITO_RC=0 e LANCADOR_RC=0", prev[:40], last_b[:80])
RUN_ID = m_l.group(2).decode()
RR_P = os.path.join(E2, "RODADA_%s_%s.json" % (V, RUN_ID)); RR = jl(RR_P)
rc_f = RR.get("rc_final_do_lancador")
assert RR.get("rodada_id") == RUN_ID and RR.get("candidato_sha256") == CM["sha256"] and type(rc_f) is int and rc_f == int(m_l.group(1)) \
    and rc_f == 0 and is0(RR.get("rc")) and RR.get("falha_terminal") == [] and RR.get("modo") == "INTERMEDIARIA" \
    and (ENSAIO or (RR.get("ensaio") is False and os.path.normcase(str(RR.get("pasta"))) == os.path.normcase(RUN_REAL))) \
    and RR.get("falha_interna") == [] and RR.get("encerramentos_forcados") == [] \
    and RR.get("stdout_sha256_sem_linha_do_lancador") == h256(body_b), ("o registro do lancador nao e' o desta rodada limpa", os.path.basename(RR_P))
# --- a conferencia pos-rodada: a mais nova, TUDO_BATE, ligada a esta rodada
_cf = sorted(glob.glob(os.path.join(E2, "CONFERENCIA_POS_RODADA_%s_*.json" % V)))
_cf = [p for p in _cf if re.fullmatch(r"CONFERENCIA_POS_RODADA_%s_\d{8}_\d{6}\.json" % V, os.path.basename(p))]
assert _cf, "nao ha CONFERENCIA_POS_RODADA_%s_*.json: rode o conferidor pos-rodada antes -- nao instalo" % V
CF_P = _cf[-1]; CF = jl(CF_P)
_chk = CF.get("checagens") or []
assert CF.get("veredito") == "TUDO_BATE" and type(CF.get("n")) is int and CF["n"] > 0 and CF.get("n_ok") == CF["n"] == len(_chk) and all(c.get("ok") is True for c in _chk), \
    ("a conferencia pos-rodada mais nova nao diz TUDO_BATE", os.path.basename(CF_P), CF.get("veredito"), CF.get("n_ok"), CF.get("n"))
_d0 = (_chk[0].get("detalhe") or [None, None]) if _chk else [None, None]
assert isinstance(_d0, list) and len(_d0) == 2 and _d0[1] == last_b.decode("utf-8", "replace")[:80], ("a conferencia mais nova nao e' a desta rodada (RODADA_ID)", _d0, RUN_ID)
SP_RUN = os.path.join(RUN, "um_absoluto_selo.json")
assert os.path.getmtime(CF_P) >= max(os.path.getmtime(SP_RUN), os.path.getmtime(os.path.join(RUN, STDOUT_N))), "a conferencia e' anterior ao selo ou ao stdout da rodada -- nao instalo"
# --- o selo da rodada (recalculado aqui, nao so' lido da conferencia)
seal_b = rb(SP_RUN); S = json.loads(seal_b)
assert S.get("um_version") == V, ("o selo da rodada nao diz %s" % V, S.get("um_version"))
cand = rb(os.path.join(RUN, "um.py"))
assert h256(cand) == CM["sha256"] == S["sha256"].get("um.py") and len(cand) == int(CM["bytes"]), "o um.py da rodada nao e' o do CANDIDATO / o selo nao pina o candidato"
_div = [n for n, h in sorted(S["sha256"].items()) if not os.path.isfile(os.path.join(RUN, n)) or h256(rb(os.path.join(RUN, n))) != h]
assert not _div, ("o selo da rodada nao pina o disco da rodada", _div)
assert S.get("formal_source_hash") == CM["hash_formal_previsto"], ("hash formal diferente do previsto", S.get("formal_source_hash"))
_rcp = S.get("rite_checkpoints") or {}
assert _rcp.get("switch_on") is True and _rcp.get("reused") == 0 and type(_rcp.get("computed_and_saved")) is int and _rcp["computed_and_saved"] == len(_rcp.get("log") or []) > 0, \
    ("a rodada intermediaria reaproveitou algum rito, ou nao registrou os ritos calculados -- nao instalo", {k_: _rcp.get(k_) for k_ in ("switch_on", "reused", "computed_and_saved")})
_inh = S.get("selftest_inheritance_v417") or {}
assert S.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V416" and _inh.get("state") == "INHERITED" and _inh.get("base_um_py_sha256") == CM["base_sha256"] \
    and _inh.get("audit_source_sha256") == CM["heranca_do_autoteste"]["base"]["audit_source_sha256"], \
    ("o autoteste nao e' o herdado da rodada completa selada da base, com a auditoria do candidato -- nao instalo", S.get("fail_closed_selftest"), _inh.get("state"))
_qp = (jl(os.path.join(RUN, "um_absoluto.json")).get("core") or {}).get("quantum_pillar_v384") or {}
assert _qp.get("mode") == "REUSE" and _qp.get("all_verified") is True, ("o pilar nao e' o reaproveitado pela chave e verificado -- nao instalo", _qp.get("mode"))
# --- trava de origem: o Nos ainda e' a v416 selada
um = os.path.join(NOS, "um.py"); raw0 = rb(um)
SP_NOS = os.path.join(NOS, "um_absoluto_selo.json"); seal0_b = rb(SP_NOS); selo0 = json.loads(seal0_b)
assert selo0.get("um_version") == VB and selo0["sha256"]["um.py"] == h256(raw0) == CM["base_sha256"], ("o Nos nao guarda a %s selada do CANDIDATO" % VB, h16(raw0))
assert isinstance(RR.get("selo_v416_sha256"), str) and h256(seal0_b) == RR["selo_v416_sha256"], "o selo do Nos nao e' o selo-base pinado no lancamento"
assert _inh.get("base_seal_sha256") == h256(seal0_b) and selo0.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED" \
    and (selo0.get("rite_checkpoints") or {}).get("switch_on") is False and (selo0.get("rite_checkpoints") or {}).get("reused") == 0, \
    "o selo-base nomeado no selo da rodada nao e' o do Nos, ou o selo do Nos nao e' de rodada completa com o autoteste aprovado -- nao instalo"
assert set(S["sha256"]) == set(selo0["sha256"]), ("o selo da rodada nao pina o mesmo conjunto da %s" % VB, sorted(set(S["sha256"]) ^ set(selo0["sha256"])))
assert S.get("qg_closure_verdict_four_degrees") == selo0.get("qg_closure_verdict_four_degrees") == CM["gate_quatro_degraus"] and S.get("qg_closure_verdict") == selo0.get("qg_closure_verdict"), "O GATE OU OS QUATRO DEGRAUS MUDARAM EM RELACAO A BASE -- nao instalo"
_pf = S.get("final_proof_v415") or {}
assert S.get("qg_closure_verdict") == CM["gate_esperado"] and _pf.get("all_verified") is True and _pf.get("path") == CM["gate_caminho_esperado"], \
    ("O GATE DA RODADA NAO E' O ESPERADO NO CANDIDATO -- nao instalo (o gate se move so' pelo degrau da prova final, calculado na rodada)", S.get("qg_closure_verdict"), _pf)
_div0 = [n for n, h in sorted(selo0["sha256"].items()) if not os.path.isfile(os.path.join(NOS, n)) or h256(rb(os.path.join(NOS, n))) != h]
assert not _div0, ("o Nos nao bate com o selo da %s" % VB, _div0)
# --- o pre-selo do B(n): antes da instalacao, com o Nos ainda na v416
pino_p = os.path.join(E2, "PINO_RECIBO_PRE_SELO_%s.json" % V); pre = {"path": pino_p}
if os.path.isfile(pino_p):
    pp = jl(pino_p)
    pre.update({"sha256": h256(rb(pino_p)), "contrato": pp.get("contrato"), "utilizavel": pp.get("utilizavel_como_recibo_pre_selo_do_B_n"), "versao_nos": pp.get("versao_nos"),
                "um_py_sha16_do_nos": pp.get("um_py_sha16_do_nos"), "veredito": pp.get("veredito")})
    pre["ok"] = bool(str(pre["contrato"] or "").startswith("PINO_RECIBO_PRE_SELO_%s" % V) and pre["utilizavel"] is True and pre["versao_nos"] == VB
                     and pre["um_py_sha16_do_nos"] == h16(raw0))
else:
    pre["ok"] = False
if not pre["ok"]:
    assert SEM_PRE, ("o pre-selo do B(n) da %s nao esta' utilizavel (%s): rode o pre-selo com o Nos ainda na %s, ou passe --sem-pre-selo-bn \"<motivo>\" "
                     "(DESVIO DECLARADO: o B(n) da %s vira decisao do operador)" % (V, pre, VB, V))
    pre["desvio_declarado"] = {"motivo": SEM_PRE, "efeito": "instalado sem o pre-selo; o B(n) da %s so' com decisao do operador ou num B(n) futuro" % V}
# --- o kernel: o do Nos == manifesto da v416; o da rodada == manifesto da v417
MAN = "tgl_kernel_proof_manifest.json"
assert h256(rb(os.path.join(NOS, MAN))) == selo0["sha256"][MAN], "o manifesto do kernel do Nos nao e' o pinado pelo selo da %s" % VB
fmap0 = jl(os.path.join(NOS, MAN))["formal_files_sha256"]
kp = lambda base, rel: os.path.join(base, "tgl_kernel", *rel.split("/"))
mal = [n for n, h in fmap0.items() if not os.path.isfile(kp(NOS, n)) or h256(rb(kp(NOS, n))) != h]
# a deriva CONHECIDA (DERIVA_CONHECIDA_NOS_v416.json): um arquivo do kernel do Nos que mudou depois do selo da v416 por decisao do operador, por bytes
# (22/11: os limites apagados da docstring da PonteCookLevin nao voltam). So' passa se estiver no registro com o MESMO sha256 de hoje, se o backup ao
# lado guarda os bytes pinados da v416, se a fala confere por sha256, e (conferido mais abaixo) se a v417 substitui o arquivo. Nada volta a v416.
DERIVA = {}
if mal:
    DP = os.path.join(E2, "DERIVA_CONHECIDA_NOS_%s.json" % VB)
    assert os.path.isfile(DP), ("o kernel do Nos nao e' o pinado pelo selo da %s e nao ha registro de deriva conhecida" % VB, len(mal), mal[:5])
    DK = jl(DP)
    assert DK.get("contrato") == "DERIVA_CONHECIDA_NOS_v416_R1" and DK.get("manifesto_v416_sha256") == selo0["sha256"][MAN], "o registro de deriva nao e' deste Nos"
    _dec = DK.get("decisao_do_operador") or {}
    assert os.path.isfile(_dec.get("fala") or "") and h256(rb(_dec["fala"])) == _dec.get("fala_sha256"), "a fala do operador do registro de deriva nao confere por sha256"
    _de = {d["rel"]: d for d in DK.get("derivas") or []}
    for n in mal:
        d = _de.get(n)
        assert d and os.path.isfile(kp(NOS, n)) and h256(rb(kp(NOS, n))) == d["sha256_no_nos"] and d["sha256_pinado_v416"] == fmap0[n], \
            ("o kernel do Nos tem um arquivo fora do selo da %s que nao e' a deriva conhecida (ou mudou de novo)" % VB, n)
        assert os.path.isfile(d["backup_com_o_pinado"]) and h256(rb(d["backup_com_o_pinado"])) == fmap0[n], ("o backup com os bytes pinados da %s sumiu ou mudou" % VB, n)
        DERIVA[n] = {"sha256_no_nos": d["sha256_no_nos"], "sha256_pinado_v416": fmap0[n], "backup_com_o_pinado": d["backup_com_o_pinado"]}
man1 = jl(os.path.join(RUN, MAN)); fmap1 = man1["formal_files_sha256"]
assert man1.get("formal_source_hash") in (None, CM["hash_formal_previsto"]), "o manifesto da rodada traz outro hash formal"
assert len(fmap1) == int(CM["entradas_do_hash"]), ("entradas do hash", len(fmap1), CM["entradas_do_hash"])
mal1 = [n for n, h in fmap1.items() if not os.path.isfile(kp(RUN, n)) or h256(rb(kp(RUN, n))) != h]
assert not mal1, ("o kernel da rodada nao bate com o manifesto selado da %s" % V, len(mal1), mal1[:5])
K_NOVOS = sorted(r for r in fmap1 if r not in fmap0)
K_TROCA = sorted(r for r in fmap1 if r in fmap0 and fmap1[r] != fmap0[r])
K_FORA = sorted(r for r in fmap0 if r not in fmap1)                     # saiu do manifesto: fica no Nos, intocado
assert all(r.endswith(".lean") and "/" in r for r in K_NOVOS), ("modulo novo fora de uma pasta ou que nao e' .lean", [r for r in K_NOVOS if not (r.endswith(".lean") and "/" in r)])
assert not [r for r in K_NOVOS if os.path.exists(kp(NOS, r))], "algum dos modulos novos (%s) ja esta no kernel do Nos -- nao instalo (reverter antes)" % V
for x_ in ("TGL/Audit.lean",):                                          # o que o rito da v416 reescrevia fora do manifesto: so' entra se mudou
    if x_ not in fmap1 and os.path.isfile(kp(RUN, x_)) and os.path.isfile(kp(NOS, x_)) and rb(kp(RUN, x_)) != rb(kp(NOS, x_)):
        K_TROCA.append(x_)
assert set(DERIVA) <= set(K_TROCA), ("a deriva conhecida do Nos nao e' substituida pela %s -- nao instalo (nada volta a %s por instalacao)" % (V, VB), sorted(set(DERIVA) - set(K_TROCA)))
# --- o plano: (rel no Nos, origem na rodada, sha256 esperado ou None)
PLANO = []
PLANO += [(os.path.join("tgl_kernel", *r.split("/")), kp(RUN, r), fmap1.get(r)) for r in K_NOVOS + sorted(K_TROCA)]
ACOMP = sorted(os.path.basename(p) for p in glob.glob(os.path.join(RUN, "tgl_kernel_*capture*.txt")) if ".bak_" not in os.path.basename(p))
# the probes of the final degree (the .lean the run compiled against the kernel and their captures) go to the Nós with the rest
ACOMP += sorted(os.path.basename(p) for p in glob.glob(os.path.join(RUN, "tgl_v415_final_probe_*")) if ".bak_" not in os.path.basename(p)
                and re.fullmatch(r"tgl_v415_final_probe_[a-z0-9_]+(?:_capture\.txt|\.lean)", os.path.basename(p)))
ACOMP += [n for n in ("um_absoluto_pt.aux", "um_absoluto_pt.log", "um_absoluto_pt.out", "um_absoluto_pt.toc",
                      "um_absoluto_en.aux", "um_absoluto_en.log", "um_absoluto_en.out", "um_absoluto_en.toc") if os.path.isfile(os.path.join(RUN, n))]
PLANO += [(n, os.path.join(RUN, n), None) for n in ACOMP]
DECL = ["um_absoluto_selo_acom.json", "um_absoluto_pt.txt", "um_absoluto_en.txt"]
for n in DECL:
    assert os.path.isfile(os.path.join(RUN, n)), ("falta na rodada o arquivo declarado", n)
_acom = jl(os.path.join(RUN, "um_absoluto_selo_acom.json"))
assert _acom.get("um_version") in (None, V), "o sidecar da rodada e' de outra versao"
PLANO += [(n, os.path.join(RUN, n), None) for n in DECL]
PLANO += [(n, os.path.join(RUN, n), S["sha256"][n]) for n in sorted(S["sha256"]) if n != "um.py"]
PLANO += [(STDOUT_N, os.path.join(RUN, STDOUT_N), h256(out_b))]
PLANO += [("um.py", os.path.join(RUN, "um.py"), CM["sha256"])]
PLANO += [("um_absoluto_selo.json", SP_RUN, h256(seal_b))]               # o selo por ultimo
_rels = [os.path.normcase(r) for r, _, _ in PLANO]
assert len(_rels) == len(set(_rels)), "alvo repetido no plano"
# --- leitura de tudo (nenhuma escrita no Nos ate' aqui)
ts = time.strftime("%Y%m%d_%H%M%S")
LIDO, SRC = {}, {}
for rel, src, want in PLANO:
    data = rb(src)
    if want is not None:
        assert h256(data) == want, ("a origem na rodada mudou depois de conferida", rel)
    SRC[rel] = data
    p = os.path.join(NOS, rel)
    if os.path.exists(p):
        assert os.path.isfile(p), ("o alvo no Nos nao e' arquivo", rel)
        assert not os.path.exists(p + ".bak_" + ts), p + ".bak_" + ts
        LIDO[rel] = rb(p)
assert all(r in LIDO for r in DECL + sorted(selo0["sha256"]) + ["um_absoluto_selo.json"]), "falta no Nos algum arquivo que a v416 selou ou declarou"
rec = {"ts": ts, "ensaio": bool(ENSAIO), "versao": V, "base": VB, "estado": "BACKUPS_FEITOS__TROCA_EM_CURSO",
       "rodada": {"pasta": RUN, "rodada_id": RUN_ID, "registro_lancador": RR_P, "registro_lancador_sha256": h256(rb(RR_P)), "rc_final": rc_f,
                  "stdout_sha256": h256(out_b), "selo_sha256": h256(seal_b)},
       "candidato": {"caminho": CM_P, "sha16_arquivo": h16(rb(CM_P)), "um_py_sha256": CM["sha256"], "bytes": int(CM["bytes"])},
       "conferencia_pos_rodada": {"arquivo": CF_P, "sha256": h256(rb(CF_P)), "veredito": CF["veredito"], "n": CF["n"],
                                  "conferidor_sha256": h256(rb(os.path.join(HERE, "conferir_pos_rodada_%s.py" % V))) if os.path.isfile(os.path.join(HERE, "conferir_pos_rodada_%s.py" % V)) else None},
       "pino_recibo_pre_selo": pre, "backups": {}, "novos_no_nos": []}
# --- os backups de BYTES (antes de qualquer troca)
for rel, _, _ in PLANO:
    if rel not in LIDO:
        continue
    p = os.path.join(NOS, rel); b = p + ".bak_" + ts; data = LIDO[rel]
    with open(b, "wb") as f:
        f.write(data)
    assert rb(b) == data, "backup falhou: %s" % b
    if rel in selo0["sha256"]:
        assert h256(data) == selo0["sha256"][rel], ("o backup de um arquivo selado nao tem o sha256 do selo da %s" % VB, rel)
    rec["backups"][rel] = {"backup": b, "bytes": len(data), "sha16": h16(data), "sha256": h256(data), "selado_v416": rel in selo0["sha256"]}
rec["kernel"] = {"modulos_novos_v417": {"fonte": "manifesto selado da rodada menos o manifesto pinado pelo selo da %s" % VB, "n": len(K_NOVOS), "lista": K_NOVOS},
                 "substituidos": {r: {"sha256_antes": h256(LIDO[os.path.join("tgl_kernel", *r.split("/"))]), "sha256_pinado_v416": fmap0.get(r),
                                      "sha256_depois": fmap1.get(r) or h256(SRC[os.path.join("tgl_kernel", *r.split("/"))]),
                                      "backup": rec["backups"][os.path.join("tgl_kernel", *r.split("/"))]["backup"]} for r in sorted(K_TROCA)},
                 "deriva_conhecida_substituida": DERIVA,
                 "fora_do_manifesto_novo_intocados": K_FORA}
rec["selo_v416_pina"] = {"n_arquivos": len(selo0["sha256"]), "arquivos": sorted(selo0["sha256"])}
rec["acompanhantes"] = ACOMP
rec["rodada_intermediaria"] = {"rite_checkpoints": {k_: _rcp.get(k_) for k_ in ("switch_on", "reused", "computed_and_saved", "reading")},
                               "pilar": {"mode": _qp.get("mode"), "all_verified": _qp.get("all_verified")},
                               "autoteste": S.get("fail_closed_selftest"), "heranca": _inh}
REC_P = os.path.join(REG, "APLICADO_AO_CANONICO_%s.json" % ts)


def grava_registro():
    with open(REC_P + ".tmp", "w", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False, indent=1))
    assert os.path.getsize(REC_P + ".tmp") > 0
    os.replace(REC_P + ".tmp", REC_P)


grava_registro()                                                     # a reversao ja' acha os backups, mesmo se a troca parar no meio
# --- a troca: temporario -> tamanho e sha -> o alvo nao mudou -> replace (o selo por ultimo)
for rel, _, _ in PLANO:
    p = os.path.join(NOS, rel); data = SRC[rel]
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".t%s" % ts[-6:]
    assert not os.path.exists(tmp), tmp
    with open(tmp, "wb") as f:
        f.write(data)
    assert os.path.getsize(tmp) == len(data) and h256(rb(tmp)) == h256(data), ("o temporario nao bate", rel)
    if rel in LIDO:
        assert rb(p) == LIDO[rel], ("o alvo no Nos mudou entre a leitura e a troca -- nao substituo", rel)
    else:
        assert not os.path.exists(p), ("apareceu no Nos um arquivo novo durante a instalacao", rel)
        rec["novos_no_nos"].append(rel)
    os.replace(tmp, p)
    assert rb(p) == data, ("a troca nao deixou os bytes da rodada", rel)
# --- a conferencia final do Nos contra o selo novo
selo1 = jl(SP_NOS)
assert selo1.get("um_version") == V and h256(rb(SP_NOS)) == h256(seal_b), "o selo do Nos nao e' o da rodada"
_divf = [n for n, h in sorted(selo1["sha256"].items()) if not os.path.isfile(os.path.join(NOS, n)) or h256(rb(os.path.join(NOS, n))) != h]
assert not _divf, ("o Nos nao bate com o selo da %s depois da instalacao" % V, _divf)
_kf = [n for n, h in fmap1.items() if not os.path.isfile(kp(NOS, n)) or h256(rb(kp(NOS, n))) != h]
assert not _kf, ("o kernel do Nos nao bate com o manifesto da %s depois da instalacao" % V, len(_kf), _kf[:5])
rec["um_py_novo"] = {"bytes": len(cand), "sha16": h16(cand), "origem": os.path.join(RUN, "um.py")}
rec["estado"] = "APLICADO"
grava_registro()
print(json.dumps({"ts": ts, "ensaio": bool(ENSAIO), "um_py_novo": rec["um_py_novo"], "n_backups": len(rec["backups"]), "novos_no_nos": len(rec["novos_no_nos"]),
                  "modulos_novos": len(K_NOVOS), "kernel_substituidos": sorted(K_TROCA), "fora_do_manifesto": K_FORA,
                  "pre_selo_bn": "OK" if pre["ok"] else "DESVIO DECLARADO", "registro": REC_P}, ensure_ascii=False))
