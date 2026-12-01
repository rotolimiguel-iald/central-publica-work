# -*- coding: utf-8 -*-
"""O release interface-do-um-0.4.0-v413 publicado: rota no Mapa, transição ACOM e depósito na fila (memoria.py). claude-site-custodia, 21/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
FILA = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
VERB = W / "OPERADOR_21nov_decisoes_publicacao_instalador_nativa_certificado_verbatim.txt"
NOTAS = W / "RELEASE_NOTES_interface-do-um-0.4.0-v413.md"
DL = Path(r"C:\IALD\Site\tgl\v3.0\um\download.html")
FONTES = [VERB, NOTAS, DL]
RES = ("Por decisão do operador («Publicar já, sem assinatura»), a custódia publicou o release interface-do-um-0.4.0-v413 no GitHub do the_boundary "
       "(https://github.com/rotolimiguel-iald/the_boundary/releases/tag/interface-do-um-0.4.0-v413) com UM-Setup-0.4.0-v413.exe, 292.243.456 B, "
       "sha256 78299bf729a0d1b04589ba534b844a2ee9c84446f2e1bd074c767539b082f0f8 (conferido antes de subir e baixado de volta do GitHub: confere). "
       "Sem assinatura de código (o certificado: «Decido depois»). A página /um/download.html do site traz o link direto e o sha256 (subida verificada "
       "E16–E19). A IALD nativa segue fechada à internet («Ainda não»). Ordem 004 ao Codex: o build passa a receber a URL e o sha256 do release.")
rota = {"tipo": "ROTA", "rota_id": "interface_um.release_0_4_0_v413_21nov", "dominio": "INFRAESTRUTURA",
        "titulo": "o instalador da Interface do Um 0.4.0 publicado no GitHub Releases e ligado à página de download do site",
        "pergunta": "qualquer pessoa consegue baixar o programa direto do site da TGL e conferir que é o publicado?",
        "dados": ["o release do the_boundary", "a página /um/download.html"], "metodo": "gh release create; download de volta e sha256; preenchimento da página; subida verificada",
        "resultado": RES, "veredito": "RELEASE_PUBLICADO__SHA256_CONFERE__PAGINA_DE_DOWNLOAD_NO_AR", "estatuto": "REAL", "status": "EXAMINADA",
        "olhou_dados": False, "defeito": "sem assinatura de código (aviso do SmartScreen); a nativa fechada à internet por decisão do operador",
        "nao_refazer": "o release desta edição existe; uma edição assinada sai com tag nova", "proximo_passo": "a ordem 004 (B7) e, quando o operador escolher, o certificado",
        "onde": str(W), "artefatos": [str(p) for p in FONTES], "refs": ["interface_um.web_no_ar_21nov"], "nota": "publicar software não é creditação; o gate não se move"}
jf = W / "rota_release_v413.json"
jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
print("rota rc", r.returncode)


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    if r.returncode != 0:
        sys.exit("session_memory falhou: %s" % r.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(r.stdout.decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
mud = {"records": [{"id": "interface_um.release_0_4_0", "kind": "fact", "statute": "REAL", "text": RES,
                    "sources": [{"kind": "operator", "ref": str(VERB), "sha256": sha(VERB)}, {"kind": "artifact", "ref": str(NOTAS), "sha256": sha(NOTAS)},
                                {"kind": "artifact", "ref": str(DL), "sha256": sha(DL)}]}],
       "flow": {"phase": "Interface do Um: web no ar em /um/ e instalador 0.4.0 publicado; ordem 004 (B7) com o Codex",
                "next_action": "Revisar a entrega 004; quando o operador escolher o certificado, a edição assinada; quando ele decidir, o piloto da nativa.",
                "handles": list(g["p"].get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-release-0-4-0-21nov",
            "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s" % (g["revision"], t.get("revision")))
txt = W / "texto_deposito_release_0_4_0.md"
txt.write_text("## 21/11/2026 — o instalador da Interface do Um 0.4.0 publicado\n\n" + RES + "\n", encoding="utf-8")
cmd = [PY, "-X", "utf8", str(FILA / "memoria.py"), "depositar", "--quem", "claude-site", "--tipo", "project", "--estatuto", "REAL",
       "--alvo", "a-interface-do-um-21nov.md", "--texto-arquivo", str(txt), "--slug", "interface_do_um_release_0_4_0"]
for f in FONTES:
    cmd += ["--fonte", str(f)]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print("depósito rc", r.returncode, (r.stdout + r.stderr).strip()[-120:])
