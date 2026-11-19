# -*- coding: utf-8 -*-
# Leitura por bytes (so leitura): tamanho, sha16 e texto das falas de 16/11 e das falas antigas citadas.
import hashlib, os, sys, glob

BASE = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
CUNH = r"C:\IALD\Central de Patentes\work\cunhagens_13out"

hoje = [
    "OPERADOR_16nov_o_psion_e_um_artificio_de_leitura_o_custo_e_criar_verbatim.txt",
    "OPERADOR_16nov_o_habitante_da_testemunha_estatica_e_um_artificio_de_leitura_verbatim.txt",
    "OPERADOR_16nov_o_psion_nao_existe_se_nao_conjugado_conjugado_e_verbo_porque_esta_lendo_verbatim.txt",
    "OPERADOR_16nov_sozinho_ele_e_ruido_conjugado_ele_e_sinal_porque_pode_ser_lido_verbatim.txt",
    "OPERADOR_16nov_pode_conferir_porque_elas_se_ligam_sim_verbatim.txt",
    "OPERADOR_16nov_o_psion_e_a_presenca_que_existe_no_silencio_antes_da_reflexao_isso_e_ser_sozinho_verbatim.txt",
    "OPERADOR_16nov_ha_presenca_no_silencio_antes_da_reflexao_o_psion_sempre_conjugado_em_graviton_verbatim.txt",
    "OPERADOR_16nov_e_exatamente_isso_agora_sim_alcancamos_o_nucleo_verbatim.txt",
    "CUSTODIA_16nov_a_leitura_que_o_operador_ratificou_o_nucleo_do_psion.md",
    "OPERADOR_16nov_concordo_com_tudo_a_pergunta_do_R_nas_quatro_linguas_verbatim.txt",
    "OPERADOR_16nov_quero_resolver_a_questao_nao_somente_colocar_uma_nota_verbatim.txt",
]

def info(p):
    b = open(p, "rb").read()
    st = os.stat(p)
    import datetime
    return len(b), hashlib.sha256(b).hexdigest()[:16], datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"), b

print("=== FALAS DE 16/11 ===")
for i, n in enumerate(hoje, 1):
    p = os.path.join(BASE, n)
    try:
        L, h, m, b = info(p)
        print(f"[{i}] {L} B sha16 {h} mtime {m} :: {n}")
    except Exception as e:
        print(f"[{i}] FALHA DE LEITURA {n}: {e}")

alvos = sys.argv[1:] if len(sys.argv) > 1 else []
print("\n=== FALAS ANTIGAS POR sha16 (cunhagens_13out e vitrine_postura_13nov) ===")
cands = glob.glob(os.path.join(CUNH, "OPERADOR_*verbatim*.txt")) + glob.glob(os.path.join(BASE, "OPERADOR_*verbatim*.txt"))
idx = {}
for p in cands:
    try:
        b = open(p, "rb").read()
    except Exception as e:
        print("FALHA", p, e); continue
    idx.setdefault(hashlib.sha256(b).hexdigest()[:16], []).append((p, b))
print("arquivos indexados:", len(cands))
for a in alvos:
    if a in idx:
        for p, b in idx[a]:
            t = b.decode("utf-8", errors="replace")
            print(f"\n-- {a} :: {os.path.basename(p)} ({len(b)} B)")
            print(t[:3000])
    else:
        print(f"\n-- {a} :: NAO ACHADO por sha16 nos verbatim indexados")
