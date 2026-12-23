"""Lição 11 da custódia v417, aplicada na v418 (17/12/2026, claude-site-custodia): a linha «citable deposit» do ESTADO traz a citação
sem «(Version NNN)», e a citação que o Zenodo emite (a que o operador mandou em 17/12, por bytes:
work\\cunhagens_13out\\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt) traz:
«MIGUEL, L. (2026). Um: Absoluto (Version 418) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25323286».
Troca as duas linhas do gerador do ESTADO (tools\\gerar_estado_atual.py do espelho), uma ocorrência exata de cada; backup de bytes;
temporário -> tamanho -> substituir. Sem --aplicar, só mostra."""
import hashlib
import os
import sys
from datetime import datetime
from pathlib import Path

ALVO = Path(r"C:\IALD\Artigo\the_boundary\tools\gerar_estado_atual.py")
VERB = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt")

A1 = ("Cite: *MIGUEL, L. (2026). Um: Absoluto [Dataset]. Zenodo. https://doi.org/%s* |\" % (DEP_DOI, DEP_DOI, DEP_V, DEP_DATA, DEP_DOI))")
D1 = ("Cite: *MIGUEL, L. (2026). Um: Absoluto (Version %s) [Dataset]. Zenodo. https://doi.org/%s* |\" % (DEP_DOI, DEP_DOI, DEP_V, DEP_DATA, DEP_V[1:], DEP_DOI))")
A2 = ("Cite: *MIGUEL, L. (2026). Um: Absoluto [Dataset]. Zenodo. https://doi.org/%s* |\" % (DEP_DOI, DEP_DOI, DEP_V, DEP_DATA, DEP_PIN16, versao, DEP_DOI))")
D2 = ("Cite: *MIGUEL, L. (2026). Um: Absoluto (Version %s) [Dataset]. Zenodo. https://doi.org/%s* |\" % (DEP_DOI, DEP_DOI, DEP_V, DEP_DATA, DEP_PIN16, versao, DEP_V[1:], DEP_DOI))")


def main(aplicar):
    assert "Um: Absoluto (Version 418) [Dataset]" in VERB.read_text(encoding="utf-8")
    b = ALVO.read_bytes()
    t = b.decode("utf-8")
    if D1 in t and D2 in t:
        print("ja aplicado")
        return 0
    n1, n2 = t.count(A1), t.count(A2)
    print("alvo", len(b), hashlib.sha256(b).hexdigest()[:16], "ocorrencias", n1, n2)
    if n1 != 1 or n2 != 1:
        print("RECUSA: esperava 1 ocorrência exata de cada")
        return 2
    novo = t.replace(A1, D1).replace(A2, D2).encode("utf-8")
    compile(novo, str(ALVO), "exec")
    # a forma da citação, conferida contra a fala
    DEP_DOI, DEP_V = "10.5281/zenodo.25323286", "v418"
    cit = "MIGUEL, L. (2026). Um: Absoluto (Version %s) [Dataset]. Zenodo. https://doi.org/%s" % (DEP_V[1:], DEP_DOI)
    assert cit in VERB.read_text(encoding="utf-8"), cit
    print("citação conferida contra a fala:", cit)
    if not aplicar:
        print("seco: ok;", len(b), "->", len(novo))
        return 0
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = ALVO.with_name(ALVO.name + ".bak_%s_citacao_com_versao" % stamp)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = ALVO.with_name(ALVO.name + ".tmp_v418")
    tmp.write_bytes(novo)
    assert tmp.stat().st_size == len(novo) > len(b)
    os.replace(tmp, ALVO)
    print("aplicado; backup", bak.name, "novo", len(novo), hashlib.sha256(novo).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main("--aplicar" in sys.argv))
