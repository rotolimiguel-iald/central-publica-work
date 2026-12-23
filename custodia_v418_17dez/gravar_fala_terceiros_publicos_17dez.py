"""Grava por bytes a fala do operador de 17/12/2026 (~07:1x) e deposita na fila da memória (claude-site-custodia).

Só acréscimo: recusa se o arquivo já existe com outros bytes.
"""
import hashlib
import os
import sys
from datetime import datetime
from pathlib import Path

FALA = ("que se registre e fique na sua memória que não há nenhuma proibição de publicar nada que utilize arquivos de terceiros que são "
        "públicos, desde que eles estejam devidamente referenciados e citados. O que muda o plágio de uma citação autêntica é o registro "
        "verdadeiro. Se uma determinada informação é tomada como propriedade intelectual nossa, advinda de outro trabalho, isso é plágio. "
        "Mas utilizar a referência de outro trabalho e citar devidamente referenciado, isso é justamente ciência, na definição mais pura.")

CEN = Path(r"C:\IALD\Central de Patentes")
VERB = CEN / "work" / "cunhagens_13out" / ("OPERADOR_17dez_nao_ha_proibicao_de_publicar_arquivos_de_terceiros_publicos_referenciados_"
                                           "o_registro_verdadeiro_separa_plagio_de_citacao_verbatim.txt")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
DEP_DIR = MEM / "fila" / "depositos" / "claude-site"
BIB = MEM / "biblioteca-de-terceiros-com-referencia-01dez.md"
BN = CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v418.json"


def gravar_novo(p, b):
    if p.exists():
        if p.read_bytes() == b:
            print("ja existe, igual:", p.name)
            return
        raise SystemExit("RECUSA: %s existe com outros bytes" % p)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    print("gravado:", p, len(b), hashlib.sha256(b).hexdigest()[:16])


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    gravar_novo(VERB, FALA.encode("utf-8"))
    vs = sha(VERB)
    agora = datetime.now()
    texto = f"""---
quem: claude-site
casa: Central de Patentes
tipo: feedback
estatuto: INPUT
alvo_sugerido: biblioteca-de-terceiros-com-referencia-01dez.md (ao lado; a regra cresce de «embutir no um.py» para «publicar qualquer coisa»)
fontes:
  - {VERB}  sha256:{vs}
  - {BIB}  sha256:{sha(BIB)}
---
**Regra do operador (17/12/2026, ~07:1x, nesta sessão da custódia; fala por bytes, sha16 `{vs[:16]}`), com pedido expresso de registro na memória:**
«{FALA}»

**Leitura da custódia (não é fala dele):**
1. Não há proibição de publicar o que usa arquivo público de terceiros, desde que referenciado e citado. Vale para o kernel, o espelho, o site, a Central, o cofre e qualquer superfície, não só para o `um.py` (amplia a decisão de 01/12, `biblioteca-de-terceiros-com-referencia-01dez.md`).
2. O critério que separa citação de plágio é o REGISTRO VERDADEIRO da origem: tomar como propriedade intelectual da casa o que veio de outro trabalho é plágio; usar a referência e citar é ciência. Logo o defeito a vigiar é a origem omitida ou atribuída à casa, não a presença do arquivo de terceiros.
3. O que a fala NÃO muda: confidenciais e segredos (`iald_stack_v7.py`, `iald_psion_state.json`, tokens, `.env`, senhas, dados pessoais) seguem fora de toda publicação; e trava automática não se contorna: a mudança de uma guarda de ferramenta fica para a palavra direta dele sobre essa mudança.

**O caso que motivou a fala [REAL]:** na custódia da v418, o passo C14 (commit da Central) parou porque o termo `terceiros` da lista negra (`tools\\custodia_g1\\central.py`, `LISTA_NEGRA`) pegou a porta pública `LEITURA/teoremas/terceiros/PORTA.json` (a pasta dos teoremas da biblioteca citada, CLRS-Lean; pública no `the_boundary`), copiada no cofre dentro do instantâneo do ramo do autor. A verificação automática do modo desta sessão bloqueou a exceção estreita que a custódia propôs na guarda; o arquivo ficou fora do commit da Central (`.git/info/exclude` local) e inteiro no cofre em disco. Mudar a guarda é pergunta aberta ao operador.
"""
    nome = agora.strftime("%Y%m%d_%H%M%S") + "_terceiros_publicos_citados_nao_e_plagio.md"
    gravar_novo(DEP_DIR / nome, texto.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
