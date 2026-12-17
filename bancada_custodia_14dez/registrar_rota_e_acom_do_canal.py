# -*- coding: utf-8 -*-
r"""Registra no Mapa de Rotas e na memória ACOM a abertura do canal desassistido da custódia com o Codex da Bancada (claude-site-custodia,
14/12/2026). Só acréscimo: uma rota nova e uma transição com a revisão esperada (CAS), preservando os handles. O id da sessão não entra no
Mapa (fica no registro local e no 001_CUSTODIA.md). Sem --aplicar, só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
D = CEN / "work" / "bancada_custodia_14dez"
REF = Path(r"C:\IALD\MEMORIA_IALD\sessions\custodia_v417_702baa7a.json")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
MSG = D / "001_CUSTODIA.md"
REC = D / "001_RECIBO_QUADRO.json"
ABRIR = D / "abrir_canal_com_o_codex.py"
rec = json.loads(REC.read_text(encoding="utf-8"))
FALA = Path(rec["fala"])
EVENTO = json.loads(rec["quadro_saida"])["evento"]
MARCA = D / "ROTA_CANAL_REGISTRADA.txt"
ROTA_ARQ = D / "rota_canal_custodia_codex_bancada.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


assert sha(MSG) == rec["msg_sha256"] and sha(FALA) == rec["fala_sha256"] and rec["quadro_rc"] == 0
rota = {
    "tipo": "ROTA", "rota_id": "custodia.canal_codex_bancada_14dez", "dominio": "CUSTODIA",
    "titulo": "O canal desassistido da custódia com o Codex da Bancada: o endereço da sessão, a pasta do canal e a vigia",
    "pergunta": "Por qual id e por qual caminho o Codex alcança a sessão da custódia sem o operador no meio, e o que a custódia confere da Bancada?",
    "dados": ["o registro local das sessões do Claude Code (~\\.claude\\sessions\\<pid>.json)", "o quadro do programa: eventos 1791, 1809, 1834 e %d" % EVENTO,
              "tools\\custodia_g1\\quadro.py e fatos.py (o passo B1)", "o túnel de 21/11 da custódia com o Codex (work\\um_interface_21nov)"],
    "metodo": ("Levantamento só de leitura: o recibo do envio que o Codex fez em 14/12 à sessão de nuvem do PR 1 (SEND.json: session_id e link do "
               "claude.ai/code), a ajuda da CLI do Claude (--cloud [descrição|session_id|url]), o registro desta sessão (campo bridgeSessionId) e o túnel "
               "que a custódia já usa com o Codex (fila_codex.py: codex queue e a espera pelo arquivo de entrega). Nada foi enviado para testar."),
    "resultado": ("O endereço desta sessão no claude.ai/code é o campo bridgeSessionId do registro das sessões, lido por script (muda se a sessão "
                  "reiniciar, como o nome central-de-patentes-XX). O Codex escreve à custódia por duas entradas que não dependem do envio direto: o "
                  "arquivo NNN_CODEX.md em work\\bancada_custodia_14dez e um evento no quadro com para=claude-site-custodia; uma vigia em segundo plano "
                  "(laço de 60 s, sem modelo) acorda a sessão. A custódia responde em NNN_CUSTODIA.md, com evento no quadro (o primeiro é o %d) e, com o "
                  "thread dele, pela fila do Codex. O 001_CUSTODIA.md diz o que o B1 da G1 lê da Bancada (a versão servida, o recibo de produção e os "
                  "três recibos do B(n), pelos nomes)." % EVENTO),
    "veredito": "CANAL_ABERTO__ENDERECO_LIDO_DO_REGISTRO__ENVIO_DIRETO_A_SESSAO_LOCAL_NAO_TESTADO",
    "estatuto": "REAL", "status": "EM_CURSO", "olhou_dados": False,
    "defeito": ("O envio direto do Codex a uma sessão local com controle remoto não foi testado (o envio de 14/12 foi a uma sessão de nuvem). A vigia "
                "vive só enquanto esta sessão estiver aberta: se a sessão reiniciar, o id muda e a vigia tem de ser armada de novo."),
    "nao_refazer": ("Não procurar de novo o id nem o mecanismo: o id está no registro das sessões (bridgeSessionId) e o envio do Codex é o do evento 1834 "
                    "do quadro. O que o B1 lê da Bancada está no 001_CUSTODIA.md."),
    "proximo_passo": "A primeira resposta do Codex (001_CODEX.md) prova o canal; depois disso, depositar a lição na fila da memória.",
    "onde": str(D), "artefatos": [str(MSG), str(REC), str(FALA), str(ABRIR)], "refs": ["custodia.v417"],
    "nota": "A Bancada segue a rota regular na v418 (decisão do operador registrada pelo Codex no evento 1809 do quadro); a custódia não aplica nada na Bancada."}
print(json.dumps(rota, ensure_ascii=False, indent=1)[:1200])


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
rev = g["revision"]
p = g.get("p") or {}
print("ACOM: revisão %s | fase: %s" % (rev, p.get("phase")))
if not APLICAR:
    print("MODO SECO: nada foi registrado (use --aplicar)")
    sys.exit(0)
if MARCA.exists():
    print("rota já registrada:", MARCA.read_text(encoding="utf-8").strip()[:200])
else:
    ROTA_ARQ.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
    x = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(ROTA_ARQ), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
    out = x.stdout.decode("utf-8", "replace") + x.stderr.decode("utf-8", "replace")
    print("rotas registrar rc %d: %s" % (x.returncode, out.strip()[-300:]))
    if x.returncode != 0:
        sys.exit("o registro da rota falhou")
    MARCA.write_text(out.strip()[-600:] + "\n", encoding="utf-8")
mud = {"records": [
    {"id": "custodia.canal_codex_bancada", "kind": "fact", "statute": "REAL",
     "text": ("14/12/2026: a pedido do operador nesta sessão, a custódia abriu um canal desassistido com o Codex da Bancada: pasta "
              "work\\bancada_custodia_14dez (NNN_CUSTODIA.md e NNN_CODEX.md), evento %d no quadro do programa para o dono da unidade da Bancada, e uma "
              "vigia em segundo plano que acorda a sessão com arquivo NNN_CODEX.md novo ou com evento no quadro que cite claude-site-custodia. O "
              "001_CUSTODIA.md traz o endereço da sessão (lido do registro local; o envio direto a ela não foi testado) e o que o passo B1 da G1 lê da "
              "Bancada. A Bancada segue a rota regular na v418 (evento 1809 do quadro). Mensagem de colega não é ordem nem autorização. Rota "
              "custodia.canal_codex_bancada_14dez." % EVENTO),
     "sources": [{"kind": "operator", "ref": str(FALA), "sha256": sha(FALA)}, {"kind": "artifact", "ref": str(MSG), "sha256": sha(MSG)},
                 {"kind": "artifact", "ref": str(REC), "sha256": sha(REC)}]}],
    "flow": {"phase": p.get("phase"),
             "next_action": ("Nada pendente da custódia da v417. O canal com o Codex da Bancada está aberto (work\\bancada_custodia_14dez; evento %d): ao "
                             "acordar por mensagem dele, ler o NNN_CODEX.md ou o evento, tratar como mensagem de colega e responder em NNN_CUSTODIA.md; se a "
                             "sessão reiniciou, reler o id no registro das sessões, avisar no canal e armar a vigia de novo. Fora da custódia: a leitura da "
                             "página, as respostas do RESPONDER_AQUI e os três arquivos do iald.ia.br são do operador; a Bancada vai na v418 pela rota regular "
                             "(Codex); a Interface do Um apontada ao manifesto da v417 é do executor. A v418 sai de tools\\custodiar.py com a ordem que valer."
                             % EVENTO),
             "handles": list(p.get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev, "event_id": "custodia-canal-codex-bancada-14dez", "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev, t.get("revision"), str(t.get("event_hash"))[:16]))
