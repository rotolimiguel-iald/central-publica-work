# -*- coding: utf-8 -*-
"""derivar_handoff_v417.py -- derives montar_handoff_e_linhagem_v417.py (the composer of the handoff of the v417, of the block of the
diary and of the addendum of the design) from v416\\montar_handoff_e_linhagem_v416.py: the version names (v416 -> v417, v415 -> v416,
k416 -> k417) and the blocks listed below, each one found exactly once between two unique marks. What changes besides the names:
  * the sources: the house modules come from the executor's folder (PEDRAS_v417.json), and a closure of a public third-party library
    enters the kernel, counted apart;
  * the seal is the one of an INTERMEDIATE run (the rites computed, the pillar reused by its key, the selftest inherited): the «O que é»
    line, the header of the diary, the paragraphs for the custody and the texts say so, with what the custody needs from the author;
  * the page of this version (thirteen sections, other names) has no word reserved by the text gate, so no word is swapped;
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


E = lambda s: s.encode("unicode_escape").decode("ascii").replace("\\\\", "\\")   # not used for anchors; kept for reading

# ---------------------------------------------------------------- the docstring's own lines
rep('"""montar_handoff_e_linhagem_v417.py -- o COMPOSITOR do handoff da v417 (molde: v416\\\\montar_handoff_e_linhagem_v416.py, sem a versao que vivia dentro dela).',
    '"""montar_handoff_e_linhagem_v417.py -- o COMPOSITOR do handoff da v417 (derivado do da v416 por derivar_handoff_v417.py).')
# ---------------------------------------------------------------- the author's words by bytes
bloco('FALA_ORDEM = CUN / ', 'for _p in (FALA_REVISAO,',
      'FALA_ORDEM = CUN / "OPERADOR_01dez_agora_vamos_comecar_a_preparar_a_v417_com_os_ultimos_avancos_com_o_kimi_e_o_codex_somente_a_curta_e_publicar_tudo_verbatim.txt"\n'
      'FALA_LEITOR = CUN / "OPERADOR_30nov_o_teorema_do_leitor_nao_existe_maquina_sem_leitor_nao_existe_objeto_sem_observador_incorporar_tudo_o_que_apresentei_ao_kimi_verbatim.txt"\n'
      'FALA_FECHAR = CUN / "OPERADOR_01dez_ja_avancamos_mais_estamos_fechando_o_que_falta_incorpore_tudo_e_deixe_preparado_para_rodar_a_v417_verbatim.txt"\n'
      'FALA_CODEX = CUN / "OPERADOR_30nov_vou_dormir_ao_acabar_de_rodar_emita_o_handoff_de_custodia_e_ative_a_sessao_irma_app_e_bancada_com_o_codex_verbatim.txt"\n'
      'FALA_BIBLIOTECA = CUN / "OPERADOR_01dez_pode_embutir_sim_e_publico_a_questao_se_resolve_com_a_referencia_o_problema_e_usar_escondido_sem_citar_de_onde_foi_verbatim.txt"\n'
      'FALA_README = CUN / "OPERADOR_01dez_nao_tem_problema_aumentarmos_o_readme_o_problema_e_informacao_essencial_nao_visivel_e_nao_indexada_verbatim.txt"\n'
      'FALA_SELO = CUN / "OPERADOR_01dez_siga_com_o_que_e_possivel_o_selo_do_um_py_basta_conferencias_quase_interminaveis_consomem_creditos_verbatim.txt"\n')
rep('for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_ORDEM, FALA_LEITOR, FALA_FECHAR, FALA_CODEX, FRASES, PNP["pt"], PNP["en"]):',
    'for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_ORDEM, FALA_LEITOR, FALA_FECHAR, FALA_CODEX, FALA_BIBLIOTECA, FALA_README, FALA_SELO, PNP["pt"], PNP["en"]):')
# ---------------------------------------------------------------- the facts
rep('V.glob("RODADA_CURTA_v417_*.json")', 'V.glob("RODADA_ENSAIO_v417_*.json")')
rep('assert rr_c, "nao ha rodada curta deste candidato para o ensaio"', 'assert rr_c, "nao ha rodada de ensaio deste candidato"')
rep('CFP, CF = conf_tudo_bate(V, "CONFERENCIA_RODADA_CURTA_v417_*.json")', 'CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json")')
rep('assert CFP, "o conferidor da rodada curta nao bateu"', 'assert CFP, "o conferidor da rodada de ensaio nao bateu"')
rep('um_absoluto_selo.provisorio.json', 'um_absoluto_selo.json', 2)
rep('        assert selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED"\n', '')
rep('    body = SO.rstrip(b"\\r\\n").split(b"\\n")\n',
    '    # the seal of an intermediate version: what was reused and what was inherited, read from the seal and the core\n'
    '    _rc, _inh, _qp = selo.get("rite_checkpoints") or {}, selo.get("selftest_inheritance_v417") or {}, core.get("quantum_pillar_v384") or {}\n'
    '    assert selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V416" and _inh.get("state") == "INHERITED" \\\n'
    '        and _inh.get("base_seal_sha256") == sha(COFRE415 / "um_absoluto_selo.json") and _inh.get("base_um_py_sha256") == CAN["base_sha256"], "o selo nao traz o autoteste herdado do selo do cofre da v416"\n'
    '    assert _rc.get("switch_on") is True and type(_rc.get("reused")) is int and (ENSAIO or _rc.get("reused") == 0) and _qp.get("mode") == "REUSE" and _qp.get("all_verified") is True, \\\n'
    '        ("a rodada nao e\' a intermediaria que a v417 pede", {k_: _rc.get(k_) for k_ in ("switch_on", "reused", "computed_and_saved")}, _qp.get("mode"))\n'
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
bloco('# as pedras por origem, lidas dos manifestos das fontes congeladas (nunca digitadas)\n', '# ------------------------------------------------------------------ o gate: o da rodada',
      '# os modulos da casa e a biblioteca de terceiros, lidos do registro das fontes (nunca digitados)\n'
      '_ped = lj(V / "PEDRAS_v417.json")\n'
      'assert sha(V / "PEDRAS_v417.json") == CAN["pedras_v417_sha256"], "PEDRAS_v417.json nao e\' o do candidato"\n'
      'P_EXEC = [s["modulo"] for s in _ped["pedras"]]; LIBR = _ped["biblioteca"]\n'
      'assert sorted(P_EXEC) == sorted(CAN["pedras"]) == sorted(MNEW) and len(_ped["terceiros"]) == NTERC == CAN["n_terceiros"], "os modulos da casa ou os arquivos de terceiros nao sao os do candidato"\n'
      'assert LIBR["commit"] == CAN["biblioteca"]["commit"] and LIBR["repositorio"] == CAN["biblioteca"]["repository"]\n'
      'NDT = int(CAN["novas_de_terceiros"]); RCK, INH, QP = F["RC"], F["INH"], F["QP"]\n'
      'MAIOR = max(len(k) for k in F["NEW_TERC"])\n')
rep('final_proof_v416', 'final_proof_v415', 2)
bloco('NOME_SEC = {1: "CARREGA"', 'SEC_PUB = {}',
      'NOME_SEC = {1: "CARREGA", 2: "IGUALDADE_CLASSICA", 3: "BIBLIOTECA", 4: "MAQUINA_TOTAL", 5: "ESCALA", 6: "JONES", 7: "PASSAGENS", 8: "CUSTO", 9: "LEITURAS",\n'
      '            10: "SELO", 11: "GATE", 12: "ABERTOS", 13: "NAO_DIZ"}\n'
      '# o portao de texto da G1 reserva «provada/proved» para a frase que traz o estatuto. A pagina desta versao nao usa a palavra: nenhuma troca.\n'
      'TROCAS_PORTAO = {"en": [], "pt": []}\n')
bloco('TIT_EN = "The reader as the verdict', 'if BN["modo"] == "RECIBOS":\n    BN_EN = ',
      'TIT_EN = "The classical equality tied to the frontier, the echo and the modular zero on the tape, and the verdict read on the scale of β"\n'
      'TIT_PT = "A igualdade clássica amarrada à fronteira, o eco e o zero modular na fita, e o veredito lido na escala de β"\n'
      'REGS_EN = ", ".join("`%s` (%d checks)" % (r_, F["NCHK"][r_]) for r_ in F["REGS16"])\n'
      'S1_EN = plano(SEC["en"][1][2]); S1_PT = plano(SEC["pt"][1][2])\n'
      'LIB_EN = "%s, `%s`, commit `%s`" % (LIBR["nome"], LIBR["repositorio"], LIBR["commit"])\n'
      'INT_EN = ("sealed by an intermediate run: %d rites computed in the run and none reused, the quantum pillar reused by its key, and the fail-closed selftest inherited "\n'
      '          "from the sealed complete run of v416 (the seal names that base seal and the audit source, which is the same)") % RCK.get("computed_and_saved")\n'
      'INT_PT = ("selada por uma rodada intermediária: %d ritos calculados na rodada e nenhum reaproveitado, o pilar quântico reaproveitado pela chave, e o autoteste do "\n'
      '          "fecho herdado da rodada completa selada da v416 (o selo nomeia esse selo-base e a fonte da auditoria, que é a mesma)") % RCK.get("computed_and_saved")\n'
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
      'ABS = abertos(SEC_PUB["en"][12][2])\n'
      'ABERT = "Stays open: %s; creditation belongs to the observer who rereads, and that of the problem to the Institute." % "; ".join(x[0].lower() + x[1:] for x in ABS)\n'
      'ARCO_EN = ("The custody of v417 (%s): %s. %d new modules of the house, %d files of a cited public third-party library and %d new flags against v416, ladder %d/%d "\n'
      '           "(from %d), all in the trio. Computing the reader on the tape machine that receives only the formula, in polynomial time, stays open. No new number from "\n'
      '           "nature; %s; validity, not creditation.") % (INT_EN, TIT_EN[0].lower() + TIT_EN[1:], NCASA, NTERC, NB, B_, B_, A_, GATE_FR_EN)\n'
      'ARCO_PT = ("A custódia da v417 (%s): %s. %d módulos novos da casa, %d arquivos de uma biblioteca pública de terceiros, citada, e %d bandeiras novas contra a v416, "\n'
      '           "escada %d/%d (a partir de %d), tudo no trio. Computar o leitor na máquina de fita que recebe só a fórmula, em tempo polinomial, segue aberto. Nenhum "\n'
      '           "número novo da natureza; %s; validade, não creditação.") % (INT_PT, TIT_PT[0].lower() + TIT_PT[1:], NCASA, NTERC, NB, B_, B_, A_, GATE_FR_PT)\n'
      'COMMIT = UT.ascii_sem_acento(("v417: %s: %d modulos novos da casa e %d arquivos de uma biblioteca publica de terceiros, citada, no kernel contra a v416, %d bandeiras "\n'
      '                              "novas, escada %d -> %d, tudo no trio; registros por especificacao (%s); selada por rodada intermediaria (ritos calculados, pilar pela "\n'
      '                              "chave, autoteste herdado da rodada completa da v416). Computar o leitor na maquina de fita que recebe so a formula, em tempo "\n'
      '                              "polinomial, segue aberto. Nenhum numero novo da natureza; %s; provado e validade, nao creditacao.") % (\n'
      '    TIT_PT, NCASA, NTERC, NB, A_, B_, ", ".join(F["REGS16"]), GATE_FR_PT.replace("`", "")))\n')
rep('"The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (',
    '"This version was %s. The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (')
rep('    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, DEP["versao"], DEP["doi"])',
    '    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, INT_EN, DEP["versao"], DEP["doi"])')
bloco('OQUEE = ("**O que \\u00e9:**', 'RESP1 = (V / "RESPONDER_AQUI_um_py_v417.md")',
      'OQUEE = ("**O que \\u00e9:** `um.py` **%s** `%s` (%s B) sobre a %s `%s`; %d/%d; INTERMEDIARIA; rc 0; selftest HERDADO; gate %s; conferidor `%s` (%d/%d); %d m\\u00f3dulos "\n'
      '         "novos contra a %s (%d da casa e %d arquivos de uma biblioteca p\\u00fablica de terceiros) e %d bandeiras novas, tudo no trio; a rodada: %d ritos calculados, nenhum "\n'
      '         "reaproveitado, o pilar pela chave, o autoteste herdado da rodada completa selada da %s; o elo B(n): %s. Selo `%s`.") % (\n'
      '    VER, U16, BYTES_PT, ANT, F["ORIG16"], B_, B_, GATE_OQ, F["CF16"], F["NCF"], F["NCF"], NALL, ANT, NCASA, NTERC, NB, RCK.get("computed_and_saved"), ANT,\n'
      '    "RODOU (tres recibos)" if BN["modo"] == "RECIBOS" else "NAO RODOU (decisao do operador)", F["TS"])\n')
bloco('RESP1 = (V / "RESPONDER_AQUI_um_py_v417.md")', '# a guarda privada: o recibo da fase DEPOIS da rodada',
      '# a palavra do autor para a rodada, por bytes: o recibo do lancamento, pinado a este candidato (no ensaio, a ordem de preparar a versao)\n'
      'REC_P1 = V / "RECIBO_PALAVRA_DO_LANCAMENTO_v417.json"\n'
      'if REC_P1.is_file():\n'
      '    _r1 = json.loads(REC_P1.read_text(encoding="utf-8"))\n'
      '    _f1 = Path(_r1.get("fala") or "")\n'
      '    _ok1 = (_r1.get("decisao") == "LANCAR" and _f1.is_file() and sha(_f1) == _r1.get("fala_sha256") and _r1.get("candidato_sha256") == F["CAN"]["sha256"])\n'
      '    assert _ok1, ("o recibo da palavra do autor nao confere com este candidato", str(REC_P1))\n'
      '    PAG_PALAVRA = ("a palavra do autor para a rodada, pelos bytes dele (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16]))\n'
      'else:\n'
      '    assert ENSAIO, "falta o recibo da palavra do autor para a rodada (RECIBO_PALAVRA_DO_LANCAMENTO_v417.json)"\n'
      '    _f1 = FALA_FECHAR\n'
      '    PAG_PALAVRA = "a palavra do autor para a rodada (ensaio: ainda nao dada; a ordem de preparar a versao esta\' em `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16])\n')
# ---------------------------------------------------------------- the paragraphs for the custody
bloco('     "**A l\\u00edngua do leitor muda nesta vers\\u00e3o:**', '     "**A revis\\u00e3o final antes do push:**',
      '     "**O selo desta vers\\u00e3o \\u00e9 de rodada intermedi\\u00e1ria:** por ordem do autor de 01/12 (bytes `work\\\\cunhagens_13out\\\\%s`, sha16 `%s`), a v417 roda s\\u00f3 a rodada "\n'
      '     "curta e \\u00e9 publicada. O selo diz o que a rodada foi: `rite_checkpoints` traz a chave ligada, %d ritos calculados e %d reaproveitados (leitura `%s`); o pilar "\n'
      '     "qu\\u00e2ntico foi reaproveitado pela chave (o registro `quantum_pillar_v384` diz o modo `%s`, verificado); e `fail_closed_selftest` \\u00e9 `%s`, com o bloco "\n'
      '     "`selftest_inheritance_v417`: o autoteste do fecho foi exercitado na rodada completa selada da v416 (selo-base sha256 `%s`, o do cofre da v416) e n\\u00e3o foi "\n'
      '     "exercitado de novo, porque a fonte das %d fun\\u00e7\\u00f5es alcan\\u00e7adas pela verifica\\u00e7\\u00e3o do kernel \\u00e9 a mesma, byte a byte (sha256 `%s`), e os arquivos de que a "\n'
      '     "auditoria depende (`TGL/HalfNat.lean`, `TGL/Audit.lean`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`) s\\u00e3o os mesmos. O programa s\\u00f3 herda nessas "\n'
      '     "condi\\u00e7\\u00f5es; faltando uma, o autoteste roda. **O que a esteira G1 l\\u00ea hoje e esta vers\\u00e3o n\\u00e3o satisfaz:** `espelho.py` (l.295\\u2013296 e 300\\u2013301) pede "\n'
      '     "`FAIL_CLOSED_SELFTEST_PASSED` no selo e `rite_checkpoints.switch_on` falso, e `fatos.py` (l.591\\u2013592) pede \\u00abCOMPLETA\\u00bb na linha do \\u00abO que \\u00e9\\u00bb, que "\n'
      '     "aqui diz INTERMEDIARIA e HERDADO, como o selo. Aceitar o selo de vers\\u00e3o "\n'
      '     "intermedi\\u00e1ria \\u00e9 mudan\\u00e7a de checagem da esteira: \\u00e9 da cust\\u00f3dia com a palavra do autor, na sess\\u00e3o dela; a ger\\u00eancia n\\u00e3o toca essas ferramentas. O "\n'
      '     "aplicativo (a Interface do Um, do executor) tamb\\u00e9m l\\u00ea o estado do autoteste. O que a rodada curta n\\u00e3o exercita: o autoteste e o pilar calculados de "\n'
      '     "novo; num computador sem o selo-base e sem o resultado do pilar, a rodada \\u00e9 a completa."\n'
      '     % (FALA_ORDEM.name, sha(FALA_ORDEM)[:16], RCK.get("computed_and_saved"), RCK.get("reused"), RCK.get("reading"), QP.get("mode"), F["selo"].get("fail_closed_selftest"),\n'
      '        INH.get("base_seal_sha256"), INH.get("audit_functions"), INH.get("audit_source_sha256")), "",\n'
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
      '     "**Pend\\u00eancias S\\u00d3 do operador:** (1) o dep\\u00f3sito no Zenodo; (2) a palavra dele \\u00e0 cust\\u00f3dia para aceitar o selo de vers\\u00e3o intermedi\\u00e1ria (o par\\u00e1grafo "\n'
      '     "acima); (3) %s%s; (4) a palavra dele sobre o que segue de fora (`RESPONDER_AQUI_um_py_v417.md`): a pedra da f\\u00f3rmula, a leitura do or\\u00e1culo externo e o "\n'
      '     "termo que espelha \\u00abtipo II\\u00bb e \\u00aba passagem\\u00bb; (5) [OPEN]: a credita\\u00e7\\u00e3o, de quem observa de fora; %s."\n'
      '     % (PAG_PALAVRA, PEND_BN, "; ".join(x[0].lower() + x[1:] for x in abertos(SEC["pt"][12][2]))), "",\n')
bloco('     "5. **O README:**', '     "6. **As fontes pinadas:**',
      '     "5. **O README:** os blocos `TEXTO_PUBLICO_README_*_v417` abaixo s\\u00e3o o texto p\\u00fablico desta vers\\u00e3o, as treze se\\u00e7\\u00f5es da p\\u00e1gina da v417; o lugar \\u00e9 da "\n'
      '     "cust\\u00f3dia. Por decis\\u00e3o do autor de 01/12 (bytes `work\\\\cunhagens_13out\\\\%s`, sha16 `%s`), o README pode crescer: o defeito \\u00e9 informa\\u00e7\\u00e3o essencial "\n'
      '     "n\\u00e3o vis\\u00edvel e n\\u00e3o indexada. N\\u00e3o h\\u00e1 `PARAGRAFO_*` nesta vers\\u00e3o (o \\u201co que mudou\\u201d do README sai da primeira frase do `ARCO_EN`). A p\\u00e1gina desta vers\\u00e3o, a "\n'
      '     "se\\u00e7\\u00e3o pr\\u00f3pria da computa\\u00e7\\u00e3o e o resumo que o `um.py` v417 emite j\\u00e1 n\\u00e3o usam \\u00abprovada/proved\\u00bb fora da frase do estatuto: nenhuma troca de palavra "\n'
      '     "nos blocos (%d). A se\\u00e7\\u00e3o da v416, que o artigo selado carrega, fica como foi selada."\n'
      '     % (FALA_README.name, sha(FALA_README)[:16], N_TROCAS_PORTAO),\n')
bloco('     "7. **O que entrou, por origem:**', '     "**Textos da cust\\u00f3dia (n\\u00fameros lidos',
      '     "7. **O que entrou, por origem:** %d m\\u00f3dulos da casa, congelados por bytes da pasta de trabalho do executor (`MANIFESTO_FONTES_v417.json`, sha16 `%s`), e %d "\n'
      '     "arquivos de terceiros, lidos dos objetos do commit citado (o id de cada blob conferido). Ordem do autor por bytes: `work\\\\cunhagens_13out\\\\%s` (sha16 `%s`) e "\n'
      '     "`%s` (sha16 `%s`). A d\\u00edvida que o autor apontou em 01/12 (bytes `%s`, sha16 `%s`): depois do selo, s\\u00f3 o transporte; a cust\\u00f3dia n\\u00e3o empilha confer\\u00eancia "\n'
      '     "al\\u00e9m das da esteira." % (NCASA, sha(V / "MANIFESTO_FONTES_v417.json")[:16], NTERC, FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_FECHAR.name,\n'
      '                              sha(FALA_FECHAR)[:16], FALA_SELO.name, sha(FALA_SELO)[:16]), "",\n')
# ---------------------------------------------------------------- the diary and the design
bloco('CAB = ("## %s \\u2014 **%s SELADA (COMPLETA)**', 'linhagem = "\\n".join(LIN)',
      'CAB = ("## %s \\u2014 **%s SELADA (INTERMEDIARIA)** `%s` \\u2014 %s (%s): %d da casa e %d de terceiros; %d m\\u00f3dulos novos, escada %d \\u2192 %d") % (\n'
      '    HOJE, VER, U16, TIT_PT, VER, NCASA, NTERC, NALL, A_, B_)\n'
      'LIN = ["", CAB, "<!-- linhagem_%s_selada -->" % VER, "",\n'
      '       "**O que entrou** [REAL, lido por script]: o `um.py` sha16 `%s` (%s B) sobre a v416 `%s`; escada **%d/%d** (antes %d/%d); %d arquivos novos no kernel: %d "\n'
      '       "m\\u00f3dulos da casa, da pasta do executor (a lista est\\u00e1 em `PEDRAS_v417.json`), e %d arquivos da biblioteca p\\u00fablica %s (`%s`, commit `%s`), em "\n'
      '       "`TGLExt/CLRSLean/`, com a refer\\u00eancia no cabe\\u00e7alho de cada um e s\\u00f3 o caminho dos imports mudado; %d bandeiras novas; %d declara\\u00e7\\u00f5es auditadas e %d "\n'
      '       "teoremas no relat\\u00f3rio de axiomas (as %d de terceiros inclu\\u00eddas, sem bandeira), nenhuma fora do trio; registros por especifica\\u00e7\\u00e3o, todos verificados: "\n'
      '       "%s; %s; selo `%s` (sha16 `%s`); o stdout do rito tem `RITO_RC=0` (sha16 `%s`); conferidor TUDO BATE (%d/%d); o elo B(n): %s." % (\n'
      '           U16, BYTES_PT, F["ORIG16"], B_, B_, A_, A_, NALL, NCASA, NTERC, LIBR["nome"], LIBR["repositorio"], LIBR["commit"], NB, F["DECL"], F["THM"], NDT,\n'
      '           "; ".join("`%s` (`%s\\u2026`, %d checagens)" % (r_, F["VPRE"][r_], F["NCHK"][r_]) for r_ in F["REGS16"]), GATE_FR_PT, F["TS"], F["SELO16"], F["SO16"],\n'
      '           F["NCF"], F["NCF"], "rodou (tres recibos)" if BN["modo"] == "RECIBOS" else "n\\u00e3o rodou (decis\\u00e3o do operador)"), "",\n'
      '       "**A rodada** [REAL, lido do selo]: intermedi\\u00e1ria. %d ritos calculados e %d reaproveitados; o pilar qu\\u00e2ntico no modo `%s`, pela chave; o autoteste do fecho "\n'
      '       "`%s`, herdado da rodada completa selada da v416 (selo-base sha256 `%s`), com a fonte das %d fun\\u00e7\\u00f5es da auditoria igual \\u00e0 da v416 (sha256 `%s`). O "\n'
      '       "registro `arquivo_unico_v414` passou a dizer os dois modos do pilar e o autoteste da rodada ou herdado." % (\n'
      '           RCK.get("computed_and_saved"), RCK.get("reused"), QP.get("mode"), F["selo"].get("fail_closed_selftest"), INH.get("base_seal_sha256"),\n'
      '           INH.get("audit_functions"), INH.get("audit_source_sha256")), "",\n'
      '       "**A ordem e o caminho** [INPUT; registro paralelo]: a v417 foi aberta em 01/12 para trazer ao kernel o que a bancada derivou depois do congelamento da v416, "\n'
      '       "rodando s\\u00f3 a curta e publicando tudo (fala por bytes `%s`, sha16 `%s`); no mesmo dia o autor decidiu que a biblioteca p\\u00fablica pode ser embutida com a "\n'
      '       "refer\\u00eancia indexada (fala `%s`, sha16 `%s`) e mandou incorporar tudo e deixar pronto para rodar (fala `%s`, sha16 `%s`). A bancada amarrou a igualdade "\n'
      '       "cl\\u00e1ssica das duas classes \\u00e0 fronteira, com o teorema de Cook\\u2013Levin tomado da biblioteca; construiu a m\\u00e1quina total, que decide por enumera\\u00e7\\u00e3o; leu o eco "\n'
      '       "e o zero modular na fita; leu o veredito num d\\u00edgito na escala de \\u03b2; e mediu que as realiza\\u00e7\\u00f5es constru\\u00eddas t\\u00eam custo exponencial. A fronteira segue sem "\n'
      '       "termo. A palavra da rodada: %s. As p\\u00e1ginas da v417 (sha16 `%s` e `%s`); a revis\\u00e3o final s\\u00f3 com tudo instalado e funcionando, antes de publicar (fala sha16 "\n'
      '       "`%s`), feita pela ger\\u00eancia, sem outro modelo (fala sha16 `%s`). Validade n\\u00e3o \\u00e9 credita\\u00e7\\u00e3o; `NOT_FALSIFIED` nunca \\u00e9 `CONFIRMED`." % (\n'
      '           FALA_ORDEM.name, sha(FALA_ORDEM)[:16], FALA_BIBLIOTECA.name, sha(FALA_BIBLIOTECA)[:16], FALA_FECHAR.name, sha(FALA_FECHAR)[:16], PAG_PALAVRA,\n'
      '           sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(FALA_REVISAO)[:16], sha(FALA_REVISAO_FINAL)[:16]), ""]\n')
bloco('ADENDO = ["", "## ADENDO %s \\u2014 a v417 selada', 'adendo = "\\n".join(ADENDO)',
      'ADENDO = ["", "## ADENDO %s \\u2014 a v417 selada `%s` (o caminho cr\\u00edtico n\\u00e3o muda de estatuto)" % (HOJE, U16), "<!-- desenho_%s_selada -->" % VER, "",\n'
      '          "A v417 acrescenta %d m\\u00f3dulos da casa e %d arquivos de uma biblioteca p\\u00fablica de terceiros ao kernel contra a v416; escada %d \\u2192 %d, tudo no trio. "\n'
      '          "Nenhum dos m\\u00f3dulos deriva a hip\\u00f3tese H3 nem \\u00e9 termo da fronteira na l\\u00edngua cl\\u00e1ssica (`AFronteira`: computar o leitor, na m\\u00e1quina de fita que "\n'
      '          "recebe s\\u00f3 a f\\u00f3rmula, em tempo polinomial); o enunciado do fecho da v392 n\\u00e3o muda. O que a vers\\u00e3o acrescenta ao desenho: a fronteira equivale, por termo "\n'
      '          "do kernel, \\u00e0 igualdade cl\\u00e1ssica das duas classes escrita com as defini\\u00e7\\u00f5es do livro-texto (com o teorema de Cook\\u2013Levin tomado da biblioteca) e \\u00e0 "\n'
      '          "exist\\u00eancia de um leitor de unidade fixa; a m\\u00e1quina total decide por enumera\\u00e7\\u00e3o; e as realiza\\u00e7\\u00f5es constru\\u00eddas do leitor t\\u00eam custo exponencial nas "\n'
      '          "fam\\u00edlias medidas. O selo \\u00e9 de rodada intermedi\\u00e1ria (o autoteste herdado da rodada completa da v416). O gate n\\u00e3o se move: %s. Validade no kernel "\n'
      '          "n\\u00e3o \\u00e9 credita\\u00e7\\u00e3o." % (NCASA, NTERC, A_, B_, GATE_FR_PT), ""]\n')
# ---------------------------------------------------------------- the conference
rep('("comp", "COMPLETA" in q["comp"], True), ("rc", q["rc"], "0"), ("st", q["st"], "PASSED"),',
    '("comp", "INTERMEDIARIA" in q["comp"], True), ("rc", q["rc"], "0"), ("st", q["st"], "HERDADO"),')
rep('for k in ("A l\\u00edngua do leitor muda nesta vers\\u00e3o", "A revis\\u00e3o final antes do push", "A interface do Um depois da publica\\u00e7\\u00e3o"):',
    'for k in ("O selo desta vers\\u00e3o \\u00e9 de rodada intermedi\\u00e1ria", "A biblioteca de terceiros", "A revis\\u00e3o final antes do push", "A interface do Um depois da publica\\u00e7\\u00e3o"):')
rep('"nota": "ENSAIO: a rodada curta da v417 no papel da rodada selada (selo retido), B(n) pela fala do autor; nada escrito no Nos"}',
    '"nota": "ENSAIO: a rodada de ensaio da v417 (C:\\\\t\\\\k417\\\\curta) no papel da rodada que sela, B(n) pela fala do autor; nada escrito no Nos"}')
assert "FRASES" not in t.replace("FRASES_", ""), "a reference to the phrases file of the v416 is left"
compile(t, OUT, "exec")
b = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16])
