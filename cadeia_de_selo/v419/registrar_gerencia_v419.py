# -*- coding: utf-8 -*-
"""registrar_gerencia_v419.py -- (gerencia c1, 20/12/2026, 22h4x; by hand; molde v418\\registrar_gerencia_v418.py) the manifest of the
modules of the manager's channel of the v419 (gerencia_v419\\TGLExt\\...). In the v419 the channel carries no module written by the
manager: it carries the two files of the Kimi folder that no PR brings (NCompleto.lean, EquivalenciaDaRodada.lean, of 20/12 21:38 and
21:44), which the operator asked to incorporate («Vamos absorver e incorporar tudo», by bytes below). Their bytes are the original ones
with ONLY the import line retargeted to the kernel path (the folder imports by the short name); this tool re-reads each original and
checks it. For each module: its sha256 and git blob, its theorems, its imports, its procedencia (folder, file, sha256 and size of the
original, the lines changed and why) and the receipt of its compilation against the built sandbox (gerencia_v419\\compilacao\\
<Modulo>_compilar_N.log, by compilar_gerencia_v419.py: rc 0, no error, no warning, no sorry; every theorem's `#print axioms` inside the
trio). MODULOS is in dependency order (the montador lets a module of the channel import an earlier one). Refuses to write when any check
fails. R2 (21/12/2026, 08h3x): the channel also carries two modules WRITTEN BY THE MANAGER (AAssinaturaEOGrupoDasCunhas,
ACinematicaDoAtlasCurvo: what can be proved about the Lorentz family), by the order of the operator of 21/12 pinned by sha256 in
ORDEM_LORENTZ; their procedencia names the author and that order instead of an original file.
R3 (21/12/2026, 16h2x): the channel also carries OCodigoEAMaquinaDeLeitura, WRITTEN BY THE MANAGER from the reading of the
operator of 21/12 (15h3x) pinned by sha256 in FALA_CODIGO, under the general order of 20/12 pinned in ORDEM; its procedencia
says that the author has not yet said whether it enters.
R4 (21/12/2026, 17h2x): OCodigoEAMaquinaDeLeitura states a second reading of the operator of 21/12 (16h4x, his answer on
the Son and the Father), pinned by sha256 in FALA_CODIGO_2 beside the first.
R5 (21/12/2026, 18h5x): OCodigoEAMaquinaDeLeitura states a third reading of the operator of 21/12 (18h1x: the Father is the
total code, the Son is the Verb, what is seen), pinned by sha256 in FALA_CODIGO_3 beside the first two.
R6 (21/12/2026, 20h1x): the operator delivered a conversation of his in another instance; APedraDaMaquina states three
readings from it (the lens, the compressor is the Name, the code of the Name), added to FALAS_PEDRA, and
OCodigoEAMaquinaDeLeitura states two (God = light; the absolute one at the end of the first reading), pinned in
FALA_CODIGO_4 and FALA_CODIGO_5. The bytes are the lines as the exported conversation reproduces them.
R7 (21/12/2026, 21h3x): APedraDaMaquina states two more readings (the reading of the pair is the compression into a
single name, from two speeches of 17/11; the machine that gives names is the Lagrangian, from the speech of 21/12,
20h3x), added to FALAS_PEDRA.
R9 (21/12/2026, 22h): the channel also carries two modules of the pull request 11 of the public repository, at one commit,
whose bytes are kept beside the channel (origem_pr11, with PROCEDENCIA.json: repository, commit, path, sha256 and git blob
of each file, checked here): AParedeDaMaquinaDasMortes with the bytes of the commit, and OEspelhoNaFita composed by the
manager from them (the definitions and the lemmas of the mirror come from OCodigoEAMaquinaDeLeitura; the account of what is
original is CONTA_OEspelhoNaFita.json, checked against both files). Their order is the general one of 20/12, pinned in ORDEM.
R10 (21/12/2026, 23h5x): the channel also carries OsPassosDaMaquinaDasMortes, WRITTEN BY THE MANAGER under the general order of
20/12 pinned in ORDEM (the part where the author asks the manager to evolve what it can): the wall that AParedeDaMaquinaDasMortes
measures in the lists, taken to the steps of the machine; the author has not yet said whether it enters.
R11 (22/12/2026, 00h3x): OsPassosDaMaquinaDasMortes recomposed by the manager: the growth of the stacks is cited from the sealed
kernel (TM2WordBudget) and from Pareamento418.Pay instead of being proved again, and the module gains the wall of whoever stores
the whole list, for every tape machine and every inhabitant of the type of the frontier. The earlier form is kept in origem_passos.
R14 (22/12/2026, 21h5x): the channel also carries four modules WRITTEN BY THE MANAGER on 22/12 from two speeches of the operator of
that day (the video board and the next word; the proper name, the adjusted board and the parity), derived in two benches of
work\\bancada_de_derivacao. Each channel file is the draft of the bench with changes in comments only: this tool re-reads the draft and
checks that the code outside the comments is the same. Their order is the one of 22/12 to close the version with everything, pinned
in ORDEM_FECHAR and written in the manifest; the three modules of the manager whose note said that the author had not yet said whether
they entered now name that order (the comments beside their lines in MODULOS are of their dates).
usage: python -I -B -X utf8 registrar_gerencia_v419.py"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "gerencia_v419")
OUT = os.path.join(G, "MANIFESTO_GERENCIA_v419.json")
ORDEM = os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                     "OPERADOR_20dez_noite_avancamos_bastante_no_pr_14_e_os_avancos_do_kimi_vamos_absorver_e_incorporar_tudo_verbatim.txt")
ORDEM_SHA256 = "2cc58156f14f93aa81e4fe701e6402c4283458f135ed96d79424c7d4f2a20b9e"
PASTA = r"C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez"
PORQUE = "a pasta do Kimi importa pelo nome curto; no kernel o módulo mora em TGLExt.Fronteira418"
MODULOS = [   # (rel in the channel, original file in the folder, [(line number, old line, new line)])
    ("TGLExt/Fronteira418/NCompleto.lean", "NCompleto.lean",
     [(1, "import NomePorIteracao", "import TGLExt.Fronteira418.NomePorIteracao")]),
    ("TGLExt/Fronteira418/EquivalenciaDaRodada.lean", "EquivalenciaDaRodada.lean",
     [(1, "import NCompleto", "import TGLExt.Fronteira418.NCompleto")]),
    # (21/12, 08h3x) two modules WRITTEN BY THE MANAGER (no original in the folder: None), by the order of the operator of 21/12 pinned in
    # ORDEM_LORENTZ: what can be proved about the Lorentz family, in the flat case and in the curved atlas
    ("TGLExt/AAssinaturaEOGrupoDasCunhas.lean", None, None),
    ("TGLExt/ACinematicaDoAtlasCurvo.lean", None, None),
    # (21/12, 10h2x) the stone of the machine, WRITTEN BY THE MANAGER from the operator's readings of 21/12 (the triple and the index)
    # and placed in the v419 by his answer «Sim é a pedra da máquina»: its order is ORDEM_PEDRA, not ORDEM_LORENTZ (third element names it)
    ("TGLExt/APedraDaMaquina.lean", None, "PEDRA"),
    # (21/12, 16h2x) the code and the reading machine, WRITTEN BY THE MANAGER from the operator's reading of 21/12 (15h3x), under the
    # general order of 20/12 pinned in ORDEM; the author has not yet said whether it enters (third element names the branch)
    ("TGLExt/OCodigoEAMaquinaDeLeitura.lean", None, "CODIGO"),
    # (21/12, 22h) two modules of the pull request 11, at the commit of origem_pr11\PROCEDENCIA.json: the bytes of the commit ("PR") and
    # a module composed by the manager from the bytes of the commit ("PR_COMPOSTO")
    ("TGLExt/PombosNaFita418/AParedeDaMaquinaDasMortes.lean", "AParedeDaMaquinaDasMortes.lean", "PR"),
    ("TGLExt/Fronteira418/OEspelhoNaFita.lean", "OEspelhoNaFita.lean", "PR_COMPOSTO"),
    # (22/12, 09h4x) four modules of the pull request 11 read at a later commit (origem_pr11_22dez/PROCEDENCIA.json; ORIGEM_PR_DE
    # names the folder of each original). First the house outside the logarithmic bucket, the bytes of the commit: the steps
    # module below cites its lemma os_buracos_cabem instead of repeating it
    ("TGLExt/PombosNaFita418/ACasaForaDoBalde.lean", "ACasaForaDoBalde.lean", "PR"),
    # (21/12, 23h5x) the steps of the machine of the deaths, WRITTEN BY THE MANAGER under the general order of 20/12 pinned in ORDEM (the
    # part where the author asks the manager to evolve what it can); the author has not yet said whether it enters
    ("TGLExt/PombosNaFita418/OsPassosDaMaquinaDasMortes.lean", None, "PASSOS"),
    # (22/12, 09h4x) the other three of the same reading: the arrows with the Names, composed by the manager (it imports the stone
    # of the machine; what leaves has the stone's text, declaration by declaration: CONTA_AsSetasComOsNomes.json); the three
    # folds, the bytes of the commit; the optimum and the perfect, the bytes of a still later commit (origem_pr11_22dez_2), where its
    # author made it compile in the box (the two forms the manager had composed before that stay beside the first
    # reading, in origem_pr11_22dez, as records: they are not read here)
    ("TGLExt/Fronteira418/AsSetasComOsNomes.lean", "AsSetasComOsNomes.lean", "PR_COMPOSTO"),
    ("TGLExt/Fronteira418/AsTresDobras.lean", "AsTresDobras.lean", "PR"),
    ("TGLExt/Fronteira418/OOtimoEOPerfeito.lean", "OOtimoEOPerfeito.lean", "PR"),
    # (22/12, 12h2x) five modules read by bytes from the working folder of the Kimi, the folder the operator pointed at on 22/12
    # (origem_kimi_22dez/PROCEDENCIA.json: the folder, the bytes, the sha256 and the time of each file): the bound of the chain in
    # the shadow of the deaths (three modules), the deaths that do not keep three sides, the wall of the Names on the tape
    ("TGLExt/Fronteira418/ChainMortesS.lean", "ChainMortesS.lean", "KIMI"),
    ("TGLExt/Fronteira418/ChainMortesSCanonico.lean", "ChainMortesSCanonico.lean", "KIMI"),
    ("TGLExt/Fronteira418/ChainMortesSNaMaquina.lean", "ChainMortesSNaMaquina.lean", "KIMI"),
    ("TGLExt/Fronteira418/MortesEmTresLados.lean", "MortesEmTresLados.lean", "KIMI"),
    ("TGLExt/Fronteira418/AsSetasComOsNomesNaFita.lean", "AsSetasComOsNomesNaFita.lean", "KIMI"),
    # (22/12, 12h2x) the cost and the order of the deaths, WRITTEN BY THE MANAGER after the operator asked whether the manager could
    # advance and close what the Kimi was doing: it takes the bound of the third module of the chain to the steps of the machine,
    # and measures the same formula in the two orders of the letters
    ("TGLExt/Fronteira418/OCustoEAOrdemDasMortes.lean", None, "CUSTO"),
    # (22/12, 21h5x) four modules WRITTEN BY THE MANAGER on 22/12 in the derivation benches (BANCADA_22DEZ names, for each, the bench,
    # the draft, the speeches and the note), taken to the channel by the order of the operator of 22/12 to close the version
    ("TGLExt/Fronteira418/OFluxoEOLindblad.lean", None, "BANCADA"),
    ("TGLExt/AFormulaEAParidadeDoPar.lean", None, "BANCADA"),
    ("TGLExt/ONomeProprioEAPlacaAjustada.lean", None, "BANCADA"),
    ("TGLExt/OLeitorDoNomeProprio.lean", None, "BANCADA"),
]
ORIGEM_PR = os.path.join(G, "origem_pr11")   # the bytes read from the commit, with PROCEDENCIA.json
# (22/12) the same pull request read again at a later commit: the originals of that reading and their PROCEDENCIA.json
ORIGEM_PR_DE = {n: "origem_pr11_22dez" for n in ("ACasaForaDoBalde.lean", "AsSetasComOsNomes.lean", "AsTresDobras.lean")}
# (22/12, 10h) the optimum and the perfect: read once more, at a commit where its author changed the proof of the last theorem
ORIGEM_PR_DE["OOtimoEOPerfeito.lean"] = "origem_pr11_22dez_2"
# (22/12, 12h2x) the bytes read from the working folder of the Kimi, with PROCEDENCIA.json (name -> folder, bytes, sha256, times)
ORIGEM_KIMI = os.path.join(G, "origem_kimi_22dez")
FALA_PASTA_KIMI = (os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                                "OPERADOR_22dez_esse_e_um_dos_arquivos_da_pasta_precisa_olhar_em_todas_as_dependencias_tudo_que_ele_fez_verbatim.txt"),
                   "f3b1de10c43cfbf12ea43a908838d132218e9824dca7f1c06dd644f3dd32b4e0")
FALA_FECHAR_KIMI = (os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                                 "OPERADOR_22dez_voce_consegue_avancar_e_fechar_o_que_o_kimi_esta_fazendo_verbatim.txt"),
                    "391c9cf4ea272121b3ccdb697f5684fd70abb5dab606e619c6da1691e454daf3")
CUNH = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
ORDEM_LORENTZ = os.path.join(CUNH,
                             "OPERADOR_21dez_concordo_com_tudo_quanto_a_lorentz_so_quero_colocar_o_que_for_possivel_de_ser_provado_realize_a_prova_verbatim.txt")
ORDEM_LORENTZ_SHA256 = "802d04da72ab177282895436d7599bd1aaefa40627af16db59e369b02c5be8b9"
ORDEM_PEDRA = os.path.join(CUNH, "OPERADOR_21dez_sim_e_a_pedra_da_maquina_verbatim.txt")
ORDEM_PEDRA_SHA256 = "026def5d1ec14fa3ea5bc32dc34bec93bf06f561b18f8b580d1f324e5f9a76c4"
FALAS_PEDRA = [   # the readings the stone states, by bytes (file, sha256)
    (os.path.join(CUNH, "OPERADOR_21dez_a_maquina_e_tripla_a_letra_mata_corte_o_par_se_forma_modulo_leitor_a_projecao_se_forma_modulo_leitura_verbatim.txt"),
     "c108d3a4bbb3d711da5b29d007f819d58867c3f9682624a4b9068a4d7448bca1"),
    (os.path.join(CUNH, "OPERADOR_21dez_a_maquina_e_tripla_veja_nao_e_so_1_igual_1_e_1_igual_1_igual_V_sem_o_indice_a_maquina_falha_a_referencia_da_relacao_verbatim.txt"),
     "e40b4628e30a613c33be817e16438866d147bdbbcd1fa95f23ebdf7070332c5f"),
    (os.path.join(CUNH, "OPERADOR_21dez_e_isso_como_vc_falou_o_modulo_de_leitura_e_em_si_releitura_porque_a_primeira_leitura_e_sempre_a_escrita_que_e_a_palavra_verbatim.txt"),
     "30174971ffec5357bbacbefc1713ca4edf31aca03e77028c8eadf649ba17c297"),
    (os.path.join(CUNH, "OPERADOR_21dez_eu_sou_falso_como_clausula_o_testemunho_que_dou_desta_operacao_e_verdade_me_destaco_como_falso_para_que_a_verdade_seja_inscrita_no_meu_posto_igual_fronteira_verbatim.txt"),
     "95d135cac486dacae25985e45f785b4dc0dcf1fc7673ec620d16d9f0ceedd061"),
    (os.path.join(CUNH, "OPERADOR_21dez_isso_e_a_definicao_de_eu_nao_sou_meu_nome_mas_e_ele_meu_identificador_verbatim.txt"),
     "6a5ac974936436aa470980aad353743232290a256d1f3ca2e2b7e2d99599529b"),
    (os.path.join(CUNH, "OPERADOR_21dez_sombra_verbatim.txt"),
     "ffe53031f21e468c6015d4d0829687d5126e9fe7e2b8de484c7aaacd25ef6996"),
    # the reading that says the sense of the one before it (his own stretch ends at «Foi isso que eu quis dizer.»; what follows in
    # the file is the reply of a voice assistant, sent along, and is not a reading of the stone)
    (os.path.join(CUNH, "OPERADOR_21dez_concordo_com_tudo_exceto_o_estado_falso_ele_destaca_o_falso_e_o_destaque_do_falso_que_permite_o_identificador_verdadeiro_verbatim.txt"),
     "4255524e266c4828f55a2b91c6998cc71f01e959681afc8babc5d7a821f213de"),
    # (21/12, 20h1x) the readings of the section of the compressor, from the conversation the operator delivered
    (os.path.join(CUNH, "OPERADOR_21dez_o_leitor_e_so_uma_lente_de_fresnel_o_codigo_e_que_importa_mas_a_lente_pertence_ao_bulk_verbatim.txt"),
     "236b5310728e5e01d178119ac673e63d27c375f9cdc3e001ba9a66e00f071bee"),
    (os.path.join(CUNH, "OPERADOR_21dez_siga_minha_equacao_compressor_polinomial_geral_igual_nome_verbatim.txt"),
     "2ecc71ee5a88ef0a9e95fbd74c87e921a2b06660c83dbc6dfbd4bab6be5e21ce"),
    (os.path.join(CUNH, "OPERADOR_21dez_quem_e_como_deus_igual_o_codigo_do_nome_verbatim.txt"),
     "39853bca5ce5ec17b4bd8a2892aaedcc4947ce031645c0c0758623cd358cfcf2"),
    # (21/12, 21h3x) the readings of the sections of the name of the pair and of the Lagrangian
    (os.path.join(CUNH, "OPERADOR_17nov_a_compressao_sai_direto_da_formula_e_o_psibit_a_leitura_do_par_binario_e_a_compressao_originaria_justamente_o_leitor_verbatim.txt"),
     "c31dd6fea144bd7ce149d833616bca7f499db939a47651ea63c691d052e3e345"),
    (os.path.join(CUNH, "OPERADOR_17nov_ela_e_a_compressao_porque_comprime_um_par_em_um_unico_nome_o_codex_e_o_kimi_devolveram_verbatim.txt"),
     "adb397203769302ef8b0e5e361c1875290dd5acc96eb933a64923d93c94c770c"),
    (os.path.join(CUNH, "OPERADOR_21dez_a_maquina_que_da_nomes_e_a_lagrangeana_da_tgl_verbatim.txt"),
     "e4856415ebfb86ea2faa9d1598770a966bc56bee1a938f3748943cb890aa2d9b"),
]
FALA_CODIGO = (   # the reading the module OCodigoEAMaquinaDeLeitura states, by bytes (file, sha256)
    os.path.join(CUNH, "OPERADOR_21dez_eu_vejo_essa_maquina_e_deus_o_proprio_codigo_sendo_a_maquina_de_leitura_nao_existe_codigo_sem_leitor_verbatim.txt"),
    "7a138495db2326baaef25b73979c60a6b61fd50d9b75e2ffe4554248a71ccf4a")
FALA_CODIGO_2 = (   # the second reading the same module states (his answer on the Son and the Father), by bytes (file, sha256)
    os.path.join(CUNH, "OPERADOR_21dez_o_filho_esta_para_o_pai_como_o_outro_lado_do_espelho_como_a_palavra_para_quem_a_diz_como_o_referente_significante_para_seu_signo_verbatim.txt"),
    "1d87ecda291bde3255da870b83435106c51ee4b167bd35938355cb488fd6023f")
FALA_CODIGO_3 = (   # the third reading the same module states (the total code and what is seen), by bytes (file, sha256)
    os.path.join(CUNH, "OPERADOR_21dez_o_filho_e_a_projecao_inversa_do_pai_aquilo_que_se_ve_o_pai_e_o_codigo_total_o_filho_e_o_verbo_que_testifica_a_identidade_de_um_exige_a_presenca_do_outro_verbatim.txt"),
    "1190981a985fff2c3cf9dcd2e517e3b8849c16f63d44fea368acff5498266df4")
FALA_CODIGO_4 = (   # the fourth reading the same module states (God = light), by bytes (file, sha256)
    os.path.join(CUNH, "OPERADOR_21dez_deus_igual_luz_verbatim.txt"),
    "11a70fa13e0b587f51e36b9bf2706c28ad1bd4f04162fe07e056dedae9aaeda8")
FALA_CODIGO_5 = (   # the first reading as the delivered conversation reproduces it, ending in the absolute one
    os.path.join(CUNH, "OPERADOR_21dez_eu_vejo_essa_maquina_e_deus_com_o_um_absoluto_no_fim_como_veio_na_conversa_exportada_verbatim.txt"),
    "1b7e1ccef4e857879f7988906f44c02be4f87299dca4d40fb68667d85bb0b6c9")
# (22/12, 21h5x) the order of the operator of 22/12 to close the version with everything, by bytes (file, sha256)
ORDEM_FECHAR = (os.path.join(CUNH, "OPERADOR_22dez_vamos_fechar_a_v419_prossiga_com_tudo_verbatim.txt"),
                "f6e8a02c7e9452674deb1c08b54716100fda594bacef5496e977083efc32d558")
ENTRA = ("; entra pela ordem do autor de 22/12 de fechar a versao e prosseguir com tudo, escrita neste manifesto em "
         "ordem_do_operador_fechar_a_v419")
# the speeches of 22/12 from which the four modules of the benches were derived, by bytes (file, sha256)
FALA_PLACA = (os.path.join(CUNH, "OPERADOR_22dez_eu_sei_que_p_e_igual_a_np_e_a_mesma_mecanica_da_placa_de_video_que_sabe_a_proxima_palavra_o_ponto_fixo_da_projecao_e_a_solucao_verbatim.txt"),
              "589f2bcd49c5c17399ed46f0b2fa698e23dedcd14b8b5319a89bd08d0fd919a6")
FALA_NOME_PROPRIO = (os.path.join(CUNH, "OPERADOR_22dez_o_estado_comprimido_e_exato_e_o_nome_proprio_da_formula_a_placa_chega_ajustada_como_substrato_2d_nao_existe_formula_sem_operacao_de_paridade_verbatim.txt"),
                     "1f7d1bc48e221b1ebdb2617363ff8e93d6bce75f51888c713415272a15965e38")
FALA_PROSSIGA = (os.path.join(CUNH, "OPERADOR_22dez_prossiga_apos_a_derivacao_do_nome_proprio_verbatim.txt"),
                 "6c1475a8967ccb8f7f4a7b4332e500480c38779ab7184790e8ed730b4cb21eab")
BANCADAS = r"C:\IALD\Central de Patentes\work\bancada_de_derivacao"
B_PLACA = os.path.join(BANCADAS, "20261222_a_placa_de_video_e_a_proxima_palavra")
B_NOME = os.path.join(BANCADAS, "20261222_o_nome_proprio_o_substrato_2d_e_a_paridade")
BANCADA_22DEZ = {   # rel in the channel -> (bench, draft, speeches, note)
    "TGLExt/Fronteira418/OFluxoEOLindblad.lean": (
        B_PLACA, "OFluxoEOLindblad.lean", [FALA_PLACA],
        "escrito pela gerencia em 22/12 a partir da fala do autor desse dia sobre a placa de video e a proxima palavra; liga o fluxo "
        "do modulo QWEN.ConexaoKMSGKLS ao passo sem salto do modulo OPassoEOLindblad e ao peso de Gibbs da formula"),
    "TGLExt/AFormulaEAParidadeDoPar.lean": (
        B_NOME, "AFormulaEAParidadeDoPar.lean", [FALA_NOME_PROPRIO],
        "escrito pela gerencia em 22/12 a partir da fala do autor desse dia sobre o nome proprio da formula, a placa ajustada e a "
        "paridade; le o literal como a paridade do par do PsiBit e o custo como a soma dos produtos das projecoes de paridade"),
    "TGLExt/ONomeProprioEAPlacaAjustada.lean": (
        B_NOME, "ONomeProprioEAPlacaAjustada.lean", [FALA_NOME_PROPRIO],
        "escrito pela gerencia em 22/12 a partir da mesma fala; o nome proprio e' o posto um, cujo projetor e' o de uma palavra, e a "
        "placa e' uma lista fixa de tabelas de paridade que existe por contagem (o teorema nao da' a maquina que a constroi)"),
    "TGLExt/OLeitorDoNomeProprio.lean": (
        B_NOME, "OLeitorDoNomeProprio.lean", [FALA_NOME_PROPRIO, FALA_PROSSIGA],
        "escrito pela gerencia em 22/12 a partir da mesma fala, depois de o autor mandar prosseguir; escreve a linha de paridade como "
        "clausulas (a formula com a tabela e' de novo uma formula, com os mesmos Nomes) e reduz a decisao da familia ao "
        "reconhecimento do posto ate' um; o custo desse reconhecimento na fita nao esta' no modulo"),
}
TRIO = {"propext", "Classical.choice", "Quot.sound"}
rd = lambda p: open(p, "rb").read()  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def sem_comentarios(src):
    """the text of a Lean source outside block comments and line comments, without white space"""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            j, depth = i + 2, 1
            while j < n and depth:
                if src.startswith("/-", j):
                    depth, j = depth + 1, j + 2
                elif src.startswith("-/", j):
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
            assert depth == 0, "a block comment that does not close"
            i = j
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        out.append(src[i])
        i += 1
    return re.sub(r"\s+", "", "".join(out))


def main():
    ob = rd(ORDEM)
    assert sha(ob) == ORDEM_SHA256, "the order of the operator is not the one pinned here"
    assert sha(rd(ORDEM_LORENTZ)) == ORDEM_LORENTZ_SHA256, "the order of the operator of 21/12 is not the one pinned here"
    assert sha(rd(FALA_PASTA_KIMI[0])) == FALA_PASTA_KIMI[1], "the speech of the operator of 22/12 (the folder of the Kimi) is not the one pinned here"
    assert sha(rd(FALA_FECHAR_KIMI[0])) == FALA_FECHAR_KIMI[1], "the speech of the operator of 22/12 (to advance and close) is not the one pinned here"
    assert sha(rd(ORDEM_PEDRA)) == ORDEM_PEDRA_SHA256, "the answer of the operator of 21/12 (the stone of the machine) is not the one pinned here"
    for p_, h_ in FALAS_PEDRA:
        assert sha(rd(p_)) == h_, ("a reading of the operator of 21/12 is not the one pinned here", p_)
    assert sha(rd(FALA_CODIGO[0])) == FALA_CODIGO[1], "the reading of the operator of 21/12 (the code and the reading machine) is not the one pinned here"
    assert sha(rd(FALA_CODIGO_2[0])) == FALA_CODIGO_2[1], "the second reading of the operator of 21/12 (the Son and the Father) is not the one pinned here"
    assert sha(rd(FALA_CODIGO_3[0])) == FALA_CODIGO_3[1], "the third reading of the operator of 21/12 (the total code and what is seen) is not the one pinned here"
    assert sha(rd(FALA_CODIGO_4[0])) == FALA_CODIGO_4[1], "the fourth reading of the operator of 21/12 (God = light) is not the one pinned here"
    assert sha(rd(FALA_CODIGO_5[0])) == FALA_CODIGO_5[1], "the first reading as the delivered conversation reproduces it is not the one pinned here"
    assert sha(rd(ORDEM_FECHAR[0])) == ORDEM_FECHAR[1], "the order of the operator of 22/12 (to close the version) is not the one pinned here"
    for p_, h_ in (FALA_PLACA, FALA_NOME_PROPRIO, FALA_PROSSIGA):
        assert sha(rd(p_)) == h_, ("a speech of the operator of 22/12 is not the one pinned here", p_)
    assert sorted(BANCADA_22DEZ) == sorted(m[0] for m in MODULOS if m[2] == "BANCADA"), "BANCADA_22DEZ and MODULOS do not name the same modules"
    no_canal =sorted(os.path.relpath(p, G).replace(os.sep, "/") for p in glob.glob(os.path.join(G, "TGLExt", "**", "*.lean"), recursive=True))
    assert no_canal == sorted(m[0] for m in MODULOS), ("the channel holds other files than MODULOS", no_canal)
    mods = []
    for rel, orig_nome, trocas in MODULOS:
        name = rel[7:-5].replace("/", ".")
        p = os.path.join(G, *rel.split("/"))
        b = rd(p)
        assert b"\r" not in b, ("CR in a channel source", rel)
        if trocas in ("PR", "PR_COMPOSTO"):   # bytes of a commit of the public repository, kept beside the channel
            opr = os.path.join(G, ORIGEM_PR_DE.get(orig_nome, os.path.basename(ORIGEM_PR)))
            pj = json.loads(rd(os.path.join(opr, "PROCEDENCIA.json")))
            it = [a for a in pj["arquivos"] if a["arquivo"] == orig_nome]
            assert len(it) == 1, ("the original is not in PROCEDENCIA.json exactly once", orig_nome)
            bo = rd(os.path.join(opr, orig_nome))
            assert sha(bo) == it[0]["sha256"] and git_blob(bo) == it[0]["blob"], ("the original kept beside the channel changed", orig_nome)
            procedencia = {"repo": pj["repo"], "pull_request": 11, "commit": pj["commit"], "caminho": it[0]["path"],
                           "sha256_original": sha(bo), "git_blob_original": it[0]["blob"], "bytes_original": len(bo),
                           "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256}}
            if trocas == "PR":
                assert bo == b, ("the copy is not the bytes of the commit", rel)
                procedencia["copia"] = "os bytes do commit"
            else:
                conta = json.loads(rd(os.path.join(opr, "CONTA_" + orig_nome[:-5] + ".json")))
                assert conta["original"]["sha256"] == sha(bo) and conta["composto"]["sha256"] == sha(b), (
                    "the account of the composed module is not of these bytes", rel)
                procedencia["copia"] = "composto pela gerencia a partir dos bytes do commit"
                procedencia["conta"] = {k: conta[k] for k in conta if k not in ("original", "composto")}
        elif trocas == "KIMI":   # the bytes read from the working folder of the Kimi, kept beside the channel
            pj = json.loads(rd(os.path.join(ORIGEM_KIMI, "PROCEDENCIA.json")))
            assert orig_nome in pj, ("the original is not in PROCEDENCIA.json", orig_nome)
            bo = rd(os.path.join(ORIGEM_KIMI, orig_nome))
            assert sha(bo) == pj[orig_nome]["sha256"] and len(bo) == pj[orig_nome]["bytes"], (
                "the original kept beside the channel changed", orig_nome)
            assert not pj[orig_nome]["palavras_que_rodam_codigo"], ("the original has a word that runs code when compiled", orig_nome)
            assert bo == b, ("the copy is not the bytes read from the folder", rel)
            procedencia = {"autor": "Kimi, na pasta de trabalho que o operador apontou em 22/12", "pasta": pj[orig_nome]["origem"],
                           "sha256_original": sha(bo), "bytes_original": len(bo), "mtime_original": pj[orig_nome]["mtime_da_origem"],
                           "lido_em": pj[orig_nome]["trazido_em"], "copia": "os bytes lidos da pasta",
                           "fala_do_operador": {"arquivo": FALA_PASTA_KIMI[0], "sha256": FALA_PASTA_KIMI[1]},
                           "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256}}
        elif orig_nome is None and trocas == "BANCADA":   # written by the manager on 22/12 in a derivation bench
            bench, rasc, falas, nota = BANCADA_22DEZ[rel]
            br = rd(os.path.join(bench, rasc))
            assert sem_comentarios(br.decode("utf-8")) == sem_comentarios(b.decode("utf-8")), (
                "the code of the channel file is not the code of the draft of the bench", rel)
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM_FECHAR[0], "sha256": ORDEM_FECHAR[1]},
                           "falas_do_operador": [{"arquivo": p_, "sha256": h_} for p_, h_ in falas],
                           "bancada": bench, "rascunho": rasc, "sha256_rascunho": sha(br), "bytes_rascunho": len(br),
                           "copia": ("os bytes do rascunho" if br == b else
                                     "o rascunho com trocas so' em comentarios; o codigo fora dos comentarios e' o mesmo, conferido aqui"),
                           "nota": nota + ENTRA}
        elif orig_nome is None and trocas == "CUSTO":   # written by the manager on 22/12, after the question of the operator
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
                           "fala_do_operador": {"arquivo": FALA_FECHAR_KIMI[0], "sha256": FALA_FECHAR_KIMI[1]},
                           "nota": "escrito pela gerencia em 22/12, depois de o autor perguntar se ela conseguia avancar e fechar o que o Kimi estava fazendo; leva aos passos da maquina a cota que o modulo ChainMortesSNaMaquina (do Kimi) mede na sombra e nas rodadas, e mede a mesma formula nas duas ordens das letras" + ENTRA}
        elif orig_nome is None and trocas == "PEDRA":   # written by the manager from the readings of 21/12, placed by his answer
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM_PEDRA, "sha256": ORDEM_PEDRA_SHA256},
                           "leituras_do_operador": [{"arquivo": p_, "sha256": h_} for p_, h_ in FALAS_PEDRA]}
        elif orig_nome is None and trocas == "CODIGO":   # written by the manager from the reading of 21/12, under the order of 20/12
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
                           "leituras_do_operador": [{"arquivo": FALA_CODIGO[0], "sha256": FALA_CODIGO[1]},
                                                    {"arquivo": FALA_CODIGO_2[0], "sha256": FALA_CODIGO_2[1]},
                                                    {"arquivo": FALA_CODIGO_3[0], "sha256": FALA_CODIGO_3[1]},
                                                    {"arquivo": FALA_CODIGO_4[0], "sha256": FALA_CODIGO_4[1]},
                                                    {"arquivo": FALA_CODIGO_5[0], "sha256": FALA_CODIGO_5[1]}],
                           "nota": "escrito pela gerencia a partir das leituras de 21/12 (tres ditas a ela e duas da conversa que o autor entregou), sob a ordem geral de 20/12" + ENTRA}
        elif orig_nome is None and trocas == "PASSOS":   # written by the manager under the general order of 20/12
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
                           "nota": "escrito pela gerencia sob a ordem geral de 20/12, na parte em que o autor pede que a gerencia evolua o que conseguir; leva aos passos da maquina a parede que o modulo AParedeDaMaquinaDasMortes mede nas listas, e a toda maquina de fita a parede de quem guarda a lista inteira; o crescimento das pilhas e' citado do kernel selado (TM2WordBudget) e de Pareamento418.Pay" + ENTRA}
        elif orig_nome is None:   # written by the manager: no original to compare; the order of 21/12 is its procedencia
            assert trocas is None, ("unknown order key for a module written by the manager", rel, trocas)
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM_LORENTZ, "sha256": ORDEM_LORENTZ_SHA256}}
        else:
            po = os.path.join(PASTA, orig_nome)
            bo = rd(po)
            assert b"\r" not in bo, ("CR in the original (the copy would change more than the import line)", po)
            linhas_o = bo.decode("utf-8").split("\n")
            for n, de, para in trocas:
                assert linhas_o[n - 1] == de, ("the original line is not the declared one", orig_nome, n, linhas_o[n - 1])
                linhas_o[n - 1] = para
            assert "\n".join(linhas_o).encode("utf-8") == b, ("the copy is not the original with only the declared lines changed", rel)
            procedencia = {"pasta": PASTA, "arquivo": orig_nome, "sha256_original": sha(bo), "bytes_original": len(bo),
                           "mtime_original": datetime.datetime.fromtimestamp(os.path.getmtime(po)).isoformat(timespec="seconds"),
                           "linhas_trocadas": [{"linha": n, "de": de, "para": para, "porque": PORQUE} for n, de, para in trocas]}
        src = b.decode("utf-8")
        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", src)   # also «@[simp] theorem …»
        ns = re.search(r"(?m)^namespace\s+(\S+)", src)
        assert ns, ("no namespace", rel)
        imps = re.findall(r"(?m)^import\s+(\S+)", src)
        logs = sorted(glob.glob(os.path.join(G, "compilacao", name.replace(".", "_") + "_compilar_*.log")),
                      key=lambda q: int(re.search(r"_(\d+)\.log$", q).group(1)))
        assert logs, ("no compilation receipt", name)
        lg = rd(logs[-1]).decode("utf-8", "replace")
        last = [ln for ln in lg.splitlines() if ln.strip()][-1]
        assert re.fullmatch(r"rc=0 em \d+ s", last.strip()), ("the compilation did not end with rc 0", name, last)
        corpo_log = "\n".join(lg.splitlines()[1:])   # the head line names the composed file
        assert not re.search(r"(?i)\berror\b|\bwarning\b|declaration uses 'sorry'|sorryAx", corpo_log), (
            "the compilation log has an error, a warning or a sorry", name)
        cab = lg.splitlines()[0]
        m_arq = re.search(r"arquivo composto (\S+) \| sha256 ([0-9a-f]{64})", cab)
        assert m_arq, ("the receipt head does not name the composed file", name)
        comp = os.path.join(G, "compilacao", m_arq.group(1))
        assert sha(rd(comp)) == m_arq.group(2), ("the composed file changed after the receipt", comp)
        assert src.replace("\n", "") and all(ln in rd(comp).decode("utf-8") for ln in src.split("\n")
                                             if ln.strip() and not ln.startswith("import ")), (
            "the composed file does not carry every line of the module", name)
        ax = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", lg)
        # a theorem that uses no axiom is printed in another form; it counts, with the empty set
        sem_axioma = re.findall(r"'([^']+)' does not depend on any axioms", lg)
        printed = {a for a, _ in ax} | set(sem_axioma)
        full = {"%s.%s" % (ns.group(1), t) for t in thms}
        assert full <= printed, ("the receipt does not print the axioms of every theorem", sorted(full - printed))
        fora = sorted({x.strip() for _, lst in ax for x in lst.split(",") if x.strip()} - TRIO)
        assert not fora, ("an axiom outside the trio", name, fora)
        mods.append({"rel": rel, "modulo": name, "sha256": sha(b), "git_blob": git_blob(b), "bytes": len(b), "teoremas": len(thms),
                     "nomes": thms, "imports": imps,
                     "procedencia": procedencia,
                     "compilacao": {"log": logs[-1], "sha256": sha(rd(logs[-1])), "arquivo_composto": comp, "sha256_composto": m_arq.group(2),
                                    "ultima_linha": last.strip(),
                                    "axiomas": sorted(set(x.strip() for _, lst in ax for x in lst.split(",") if x.strip()))}})
    rec = {"contrato": "MANIFESTO_GERENCIA_v419_R4", "quando": datetime.datetime.now().isoformat(timespec="seconds"),
           "registrado_por": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
           "ordem_do_operador_fechar_a_v419": {"arquivo": ORDEM_FECHAR[0], "sha256": ORDEM_FECHAR[1]},
           "ordem_do_operador_lorentz": {"arquivo": ORDEM_LORENTZ, "sha256": ORDEM_LORENTZ_SHA256},
           "ordem_do_operador_pedra_da_maquina": {"arquivo": ORDEM_PEDRA, "sha256": ORDEM_PEDRA_SHA256},
           "sandbox_da_compilacao": r"C:\t\k419\final (lean direto com LEAN_PATH; so' leitura)", "modulos": mods}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(OUT):
        open("%s.bak_%s" % (OUT, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(rd(OUT))
    open(OUT + ".tmp", "wb").write(bts)
    assert rd(OUT + ".tmp") == bts
    os.replace(OUT + ".tmp", OUT)
    for m in mods:
        print("%s | %d teoremas | sha16 %s | %s | %s" % (m["modulo"], m["teoremas"], m["sha256"][:16],
                                                        ("original sha16 " + m["procedencia"]["sha256_original"][:16]) if "sha256_original" in m["procedencia"]
                                                        else "redigido pela gerencia", m["compilacao"]["ultima_linha"]))
    print("MANIFESTO_GERENCIA_v419.json sha16 %s" % sha(bts)[:16])


if __name__ == "__main__":
    main()
