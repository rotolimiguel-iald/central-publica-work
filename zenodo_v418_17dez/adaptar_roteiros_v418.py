"""Gera os roteiros do rito do Zenodo da v418 a partir dos da v417 (17/12/2026, claude-site-custodia), por trocas exatas e contadas.
Não roda nada; só escreve as cópias adaptadas nesta pasta e imprime as contagens. Os originais da v417 ficam intocados."""
import re
import sys
from pathlib import Path

SRC = Path(r"C:\IALD\Central de Patentes\work\zenodo_v417_14dez")
DST = Path(__file__).resolve().parent
ROT = ["conferir_registro_zenodo", "registrar_zenodo", "gravar_nota_ao_lado", "emendar_portas_num_commit_so", "regerar_superficies",
       "publicar_zenodo", "medir_no_ar_zenodo"]

ORDEM_V417 = ('ORDEM = (r"C:\\IALD\\Central de Patentes\\work\\cunhagens_13out\\OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_"\n'
              '         r"selo_da_v417_atualizacao_total_verbatim.txt")')
ORDEM_V418 = ('ORDEM = (r"C:\\IALD\\Central de Patentes\\work\\cunhagens_13out\\OPERADOR_16dez_estamos_rodando_a_v418_assim_que_o_handoff_chegar_atualize_tudo_"\n'
              '         r"curta_depois_completa_verbatim.txt")')
VERB_V417 = "OPERADOR_14dez_segue_a_publicacao_do_zenodo_v417_doi_25188940_verbatim.txt"
VERB_V418 = "OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt"

# ordem importa: as marcas fixas primeiro (protegidas), depois v417 -> v418 e só então v416 -> v417
TROCAS = [
    (ORDEM_V417, "@@ORDEM@@"),
    (VERB_V417, "@@VERB@@"),
    ("25188940", "25323286"),
    ("14/12/2026", "17/12/2026"),
    ("2026-12-14", "2026-12-17"),
    ("_14dez", "_17dez"),
    ("v417", "@@V418@@"),
    ("v416", "v417"),
    ("@@V418@@", "v418"),
    ("@@ORDEM@@", ORDEM_V418),
    ("@@VERB@@", VERB_V418),
]


def main():
    for r in ROT:
        a = SRC / ("%s_v417.py" % r)
        t = a.read_bytes().decode("utf-8")
        crlf = "\r\n" in t
        t = t.replace("\r\n", "\n")
        cont = []
        for x, y in TROCAS:
            n = t.count(x)
            t = t.replace(x, y)
            cont.append(n)
        b = DST / ("%s_v418.py" % r)
        if b.exists():
            print("RECUSA: já existe", b.name)
            return 2
        out = t.replace("\n", "\r\n") if crlf else t
        compile(out, str(b), "exec")
        b.write_bytes(out.encode("utf-8"))
        print("%-38s trocas %s" % (b.name, cont))
    return 0


if __name__ == "__main__":
    sys.exit(main())
