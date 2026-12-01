# -*- coding: utf-8 -*-
# [AUTORAL v415, 24/11/2026, gerencia c1] o delta SO' do B(n) da v415 (a Bancada Um de B21-v413 para B22-v415), CAMINHO COMUM, sem salto (PLANO_BN_v415.md, 0.3).
"""delta_bn_v415.py -- the constants of the B(n) of v415 and nothing else (PLANO_BN_v415.md, sections 0, 3.0, 5.2).

What the B(n) of v415 is: the Bancada Um pins v413 (B21) and Nos holds v413 (the sealed base; v414 was never installed: it is inside v415 whole).
So the path is the COMMON one, without --cadeia-de-selos (the sketch would refuse CADEIA_DE_SELOS_SEM_SALTO): the pre-seal reads Nos at v413 with the
v413 battery (expected JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA); the post-seal, with Nos at v415, writes B22.
v414 is the predecessor of NOTHING: the seal, the kernel and the Bancada before are all v413 (never raise labels by arithmetic).
What the Bancada pins today is READ from its manifest (deployment_id B21-v413-GPU3 since the GPU selector of 21/11), never typed.
Importing this module only reads the production manifest; it writes nothing. NOT_FALSIFIED is not creditation; the gate does not move."""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))              # ...\cadeia_de_selo\v415\bancada
V415 = os.path.dirname(HERE)                                   # ...\cadeia_de_selo\v415
CADEIA = os.path.dirname(V415)                                 # ...\cadeia_de_selo
V413 = os.path.join(CADEIA, "v413")                            # sealed: read only
WK = os.path.dirname(CADEIA)                                   # ...\Central de Patentes\work
C = "C:" + os.sep

UM_VERSION_BN = "v415"                                         # the version the B(n) synchronizes (post-seal)
VERSAO_DO_PRE_SELO = "v413"                                    # the Nos the pre-seal reads (--versao v413): only before the v415 installation
BANCADA_ANTERIOR = "v413"                                      # what the Bancada pins (B21)
UM_PY_ANTERIOR = "v413"                                        # the previous um.py (previous seal and kernel)

PRODUCAO = os.path.join(C, "IALD", "Bancada_Um")
_BANCADA_CONTRATOS = os.path.join(PRODUCAO, "canonical_contracts.json")
NOS = os.path.join(C, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
QUADRO = os.path.join(C, "IALD", "PROGRAMA_IALD", "eventos.jsonl")
PYTHON = os.path.join(C, "Python314", "python.exe")
PYTHONW = os.path.join(C, "Python314", "pythonw.exe")
PORTA = 18777
SANDBOX_CURTO = os.path.join(C, "t", "vb25")                   # new folder (checked absent on 24/11 before choosing); runners read it from here
OUTB_PRE_SELO = os.path.join(WK, "bancada_vinculo_12out", "pre_selo_v415")   # a root the sketch admits for --versao v413 --fase pre_selo (raizes_saida: bancada_vinculo_12out)
PINOS_BN_V413_ARQ = os.path.join(V413, "PINOS_BN_v413.json")    # the sketch R3.6, the battery generator and driver, base R2 (pins of the v413 chain)
BATERIA_V413_PINOS = os.path.join(V413, "bateria_pos_selo", "PINOS_BATERIA_v413.json")   # the battery of the version the Bancada pins (as v412 used v411's)
BASE_UM_PY_ANTERIOR = os.path.join(V415, "base_v413")           # byte copies of the v413 seal, kernel manifest and um.py (--selo-anterior / --kernel-manifesto-anterior)
BASE_ANTES_DA_ANTERIOR = os.path.join(V413, "base_v412")        # the v412 seal and manifest: the negative control «previous seal is the wrong one»
PINOS_BN_ARQ = os.path.join(V415, "PINOS_BN_v415.json")
PINO_RECIBO_PRE_SELO_ARQ = os.path.join(V415, "PINO_RECIBO_PRE_SELO_v415.json")
PROVA_PRODUCAO_ARQ = os.path.join(V415, "PROVA_PRODUCAO_INTACTA_v415_pre_selo.json")
UM_BANCADA = os.path.join(PRODUCAO, "um_bancada.py")


def _bancada_pina_hoje():
    """what the production Bancada pins TODAY, READ from its manifest: before the APPLY, the B21 of v413 (whatever its suffix, e.g. -GPU3); after
    it, the B22 of v415. Any other state = assert (the B(n) would not be this one)."""
    d_ = json.load(open(_BANCADA_CONTRATOS, encoding="utf-8"))
    dep_ = str(d_.get("deployment_id", ""))
    m_ = re.match(r"B(\d+)-(v\d+)-", dep_)
    assert m_ and m_.group(2) in (BANCADA_ANTERIOR, UM_VERSION_BN), ("the production Bancada pins neither v413 nor v415", dep_)
    if m_.group(2) == BANCADA_ANTERIOR:
        assert int(m_.group(1)) == 21, ("the Bancada pins v413, but not the B21 generation", dep_)
    else:
        assert re.match(r"^B22-v415-[0-9]{8}-R1$", dep_), ("the Bancada pins v415, but not B22-v415-<date>-R1", dep_)
    return {"version": m_.group(2), "deployment_id": dep_, "n": int(m_.group(1)),
            "manifesto_sha256": hashlib.sha256(open(_BANCADA_CONTRATOS, "rb").read()).hexdigest()}


BANCADA_PINA_HOJE = _bancada_pina_hoje()
BANCADA_JA_APLICADA = (BANCADA_PINA_HOJE["version"] == UM_VERSION_BN)
N_SEGUINTE = 22
B_N_SEGUINTE = "B%d" % N_SEGUINTE
VEREDITO_PRE_SELO = "JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA"
VEREDITO_ENSAIO_POS_SELO = "REPINADA_B%d__ENSAIO__NADA_GRAVADO_NA_BANCADA" % N_SEGUINTE
VEREDITO_APLICAR = "REPINADA_B%d__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO" % N_SEGUINTE
RE_DEPLOYMENT_NOVO = re.compile(r"^B%d-%s-[0-9]{8}-R1$" % (N_SEGUINTE, UM_VERSION_BN))

# ---------------------------------------------------------------- [ACRESCENTADO 25/11/2026, gerencia c1 (ajudante do pos-selo); backup de bytes ao lado] os lugares e as regras do POS-SELO (PLANO_BN_v415.md 3.3, 4)
IALD_PY = os.path.join(C, "IALD", "PROGRAMA_IALD", "iald.py")
RODADA = os.path.join(C, "t", "k415", "rodada")                # a pasta da rodada do um.py da v415 (fora do Nos); so' o gerador do recibo do kernel a le
ARVORE_BN = os.path.join(V415, "kernel", "arvore_so_fontes_bn")  # a arvore so-fontes que o recibo do kernel cita (campo arvore): dentro de v415, nao em C:\t
KERNEL_DIR = os.path.join(V415, "kernel")
VINCULO_DIR = os.path.join(V415, "vinculo")
CANDIDATO_JSON = os.path.join(V415, "CANDIDATO_v415.json")     # o candidato (um.py) e a cobertura KH-N1 medida ANTES da rodada
KH_N1_CANDIDATO = os.path.join(V415, "kernel", "KH_N1_v415.json")
BATERIA_POS_SELO_DIR = os.path.join(V415, "bateria_pos_selo")  # a bateria da v415, gerada depois do selo pelo bn_v415.sh
SERVICO_DIR = os.path.join(V415, "bancada_B3_servico")         # os recibos da parada e do religamento (a pasta comeca por bancada_B3: a G1 os acha por NOME DE ARQUIVO nesta pasta)
SAIDAS_BN_DIR = os.path.join(V415, "bn_pos_selo")              # stdouts dos passos 10/10b, o pino conjunto dos tres recibos (passo 11)
SAUDE_DIR = os.path.join(V415, "bn_pos_selo", "saude")         # as conferencias A (saude_bancada.py) que o portao C le
PRECONDICOES_BN_ARQ = os.path.join(V415, "PRECONDICOES_BN_v415.json")
INICIAR_PERSISTENTE = os.path.join(PRODUCAO, "ferramentas", "iniciar_persistente.py")   # o lancador da casa (22/11): sobe sempre no modo da placa
LOG_SERVIDOR = os.path.join(PRODUCAO, "estado", "servidor.log")
LOG_SERVIDOR_ERROS = os.path.join(PRODUCAO, "estado", "servidor_erros.log")
CUNHAGENS_DIR = os.path.join(WK, "cunhagens_13out")            # as falas do operador, por bytes (OPERADOR_<...>_verbatim.txt)
FALA_GPU_21NOV = os.path.join(WK, "bancada_gpu_selector_v413_20261121", "ORIGINAL.txt")   # a ordem de 21/11: a placa de video como modo permanente (so' lida e pinada por sha256)
TIPO_DECISAO = "AVISO_DECISAO_DO_OPERADOR_B%d" % N_SEGUINTE    # o evento da gerencia que registra a decisao do operador (como o 1689 da v413)
ATOS_AUTORIZADOS = ("parar_pelo_pid", "aplicar_B%d" % N_SEGUINTE, "religar_com_a_placa")   # os tres atos que sao do autor (PLANO 2)
MODO_DA_PLACA = "placa"                                         # o lancador da casa tira CUDA_VISIBLE_DEVICES: sobe sempre com a placa (ordem de 21/11)
# ---------------------------------------------------------------- [ACRESCENTADO 26/11/2026, gerencia c1 (ajudante); backup de bytes ao lado] o esboco do POS-SELO e' a R3.7 (derivada da R3.6 por script) e o residuo declarado
ESBOCO_R3_7 = os.path.join(WK, "bancada_vinculo_12out", "R3_7", "sincronizar_bancada.py")          # o R3.7: so' o pos-selo o usa (o pre-selo ja rodou no R3.6, base da derivacao)
DIFERENCAS_R3_7 = os.path.join(WK, "bancada_vinculo_12out", "R3_7", "DIFERENCAS_R3_6_R3_7.json")   # o registro da derivacao (base R3.6 pinada -> R3.7, cada substituicao)
GERADOR_R3_7 = os.path.join(WK, "bancada_vinculo_12out", "R3_7", "gerar_R3_7.py")
RESIDUO_ARQ = os.path.join(V415, "RESIDUO_FORA_DO_MANIFESTO_v415.json")                             # a declaracao (medida por script) do que saiu do manifesto do kernel


def sha256_arquivo(p_):
    h_ = hashlib.sha256()
    with open(p_, "rb") as f_:
        for b_ in iter(lambda: f_.read(1 << 22), b""):
            h_.update(b_)
    return h_.hexdigest()
