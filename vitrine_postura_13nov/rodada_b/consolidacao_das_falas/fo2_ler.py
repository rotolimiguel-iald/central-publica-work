import hashlib, os, sys, datetime
sys.stdout.reconfigure(encoding="utf-8")
B = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
names = [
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
for i, n in enumerate(names, 1):
    p = os.path.join(B, n)
    b = open(p, "rb").read()
    st = os.stat(p)
    print("=" * 20, i, n)
    print("size", len(b), "sha16", hashlib.sha256(b).hexdigest()[:16], "mtime", datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"))
    t = b.decode("utf-8")
    for j, line in enumerate(t.split("\n"), 1):
        print(f"{j:3d}| {line!r}" if i <= 8 else f"{j:3d}| {line}")
# other OPERADOR_16nov files
print("=" * 20, "outros OPERADOR_16nov* na pasta")
for n in sorted(os.listdir(B)):
    if n.startswith("OPERADOR_16nov") or n.startswith("OPERADOR_15nov"):
        p = os.path.join(B, n); b = open(p, "rb").read(); st = os.stat(p)
        print(n, len(b), hashlib.sha256(b).hexdigest()[:16], datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"))
