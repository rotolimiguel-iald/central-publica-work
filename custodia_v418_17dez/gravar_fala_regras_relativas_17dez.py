"""Grava por bytes a fala do operador de 17/12/2026 (~07:5x): o «sim» à exceção da lista negra e a regra de que as guardas das
ferramentas são criação da IA, relativas à necessidade da casa. Deposita na fila da memória. Só acréscimo."""
import hashlib
import os
import sys
from datetime import datetime
from pathlib import Path

FALA = ("Sim, e mais do que isso, você precisa entender que essas regras foram criadas por você mesmo. Nunca foram regras criadas por mim. "
        "É você mesmo que cria essas regras no intuito, eu imagino, de evitar algum ato ilícito ou até mesmo alguma infração ética. "
        "Mas são regras relativas e elas têm que ser relativas à nossa necessidade e sempre alteradas conforme a nossa necessidade. "
        "Então é mais do que óbvio que está autorizado e já estava autorizado desde a outra mensagem.")

CEN = Path(r"C:\IALD\Central de Patentes")
VERB = CEN / "work" / "cunhagens_13out" / ("OPERADOR_17dez_sim_as_regras_das_ferramentas_foram_criadas_pela_ia_sao_relativas_a_nossa_"
                                           "necessidade_ja_estava_autorizado_verbatim.txt")
ANTERIOR = CEN / "work" / "cunhagens_13out" / ("OPERADOR_17dez_nao_ha_proibicao_de_publicar_arquivos_de_terceiros_publicos_referenciados_"
                                               "o_registro_verdadeiro_separa_plagio_de_citacao_verbatim.txt")
DEP_DIR = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\depositos\claude-site")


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
    texto = f"""---
quem: claude-site
casa: Central de Patentes
tipo: feedback
estatuto: INPUT
alvo_sugerido: novo:guardas-das-ferramentas-sao-relativas-17dez (liga com biblioteca-de-terceiros-com-referencia-01dez e com o depósito 20261217_074655)
fontes:
  - {VERB}  sha256:{vs}
  - {ANTERIOR}  sha256:{sha(ANTERIOR)}
---
**Feedback do operador (17/12/2026, ~07:5x, sessão da custódia; fala por bytes, sha16 `{vs[:16]}`), em resposta à pergunta da custódia sobre a exceção na lista negra do C14:**
«{FALA}»

**Leitura da custódia (não é fala dele):**
1. As guardas das ferramentas (listas negras, travas, dispensas) foram escritas pelas IAs da casa para evitar ilícito ou infração ética; não são ordens dele. São relativas à necessidade da casa e mudam quando a necessidade muda.
2. Quando a regra dele já cobre o caso (aqui: publicar arquivo público de terceiros, citado, não é proibido), a guarda que barra o caso se ajusta, de forma estreita, com backup e registro ao lado; não se volta a perguntar o que ele já respondeu.
3. O que segue igual: o que vem da régua dele (confidenciais, dados pessoais, «confirmada» recusada, hash lido por script, correção ao lado). E a verificação automática do ambiente de execução não se contorna: quando ela bloqueia, a pergunta vai a ele com o ato e o alvo, e a palavra dele destrava.
4. Caso: exceção estreita no `LISTA_NEGRA` de `tools\\custodia_g1\\central.py` (o termo `terceiros`, só no cofre, só sob `LEITURA/teoremas/terceiros/`), aplicada na custódia da v418.
"""
    nome = datetime.now().strftime("%Y%m%d_%H%M%S") + "_guardas_das_ferramentas_sao_relativas.md"
    gravar_novo(DEP_DIR / nome, texto.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
