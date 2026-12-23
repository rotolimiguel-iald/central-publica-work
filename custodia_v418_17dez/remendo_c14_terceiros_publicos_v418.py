"""Remendo da G1, passo C14 (17/12/2026, claude-site-custodia), com a palavra do operador por bytes:
work\\cunhagens_13out\\OPERADOR_17dez_sim_as_regras_das_ferramentas_foram_criadas_pela_ia_sao_relativas_a_nossa_necessidade_ja_estava_autorizado_verbatim.txt
(sha16 0cbb9b9f3588132d) e a regra anterior da mesma manhã (arquivo público de terceiros, citado, não é proibido; sha16 378379fd62632fc2).

O C14 da v418 parou: o termo `terceiros` da LISTA_NEGRA pegou a PORTA pública da pasta `LEITURA/teoremas/terceiros` do the_boundary
(os teoremas da biblioteca de terceiros citada, CLRS-Lean), copiada no instantâneo do ramo do autor que a cadeia de selo guarda no cofre.
Exceção ESTREITA: só o termo `terceiros`, só no cofre (`vault/originals_copy/um_unificado_vNNN/cadeia_de_selo_vNNN/`), só sob
`/LEITURA/teoremas/terceiros/`; os outros termos da lista negra seguem valendo nesses caminhos. Backup de bytes; temporário -> tamanho ->
substituir; uma ocorrência exata de cada trecho.
"""
import hashlib
import os
import re
import sys
from datetime import datetime
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\central.py")

A1 = r'''LISTA_NEGRA = re.compile(r"\.bak_|\.tmp|/work/|^work/|EPCT/|\.env$|auth\.json|stack_v7|psion_state|terceiros|iald_privado|andamentos/|frontend/", re.I)
'''
D1 = A1 + r'''# AO LADO (17/12/2026, claude-site-custodia, com a palavra do operador por bytes: OPERADOR_17dez_sim_as_regras_das_ferramentas_..._verbatim.txt,
# sha16 0cbb9b9f3588132d; e OPERADOR_17dez_nao_ha_proibicao_de_publicar_arquivos_de_terceiros_publicos_..._verbatim.txt, sha16 378379fd62632fc2):
# arquivo público de terceiros, citado, não é proibido. O termo `terceiros` pegou a PORTA pública da pasta `LEITURA/teoremas/terceiros` do
# the_boundary (os teoremas da biblioteca citada), copiada no instantâneo do ramo do autor que a cadeia de selo guarda no cofre. Exceção
# estreita: só o termo `terceiros`, só no cofre, só sob `/LEITURA/teoremas/terceiros/`; os outros termos seguem valendo nesses caminhos.
LISTA_NEGRA_SEM_TERCEIROS = re.compile(r"\.bak_|\.tmp|/work/|^work/|EPCT/|\.env$|auth\.json|stack_v7|psion_state|iald_privado|andamentos/|frontend/", re.I)
TERCEIROS_PUBLICOS_NO_COFRE = re.compile(r"^vault/originals_copy/um_unificado_v\d+/cadeia_de_selo_v\d+/.*/LEITURA/teoremas/terceiros/[^/]+$")


def _na_lista_negra(x):
    if TERCEIROS_PUBLICOS_NO_COFRE.match(x):
        return bool(LISTA_NEGRA_SEM_TERCEIROS.search(x))
    return bool(LISTA_NEGRA.search(x))
'''

A2 = '''    ruins = [x for x in no_escopo if LISTA_NEGRA.search(x)]
'''
D2 = '''    ruins = [x for x in no_escopo if _na_lista_negra(x)]   # AO LADO 17/12/2026 (v418): ver TERCEIROS_PUBLICOS_NO_COFRE
'''

CASOS = {
    "vault/originals_copy/um_unificado_v418/cadeia_de_selo_v418/v418/congelado_20261214_140612/ramo_do_autor/LEITURA/teoremas/terceiros/PORTA.json": False,
    "vault/originals_copy/um_unificado_v418/cadeia_de_selo_v418/v418/x/LEITURA/teoremas/terceiros/a.env": True,
    "vault/originals_copy/um_unificado_v418/cadeia_de_selo_v418/v418/x/LEITURA/teoremas/terceiros/sub/PORTA.json": True,
    "vault/originals_copy/um_unificado_v418/terceiros/PORTA.json": True,
    "patents/terceiros/x.json": True,
    "memory/TGL_ATLAS.md": False,
    "vault/x.bak_2026": True,
}


def main(aplicar):
    b = ALVO.read_bytes()
    crlf = b.count(b"\r\n")
    t = b.decode("utf-8")
    nl = (lambda s: s.replace("\n", "\r\n")) if crlf else (lambda s: s)
    if "TERCEIROS_PUBLICOS_NO_COFRE" in t:
        print("ja aplicado")
        return 0
    n1, n2 = t.count(nl(A1)), t.count(nl(A2))
    print("alvo", len(b), hashlib.sha256(b).hexdigest()[:16], "crlf", crlf, "ocorrencias", n1, n2)
    if n1 != 1 or n2 != 1:
        print("RECUSA: esperava 1 ocorrência exata de cada")
        return 2
    novo = t.replace(nl(A1), nl(D1)).replace(nl(A2), nl(D2)).encode("utf-8")
    compile(novo, str(ALVO), "exec")
    ns = {"re": re}
    exec(compile(D1, "d1", "exec"), ns)
    f = ns["_na_lista_negra"]
    for k, esperado in CASOS.items():
        assert f(k) is esperado, (k, f(k), esperado)
    print("casos do recorte: %d/%d" % (len(CASOS), len(CASOS)))
    if not aplicar:
        print("seco: ok; novo tamanho", len(novo), hashlib.sha256(novo).hexdigest()[:16])
        return 0
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = ALVO.with_name(ALVO.name + ".bak_%s_v418_terceiros" % stamp)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = ALVO.with_name(ALVO.name + ".tmp_v418")
    tmp.write_bytes(novo)
    assert tmp.stat().st_size == len(novo) > len(b)
    os.replace(tmp, ALVO)
    print("aplicado; backup", bak.name, "novo", len(novo), hashlib.sha256(novo).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main("--aplicar" in sys.argv))
