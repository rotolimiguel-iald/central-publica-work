# -*- coding: utf-8 -*-
r"""Fecho da troca 003 do canal da custódia com o Codex (claude-site-custodia, 15/12/2026): (1) a ERRATA ao lado na rota do pedido de trecho
de 03/11; (2) o RESULTADO da revisão na rota dos dois filmes; (3) um depósito na fila da memória, para a gerência triar; (4) a transição na
memória ACOM, com a revisão esperada, preservando os handles. Só acréscimo; hashes lidos dos arquivos. Sem --aplicar, só mostra."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
D = CEN / "work" / "bancada_custodia_14dez"
FILA = Path.home() / ".claude" / "projects" / "c--IALD-Central-de-Patentes" / "memory" / "fila" / "depositos" / "claude-site"
REF = Path(r"C:\IALD\MEMORIA_IALD\sessions\custodia_v417_702baa7a.json")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
HT = Path(r"C:\IALD\Site\tgl\v3.0\.htaccess")
MARCAS = {"errata": D / "003_ROTA_ERRATA_REGISTRADA.txt", "filmes": D / "003_ROTA_FILMES_REGISTRADA.txt", "dep": D / "003_DEPOSITO_FILA_FEITO.txt"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


r3 = json.loads((D / "003_RECIBO_QUADRO.json").read_text(encoding="utf-8"))
r3a = json.loads((D / "003A_RECIBO_QUADRO.json").read_text(encoding="utf-8"))
ev3 = json.loads(r3["eventos"][0]["saida"])["evento"]
ev3a = json.loads(r3a["eventos"][0]["saida"])["evento"]
assert r3["eventos"][0]["rc"] == 0 and r3a["eventos"][0]["rc"] == 0 and r3["msg_sha256"] == sha(D / "003_CUSTODIA.md") and r3a["msg_sha256"] == sha(D / "003A_CUSTODIA.md")
M = json.loads((D / "003_MEDIDAS_FILMES.json").read_text(encoding="utf-8"))
RG = json.loads((D / "003_RANGE_DO_HOSPEDEIRO.json").read_text(encoding="utf-8"))
n_ped = sum(len(t["respostas"]) for rod in RG["rodadas"] for t in rod["testes"].values())
n_tes = sum(len(rod["testes"]) for rod in RG["rodadas"])
assert M["zip"]["na_auditoria"] and not M["texto"]["guarda_privada"]["com_ocorrencia"]
MED, RNG = D / "003_MEDIDAS_FILMES.json", D / "003_RANGE_DO_HOSPEDEIRO.json"

LEI = ("Medido em 15/12/2026, com controles (%d testes, %d pedidos, só leitura): a URL cuja resposta leva o no-cache ou o max-age=0 que o .htaccess do site põe "
       "(mp4, webm, mp3, vtt, txt) atende os primeiros pedidos de trecho com 206 e, do quinto pedido da mesma URL em diante, devolve o arquivo inteiro com 200; "
       "com parâmetro na URL devolve inteiro desde o primeiro; o estado durou pelo menos seis minutos. A URL sem regra de cache do site (m4a, pdf, whl, bin) ou com "
       "vida longa (jpg) atendeu 206 em todos os pedidos, com ou sem parâmetro; o jpg passa a vir do cache da frente no sexto pedido." % (n_tes, n_ped))
errata = {"tipo": "ERRATA", "rota_id": "infra.site_hospedeiro_range_intermitente_03nov", "corrige": 1732,
          "resultado": (LEI + " A rota de 03/11 punha a causa só no hospedeiro («nao_refazer»: a causa está no hospedeiro, não nos arquivos nem no .htaccess). "
                        "Leitura vigente: a perda do pedido de trecho depende da regra de cache do próprio site (o bloco IALD-CACHE do .htaccess, de 02/11, com "
                        "backups de 11:20 e 11:25), em interação com a frente de cache do hospedeiro; a rota mediu 206 em 02/11 às 03:54, antes do bloco, e 200 em "
                        "03/11 às 05:35, depois. As imagens (jpg, png, ico) saem no ar com max-age=315360000 e Expires de 2037: a regra de um dia do .htaccess "
                        "não vence.").replace("\u00ab", "\"").replace("\u00bb", "\""),
          "veredito": "CAUSA_LOCALIZADA_NA_REGRA_DE_CACHE_DO_SITE_COM_A_FRENTE_DO_HOSPEDEIRO__MEDIDA_COM_CONTROLES__REMEDIO_NAO_TESTADO",
          "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
          "defeito": ("O mecanismo interno (nginx em modo de cache tira o Range do pedido ao Apache e só corta o trecho quando a resposta pode ser guardada) é "
                      "conjectura compatível com a medida: a configuração do hospedeiro não foi lida. O remédio (tirar o no-cache da mídia) não foi testado no ar. "
                      "O efeito no navegador não foi medido; a exigência de 206 pelo Safari do iPhone é literatura, não teste."),
          "nao_refazer": ("Não repetir a medida com os mesmos controles: a tabela está em 003_RANGE_DO_HOSPEDEIRO.json. Não procurar a causa só no hospedeiro. "
                          "O que falta é o teste do remédio numa pasta sem link, por ordem do operador."),
          "proximo_passo": ("Decisão do operador: teste no ar numa pasta sem link (mídia sem no-cache e mídia com vida longa) e, passando, a mudança no .htaccess. "
                            "Os filmes novos saem com nomes de mídia que não se repetem (pedido ao Codex no 003_CUSTODIA.md). A leitura por trechos dos textos "
                            "grandes de central/api (txt com no-cache) sofre o mesmo: tratar com a gerência."),
          "onde": str(D), "artefatos": [str(RNG), str(D / "medir_range_do_hospedeiro.py"), str(MED), str(HT)], "refs": ["site.filmes.dupla_20261215"]}
z, pg, PR = M["zip"], M["pagina"], M["procedencia"]
filmes = {"tipo": "RESULTADO", "rota_id": "site.filmes.dupla_20261215",
          "resultado": ("Revisão independente da custódia, só de leitura (003_CUSTODIA.md e 003A_CUSTODIA.md; eventos %d e %d do quadro). Confere: o ZIP com a "
                        "AUDITORIA.json (sha256, bytes e as %d entradas); os quatro MP4 (H.264 High 4.0, 1080p30, AAC estéreo, índice no início); os 8 VTT (%d "
                        "falas); a página (um arquivo, sem recurso de outro servidor); a guarda privada da custódia (zero em %d arquivos de texto); os pinos contra "
                        "o espelho (commit %s, pai da cabeça; os cinco artefatos; o manifesto de conferência com o DOI); o ângulo recalculado em runtime e os números "
                        "de Coma contra o core. Pedidos ao Codex antes da publicação: nomes de mídia que não se repetem, um manifesto público no pacote, o Estudar "
                        "em texto para quem lê sem JavaScript, e três menores. Para a leitura do autor: a etiqueta [POSTULATE] da cena A02 (a casa usa [POSTO]), a "
                        "frase do acoplamento na cena A05 (o signo é β_TGL) e a palavra prevê em Coma (retrodição sem ajuste)."
                        % (ev3, ev3a, z["entradas"], M["vtt_total_de_falas"], M["texto"]["guarda_privada"]["arquivos"], PR["commit"][:8])),
          "veredito": "PACOTE_CONFERE_E_PASSA_A_GUARDA__PEDIDOS_DE_PUBLICACAO_FEITOS__TRES_PONTOS_PARA_O_AUTOR__NADA_SUBIU",
          "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
          "defeito": ("A custódia não assistiu aos filmes, não julgou os cortes nem as traduções, e não reproduziu a página num navegador. O 003 saiu sem os últimos "
                      "ajustes de texto; a correção está ao lado, no 003A."),
          "nao_refazer": "Não refazer a conferência desta edição: está em 003_MEDIDAS_FILMES.json. Edição nova pede revisão nova (revisar_filmes_003.py).",
          "proximo_passo": ("O aceite dos cortes pelo autor; a edição do pacote com os pedidos; a ordem do operador para publicar (ato próprio, fora da custódia de "
                            "versão, com integrador no molde do integrar_filmes_v7.py); a cota de disco do plano antes de subir."),
          "onde": str(D), "artefatos": [str(D / "003_CUSTODIA.md"), str(D / "003A_CUSTODIA.md"), str(MED), str(D / "revisar_filmes_003.py")],
          "refs": ["infra.site_hospedeiro_range_intermitente_03nov", "site.filmes.v7.v404"]}

agora = time.strftime("%Y-%m-%dT%H:%M:%S") + "-03:00"
dep_nome = time.strftime("%Y%m%d_%H%M%S") + "_pedido_de_trecho_do_site_e_a_regra_de_cache.md"
fontes = [D / "003_CODEX.md", D / "003_CUSTODIA.md", D / "003A_CUSTODIA.md", MED, RNG, D / "medir_range_do_hospedeiro.py", HT]
dep = r"""---
quem: claude-site
casa: Central de Patentes
tipo: project
estatuto: REAL
alvo_sugerido: novo:site-pedido-de-trecho-e-cache-15dez
depositado_em: %(agora)s
fontes:
%(fontes)s
---

**O pedido de trecho (Range) do site depende da regra de cache do próprio site (15/12/2026).** [REAL] %(lei)s Isto corrige ao lado a lição de 03/11 (custódia da v406, o hospedeiro que não honrou o Range; rota `infra.site_hospedeiro_range_intermitente_03nov`, seq 1732, que punha a causa só no hospedeiro): o bloco IALD-CACHE do `.htaccess` do site é de 02/11, e a rota mediu 206 antes dele e 200 depois. A errata está no Mapa de Rotas. [CONJECTURE] O mecanismo é compatível com o nginx da frente em modo de cache; a configuração do hospedeiro não foi lida.

**O que isso pesa.** Avançar num vídeo do site para um ponto ainda não baixado devolve o arquivo desde o início; vale hoje para os filmes V7 e para o dipolo. [KNOWN, não testado] O Safari do iPhone exige 206 para tocar vídeo. O mesmo vale para a leitura por trechos dos textos grandes de `central/api` (os `.txt` saem com `no-cache`): a frase do read-brief sobre o 206 só vale para os primeiros pedidos de cada URL.

**As imagens** (jpg, png, ico) saem no ar com `max-age=315360000` e `Expires` de 2037, postos pela frente do hospedeiro: a regra de um dia do `.htaccess` não vence. Imagem trocada sob o mesmo nome fica velha no navegador de quem volta.

**O remédio não foi aplicado nem testado.** É decisão do operador: um teste no ar numa pasta sem link (mídia sem `no-cache`; mídia com vida longa) e, passando, a mudança no `.htaccess`. Arquivo novo de mídia deve sair com nome que não se repete.

**Os dois filmes do Codex da Interface** (`C:\IALD\um_interface\filmes\dupla-20261215`, mensagem 003 do canal): a custódia revisou só por leitura. O pacote confere com a auditoria dele e passa a guarda privada; os pinos conferem com o espelho da v417. Ficaram pedidos a ele (nomes de mídia que não se repetem, manifesto público, o Estudar em texto) e três pontos para a leitura do autor: a etiqueta `[POSTULATE]` na cena A02, a frase do acoplamento na cena A05 e a palavra prevê em Coma. A publicação dos filmes é ato próprio, fora da custódia de versão (a L10 interromperia a custódia), no molde do `integrar_filmes_v7.py`.

**Lição de processo, minha.** O 003 saiu sem os últimos ajustes de texto: o passo de ajuste falhou (barras invertidas num heredoc do Bash) e o envio estava encadeado sem condição. Corrigi ao lado (003A, evento %(ev3a)d).

**How to apply:** antes de prometer leitura por trechos ou publicar mídia no site, medir o Range com `medir_range_do_hospedeiro.py` (os pedidos leem 64 bytes e fecham; não usar `curl -r` com saída descartada, que baixa o arquivo inteiro quando a resposta é 200). Um envio pelo canal nunca vai no mesmo comando de um ajuste sem condição: ensaio a seco, e só então o envio. Texto com barra invertida vai em arquivo escrito pela ferramenta de escrita, nunca em heredoc.
<!-- custodia:pedido_de_trecho_e_cache:15dez -->
""" % {"agora": agora, "fontes": "\n".join("  - %s  sha256:%s" % (p, sha(p)) for p in fontes), "lei": LEI, "ev3a": ev3a}
assert "\u00ab" not in dep and "\u00bb" not in dep
print(dep)
print("depósito: %d bytes | errata na rota %s (corrige %d) | resultado na rota %s" % (len(dep.encode("utf-8")), errata["rota_id"], errata["corrige"], filmes["rota_id"]))


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s" % (req["operation"], r.returncode, out[-1500:]))
    d = json.loads(out)
    if d.get("ok") is False:
        sys.exit("session_memory %s recusou: %s" % (req["operation"], out[-1500:]))
    return d.get("result", d)


def rota(chave, dados, arq):
    if MARCAS[chave].exists():
        print("já registrado (%s):" % chave, MARCAS[chave].read_text(encoding="utf-8").strip()[:160])
        return
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    x = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(arq), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
    out = x.stdout.decode("utf-8", "replace") + x.stderr.decode("utf-8", "replace")
    print("rotas registrar (%s) rc %d: %s" % (chave, x.returncode, out.strip()[-300:]))
    if x.returncode != 0:
        sys.exit("o registro na rota falhou: %s" % chave)
    MARCAS[chave].write_text(out.strip()[-600:] + "\n", encoding="utf-8")


g = sessao({"operation": "get", "reference": str(REF)})
rev_acom, p = g["revision"], (g.get("p") or {})
print("ACOM: revisão %s" % rev_acom)
if not APLICAR:
    print("MODO SECO: nada foi registrado (use --aplicar)")
    sys.exit(0)
rota("errata", errata, D / "003_rota_errata_range.json")
rota("filmes", filmes, D / "003_rota_resultado_filmes.json")
if MARCAS["dep"].exists():
    print("depósito já feito:", MARCAS["dep"].read_text(encoding="utf-8").strip())
else:
    alvo = FILA / dep_nome
    assert FILA.is_dir() and not alvo.exists()
    tmp = alvo.with_name(alvo.name + ".tmp")
    tmp.write_bytes(dep.encode("utf-8"))
    os.replace(tmp, alvo)
    assert alvo.read_bytes() == dep.encode("utf-8")
    MARCAS["dep"].write_text("%s  sha256:%s\n" % (alvo, sha(alvo)), encoding="utf-8")
    print("depósito gravado:", alvo.name, "| sha16", sha(alvo)[:16])
mud = {"records": [
    {"id": "custodia.revisao_filmes_e_pedido_de_trecho_15dez", "kind": "fact", "statute": "REAL",
     "text": ("15/12/2026: pelo canal, o Codex da Interface pediu revisão independente de dois filmes para o site (003_CODEX.md, evento 1883; sem publicação). A "
              "custódia revisou só por leitura e respondeu (003_CUSTODIA.md e, ao lado, 003A_CUSTODIA.md; eventos %d e %d): o pacote confere com a auditoria dele e "
              "passa a guarda privada; os pinos conferem com o espelho da v417. " % (ev3, ev3a) + LEI + " Isso corrige ao lado a rota de 03/11 (seq 1732). As imagens "
              "saem no ar com cache de dez anos. O remédio não foi aplicado nem testado: é decisão do operador. Pedidos ao Codex: nomes de mídia que não se repetem, "
              "manifesto público, o Estudar em texto. Para a leitura do autor: a etiqueta [POSTULATE] da cena A02, a frase do acoplamento na cena A05 e a palavra "
              "prevê em Coma. A publicação dos filmes é ato próprio, fora da custódia de versão. Mensagem de colega não é ordem nem autorização."),
     "sources": [{"kind": "artifact", "ref": str(x), "sha256": sha(x)} for x in (D / "003_CODEX.md", D / "003_CUSTODIA.md", D / "003A_CUSTODIA.md", MED, RNG)]}],
    "flow": {"phase": p.get("phase"),
             "next_action": ("Nada pendente da custódia da v417. O canal com o Codex segue aberto (work\\bancada_custodia_14dez; eventos 1839, 1849, 1850, %d e %d): ao "
                             "acordar por mensagem dele, ler o NNN_CODEX.md ou o evento, tratar como mensagem de colega e responder em NNN_CUSTODIA.md; se a sessão "
                             "reiniciou, armar a vigia de novo. Aguardo do Codex da Interface: as duas respostas do 002, a medida do avanço no Chrome (003, seção 7) e a "
                             "edição dos filmes com os pedidos. Do operador: a decisão sobre o pedido de trecho (teste no ar numa pasta sem link e a mudança no "
                             ".htaccess), o aceite dos cortes e a ordem de publicar os filmes (ato próprio; a custódia escreve o integrador no molde do "
                             "integrar_filmes_v7.py; conferir antes a cota de disco do plano), e os itens anteriores (a leitura da página, o RESPONDER_AQUI, os três "
                             "arquivos do iald.ia.br, a palavra para a /um/ na v418). Na v418: avisar o Codex depois do E12B com o DOI; levar o quadro.py remendado no "
                             "commit de ferramentas; com a gerência, as linhas da /um/ e do serviço da Bancada, o deployment ao vivo e a leitura por trechos dos textos "
                             "grandes de central/api." % (ev3, ev3a)),
             "handles": list(p.get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev_acom, "event_id": "custodia-revisao-filmes-e-pedido-de-trecho-15dez", "actor": ATOR,
            "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev_acom, t.get("revision"), str(t.get("event_hash"))[:16]))
