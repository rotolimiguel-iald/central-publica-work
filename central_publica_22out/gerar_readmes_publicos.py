# -*- coding: utf-8 -*-
"""Os README dos três repositórios públicos da Central (22/10/2026) — central-publica (núcleo), central-publica-work e
central-publica-bancada —, com o vínculo patentário (lido dos dockets por vinculo_patentario.py), os vínculos cruzados ao the_boundary, ao
modo interativo do site e ao um.acom, o critério público e a nota de direitos. Números lidos do selo e dos índices.
Uso: <python do backend> gerar_readmes_publicos.py <raiz_dos_preparos>"""
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): §1.8 do brief do P0b, nenhuma checagem por assert (some com -O); os dois
# `assert COND, MSG` deste arquivo viraram `_exige(COND, MSG)`, com a mesma condição e a mesma mensagem. Na cadeia, o readmes roda agora
# DEPOIS do acom e do conferir_acom (decisão 7): o um_acom_info.json lido abaixo é o do um.acom desta rodada, e o portão
# conferir_readme_acom.py confere a citação nos três README.
import json, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _exige(cond, rotulo):
    """A checagem que não some com -O: condição falsa PARA com o rótulo (exit 1, como o assert dava)."""
    if not cond:
        raise SystemExit("PARAR: %s" % (rotulo,))


W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
from vinculo_patentario import ler_vinculos  # noqa: E402
from indice_partes import em_partes, PASTA as PASTA_PARTES, CAB as CAB_PARTES  # noqa: E402  (11/11/2026, v410: o índice acima do teto vai em partes)

RAIZ = Path(sys.argv[1])
# o pino que vale no README público é o do selo PUBLICADO no the_boundary (HEAD), não o do Nós: o Nós pode estar uma versão à frente da
# custódia (22/10/2026: Nós em v396, espelho em v395 — o README diria v396 para um espelho que não a tem)
import subprocess  # noqa: E402
_r = subprocess.run(["git", "-C", r"C:\IALD\Artigo\the_boundary", "show", "HEAD:Um (absoluto) — Grande Atrator/um_absoluto_selo.json"],
                    capture_output=True)
_exige(_r.returncode == 0, ("selo do espelho ilegível — PARAR", _r.stderr[-300:]))
selo = json.loads(_r.stdout.decode("utf-8"))
PIN, VER = selo["sha256"]["um.py"], selo.get("um_version")
info = json.loads(Path(r"C:\IALD\Site\tgl\v3.0_bancada\central_publica\acom\um_acom_info.json").read_text(encoding="utf-8"))
SITE = "https://teoriadagravitacaoluminodinamica.com"
GH = "https://github.com/rotolimiguel-iald"
REPOS = {"central-publica": "o núcleo: as 16 patentes (código, execuções, selos), a Fronteira Teórica, o cofre e o kernel, o cockpit",
         "central-publica-work": "a bancada de trabalho: as custódias, os ritos, as cadeias de selo, o app e a IALD nativa",
         "central-publica-bancada": "a bancada do ChatGPT: os projetos Lean, as entregas e o túnel de pesquisa"}
vs = ler_vinculos()
linhas = ["| pedido no INPI | título | depósito | PCT (OMPI) | data do PCT |", "|---|---|---|---|---|"]
for v in vs:
    linhas.append("| **%s** | %s | %s | %s | %s |" % (v["pedido_inpi"], (v["titulo"] or "").rstrip("."), v["deposito"] or "—", v["pct"] or "—", v["pct_data"] or "—"))
# quem deposita e quem inventa: LIDO dos formulários de depósito do INPI e dos recibos do ePCT (vinculo_patentario.py), nunca digitado —
# ERRATA AO LADO (22/10/2026): a 1ª versão deste gerador escrevia «Titular: IALD Ltda.»; os 16 formulários dizem pessoa física
_deps = sorted({(v["depositante"], v["tipo_de_pessoa"]) for v in vs})
_invs = sorted({v["inventor"] for v in vs if v["inventor"]})
_reqs = sorted({v["pct_requerente"] for v in vs if v["pct_requerente"]})
QUEM = "depositante (lido dos formulários de depósito no INPI): %s; inventor: %s%s" % (
    "; ".join("%s, %s" % (n, t.lower()) for n, t in _deps), "; ".join(_invs),
    ("; requerente nos PCT (como a OMPI o escreve): %s" % "; ".join(_reqs)) if _reqs else "")
adic = [(v["pedido_inpi"], a) for v in vs for a in v["processos_adicionais"]]
TAB = "\n".join(linhas)
if adic:
    TAB += "\n\nProcessos adicionais: " + "; ".join("**%s** (%s, de %s; %s)" % (a["processo"], a["papel"], v, a["deposito"] or "—") for v, a in adic) + "."
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): as três redações R7, propostas à gerência para ratificar antes do P3, ficam
# como CONSTANTES (trocar uma é trocar uma linha). As aspas angulares são da fala do operador; o marcador novo vai entre crases.
# R7-1, a camada dos FINAL: os FINAL públicos são os de 13/11/2026 (nenhum texto público diz que são da v415).
R7_1_FINAL = "Os pacotes FINAL desta cópia pública são os de 13/11/2026; a versão corrente do código de cada patente está nos arquivos do repositório."
# R7-2, o critério público, na versão EXPLÍCITA (a implementada): o fim do item das notas operacionais, cujo sujeito ("as notas
# operacionais do operador") é o próprio início do item. "prazos" saiu da lista do que fica fora: o docket ainda vai dentro dos FINAL.
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): a redação R7-2 ratificada pela gerência c1 para o README (sem promessa sobre a
# próxima versão; o texto comum vai aos três README e nomeia os pacotes do central-publica, os de 13/11 e os bundles de julho). Era:
#   R7_2_NOTAS = ("ficam na Central dele; a exceção é o docket de cada patente (prazos e taxas), que ainda vai dentro dos pacotes FINAL de "
#                 "13/11/2026 e sai deles na próxima versão")
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 9 da gerência c1): o docket é descrito como "(prazos, taxas e
# despachos)" nas três redações da R7-2 (esta linha do README, o LEIA-ME e o criterio_publico do MANIFESTO do um.acom). Era:
#   R7_2_NOTAS = ("ficam na Central dele; a exceção é o docket de cada patente (prazos e taxas), que ainda vai dentro dos pacotes FINAL do "
#                 "`central-publica` (os de 13/11/2026 e os bundles anteriores, `*_FINAL.bundle_base64.bak.py`)")
R7_2_NOTAS = ("ficam na Central dele; a exceção é o docket de cada patente (prazos, taxas e despachos), que ainda vai dentro dos pacotes "
              "FINAL do `central-publica` (os de 13/11/2026 e os bundles anteriores, `*_FINAL.bundle_base64.bak.py`)")
# R7-2, versão MÍNIMA (alternativa registrada, não usada): "prazos" fora da lista e nada afirmado sobre o docket
R7_2_NOTAS_MINIMA = "ficam na Central dele"
R7_2 = R7_2_NOTAS   # trocar pela mínima é esta linha
# R7-3, a nota do marcador do convite: item próprio, logo depois do item do dado pessoal (o convite não é rotulado como dado pessoal);
# no item, o ponto final dá lugar ao ponto e vírgula da lista
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): a redação R7-3 ratificada («do app da IALD»). Era:
#   R7_3_CONVITE = "Convites de teste do app (links do TestFlight) aparecem como `[convite do TestFlight removido]`."
R7_3_CONVITE = "Convites de teste do app da IALD (links do TestFlight) aparecem como `[convite do TestFlight removido]`."
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; decisão D2 da gerência c1, reserva ratificada): a R7-3 ganha a RESERVA, que diz o que
# acontece com o binário (PDF ou documento) que traz um convite e não se pode mascarar. A redação é a ratificada, palavra por palavra. Ela entra no
# README SÓ se um dos dois motivos do convite que os construtores gravam no EXCLUSOES_PUBLICAS.json (MOTIVOS_DO_CONVITE: o do núcleo, «o binário fica
# fora, o texto mascarado vai», e o do binário que traz o convite sozinho, «fica fora») tiver contagem maior que zero no por_motivo de algum dos três
# preparos na hora deste passo (convite_fica_fora, abaixo); senão o README fica como está (R7_3_CONVITE). O texto é o COMUM dos três README: a
# decisão olha os três EXCLUSOES, e qualquer um que não abra, ou cujo por_motivo ou contagem esteja fora da forma, PARA (falha fechado).
R7_3_CONVITE_RESERVA = ("Convites de teste do app da IALD (links do TestFlight) aparecem como `[convite do TestFlight removido]`; o binário (PDF ou "
                        "documento) que traz um convite e não se pode mascarar fica fora.")
MOTIVOS_DO_CONVITE = ("convite do TestFlight: o binário fica fora, o texto mascarado vai", "binário com o convite do TestFlight (fica fora)")


def convite_fica_fora(raiz):
    """True se algum dos MOTIVOS_DO_CONVITE tem contagem > 0 no por_motivo de algum dos três EXCLUSOES_PUBLICAS.json de <raiz>/<repo>. Só lê as chaves de
    motivo e as contagens. Qualquer EXCLUSOES que não abra, que não seja um objeto com por_motivo (objeto), ou com contagem do convite que não seja um
    inteiro >= 0, PARA (a mensagem traz o repositório e o tipo do erro, nunca o conteúdo). Chave ausente vale 0."""
    import unicodedata
    alvo = {unicodedata.normalize("NFC", m) for m in MOTIVOS_DO_CONVITE}
    achou = False
    for repo in REPOS:
        p = Path(raiz) / repo / "EXCLUSOES_PUBLICAS.json"
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            pm = d["por_motivo"]
        except (OSError, ValueError, KeyError, TypeError) as ex:
            raise SystemExit("PARAR: o EXCLUSOES_PUBLICAS.json de %s não abre ou não traz por_motivo (%s) — a reserva do convite no README não se decide" % (
                repo, type(ex).__name__))
        _exige(isinstance(pm, dict), "o por_motivo do EXCLUSOES_PUBLICAS.json de %s não é um objeto — PARAR" % repo)
        for k, n in pm.items():
            if unicodedata.normalize("NFC", str(k)) in alvo:
                _exige(type(n) is int and n >= 0, "a contagem de um motivo do convite no EXCLUSOES_PUBLICAS.json de %s não é um inteiro >= 0 — PARAR" % repo)
                achou = achou or n > 0
    return achou


R7_3_USADA = R7_3_CONVITE_RESERVA if convite_fica_fora(RAIZ) else R7_3_CONVITE
print("README: reserva do convite (o binário que traz um convite e não se mascara fica fora): %s" % (
    "INCLUÍDA (um dos dois motivos do convite tem contagem > 0 em algum dos três EXCLUSOES_PUBLICAS.json)" if R7_3_USADA is R7_3_CONVITE_RESERVA
    else "não incluída (contagem 0 nos três)"))
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): a R7-4 ratificada pela gerência c1. O "só" da lista do que fica fora tem de cobrir
# os dois motivos novos desta noite no EXCLUSOES_PUBLICAS.json: o retirado por decisão do operador (com os papéis do reparo) e a pasta de
# sobras. Os dois itens entram antes do último, o dos arquivos acima do limite.
R7_4_RETIRADOS = ("**itens retirados por decisão do operador**, e os papéis do reparo que dizem onde eles estavam: a contagem e a data "
                  "estão em `EXCLUSOES_PUBLICAS.json`")
R7_4_SOBRAS = "**sobras e temporários de teste** (pastas `sobras_*`): ficam fora"
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; CRITICO.12, saída (b) ratificada pela gerência c1): o item novo da lista «Ficam
# fora só», depois do item das sobras e antes do último (o dos arquivos acima do limite): as varreduras (varredura_*) e os registros de rodada
# (rodadas/<carimbo>.json) da ferramenta de publicação ficam locais, porque nomeiam o que foi barrado. A redação é a RATIFICADA, palavra por
# palavra; o ponto e vírgula do fim é o da lista, posto no texto comum. Os registros de rodada saem do preparo do work pela esteira
# (atualizar_pasta_no_preparo.py, FORA com ^rodadas$).
R7_4_RELATORIOS = ("**relatórios e registros da ferramenta de publicação** (varreduras e registros de rodada): ficam locais, porque nomeiam "
                   "o que foi barrado")
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): no texto comum abaixo, a linha das notas operacionais era
#   - **as notas operacionais do operador** (prazos, protocolo do PCT, leituras do monitor, pendências, prompts compilados): ficam na Central dele;
# e passou a ter "prazos" fora da lista e o fim em R7_2; depois do item dos dados pessoais entrou o item R7_3.
COMUM = """
## O critério público

Por ordem do operador, **todo o código e todo resultado** estão publicados. Ficam fora só:
- **dados pessoais** (a regra do operador: «segredo são dados pessoais, somente») — trocados à vista por «[dado pessoal removido]» no
  texto (CPF, RG, telefone, e-mail pessoal, endereço, CEP, data de nascimento); PDFs, compactados e documentos que os trazem e não se
  podem mascarar ficam fora (o texto técnico dos pedidos segue nas partes separadas: relatório, reivindicações, resumo, desenhos);
- {R7_3};
- **credenciais e estado de execução** (senhas, tokens, chaves; perfis de navegador, login, sessões, segredos): todo arquivo que os contém
  fica fora;
- **as notas operacionais do operador** (protocolo do PCT, leituras do monitor, pendências, prompts compilados): {R7_2};
- **obras de terceiros** (PDFs de artigos e livros consultados, pacotes de software de terceiros): ficam fora — baixar da fonte;
- {R7_4_RETIRADOS};
- {R7_4_SOBRAS};
- {R7_4_RELATORIOS};
- arquivos acima do limite do GitHub e caches binários deriváveis: só no índice.

Os marcadores internos da casa (nomes de módulos, o protocolo de colapso, desclassificado pelo operador em 28/09/2026) **não** são motivo
de exclusão: não há segredo industrial a proteger.

`INDICE_PUBLICO.json` dá o sha256 de cada arquivo publicado; `EXCLUSOES_PUBLICAS.json`, a contagem do que ficou fora e o motivo.

## Direitos

Como no [the_boundary](https://github.com/rotolimiguel-iald/the_boundary#license): publicado como **source-available**, para
reprodutibilidade e verificação científica — o código pode ser **lido, executado e verificado**. Os dispositivos são objeto de **pedidos de
patente** depositados (tabela no núcleo; {QUEM}): a reprodução comercial depende de autorização do depositante. A reprodução científica
e simulada da teoria é livre — uma teoria científica não é patenteável.

## A régua

PROVADA = validade (o kernel prova a implicação); CONFIRMADA = creditação (ato de terceiros, recusada à máquina); `NOT_FALSIFIED` nunca é
`CONFIRMED`; β = α·√e, nunca literal. Pedido de patente depositado não é patente concedida.
""".replace("{QUEM}", QUEM).replace("{R7_2}", R7_2).replace("{R7_3}", R7_3_USADA.rstrip(".")).replace(
    "{R7_4_RETIRADOS}", R7_4_RETIRADOS).replace("{R7_4_SOBRAS}", R7_4_SOBRAS).replace("{R7_4_RELATORIOS}", R7_4_RELATORIOS)
LINKS = """
| onde | o quê |
|---|---|
| [%s/central/](%s/central/) | **o modo interativo da Central**, só de visualização: o cockpit do operador em retrato (patentes, código, execuções, Fronteira, TGL) |
| [%s/central/um.acom](%s/central/um.acom) | **o um.acom**: a Central inteira colapsada pelo dispositivo ACOM (%d arquivos; sha256 `%s`); chave universal pública `%s`; abrir no descompactador público da IALD |
| [%s/the_boundary](%s/the_boundary) | **a teoria**: o `um.py` %s (`%s`), os artigos, o kernel Lean — o espelho canônico |
| [%s/central-publica](%s/central-publica) · [work](%s/central-publica-work) · [bancada](%s/central-publica-bancada) | os três repositórios desta Central |
""" % (SITE, SITE, SITE, SITE, info["n_arquivos"], info["sha256"][:16], info["chave_publica"], GH, GH, VER, PIN[:16], GH, GH, GH, GH)
SO = set(sys.argv[2:])   # (opcional) só estes repositórios — o README de um repositório já publicado não se regrava por tabela
for repo, desc in REPOS.items():
    if SO and repo not in SO:
        continue
    d = RAIZ / repo
    if not d.is_dir():
        print("sem preparo:", repo); continue
    idx = json.loads((d / "INDICE_PUBLICO.json").read_text(encoding="utf-8"))
    n_refs = sum(1 for a in idx["arquivos"] if a.get("igual_a"))   # (11/11/2026) a cópia vira referência (copias_referencia.py)
    corpo = ["# %s — a Central de Patentes da IALD, aberta" % repo, "",
             "Este repositório é **%s**. A Central foi aberta ao público por ordem do operador, Luiz Antonio Rotoli Miguel (IALD Ltda., CNPJ "
             "62.757.606/0001-23), em 22/10/2026. %d arquivos publicados%s; selo da teoria: `um.py` %s `%s`." % (
                 desc, idx["n_arquivos"], (" (%d deles são cópias idênticas de outro arquivo deste repositório e estão só no índice)" % n_refs) if n_refs else "",
                 VER, PIN[:16]),
             "", LINKS.strip(), ""]
    if repo == "central-publica":
        corpo += ["## O vínculo patentário", "",
                  "Os dispositivos da Central são objeto de **pedidos de patente depositados** no INPI (Brasil) e no PCT (OMPI) — pedidos, não "
                  "patentes concedidas. " + QUEM[0].upper() + QUEM[1:] + ".", "", TAB, "",
                  # AO LADO (26/11/2026, claude-site-custodia, C18 v415): o parágrafo dos FINAL ganhou no fim a R7-1 (os FINAL públicos são
                  # os de 13/11/2026); era o mesmo parágrafo, terminando em  está em `Patentes/`.", ""]
                  "Cada pasta `patents/<pedido>_<dispositivo>/` traz o runner (`runner/one_<dispositivo>.py`), o código FINAL autocontido "
                  "(`<dispositivo>_FINAL.py`), as execuções (`results/`) e os selos (`seals/`); o texto técnico de cada pedido (relatório, "
                  "reivindicações, resumo, desenhos) está em `Patentes/`. " + R7_1_FINAL, ""]
    comum = COMUM.strip()
    if em_partes(d):   # AO LADO (11/11/2026, custódia v410, claude-site-custodia): acima do teto de arquivo do GitHub, o índice vai em partes
        frase = "`INDICE_PUBLICO.json` dá o sha256 de cada arquivo publicado;"
        _exige(comum.count(frase) == 1, "a frase do índice mudou no texto comum — PARAR")
        comum = comum.replace(frase, "o índice público, com o sha256 de cada arquivo publicado, vai em partes em `%s/` (`%s` lista as partes, com o "
                              "sha256 de cada uma e o do índice inteiro, que passaria do limite de 100 MB por arquivo do GitHub);" % (PASTA_PARTES, CAB_PARTES))
    if n_refs:   # AO LADO (11/11/2026, claude-site-custodia; decisão do operador: a cópia vira referência, a partir da v411)
        comum += ("\n\n**Cópias idênticas** (decisão do operador, 11/11/2026): um arquivo igual, byte a byte, a outro já publicado neste repositório "
                  "não se repete no git. O índice o lista com o campo `igual_a`, que dá o caminho do original, com os mesmos bytes e o mesmo "
                  "sha256. Nenhum conteúdo fica de fora. Para ter a árvore inteira num clone: `python RECONSTRUIR_COPIAS.py` (recria cada cópia "
                  "a partir do original e confere o sha256; `--conferir` só confere).")
    corpo.append(comum)
    (d / "README.md").write_text("\n".join(corpo) + "\n", encoding="utf-8")
    if repo == "central-publica":
        (d / "PATENTES.md").write_text("# O vínculo patentário da Central\n\n" + TAB + "\n\nPedidos de patente depositados (não concedidos). "
                                       + QUEM[0].upper() + QUEM[1:] + ".\n", encoding="utf-8")
        (d / "vinculo_patentario.json").write_text(json.dumps([{k: v[k] for k in v if k != "dir"} for v in vs], ensure_ascii=False, indent=1),
                                                   encoding="utf-8")
    print("README:", repo, (d / "README.md").stat().st_size, "bytes")
