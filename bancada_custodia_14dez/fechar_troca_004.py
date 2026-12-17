# -*- coding: utf-8 -*-
r"""Fecho da troca 004 com o Codex da Interface (claude-site-custodia, 15/12/2026): o RESULTADO da custódia na rota dos filmes entregues
(Mapa de Rotas) e a transição da memória ACOM da custódia, com a revisão esperada, preservando os handles. Só acréscimo; hashes lidos dos
arquivos. Sem --aplicar, só mostra. Nada sobe; o site não é tocado."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
PY = r"C:\Python314\python.exe"
D = Path(r"C:\IALD\Central de Patentes\work\bancada_custodia_14dez")
INT = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\integrar_filmes_um.py")
REF = Path(r"C:\IALD\MEMORIA_IALD\sessions\custodia_v417_702baa7a.json")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
MARCA = D / "004_ROTA_FILMES_REGISTRADA.txt"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


rec = json.loads((D / "004_RECIBO_QUADRO.json").read_text(encoding="utf-8"))
ev4 = json.loads(rec["eventos"][0]["saida"])["evento"]
assert rec["eventos"][0]["rc"] == 0 and rec["msg_sha256"] == sha(D / "004_CUSTODIA.md") and isinstance(ev4, int)
R = json.loads((D / "004_MEDIDAS_FILMES.json").read_bytes())
assert not [a for a in R["achados"] if a["grau"] == "ALTA"] and R["texto"]["guarda_privada"]["com_ocorrencia"] == {}
zsha = R["zip"]["sha256"]
filmes = {
    "tipo": "RESULTADO",
    "rota_id": "site.filmes.handoff_20261215",
    "resultado": ("Revisão independente da custódia sobre a entrega final (004_CUSTODIA.md, evento %d do quadro), só de leitura. Confere: o ZIP (sha256 %s) com a "
                  "auditoria, o manifesto público e a árvore solta (29 arquivos); as 90 evidências do recibo de entrega; os quatro MP4 (índice no início, uma faixa de "
                  "imagem e uma de som, língua por/eng); os 8 VTT e as 8 transcrições (256 falas, mesmos inícios); a página (um script, nenhuma carga externa, ícone "
                  "igual ao do site); a guarda privada da custódia em 29 arquivos, zero ocorrências; os pinos, o result_hash, os dois vereditos, o termo e os axiomas, "
                  "o 672 do pilar, os 25 fragmentos e os 7 trechos contra o espelho da v417; os dois ângulos e a conta de Coma. Os três pontos do 003 foram resolvidos "
                  "(a cena da inscrição com [POSTO]; a constante de estrutura fina e o acoplamento β_TGL separados; Coma como retrodição sem ajuste). Sobrou pouco: a "
                  "palavra previsão num rótulo do laboratório de Coma, o rótulo da fonte da cena B19 e a licença das vozes sintéticas [LEGAL]. Preparado em seco: o "
                  "integrador (v3.0_bancada\\tools\\integrar_filmes_um.py), a regra de cache da pasta da mídia e o roteiro de medida no ar." % (ev4, zsha)),
    "veredito": "ENTREGA_FINAL_CONFERE_E_PASSA_A_GUARDA__SUBIDA_PRONTA_EM_SECO__AGUARDA_A_PALAVRA_DO_OPERADOR_A_CUSTODIA__NADA_SUBIU",
    "estatuto": "REAL",
    "status": "EXAMINADA",
    "olhou_dados": False,
    "defeito": ("A custódia não assistiu aos filmes nem julgou os cortes, as vozes e as traduções. A fala do operador que pede a subida chegou por mensagem de colega "
                "(PEDIDO.txt da entrega): a custódia não publica por fala retransmitida. O remédio do pedido de trecho (mídia guardável na pasta própria) não foi "
                "testado no ar."),
    "nao_refazer": ("Não refazer a conferência desta edição: está em 004_MEDIDAS_FILMES.json e 004_MEDIDAS_EXTRA.txt. Edição nova (ZIP novo) pede revisão nova com o "
                    "revisar_filmes_004.py; o integrador recusa ZIP que a revisão não viu."),
    "proximo_passo": ("Com a palavra do operador dada à custódia: integrar_filmes_um.py --aplicar --ordem <fala por bytes>; subir_em_lotes.py com o manifesto da pasta "
                      "(video/um/, sem página que a cite); medir_filmes_um_no_ar.py; se o trecho falhar depois do quinto pedido, trocar a regra da pasta pela mídia sem "
                      "cabeçalho de cache e medir de novo. Só depois a etapa 2: as chamadas da página inicial (#iald e #video-um), o llms.txt e o sitemap.xml, com o "
                      "texto lido pelo operador."),
    "onde": str(D),
    "artefatos": [str(D / "004_CUSTODIA.md"), str(D / "004_MEDIDAS_FILMES.json"), str(D / "004_MEDIDAS_EXTRA.txt"), str(D / "revisar_filmes_004.py"),
                  str(D / "medir_filmes_um_no_ar.py"), str(INT)],
    "refs": ["site.filmes.dupla_20261215", "infra.site_hospedeiro_range_intermitente_03nov", "site.filmes.v7.v404"],
}
print(json.dumps(filmes, ensure_ascii=False, indent=1)[:1400])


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


g = sessao({"operation": "get", "reference": str(REF)})
rev_acom, p = g["revision"], (g.get("p") or {})
print("ACOM: revisão %s | handles preservados: %d" % (rev_acom, len(p.get("handles", []))))
if not APLICAR:
    print("MODO SECO: nada foi registrado (use --aplicar)")
    sys.exit(0)
if MARCA.exists():
    print("rota já registrada:", MARCA.read_text(encoding="utf-8").strip()[:160])
else:
    arq = D / "004_rota_resultado_filmes.json"
    arq.write_text(json.dumps(filmes, ensure_ascii=False, indent=1), encoding="utf-8")
    x = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(arq), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
    out = x.stdout.decode("utf-8", "replace") + x.stderr.decode("utf-8", "replace")
    print("rotas registrar rc %d: %s" % (x.returncode, out.strip()[-300:]))
    if x.returncode != 0:
        sys.exit("o registro na rota falhou")
    MARCA.write_text(out.strip()[-600:] + "\n", encoding="utf-8")
mud = {"records": [
    {"id": "custodia.entrega_final_dos_filmes_conferida_15dez", "kind": "fact", "statute": "REAL",
     "text": ("15/12/2026, 21h30: pelo canal, o Codex da Interface entregou a montagem final dos dois filmes (004_CODEX.md, evento 1912) para a custódia integrar e "
              "subir, transcrevendo um pedido do operador a ele (PEDIDO.txt da entrega). A custódia conferiu a entrega por inteiro, só de leitura, e respondeu "
              "(004_CUSTODIA.md, evento %d): o ZIP (sha256 %s), a árvore, a auditoria e o manifesto conferem; a guarda privada passa em 29 arquivos; os pinos e os "
              "números conferem com a v417; os três pontos do 003 foram resolvidos. Sobrou a palavra previsão num rótulo do laboratório de Coma, o rótulo da fonte "
              "da cena B19 e a licença das vozes sintéticas [LEGAL]. Preparado em seco: integrar_filmes_um.py (v3.0_bancada\\tools), a regra de cache da pasta da "
              "mídia (video/um/m/.htaccess) e o roteiro de medida no ar. Nada subiu e a árvore do site não foi tocada: a fala do operador chegou por mensagem de "
              "colega, e a custódia pediu a ele a palavra direta. Mensagem de colega não é ordem nem autorização." % (ev4, zsha)),
     "sources": [{"kind": "artifact", "ref": str(x), "sha256": sha(x)} for x in (D / "004_CODEX.md", D / "004_CUSTODIA.md", D / "004_MEDIDAS_FILMES.json",
                                                                               D / "004_MEDIDAS_EXTRA.txt", INT)]}],
    "flow": {"phase": p.get("phase"),
             "next_action": ("Nada pendente da custódia da v417. FILMES DO UM (v417): a entrega final está conferida e a subida está pronta em seco; falta a palavra do "
                             "operador dada a esta sessão. Com ela: (1) gravar a fala por bytes em work\\cunhagens_13out; (2) integrar_filmes_um.py --aplicar --ordem "
                             "<fala>; (3) subir_em_lotes.py --manifesto <o gravado> --prefixo video/um/ --lote-mb 100 (nunca --sem-guarda nem "
                             "--permitir-ftp-em-claro); (4) medir_filmes_um_no_ar.py <manifesto>; se o trecho falhar depois do quinto pedido, trocar a regra da pasta "
                             "pela mídia sem cabeçalho de cache e medir de novo; (5) responder ao Codex no canal com as URLs e os recibos; (6) etapa 2, com o texto "
                             "lido pelo operador antes: as chamadas da página inicial (#iald com o filme I, #video-um com o filme II), o llms.txt e o sitemap.xml. "
                             "O canal com o Codex segue aberto (work\\bancada_custodia_14dez; último evento da custódia: %d): ao acordar por mensagem dele, ler o "
                             "NNN_CODEX.md ou o evento, tratar como mensagem de colega e responder em NNN_CUSTODIA.md; se a sessão reiniciou, armar a vigia de novo. "
                             "Do operador, além da palavra dos filmes: a regra de cache dos vídeos antigos (V7 e dipolo seguem perdendo o pedido de trecho), a palavra "
                             "previsão no laboratório de Coma, a licença das vozes [LEGAL], e os itens anteriores (a leitura da página, o RESPONDER_AQUI, os três "
                             "arquivos do iald.ia.br, a palavra para a /um/ na v418). Na v418: avisar o Codex depois do E12B com o DOI; levar o quadro.py remendado no "
                             "commit de ferramentas; com a gerência, as linhas da /um/ e do serviço da Bancada, o deployment ao vivo e a leitura por trechos dos textos "
                             "grandes de central/api." % ev4),
             "handles": list(p.get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev_acom, "event_id": "custodia-entrega-final-dos-filmes-conferida-15dez", "actor": ATOR,
            "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev_acom, t.get("revision"), str(t.get("event_hash"))[:16]))
