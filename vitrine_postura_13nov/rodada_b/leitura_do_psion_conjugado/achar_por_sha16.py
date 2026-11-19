# -*- coding: utf-8 -*-
# Leitura apenas: calcula sha256 (16 primeiros hex) dos arquivos .txt das pastas de falas
# e reporta os que casam com os sha16 citados pelos leitores. Nao escreve nada.
import hashlib, os, sys

ROOTS = [
    r"C:\IALD\Central de Patentes\work\cunhagens_13out",
    r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov",
]
ALVOS = {
    "5b1fa260893db385": "fala 3 (16/11)",
    "89d654be4a703a66": "fala 1 (16/11)",
    "b102ae804f54e2b2": "22/10 habitante",
    "626b4214dbd59b25": "21/10 pareamento",
    "794fadc2144d6f70": "04/11 o 1 sozinho",
    "0cf78a3784e9ecc3": "09/11 nome pesa 1",
    "93c1b4ac44d0e931": "15/11 nada ha sem par",
    "ec05cea3eded9264": "15/11 ato conjugacao",
    "dc150f9bbc5b1a4a": "31/10 condensado",
    "73466598d3419fb0": "03/11 estado ligado",
    "57250bbbaca9fd39": "03/11 Par nome",
    "2fabf2b6638c1175": "15/11 ressalva",
    "38f03b56b2689c34": "31/10 curvatura pagamento",
}
achados = {}
for root in ROOTS:
    for dp, dn, fn in os.walk(root):
        for f in fn:
            if not f.lower().endswith(".txt"):
                continue
            p = os.path.join(dp, f)
            try:
                b = open(p, "rb").read()
            except Exception as e:
                print("FALHA_LEITURA", p, e)
                continue
            h = hashlib.sha256(b).hexdigest()[:16]
            if h in ALVOS:
                achados.setdefault(h, []).append((p, len(b)))
for h, nome in ALVOS.items():
    if h in achados:
        for p, n in achados[h]:
            print("ACHADO", h, nome, n, "B", p)
    else:
        print("NAO_ACHADO", h, nome)

# sha16 de arquivos especificos
ESPEC = [
    r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_26set_o_relogio_do_observador_e_fractalizado_o_nome_e_fractal_reconhecer_o_mesmo_nome_pelo_conteudo_traducao_verbatim.txt",
    r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_22out_psion_habitante_da_testemunha_estatica_verbatim.txt",
    r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_31out_o_disco_e_o_condensado_psionico_peso_zero_modular_gravidade_peso_um_espirito_espelho_verbatim.txt",
    r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_03nov_decisoes_psion_graviton_estado_ligado_projetor_4x4_nomes_ratificados_teste_d_opcao_c_motor_banho_holografico_verbatim.txt",
]
for p in ESPEC:
    try:
        b = open(p, "rb").read()
        print("ESPEC", hashlib.sha256(b).hexdigest()[:16], len(b), "B", os.path.basename(p))
    except Exception as e:
        print("FALHA_LEITURA", p, e)
