# -*- coding: utf-8 -*-
"""derivar_handoff_v417.py -- derives montar_handoff_e_linhagem_v417.py (the composer of the handoff of the v417, of the block of the
diary and of the addendum of the design) from v416\\montar_handoff_e_linhagem_v416.py: the version names (v416 -> v417, v415 -> v416,
k416 -> k417) and the blocks listed below, each one found exactly once between two unique marks. What changes besides the names:
  * the sources: the house modules come from three places (the branch the author published, the executor's folder and the manager;
    PEDRAS_v417.json says which), and a closure of a public third-party library enters the kernel, counted apart;
  * the seal is the one of the COMPLETE run (the author's order of 13/12/2026: the short run first, then the complete one, unattended up to
    the handoff): the «O que e'» line, the header of the diary and the conference keep the words the custody's tools read (COMPLETA,
    PASSED); the kind of run is checked against the seal, the core and the record of the launcher (the earlier derivation, for an
    intermediate run, is kept beside as derivar_handoff_v417.py.bak_20261213_intermediaria);
  * the page of this version has nineteen sections and no word reserved by the text gate, so no word is swapped;
  * the phrase guard applied to the new texts is the program's inherited one with the rule on the oracle narrowed as the v417 narrows
    it (the function is read from the v417 program itself);
  * the author's word for the run is read from the receipt of the launch (his bytes), whatever its form.
The conference with the custody's own parsers and guards is the mold's.
usage: python -I -B -X utf8 derivar_handoff_v417.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v416", "montar_handoff_e_linhagem_v416.py")
OUT = os.path.join(HERE, "montar_handoff_e_linhagem_v417.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")
assert "\x00" not in t
t = t.replace("v416", "\x00").replace("v415", "v416").replace("\x00", "v417").replace("k416", "k417")


def rep(velho, novo, n=1):
    global t
    assert t.count(velho) == n, (velho[:90], t.count(velho), n)
    t = t.replace(velho, novo)


def bloco(inicio, fim, novo):
    """Replaces the text from the unique `inicio` up to (not including) the first `fim` after it."""
    global t
    assert t.count(inicio) == 1, ("inicio", inicio[:80], t.count(inicio))
    a = t.index(inicio)
    b = t.index(fim, a + len(inicio))
    t = t[:a] + novo + t[b:]


# ---------------------------------------------------------------- the docstring's own lines
rep('"""montar_handoff_e_linhagem_v417.py -- o COMPOSITOR do handoff da v417 (molde: v416\\\\montar_handoff_e_linhagem_v416.py, sem a versao que vivia dentro dela).',
    '"""montar_handoff_e_linhagem_v417.py -- o COMPOSITOR do handoff da v417 (derivado do da v416 por derivar_handoff_v417.py).')
# ---------------------------------------------------------------- the author's words by bytes
bloco('FALA_ORDEM = CUN / ', 'for _p in (FALA_REVISAO,',
      'FALA_ORDEM = CUN / "OPERADOR_13dez_chegou_o_momento_de_concluirmos_a_v417_antes_de_rodar_vamos_conferir_montar_e_examinar_o_que_falta_verbatim.txt"\n'
      'FALA_ABRIR = CUN / "OPERADOR_01dez_agora_vamos_comecar_a_preparar_a_v417_com_os_ultimos_avancos_com_o_kimi_e_o_codex_somente_a_curta_e_publicar_tudo_verbatim.txt"\n'
      'FALA_ENTRA = CUN / "OPERADOR_13dez_sim_claro_entra_tudo_o_acom_apontava_o_simbolo_antigo_de_alpha_ao_quadrado_beta_tgl_e_o_signo_algebrico_principal_verbatim.txt"\n'
      'FALA_SENTIDO = CUN / "OPERADOR_13dez_o_bit_do_sentido_a_meia_nat_de_novo_maquina_e_a_estrutura_capaz_de_ler_o_proprio_codigo_tudo_entra_na_417_verbatim.txt"\n'
      'FALA_FECHAR = CUN / "OPERADOR_13dez_primeiro_a_curta_depois_a_completa_para_a_custodia_nada_existe_de_graca_andar_e_verbo_a_pergunta_volta_sobre_a_maquina_verbatim.txt"\n'
      'FALA_COMPLETA = CUN / "OPERADOR_13dez_eu_vou_dormir_rodar_a_versao_completa_de_forma_desassistida_ate_enviar_o_handoff_verbatim.txt"\n'
      'FALA_REGRA = CUN / "OPERADOR_13dez_quem_criou_a_regra_e28_nao_fui_eu_e_nao_concorda_com_as_minhas_definicoes_recentes_verbatim.txt"\n'
      'FALA_CODEX = CUN / "OPERADOR_30nov_vou_dormir_ao_acabar_de_rodar_emita_o_handoff_de_custodia_e_ative_a_sessao_irma_app_e_bancada_com_o_codex_verbatim.txt"\n'
      'FALA_BIBLIOTECA = CUN / "OPERADOR_01dez_pode_embutir_sim_e_publico_a_questao_se_resolve_com_a_referencia_o_problema_e_usar_escondido_sem_citar_de_onde_foi_verbatim.txt"\n'
      'FALA_README = CUN / "OPERADOR_01dez_nao_tem_problema_aumentarmos_o_readme_o_problema_e_informacao_essencial_nao_visivel_e_nao_indexada_verbatim.txt"\n'
      'FALA_SELO = CUN / "OPERADOR_01dez_siga_com_o_que_e_possivel_o_selo_do_um_py_basta_conferencias_quase_interminaveis_consomem_creditos_verbatim.txt"\n')
rep('for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_ORDEM, FALA_LEITOR, FALA_FECHAR, FALA_CODEX, FRASES, PNP["pt"], PNP["en"]):',
    'for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_ORDEM, FALA_ABRIR, FALA_ENTRA, FALA_SENTIDO, FALA_FECHAR, FALA_COMPLETA, FALA_REGRA, FALA_CODEX,\n'
    '           FALA_BIBLIOTECA, FALA_README, FALA_SELO, PNP["pt"], PNP["en"]):')
# ---------------------------------------------------------------- the facts
rep('V.glob("RODADA_CURTA_v417_*.json")', 'V.glob("RODADA_ENSAIO_v417_*.json")')
rep('assert rr_c, "nao ha rodada curta deste candidato para o ensaio"', 'assert rr_c, "nao ha rodada de ensaio deste candidato"')
rep('CFP, CF = conf_tudo_bate(V, "CONFERENCIA_RODADA_CURTA_v417_*.json")', 'CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json")')
rep('assert CFP, "o conferidor da rodada curta nao bateu"', 'assert CFP, "o conferidor da rodada de ensaio nao bateu"')
rep('um_absoluto_selo.provisorio.json', 'um_absoluto_selo.json', 2)
rep('    body = SO.rstrip(b"\\r\\n").split(b"\\n")\n',
    '    # the kind of run, read from the seal, the core and the record of the launcher: the complete one (in the rehearsal, the run of the rehearsal folder plays its part)\n'
    '    _rc, _inh, _qp = selo.get("rite_checkpoints") or {}, selo.get("selftest_inheritance_v417") or {}, core.get("quantum_pillar_v384") or {}\n'
    '    assert ENSAIO or (selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED" and "selftest_inheritance_v417" not in selo and _rc.get("switch_on") is False\n'
    '                      and _rc.get("reused") == 0 and _qp.get("mode") == "COMPUTE" and _qp.get("all_verified") is True and RR.get("modo") == "COMPLETA"), \\\n'
    '        ("a rodada nao e\' a completa que a v417 pede", selo.get("fail_closed_selftest"), _inh.get("state"), _rc.get("switch_on"), _rc.get("reused"), _qp.get("mode"), RR.get("modo"))\n'
    '    body = SO.rstrip(b"\\r\\n").split(b"\\n")\n')
bloco('    NEW = sorted(set(pm) - set(pm415)); REM = ', '    FONTES = sorted({(r_, f.get("chave"))',
      '    NEW = sorted(set(pm) - set(pm415)); REM = sorted(set(pm415) - set(pm))\n'
      '    MUD = sorted(k for k in set(pm) & set(pm415) if pm[k] != pm415[k] and k not in ("TGLExt.lean", "TGL/Audit.lean"))\n'
      '    NEW_TERC = [k for k in NEW if k.startswith("TGLExt/CLRSLean/")]; NEW_CASA = [k for k in NEW if k not in set(NEW_TERC)]\n'
      '    assert sorted(mods(NEW_CASA)) == sorted(CAN["pedras"]) and len(NEW_TERC) == CAN["n_terceiros"] and not REM and not MUD, (\n'
      '        "os arquivos novos do kernel nao sao os modulos da casa e os arquivos de terceiros do candidato, ou algo saiu ou mudou",\n'
      '        sorted(set(mods(NEW_CASA)) ^ set(CAN["pedras"]))[:8], len(NEW_TERC), REM[:5], MUD[:5])\n')
rep('"REGS": REGS, "REGS16": REGS16, "NEW": NEW, "REM": REM, "FONTES": FONTES,',
    '"REGS": REGS, "REGS16": REGS16, "NEW": NEW, "NEW_CASA": NEW_CASA, "NEW_TERC": NEW_TERC, "REM": REM, "FONTES": FONTES, "RC": _rc, "INH": _inh, "QP": _qp,')
rep('NALL = len(F["NEW"]); MNEW = mods(F["NEW"])', 'NALL = len(F["NEW"]); NCASA = len(F["NEW_CASA"]); NTERC = len(F["NEW_TERC"]); MNEW = mods(F["NEW_CASA"])')
# the phrase guard for the new texts: the inherited one, with the rule on the oracle narrowed as this version's program narrows it
rep('g12, g392 = carregar_guarda(CAN["base_sha256"])\n',
    'g12, g392 = carregar_guarda(CAN["base_sha256"])\n'
    '_src417 = Path(F["um"]).read_bytes().decode("utf-8").replace("\\r\\n", "\\n")\n'
    '_i417 = _src417.index("\\ndef _v417_oraculo_negado(") + 1\n'
    '_NS417 = {}\n'
    'exec(compile(_src417[_i417:_src417.index("\\n\\n\\n", _i417)], "um.py v417 (_v417_oraculo_negado)", "exec"), _NS417)\n'
    '_g12_herdada = g12\n'
    'g12 = lambda t_: [(r_, tr_) for r_, tr_ in _g12_herdada(t_) if not (r_ == "F43_leitor_de_turing_sem_a_E28" and _NS417["_v417_oraculo_negado"](tr_))]\n')
bloco('# as pedras por origem, lidas dos manifestos das fontes congeladas (nunca digitadas)\n', '# ------------------------------------------------------------------ o gate: o da rodada',
      '# os modulos da casa, por origem, e a biblioteca de terceiros, lidos do registro das fontes (nunca digitados)\n'
      '_ped = lj(V / "PEDRAS_v417.json")\n'
      'assert sha(V / "PEDRAS_v417.json") == CAN["pedras_v417_sha256"], "PEDRAS_v417.json nao e\' o do candidato"\n'
      'P_EXEC = [s["modulo"] for s in _ped["pedras"]]; LIBR = _ped["biblioteca"]\n'
      'assert sorted(P_EXEC) == sorted(CAN["pedras"]) == sorted(MNEW) and len(_ped["terceiros"]) == NTERC == CAN["n_terceiros"], "os modulos da casa ou os arquivos de terceiros nao sao os do candidato"\n'
      'assert LIBR["commit"] == CAN["biblioteca"]["commit"] and LIBR["repositorio"] == CAN["biblioteca"]["repository"]\n'
      'ORIG = {o_: sum(1 for s in _ped["pedras"] if s["origem"] == o_) for o_ in ("ramo", "executor", "gerencia")}\n'
      'assert sum(ORIG.values()) == NCASA, ("uma origem fora das tres", sorted({s["origem"] for s in _ped["pedras"]}))\n'
      'NDT = int(CAN["novas_de_terceiros"]); RCK, INH, QP = F["RC"], F["INH"], F["QP"]\n'
      'MAIOR = max(len(k) for k in F["NEW_TERC"])\n')
rep('final_proof_v416', 'final_proof_v415', 2)
rep('    assert sorted(SEC[lg]) == list(range(1, 14)), ("a pagina da v417 (%s) nao tem as treze secoes" % lg, sorted(SEC[lg]))',
    '    assert sorted(SEC[lg]) == list(range(1, 20)), ("a pagina da v417 (%s) nao tem as dezenove secoes" % lg, sorted(SEC[lg]))')
bloco('NOME_SEC = {1: "CARREGA"', 'SEC_PUB = {}',
      'NOME_SEC = {1: "CARREGA", 2: "IGUALDADE_CLASSICA", 3: "BIBLIOTECA", 4: "MAQUINA_TOTAL", 5: "ESCALA", 6: "JONES", 7: "PASSAGENS", 8: "CUSTO", 9: "PORTAS",\n'
      '            10: "NOME_CONJUNTO", 11: "MAQUINAS_E_RELOGIO", 12: "ORACAO_E_SENTIDO", 13: "TOMITA_COM_TRACO", 14: "BANCADAS", 15: "LEITURAS", 16: "SELO", 17: "GATE",\n'
      '            18: "ABERTOS", 19: "NAO_DIZ"}\n'
      '# o portao de texto da G1 reserva «provada/proved» para a frase que traz o estatuto. A pagina desta versao nao usa a palavra: nenhuma troca.\n'
      'TROCAS_PORTAO = {"en": [], "pt": []}\n')
bloco('TIT_EN = "The reader as the verdict', 'if BN["modo"] == "RECIBOS":\n    BN_EN = ',
      'TIT_EN = "The classical equality tied to the frontier, the echo and the modular zero on the tape, the verdict read on the scale of β, and the bit of sense"\n'
      'TIT_PT = "A igualdade clássica amarrada à fronteira, o eco e o zero modular na fita, o veredito lido na escala de β, e o bit do sentido"\n'
      'REGS_EN = ", ".join("`%s` (%d checks)" % (r_, F["NCHK"][r_]) for r_ in F["REGS16"])\n'
      'S1_EN = plano(SEC["en"][1][2]); S1_PT = plano(SEC["pt"][1][2])\n'
      'LIB_EN = "%s, `%s`, commit `%s`" % (LIBR["nome"], LIBR["repositorio"], LIBR["commit"])\n'
      'INT_EN = ("sealed by a complete run: the kernel built from zero, every rite computed, the quantum pillar computed, and the fail-closed selftest run and passed")\n'
      'INT_PT = ("selada por uma rodada completa: o kernel compilado do zero, todos os ritos calculados, o pilar quântico calculado e o autoteste do fecho rodado e "\n'
      '          "aprovado")\n'
      'ENTROU = ("%s: %d new modules of the house in `TGLExt`, all named in the page of the version, and %d files of a public third-party library in `TGLExt/CLRSLean` (%s; "\n'
      '          "each file carries the reference to its origin, and only the import paths were changed); against v416, %d new flags, ladder %d -> %d (%d audited declarations "\n'
      '          "and %d theorems in the axiom report, the %d third-party declarations included and without a flag, none outside the trio); registries by specification, all "\n'
      '          "verified: %s. %s No new number from nature enters this version. Certified by the sha256 the program reads of itself (%s).") % (\n'
      '    TIT_EN, NCASA, NTERC, LIB_EN, NB, A_, B_, F["DECL"], F["THM"], NDT, REGS_EN, S1_EN, U16)\n'
      'KLEIT = ("the kernel proves the terms (kernel validity, not creditation): this version adds %d modules of the house and %d flags against v416, and %d third-party files "\n'
      '         "whose declarations are audited like the others and get no flag, all with axioms in the trio; Python proves no theorem. The registries are by specification: "\n'
      '         "each records its verdict word, what it says and what it does not say, its limits and the kernel declarations it anchors on, by full name, and its checks "\n'
      '         "run again in each rite (all verified). The definitions of the theory enter as input, never as theorems; the readings of this version enter as definition, "\n'
      '         "each beside the kernel term that mirrors it.") % (NCASA, NB, NTERC)\n'
      'ABS = abertos(SEC_PUB["en"][18][2])\n'
      'ABERT = "Stays open: %s; creditation belongs to the observer who rereads, and that of the problem to the Institute." % "; ".join(x[0].lower() + x[1:] for x in ABS)\n'
      'ARCO_EN = ("The custody of v417 (%s): %s. %d new modules of the house, %d files of a cited public third-party library and %d new flags against v416, ladder %d/%d "\n'
      '           "(from %d), all in the trio. Computing the reader on the tape machine that receives only the formula, in polynomial time, stays open. No new number from "\n'
      '           "nature; %s; validity, not creditation.") % (INT_EN, TIT_EN[0].lower() + TIT_EN[1:], NCASA, NTERC, NB, B_, B_, A_, GATE_FR_EN)\n'
      'ARCO_PT = ("A custódia da v417 (%s): %s. %d módulos novos da casa, %d arquivos de uma biblioteca pública de terceiros, citada, e %d bandeiras novas contra a v416, "\n'
      '           "escada %d/%d (a partir de %d), tudo no trio. Computar o leitor na máquina de fita que recebe só a fórmula, em tempo polinomial, segue aberto. Nenhum "\n'
      '           "número novo da natureza; %s; validade, não creditação.") % (INT_PT, TIT_PT[0].lower() + TIT_PT[1:], NCASA, NTERC, NB, B_, B_, A_, GATE_FR_PT)\n'
      'COMMIT = UT.ascii_sem_acento(("v417: %s: %d modulos novos da casa e %d arquivos de uma biblioteca publica de terceiros, citada, no kernel contra a v416, %d bandeiras "\n'
      '                              "novas, escada %d -> %d, tudo no trio; registros por especificacao (%s); selada por rodada completa (kernel do zero, ritos e pilar "\n'
      '                              "calculados, autoteste do fecho rodado e aprovado). Computar o leitor na maquina de fita que recebe so a formula, em tempo "\n'
      '                              "polinomial, segue aberto. Nenhum numero novo da natureza; %s; provado e validade, nao creditacao.") % (\n'
      '    TIT_PT, NCASA, NTERC, NB, A_, B_, ", ".join(F["REGS16"]), GATE_FR_PT.replace("`", "")))\n')
rep('"The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (',
    '"This version was %s. The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (')
rep('    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, DEP["versao"], DEP["doi"])',
    '    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, INT_EN, DEP["versao"], DEP["doi"])')
bloco('OQUEE = ("**O que \\u00e9:**', 'RESP1 = (V / "RESPONDER_AQUI_um_py_v417.md")',
      'OQUEE = ("**O que \\u00e9:** `um.py` **%s** `%s` (%s B) sobre a %s `%s`; %d/%d; COMPLETA; rc 0; selftest PASSED; gate %s; conferidor `%s` (%d/%d); %d m\\u00f3dulos "\n'
      '         "novos contra a %s (%d da casa e %d arquivos de uma biblioteca p\\u00fablica de terceiros) e %d bandeiras novas, tudo no trio; o elo B(n): %s. Selo `%s`.") % (\n'
      '    VER, U16, BYTES_PT, ANT, F["ORIG16"], B_, B_, GATE_OQ, F["CF16"], F["NCF"], F["NCF"], NALL, ANT, NCASA, NTERC, NB,\n'
      '    "RODOU (tres recibos)" if BN["modo"] == "RECIBOS" else "NAO RODOU (decisao do operador)", F["TS"])\n')
# the B(n) did not run and the author's order for this run does not speak of it: the paragraph says so, and presumes no decision of his
bloco('    BN_PAR = ("**O elo B(n) da Bancada Um:** NAO RODOU na %s (%s).', 'OQUEE = ("**O que \\u00e9:**',
      '    BN_PAR = ("**O elo B(n) da Bancada Um:** NAO RODOU na %s (%s). O autor mandou, antes de dormir, rodar a versao completa de forma desassistida ate\' o handoff "\n'
      '              "(bytes %s, sha16 `%s`); a fala nao trata do B(n), e a gerencia nao presume a decisao dele sobre isso. Publicar sem os tres recibos e\' decisao dele: "\n'
      '              "quem grava BN_DISPENSADO_v417.json e\' a custodia, com a palavra dele por bytes ou, sem resposta, como leitura dela, em nome proprio e dito no arquivo, "\n'
      '              "das ordens que ele deu a ela (%s)." % (\n'
      '        VER, "; ".join(BN.get("problemas") or []) or "sem os tres recibos", FALA_COMPLETA.name, sha(FALA_COMPLETA)[:16],\n'
      '        "decisao ja\' gravada pela custodia: %s, fala sha16 `%s`" % (BN.get("decisao"), BN["fala_sha16"]) if BN["modo"] == "DISPENSADO"\n'
      '        else "na entrega vai a fala `%s`, sha16 `%s`" % (Path(BN.get("fala")).name, BN["fala_sha16"])))\n'
      '    BN_PAR += (" A Bancada e o app ficam com o executor (o Codex), por palavra do autor de 30/11, dada para a v416 (bytes %s, sha16 `%s`): a passagem da Bancada "\n'
      '               "para a %s e\' dele, depois da publicacao; a gerencia c1 e a custodia nao tocam a Bancada nem o app." % (FALA_CODEX.name, sha(FALA_CODEX)[:16], VER))\n'
      '    PEND_BN = "o B(n) da v417 n\\u00e3o rodou: publicar sem os tr\\u00eas recibos \\u00e9 decis\\u00e3o dele, que a cust\\u00f3dia registra (a palavra dele, ou a leitura dela em nome pr\\u00f3prio)"\n')
bloco('RESP1 = (V / "RESPONDER_AQUI_um_py_v417.md")', '# a guarda privada: o recibo da fase DEPOIS da rodada',
      '# a palavra do autor para a rodada, por bytes: o recibo que o lancador leu, pinado a este candidato e a esta pagina\n'
      'REC_P1 = V / "RECIBO_PALAVRA_DO_AUTOR_v417.json"\n'
      'if REC_P1.is_file():\n'
      '    _r1 = json.loads(REC_P1.read_text(encoding="utf-8"))\n'
      '    _f1 = Path(_r1.get("fala") or "")\n'
      '    _ok1 = (_r1.get("decisao") in ("CONCORDA", "ORDEM_DE_RODAR_A_COMPLETA_DESASSISTIDA") and _f1.is_file() and sha(_f1) == _r1.get("fala_sha256")\n'
      '            and _r1.get("candidato_sha256") == F["CAN"]["sha256"] and _r1.get("pagina_sha256") == [sha(PAG["pt"]), sha(PAG["en"])])\n'
      '    assert _ok1, ("o recibo da palavra do autor nao confere com este candidato e esta pagina", str(REC_P1))\n'
      '    PAG_PALAVRA = ("a ordem do autor de rodar a versão completa de forma desassistida até o handoff, pelos bytes dele (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`); a "\n'
      '                   "forma fixa «1: concordo» não foi pedida, e ele não leu a página na forma final" % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16])) \\\n'
      '        if _r1.get("decisao") != "CONCORDA" else \\\n'
      '        ("a palavra do autor para a rodada, «1: concordo», pelos bytes dele (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16]))\n'
      'else:\n'
      '    assert ENSAIO, "falta o recibo da palavra do autor para a rodada (RECIBO_PALAVRA_DO_AUTOR_v417.json)"\n'
      '    _f1 = FALA_COMPLETA\n'
      '    PAG_PALAVRA = "a ordem do autor de rodar a versão completa de forma desassistida até o handoff (ensaio: o recibo ainda não existe; a fala está em `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16])\n')
# ---------------------------------------------------------------- the paragraphs for the custody
bloco('     "**A l\\u00edngua do leitor muda nesta vers\\u00e3o:**', '     "**A revis\\u00e3o final antes do push:**',
      '     "**O selo desta vers\\u00e3o \\u00e9 de rodada completa:** por ordem do autor de 13/12 (bytes `work\\\\cunhagens_13out\\\\%s`, sha16 `%s`: primeiro a curta, depois a "\n'
      '     "completa; e `%s`, sha16 `%s`: a completa, desassistida, at\\u00e9 o handoff). O selo diz o que a rodada foi: `rite_checkpoints` traz a chave desligada (`switch_on` %s) e "\n'
      '     "%s ritos reaproveitados; o pilar qu\\u00e2ntico foi calculado nesta rodada (o registro `quantum_pillar_v384` diz o modo `%s`, verificado); `fail_closed_selftest` \\u00e9 "\n'
      '     "`%s`, e o selo n\\u00e3o traz o bloco `selftest_inheritance_v417`, que o programa s\\u00f3 grava quando o autoteste \\u00e9 herdado: nesta rodada ele rodou. A esteira G1 l\\u00ea o que sempre leu (`FAIL_CLOSED_SELFTEST_PASSED`, "\n'
      '     "`rite_checkpoints.switch_on` falso e \\u00abCOMPLETA\\u00bb na linha do \\u00abO que \\u00e9\\u00bb): nenhuma checagem da cust\\u00f3dia precisa mudar. O programa desta vers\\u00e3o tamb\\u00e9m sabe "\n'
      '     "selar por uma rodada intermedi\\u00e1ria (a se\\u00e7\\u00e3o 16 da p\\u00e1gina); esta n\\u00e3o foi uma. Antes dela rodou a rodada curta, numa pasta que nunca \\u00e9 instalada, e o "\n'
      '     "conferidor dela bateu. **A guarda de frases:** a regra herdada da v409 que pedia duas ressalvas em todo trecho com a palavra \\u00abor\\u00e1culo\\u00bb era da ger\\u00eancia, n\\u00e3o do "\n'
      '     "autor (bytes `work\\\\cunhagens_13out\\\\%s`, sha16 `%s`); na v417 o programa a estreita: o trecho que s\\u00f3 nega o or\\u00e1culo, ou s\\u00f3 nomeia um termo do kernel, n\\u00e3o deve "\n'
      '     "as ressalvas. Os blocos p\\u00fablicos abaixo foram conferidos com a guarda assim estreitada, lida do pr\\u00f3prio `um.py` v417."\n'
      '     % (FALA_FECHAR.name, sha(FALA_FECHAR)[:16], FALA_COMPLETA.name, sha(FALA_COMPLETA)[:16], RCK.get("switch_on"), RCK.get("reused"), QP.get("mode"),\n'
      '        F["selo"].get("fail_closed_selftest"), FALA_REGRA.name, sha(FALA_REGRA)[:16]), "",\n'
      '     "**A biblioteca de terceiros:** por decis\\u00e3o do autor de 01/12 (bytes `work\\\\cunhagens_13out\\\\%s`, sha16 `%s`), o kernel embute %d arquivos da biblioteca "\n'
      '     "p\\u00fablica %s (`%s`, commit `%s`, de %s), em `tgl_kernel/TGLExt/CLRSLean/`, com a refer\\u00eancia \\u00e0 origem: cada arquivo traz um cabe\\u00e7alho com a biblioteca, o "\n'
      '     "reposit\\u00f3rio, o commit, o caminho original e o sha256 e o blob git do original; o programa traz o \\u00edndice (`_V417_THIRD_PARTY`, uma linha por arquivo), "\n'
      '     "e o registro `biblioteca_de_terceiros_v417` o confere a cada rodada. S\\u00f3 o caminho dos imports da pr\\u00f3pria biblioteca foi mudado. As %d declara\\u00e7\\u00f5es dela "\n'
      '     "est\\u00e3o no relat\\u00f3rio de axiomas, no trio, sem bandeira: n\\u00e3o contam na escada. **A \\u00e1rvore do commit n\\u00e3o traz arquivo de licen\\u00e7a**; a decis\\u00e3o do autor "\n'
      '     "\\u00e9 que a refer\\u00eancia resolve, e o que n\\u00e3o se admite \\u00e9 uso escondido. Logo o README, o site e a p\\u00e1gina do reposit\\u00f3rio trazem a refer\\u00eancia \\u00e0 vista "\n'
      '     "(o bloco `TEXTO_PUBLICO_README_*_BIBLIOTECA_v417` abaixo). O manifesto por arquivo vai na entrega: `work\\\\cadeia_de_selo\\\\v417\\\\PEDRAS_v417.json` (sha16 `%s`). "\n'
      '     "**Os caminhos ficaram longos:** o maior caminho relativo de um arquivo novo dentro do kernel tem %d caracteres; o Windows desta m\\u00e1quina est\\u00e1 sem caminhos "\n'
      '     "longos (`LongPathsEnabled` 0), e o limite \\u00e9 de 259. No N\\u00f3s cabe; numa pasta de destino mais funda (um backup que guarde a \\u00e1rvore do espelho, um clone "\n'
      '     "noutro lugar) pode n\\u00e3o caber: copiar com `robocopy` ou com o prefixo de caminho longo, e medir antes."\n'
      '     % (FALA_BIBLIOTECA.name, sha(FALA_BIBLIOTECA)[:16], NTERC, LIBR["nome"], LIBR["repositorio"], LIBR["commit"], LIBR["data_do_commit"][:10], NDT,\n'
      '        sha(V / "PEDRAS_v417.json")[:16], MAIOR), "",\n')
bloco('     "**Pend\\u00eancias S\\u00d3 do operador:**', '     "**Para a sess\\u00e3o de cust\\u00f3dia:**", "",',
      '     "**Pend\\u00eancias S\\u00d3 do operador:** (1) o dep\\u00f3sito no Zenodo; (2) a leitura da p\\u00e1gina na forma final: a rodada saiu com %s; o que ele quiser mudar entra "\n'
      '     "na vers\\u00e3o seguinte, ou numa rodada nova por ordem dele; (3) %s; (4) a palavra dele sobre o que segue de fora (`RESPONDER_AQUI_um_py_v417.md`): a pedra da "\n'
      '     "f\\u00f3rmula, o termo que espelha \\u00abtipo II\\u00bb e \\u00aba passagem\\u00bb, a reda\\u00e7\\u00e3o da frase da se\\u00e7\\u00e3o da computa\\u00e7\\u00e3o herdada da v409 e a ponte como tor\\u00e7\\u00e3o de "\n'
      '     "Cartan, que entrou como leitura dele e n\\u00e3o tem termo no kernel; (5) [OPEN]: a credita\\u00e7\\u00e3o, de quem observa de fora; %s."\n'
      '     % (PAG_PALAVRA, PEND_BN or "o B(n) rodou: nada a decidir sobre ele", "; ".join(x[0].lower() + x[1:] for x in abertos(SEC["pt"][18][2]))), "",\n')
bloco('     "5. **O README:**', '     "6. **As fontes pinadas:**',
      '     "5. **O README:** os blocos `TEXTO_PUBLICO_README_*_v417` abaixo s\\u00e3o o texto p\\u00fablico desta vers\\u00e3o, as dezenove se\\u00e7\\u00f5es da p\\u00e1gina da v417; o lugar \\u00e9 da "\n'
      '     "cust\\u00f3dia. Por decis\\u00e3o do autor de 01/12 (bytes `work\\\\cunhagens_13out\\\\%s`, sha16 `%s`), o README pode crescer: o defeito \\u00e9 informa\\u00e7\\u00e3o essencial "\n'
      '     "n\\u00e3o vis\\u00edvel e n\\u00e3o indexada. N\\u00e3o h\\u00e1 `PARAGRAFO_*` nesta vers\\u00e3o (o \\u201co que mudou\\u201d do README sai da primeira frase do `ARCO_EN`). A p\\u00e1gina desta vers\\u00e3o, a "\n'
      '     "se\\u00e7\\u00e3o pr\\u00f3pria da computa\\u00e7\\u00e3o e o resumo que o `um.py` v417 emite j\\u00e1 n\\u00e3o usam \\u00abprovada/proved\\u00bb fora da frase do estatuto: nenhuma troca de palavra "\n'
      '     "nos blocos (%d). A se\\u00e7\\u00e3o da v416, que o artigo selado carrega, fica como foi selada."\n'
      '     % (FALA_README.name, sha(FALA_README)[:16], N_TROCAS_PORTAO),\n')
bloco('     "7. **O que entrou, por origem:**', '     "**Textos da cust\\u00f3dia (n\\u00fameros lidos',
      '     "7. **O que entrou, por origem:** %d m\\u00f3dulos da casa, congelados por bytes: %d do ramo que o autor publicou (`MANIFESTO_RAMO_v417.json`, sha16 `%s`), %d da "\n'
      '     "pasta de trabalho do executor (`MANIFESTO_FONTES_v417.json`, sha16 `%s`) e %d da ger\\u00eancia (`PEDRAS_C1_v417.json`, sha16 `%s`); e %d arquivos de terceiros, lidos "\n'
      '     "dos objetos do commit citado (o id de cada blob conferido). Ordem do autor por bytes: `work\\\\cunhagens_13out\\\\%s` (sha16 `%s`), `%s` (sha16 `%s`) e `%s` (sha16 "\n'
      '     "`%s`). A d\\u00edvida que o autor apontou em 01/12 (bytes `%s`, sha16 `%s`): depois do selo, s\\u00f3 o transporte; a cust\\u00f3dia n\\u00e3o empilha confer\\u00eancia al\\u00e9m das da "\n'
      '     "esteira." % (NCASA, ORIG["ramo"], sha(V / "MANIFESTO_RAMO_v417.json")[:16], ORIG["executor"], sha(V / "MANIFESTO_FONTES_v417.json")[:16], ORIG["gerencia"],\n'
      '                  sha(V / "PEDRAS_C1_v417.json")[:16], NTERC, FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_ENTRA.name, sha(FALA_ENTRA)[:16], FALA_SENTIDO.name,\n'
      '                  sha(FALA_SENTIDO)[:16], FALA_SELO.name, sha(FALA_SELO)[:16]), "",\n')
# ---------------------------------------------------------------- the diary and the design
bloco('CAB = ("## %s \\u2014 **%s SELADA (COMPLETA)**', 'linhagem = "\\n".join(LIN)',
      'CAB = ("## %s \\u2014 **%s SELADA (COMPLETA)** `%s` \\u2014 %s (%s): %d m\\u00f3dulos novos, escada %d \\u2192 %d") % (HOJE, VER, U16, TIT_PT, VER, NALL, A_, B_)\n'
      'LIN = ["", CAB, "<!-- linhagem_%s_selada -->" % VER, "",\n'
      '       "**O que entrou** [REAL, lido por script]: o `um.py` sha16 `%s` (%s B) sobre a v416 `%s`; escada **%d/%d** (antes %d/%d); %d arquivos novos no kernel: %d "\n'
      '       "m\\u00f3dulos da casa (%d do ramo que o autor publicou, %d da pasta do executor e %d da ger\\u00eancia; a lista est\\u00e1 em `PEDRAS_v417.json`) e %d arquivos da "\n'
      '       "biblioteca p\\u00fablica %s (`%s`, commit `%s`), em `TGLExt/CLRSLean/`, com a refer\\u00eancia no cabe\\u00e7alho de cada um e s\\u00f3 o caminho dos imports mudado; %d "\n'
      '       "bandeiras novas; %d declara\\u00e7\\u00f5es auditadas e %d teoremas no relat\\u00f3rio de axiomas (as %d de terceiros inclu\\u00eddas, sem bandeira), nenhuma fora do trio; "\n'
      '       "registros por especifica\\u00e7\\u00e3o, todos verificados: %s; %s; selo `%s` (sha16 `%s`); o stdout do rito tem `RITO_RC=0` (sha16 `%s`); conferidor TUDO BATE "\n'
      '       "(%d/%d); o elo B(n): %s." % (\n'
      '           U16, BYTES_PT, F["ORIG16"], B_, B_, A_, A_, NALL, NCASA, ORIG["ramo"], ORIG["executor"], ORIG["gerencia"], NTERC, LIBR["nome"], LIBR["repositorio"],\n'
      '           LIBR["commit"], NB, F["DECL"], F["THM"], NDT,\n'
      '           "; ".join("`%s` (`%s\\u2026`, %d checagens)" % (r_, F["VPRE"][r_], F["NCHK"][r_]) for r_ in F["REGS16"]), GATE_FR_PT, F["TS"], F["SELO16"], F["SO16"],\n'
      '           F["NCF"], F["NCF"], "rodou (tres recibos)" if BN["modo"] == "RECIBOS" else "n\\u00e3o rodou (decis\\u00e3o do operador)"), "",\n'
      '       "**A rodada** [REAL, lido do selo]: completa. O kernel compilado do zero; a chave dos pontos de controle desligada e %s ritos reaproveitados; o pilar "\n'
      '       "qu\\u00e2ntico no modo `%s`; o autoteste do fecho `%s`, rodado nesta rodada (o selo n\\u00e3o traz bloco de heran\\u00e7a); c\\u00f3digo final do lan\\u00e7ador %s. O registro `arquivo_unico_v414` "\n'
      '       "passou a dizer os dois modos do pilar e o autoteste da rodada ou herdado; o programa sabe selar tamb\\u00e9m por rodada intermedi\\u00e1ria, e esta n\\u00e3o foi uma." % (\n'
      '           RCK.get("reused"), QP.get("mode"), F["selo"].get("fail_closed_selftest"), F["RCL"]), "",\n'
      '       "**A ordem e o caminho** [INPUT; registro paralelo]: a v417 foi aberta em 01/12 para trazer ao kernel o que a bancada derivou depois do congelamento da v416 "\n'
      '       "(fala por bytes `%s`, sha16 `%s`); no mesmo dia o autor decidiu que a biblioteca p\\u00fablica pode ser embutida com a refer\\u00eancia indexada (fala `%s`, sha16 "\n'
      '       "`%s`). Em 13/12 ele mandou concluir a vers\\u00e3o com tudo o que derivou no per\\u00edodo, conferindo antes se tudo tinha subido (fala `%s`, sha16 `%s`); disse que "\n'
      '       "tudo entra, com os m\\u00f3dulos da ger\\u00eancia e os nomes dados a eles (falas `%s`, sha16 `%s`, e `%s`, sha16 `%s`); fixou a ordem das rodadas, primeiro a curta "\n'
      '       "e depois a completa (fala `%s`, sha16 `%s`); e, antes de dormir, mandou rodar a completa de forma desassistida at\\u00e9 o handoff (fala `%s`, sha16 `%s`). A "\n'
      '       "primeira rodada curta terminou com c\\u00f3digo 0 e o conferidor achou dois defeitos da montagem (a contagem do livro-raz\\u00e3o da v389 somava os arquivos de "\n'
      '       "terceiros; a lista de chaves novas do conferidor); consertados, a segunda bateu, e s\\u00f3 ent\\u00e3o saiu a completa%s. A bancada amarrou a igualdade cl\\u00e1ssica "\n'
      '       "das duas classes \\u00e0 fronteira, com o teorema de Cook\\u2013Levin tomado da biblioteca; construiu a m\\u00e1quina total, que decide por enumera\\u00e7\\u00e3o; leu o eco e o "\n'
      '       "zero modular na fita; leu o veredito num d\\u00edgito na escala de \\u03b2; e mediu que as realiza\\u00e7\\u00f5es constru\\u00eddas t\\u00eam custo exponencial. A ger\\u00eancia trouxe ao "\n'
      '       "kernel o bit do sentido, a m\\u00e1quina que l\\u00ea o pr\\u00f3prio c\\u00f3digo, a busca que l\\u00ea os c\\u00f3digos e o n\\u00e3o como rel\\u00f3gio. A fronteira segue sem termo. A palavra "\n'
      '       "da rodada: %s. As p\\u00e1ginas da v417 (sha16 `%s` e `%s`); a revis\\u00e3o final s\\u00f3 com tudo instalado e funcionando, antes de publicar (fala sha16 `%s`), feita "\n'
      '       "pela ger\\u00eancia, sem outro modelo (fala sha16 `%s`). Validade n\\u00e3o \\u00e9 credita\\u00e7\\u00e3o; `NOT_FALSIFIED` nunca \\u00e9 `CONFIRMED`." % (\n'
      '           FALA_ABRIR.name, sha(FALA_ABRIR)[:16], FALA_BIBLIOTECA.name, sha(FALA_BIBLIOTECA)[:16], FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_ENTRA.name,\n'
      '           sha(FALA_ENTRA)[:16], FALA_SENTIDO.name, sha(FALA_SENTIDO)[:16], FALA_FECHAR.name, sha(FALA_FECHAR)[:16], FALA_COMPLETA.name, sha(FALA_COMPLETA)[:16],\n'
      '           CONF_NAO_BATEU_LIN, PAG_PALAVRA, sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(FALA_REVISAO)[:16], sha(FALA_REVISAO_FINAL)[:16]), ""]\n')
bloco('ADENDO = ["", "## ADENDO %s \\u2014 a v417 selada', 'adendo = "\\n".join(ADENDO)',
      'ADENDO = ["", "## ADENDO %s \\u2014 a v417 selada `%s` (o caminho cr\\u00edtico n\\u00e3o muda de estatuto)" % (HOJE, U16), "<!-- desenho_%s_selada -->" % VER, "",\n'
      '          "A v417 acrescenta %d m\\u00f3dulos da casa e %d arquivos de uma biblioteca p\\u00fablica de terceiros ao kernel contra a v416; escada %d \\u2192 %d, tudo no trio. "\n'
      '          "Nenhum dos m\\u00f3dulos deriva a hip\\u00f3tese H3 nem \\u00e9 termo da fronteira na l\\u00edngua cl\\u00e1ssica (`AFronteira`: computar o leitor, na m\\u00e1quina de fita que "\n'
      '          "recebe s\\u00f3 a f\\u00f3rmula, em tempo polinomial); o enunciado do fecho da v392 n\\u00e3o muda. O que a vers\\u00e3o acrescenta ao desenho: a fronteira equivale, por termo "\n'
      '          "do kernel, \\u00e0 igualdade cl\\u00e1ssica das duas classes escrita com as defini\\u00e7\\u00f5es do livro-texto (com o teorema de Cook\\u2013Levin tomado da biblioteca) e \\u00e0 "\n'
      '          "exist\\u00eancia de um leitor de unidade fixa; a m\\u00e1quina total decide por enumera\\u00e7\\u00e3o; as realiza\\u00e7\\u00f5es constru\\u00eddas do leitor t\\u00eam custo exponencial nas "\n'
      '          "fam\\u00edlias medidas; e, com um rel\\u00f3gio do sim, o veredito falso \\u00e9 o sil\\u00eancio da busca dentro dele (`ONaoEORelogio`), sem que nenhum rel\\u00f3gio polinomial "\n'
      '          "esteja provado. O selo \\u00e9 de rodada completa. O gate \\u00e9 o da v416, lido de novo na rodada: %s. Validade no kernel n\\u00e3o \\u00e9 credita\\u00e7\\u00e3o."\n'
      '          % (NCASA, NTERC, A_, B_, GATE_FR_PT), ""]\n')
# ---------------------------------------------------------------- the conference (the words the custody reads stay: COMPLETA, PASSED)
rep('for k in ("A l\\u00edngua do leitor muda nesta vers\\u00e3o", "A revis\\u00e3o final antes do push", "A interface do Um depois da publica\\u00e7\\u00e3o"):',
    'for k in ("O selo desta vers\\u00e3o \\u00e9 de rodada completa", "A biblioteca de terceiros", "A revis\\u00e3o final antes do push", "A interface do Um depois da publica\\u00e7\\u00e3o"):')
rep('"nota": "ENSAIO: a rodada curta da v417 no papel da rodada selada (selo retido), B(n) pela fala do autor; nada escrito no Nos"}',
    '"nota": "ENSAIO: a rodada de ensaio da v417 (C:\\\\t\\\\k417\\\\curta) no papel da rodada que sela, B(n) pela fala do autor; nada escrito no Nos"}')
# ---------------------------------------------------------------- 14/12: the conference that did not match is said in the handoff
# (read from the files: none -> nothing is said; one, with the single failing check of the selftest block -> the sentence; anything else -> stop)
rep('com veredito aprovador para este `um.py`"\n'
    '                    % (REV_FINAL.name, sha(REV_FINAL)[:16])) if _okf else',
    'com veredito aprovador para este `um.py`%s"\n'
    '                    % (REV_FINAL.name, sha(REV_FINAL)[:16], CONF_NAO_BATEU_FR)) if _okf else')
rep('REV_FINAL = V / "REVISAO_FINAL_v417.md"\n',
    '_nb = [(p_, lj(p_)) for p_ in sorted(V.glob("CONFERENCIA_POS_RODADA_v417_*.json")) if ".bak_" not in p_.name]\n'
    '_nb = [(p_, r_) for p_, r_ in _nb if r_.get("veredito") != "TUDO_BATE"]\n'
    'CONF_NAO_BATEU_FR = CONF_NAO_BATEU_LIN = ""\n'
    'if _nb and not ENSAIO:\n'
    '    _falhas = [c_.get("checagem", "") for c_ in _nb[0][1].get("checagens") or [] if not c_.get("ok")]\n'
    '    if len(_nb) != 1 or len(_falhas) != 1 or not _falhas[0].startswith("autoteste fail-closed"):\n'
    '        raise SystemExit("ha conferencia pos-rodada que nao bateu por motivo que o handoff nao sabe dizer: %s" % [p_.name for p_, _ in _nb])\n'
    '    _cb, _rb = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v417_*.json")\n'
    '    assert _cb is not None and _cb.name > _nb[0][0].name, "a conferencia que bateu tem de ser posterior a que nao bateu"\n'
    '    CONF_NAO_BATEU_FR = (". Antes da instala\\u00e7\\u00e3o, o conferidor de depois da rodada disse NAO_BATE uma vez (`%s`, %s de %s checagens), por defeito da "\n'
    '                         "ferramenta da ger\\u00eancia, n\\u00e3o do programa: ela esperava no selo o bloco `selftest_inheritance_v417`, que o programa s\\u00f3 grava quando o "\n'
    '                         "autoteste \\u00e9 herdado. Corrigida a leitura, o conferidor bateu (`%s`, %s de %s), com o mesmo candidato, a mesma rodada e o mesmo selo; "\n'
    '                         "nada foi instalado antes disso, e est\\u00e1 dito no parecer"\n'
    '                         % (_nb[0][0].name, _nb[0][1].get("n_ok"), _nb[0][1].get("n"), _cb.name, _rb.get("n_ok"), _rb.get("n")))\n'
    '    CONF_NAO_BATEU_LIN = ("; depois dela, a primeira confer\\u00eancia disse NAO_BATE (%s de %s) por defeito da ferramenta da ger\\u00eancia, que esperava no selo um "\n'
    '                          "bloco que o programa s\\u00f3 grava quando o autoteste \\u00e9 herdado; corrigida a leitura, a confer\\u00eancia bateu (%s de %s), com o mesmo "\n'
    '                          "candidato, a mesma rodada e o mesmo selo, e s\\u00f3 ent\\u00e3o a vers\\u00e3o foi instalada"\n'
    '                          % (_nb[0][1].get("n_ok"), _nb[0][1].get("n"), _rb.get("n_ok"), _rb.get("n")))\n'
    'REV_FINAL = V / "REVISAO_FINAL_v417.md"\n')
assert "FRASES" not in t.replace("FRASES_", ""), "a reference to the phrases file of the v416 is left"
assert "FALA_LEITOR" not in t, "a reference to a speech this version does not carry is left"
compile(t, OUT, "exec")
b = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16])
