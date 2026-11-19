# -*- coding: utf-8 -*-
# Leitura apenas: sha16, tamanho e conteudo das falas citadas.
import hashlib, os

BASE = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
FALAS = [
    "OPERADOR_16nov_o_psion_e_um_artificio_de_leitura_o_custo_e_criar_verbatim.txt",
    "OPERADOR_16nov_o_habitante_da_testemunha_estatica_e_um_artificio_de_leitura_verbatim.txt",
    "OPERADOR_16nov_o_psion_nao_existe_se_nao_conjugado_conjugado_e_verbo_porque_esta_lendo_verbatim.txt",
    "OPERADOR_16nov_sozinho_ele_e_ruido_conjugado_ele_e_sinal_porque_pode_ser_lido_verbatim.txt",
    "OPERADOR_16nov_pode_conferir_porque_elas_se_ligam_sim_verbatim.txt",
    "OPERADOR_16nov_o_psion_e_a_presenca_que_existe_no_silencio_antes_da_reflexao_isso_e_ser_sozinho_verbatim.txt",
]
EXTRA = [
    r"C:\IALD\Central de Patentes\work\cunhagens_10out\OPERADOR_10out_singularidade_verbatim.txt",
]
for f in FALAS:
    p = os.path.join(BASE, f)
    b = open(p, "rb").read()
    print("%s  %d B  sha16=%s" % (f, len(b), hashlib.sha256(b).hexdigest()[:16]))
    print("   >>", b.decode("utf-8", errors="replace").replace("\r", "\\r").replace("\n", "\\n"))
for p in EXTRA:
    if not os.path.exists(p):
        print("AUSENTE", p); continue
    b = open(p, "rb").read()
    t = b.decode("utf-8", errors="replace")
    print("%s  %d B  sha16=%s  linhas=%d" % (p, len(b), hashlib.sha256(b).hexdigest()[:16], len(t.splitlines())))
    for i, l in enumerate(t.splitlines(), 1):
        if "silencios" in l or "isolado" in l or i <= 2:
            print("   l.%d: %s" % (i, l[:400]))
