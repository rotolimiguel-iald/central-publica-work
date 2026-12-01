# -*- coding: utf-8 -*-
"""A edicao web com o campo P = nP no ar: recibo, rota no Mapa, transicao ACOM e deposito na fila (memoria.py). claude-site-custodia, 22/11/2026."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
T = W / "TUNEL"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
FILA = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila")
SCR = Path(r"C:\Users\rotol\AppData\Local\Temp\claude\b4ca26c934d2167f\f50b1d05-8292-4283-87ca-6534734053b5\scratchpad")
DIST = Path(r"C:\IALD\um_interface\dist-web")
VERB = W / "OPERADOR_22nov_publicar_agora_o_campo_p_np_e_o_seletor_verbatim.txt"
RUN = CEN / "work" / "custodia_G1" / "runs" / "v413_20261122_070019" / "RELATORIO.json"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

TESTE = W / "navegador_um_teste_da_custodia_22nov.mjs"
TESTE.write_bytes((SCR / "navegador_um.mjs").read_bytes())
REC = W / "RECIBO_PNP_NO_AR_22nov.json"
REC.write_text(json.dumps({
    "esquema": "iald.um.publicacao_web/1", "quando": datetime.now().astimezone().isoformat(timespec="seconds"),
    "url": "https://teoriadagravitacaoluminodinamica.com/um/", "commit_interface": "182fbc46adfa76c422d0518533b10f861136fb8d",
    "ordem_do_operador_sha256": sha(VERB), "run_g1": str(RUN), "run_g1_sha256": sha(RUN),
    "arquivos": {p.relative_to(DIST).as_posix(): sha(p) for p in sorted(DIST.rglob("*")) if p.is_file()},
    "medido_no_ar": {"iguais_byte_a_byte": "22 de 22", "navegador": "94 passaram, 0 falharam", "conferencia": "14 verificados de 16 linhas"},
    "teste": str(TESTE), "teste_sha256": sha(TESTE)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

RES = ("22/11/2026: por decisao do operador («Publicar agora»), a edicao web da Interface do Um com o campo P = nP (PT e EN) e o seletor automatico "
       "esta no ar em https://teoriadagravitacaoluminodinamica.com/um/ (interface 182fbc4; E16 a E19; 22 de 22 arquivos iguais byte a byte no ar; "
       "94 checagens de navegador da custodia, 0 falhas, com Zenodo e GitHub reais). Antes de subir foram consertados: o termo do marcador 28 num "
       "comentario (retirado; isencao nao ampliada), a ressalva de P = nP no HTML sem JavaScript, os seis blocos («Relido pelo selo»), o veredito velho "
       "depois de editar a formula (gerencia, fd18ec8) e a frase de CONFIRMED (juizo de quem observa de fora).")
ERR = ("ERRATA em nome proprio da custodia: (1) em 21/11 a edicao web e o instalador 0.4.0 foram publicados sem a guarda privada, e a excecao que a "
       "custodia abriu na L10 deixava um/ sem essa guarda; varridos em 22/11 (web limpa; nos textos proprios do instalador, dois falsos positivos, "
       "binarios e bibliotecas de terceiros nao varridos); a guarda agora roda no E17 e no E18. (2) a revisao da 005 foi dada por aprovada sem ler "
       "todos os arquivos. (3) as notas do release 0.4.0, escritas pela custodia, dizem que numa maquina compativel o programa roda o um.py inteiro: "
       "nao esta demonstrado, e em 22/11 a sonda recusa ate a maquina de referencia; a correcao espera a palavra do operador.")
PEND = ("Pendente: ordem 008 (ponte do modo completo) com o Codex; depois dela a rodada B da gerencia, sem recompilar durante a rodada; depois o "
        "enunciado arabe aprovado (009), com a publicacao a perguntar; as notas do release; a guarda sobre o conteudo do pacote antes do proximo "
        "instalador (src/pnp/pnp-teste.mjs casa uma vez no marcador 28).")
HOW = ("How to apply: antes de publicar qualquer edicao da interface, ler todo arquivo novo, rodar a guarda privada e o portao de texto, testar "
       "sem JavaScript e no navegador (work\\um_interface_21nov\\navegador_um_teste_da_custodia_22nov.mjs), e repetir no ar.")
FONTES = [VERB, REC, RUN, T / "006_CODEX.md", T / "007_CODEX.md", TESTE, CEN / "tools" / "custodia_g1" / "site.py"]

rota = {"tipo": "ROTA", "rota_id": "interface_um.pnp_no_ar_22nov", "dominio": "INFRAESTRUTURA",
        "titulo": "o campo P = nP e o seletor automatico no ar em /um/, com as erratas da custodia de 21/11",
        "pergunta": "a edicao 005 pode ir ao publico sem termo privado, sem afirmacao nua e sem estado falso na tela?",
        "dados": ["interface 828137f..182fbc4", "o handoff selado da v413", "o kernel v413", "o site no ar"],
        "metodo": "guarda privada, portao de texto, leitura integral, verbatim contra o handoff, 28 termos contra o kernel, Chrome com controle negativo, byte a byte no ar",
        "resultado": RES, "veredito": "PNP_NO_AR__22_DE_22__NAVEGADOR_94_DE_94", "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
        "defeito": ERR + " " + PEND, "nao_refazer": HOW, "proximo_passo": "revisar a 008; avisar a gerencia para a rodada B",
        "onde": str(T), "artefatos": [str(p) for p in FONTES], "refs": ["interface_um.web_no_ar_21nov", "interface_um.release_0_4_0_v413_21nov"],
        "nota": "validade no kernel nao e creditacao; o gate nao se move"}
jf = W / "rota_pnp_no_ar_22nov.json"
jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
print("rota rc", r.returncode, r.stdout.decode("utf-8", "replace")[:220].replace("\n", " "))


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    if r.returncode != 0:
        sys.exit("session_memory falhou: %s" % r.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(r.stdout.decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
handles = []
for h in g["p"].get("handles", []):
    if h["id"] == "codex-interface-ordem-006":
        h = dict(h, status="completed", no_repeat=True, resultado="C1-C3 aplicados (a651678, f3c6462, 828137f) e publicados com a 007")
    handles.append(h)
handles.append({"id": "codex-interface-ordem-008", "status": "queued", "ordem": str(T / "008_CUSTODIA.md"), "entrega_esperada": str(T / "008_CODEX.md")})
mud = {"records": [
    {"id": "interface_um.pnp_no_ar", "kind": "fact", "statute": "REAL", "text": RES + " " + ERR,
     "sources": [{"kind": "operator", "ref": str(VERB), "sha256": sha(VERB)}] + [{"kind": "artifact", "ref": str(p), "sha256": sha(p)} for p in (REC, RUN)]},
    {"id": "interface_um.pendencias_22nov", "kind": "pending", "statute": "OPEN", "text": PEND, "sources": [{"kind": "artifact", "ref": str(REC), "sha256": sha(REC)}]}],
    "flow": {"phase": "Interface do Um: P = nP e seletor no ar; ordem 008 com o Codex",
             "next_action": "Revisar 008 e passar o HEAD a gerencia (rodada B); depois a 009 (arabe); perguntas ao operador: notas do release e publicar o arabe.",
             "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-pnp-no-ar-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM revisao %s -> %s" % (g["revision"], t.get("revision")))

txt = W / "texto_deposito_pnp_no_ar_22nov.md"
txt.write_text("## 22/11/2026 — o campo P = nP e o seletor no ar em /um/\n\n%s\n\n%s\n\n%s\n\n%s\n" % (RES, ERR, PEND, HOW), encoding="utf-8")
cmd = [PY, "-X", "utf8", str(FILA / "memoria.py"), "depositar", "--quem", "claude-site", "--tipo", "project", "--estatuto", "REAL",
       "--alvo", "a-interface-do-um-21nov.md", "--texto-arquivo", str(txt), "--slug", "interface_do_um_pnp_no_ar"]
for f in FONTES:
    cmd += ["--fonte", str(f)]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print("deposito rc", r.returncode, (r.stdout + r.stderr).strip()[-260:])
