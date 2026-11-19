"""Leitor distinto (lente TGL/kernel), 16/11/2026: so leitura. Calcula sha256 e tamanho dos arquivos lidos."""
import hashlib
import pathlib

BASE = pathlib.Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov")
KER = pathlib.Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt")
FILES = [
    BASE / "OPERADOR_16nov_o_psion_e_um_artificio_de_leitura_o_custo_e_criar_verbatim.txt",
    BASE / "rodada_b" / "PERGUNTA_DO_R_NAS_QUATRO_LINGUAS_16nov.md",
    BASE / "rodada_b" / "CANDIDATA_F_uma_equacao_so_16nov.md",
    KER / "PontoZeroDoPsion.lean",
    KER / "ThePsionAndTheViscosity.lean",
    KER / "PsionCanto.lean",
    KER / "TraducaoTuring.lean",
]
for p in FILES:
    try:
        b = p.read_bytes()
    except OSError as e:
        print("FALHA", p, e)
        continue
    print(hashlib.sha256(b).hexdigest()[:16], len(b), p.name)

verb = FILES[0].read_bytes().decode("utf-8")
for w in ["geometria", "fronteira", "curvatura", "cobra", "existe", "criar", "vazio", "habitar", "leitura", "natureza"]:
    print(w, w in verb)
