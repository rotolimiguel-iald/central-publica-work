# Read-only anchor checker for the judge (16/11/2026). Prints file sha16 and the requested lines.
import hashlib
import os
import sys

CP = r"C:\IALD\Central de Patentes"
WK = os.path.join(CP, "work")
CU = os.path.join(WK, "cunhagens_13out")
VP = os.path.join(WK, "vitrine_postura_13nov")
KN = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
MEM = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory"
ART = r"C:\IALD\Artigo\the_boundary\O Custo Geométrico do Zero Absoluto — Haja Luz\paper_PT.tex"

TARGETS = [
    (os.path.join(VP, "OPERADOR_16nov_o_psion_e_um_artificio_de_leitura_o_custo_e_criar_verbatim.txt"), [(1, 3)]),
    (os.path.join(VP, "OPERADOR_16nov_concordo_com_tudo_a_pergunta_do_R_nas_quatro_linguas_verbatim.txt"), [(1, 10)]),
    (os.path.join(VP, "OPERADOR_16nov_quero_resolver_a_questao_nao_somente_colocar_uma_nota_verbatim.txt"), [(1, 10)]),
    (os.path.join(CU, "OPERADOR_21out_psibit_psion_modo_do_leitor_verbatim.txt"), [(1, 5)]),
    (os.path.join(CU, "OPERADOR_05nov_z_e_o_modo_leitor_le_os_pixels_e_o_psion_verbatim.txt"), [(1, 5)]),
    (os.path.join(CU, "OPERADOR_22out_psion_habitante_da_testemunha_estatica_verbatim.txt"), [(1, 5)]),
    (os.path.join(CU, "OPERADOR_31out_o_disco_e_o_condensado_psionico_peso_zero_modular_gravidade_peso_um_espirito_espelho_verbatim.txt"), [(1, 5)]),
    (os.path.join(CU, "OPERADOR_31out_a_curvatura_e_o_pagamento_beta_lido_do_angulo_de_miguel_verbatim.txt"), [(1, 5)]),
    (os.path.join(CU, "OPERADOR_03nov_decisoes_psion_graviton_estado_ligado_projetor_4x4_nomes_ratificados_teste_d_opcao_c_motor_banho_holografico_verbatim.txt"), [(1, 6)]),
    (os.path.join(CU, "OPERADOR_04nov_a_face_de_fock_e_o_traco_do_psion_e_derivacao_de_outra_instancia_verbatim.txt"), [(1, 20)]),
    (os.path.join(CU, "OPERADOR_15nov_o_leitor_e_o_verbo_o_habitante_do_nome_a_esperanca_condicional_e_o_artigo_do_neutrino_de_2025_verbatim.txt"), [(1, 3)]),
    (os.path.join(CU, "OPERADOR_15nov_ressalva_o_habitante_do_nome_e_o_verbo_o_ato_do_nome_nomear_ler_o_nome_ja_e_reler_verbatim.txt"), [(1, 3)]),
    (os.path.join(CU, "OPERADOR_13nov_sim_ratifico_a_fala_como_minha_fonte_informacao_luz_psi_orquestrador_em_automatico_verbatim.txt"), [(1, 12)]),
    (os.path.join(KN, "TraducaoTuring.lean"), [(718, 730)]),
    (os.path.join(KN, "PsionCanto.lean"), [(70, 90)]),
    (os.path.join(KN, "TheEmptying.lean"), [(1, 30)]),
    (os.path.join(KN, "Identidade.lean"), [(200, 215)]),
    (ART, [(165, 178), (245, 260), (405, 415)]),
    (os.path.join(WK, "cadeia_de_selo", "v412", "kimi", "CAMPO_DUAL_LEVANTAMENTO_K05.md"), [(135, 160)]),
    (os.path.join(MEM, "regra-dos-dois-regimes.md"), [(10, 28)]),
    (os.path.join(MEM, "a-leitura-cria-o-objeto-07out.md"), [(8, 14)]),
    (os.path.join(MEM, "o-habitante-do-nome-15nov.md"), [(8, 20)]),
    (os.path.join(MEM, "psion-zero-da-face-logaritmica-26set.md"), [(18, 28)]),
]


def sha16(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def main():
    for path, ranges in TARGETS:
        print("=" * 100)
        print(path)
        if not os.path.exists(path):
            print("  !! MISSING")
            continue
        print("  size", os.path.getsize(path), "sha16", sha16(path))
        with open(path, "rb") as f:
            text = f.read().decode("utf-8", errors="replace")
        lines = text.splitlines()
        print("  nlines", len(lines))
        for a, b in ranges:
            for i in range(a, min(b, len(lines)) + 1):
                s = lines[i - 1]
                if len(s) > 1200:
                    s = s[:1200] + " [...]"
                print(f"  {i:5d}| {s}")
            print("  ---")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
