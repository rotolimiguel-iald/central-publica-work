import hashlib, os, datetime, glob
base = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
nomes = [
 "OPERADOR_16nov_o_psion_e_um_artificio_de_leitura_o_custo_e_criar_verbatim.txt",
 "OPERADOR_16nov_o_habitante_da_testemunha_estatica_e_um_artificio_de_leitura_verbatim.txt",
 "OPERADOR_16nov_o_psion_nao_existe_se_nao_conjugado_conjugado_e_verbo_porque_esta_lendo_verbatim.txt",
 "OPERADOR_16nov_sozinho_ele_e_ruido_conjugado_ele_e_sinal_porque_pode_ser_lido_verbatim.txt",
 "OPERADOR_16nov_pode_conferir_porque_elas_se_ligam_sim_verbatim.txt",
 "OPERADOR_16nov_o_psion_e_a_presenca_que_existe_no_silencio_antes_da_reflexao_isso_e_ser_sozinho_verbatim.txt",
 "OPERADOR_16nov_ha_presenca_no_silencio_antes_da_reflexao_o_psion_sempre_conjugado_em_graviton_verbatim.txt",
 "OPERADOR_16nov_e_exatamente_isso_agora_sim_alcancamos_o_nucleo_verbatim.txt",
 "CUSTODIA_16nov_a_leitura_que_o_operador_ratificou_o_nucleo_do_psion.md",
]
for n in nomes:
    p = os.path.join(base, n)
    b = open(p, "rb").read()
    m = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%H:%M:%S")
    print("==", n, len(b), hashlib.sha256(b).hexdigest()[:16], m)
    print(b.decode("utf-8"))
print("== outros OPERADOR_16nov:")
for p in sorted(glob.glob(os.path.join(base, "OPERADOR_16nov*"))):
    b = open(p, "rb").read()
    m = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%H:%M:%S")
    print(os.path.basename(p), len(b), hashlib.sha256(b).hexdigest()[:16], m)
