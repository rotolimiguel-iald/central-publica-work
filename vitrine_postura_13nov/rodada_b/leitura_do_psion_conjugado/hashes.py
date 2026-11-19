import hashlib, os, sys

BASE_V = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
BASE_C = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
files = [
    os.path.join(BASE_V, "OPERADOR_16nov_o_psion_nao_existe_se_nao_conjugado_conjugado_e_verbo_porque_esta_lendo_verbatim.txt"),
    os.path.join(BASE_V, "OPERADOR_16nov_o_psion_e_um_artificio_de_leitura_o_custo_e_criar_verbatim.txt"),
    os.path.join(BASE_V, "OPERADOR_16nov_o_habitante_da_testemunha_estatica_e_um_artificio_de_leitura_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_22out_psion_habitante_da_testemunha_estatica_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_31out_o_disco_e_o_condensado_psionico_peso_zero_modular_gravidade_peso_um_espirito_espelho_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_03nov_decisoes_psion_graviton_estado_ligado_projetor_4x4_nomes_ratificados_teste_d_opcao_c_motor_banho_holografico_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_21out_psibit_psion_modo_do_leitor_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_09nov_pesos_das_faces_nome_1_inalcancavel_meio_neutrino_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_15nov_o_leitor_e_o_verbo_o_habitante_do_nome_a_esperanca_condicional_e_o_artigo_do_neutrino_de_2025_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_15nov_ressalva_o_habitante_do_nome_e_o_verbo_o_ato_do_nome_nomear_ler_o_nome_ja_e_reler_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_15nov_o_unico_ato_do_verbo_e_ser_fiel_o_nome_em_ato_e_o_espelho_do_verbo_um_e_o_par_do_outro_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_15nov_assim_o_teorema_se_faz_verdadeiro_nada_ha_sem_par_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_04nov_relacao_sem_peso_e_impossivel_o_1_sozinho_e_mentira_superposicao_querendo_ser_absoluto_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_05nov_z_e_o_modo_leitor_le_os_pixels_e_o_psion_verbatim.txt"),
    os.path.join(BASE_C, "OPERADOR_23out_teste_de_veracidade_palavra_flutua_sobre_o_abismo_verbatim.txt"),
    r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v386\RESPOSTAS_operador_05out.txt",
]
for p in files:
    try:
        b = open(p, "rb").read()
    except Exception as e:
        print("FALHA", p, e)
        continue
    print(len(b), hashlib.sha256(b).hexdigest()[:16], os.path.basename(p))
