# -*- coding: utf-8 -*-
"""A Interface do Um no ar (/um/): rota no Mapa, transição ACOM e depósito na fila (pelo memoria.py). claude-site-custodia, 21/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
T = W / "TUNEL"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
FILA = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila")
G1 = CEN / "tools" / "custodia_g1"
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
art = lambda p: {"kind": "artifact", "ref": str(p), "sha256": sha(p)}
FONTES = [T / "002_CODEX.md", T / "003_CODEX.md", G1 / "manifesto_conferencia.py", G1 / "site.py", G1 / "espelho.py",
          Path(r"C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v413.json")]
RES = ("A Interface do Um está no ar em https://teoriadagravitacaoluminodinamica.com/um/ (subida verificada E16–E19; leitor de IA R1). Conferida "
       "pela custódia como um visitante: o manifesto do próprio /um/, o registro Zenodo 24417552, o selo, o núcleo e os 12 artefatos pelo GitHub raw "
       "— 14 verificados; o motor (só se pedido) e a segunda testemunha (fora do mapa do selo) como devem. Ordens 002 (web) e 003 (recibo Ed25519, "
       "portão da IALD nativa só em 127.0.0.1, instalador único 0.4.0 de 292 MB que atualiza por cima, gancho de assinatura) aprovadas pela revisão "
       "independente da custódia (testes do recibo e do portão refeitos; hashes; endereço de escuta). Na esteira: E12B (o manifesto a cada versão), a "
       "segunda testemunha copiada na E03, e a L10 do site estendida só aos arquivos de um/ idênticos à edição web ou ao manifesto oficial.")
PEND = ("Do operador: publicar o instalador 0.4.0 já (sem assinatura) ou esperar o certificado; abrir ou não a IALD nativa à internet pelo portão "
        "desenhado pelo Codex (o recibo de conferência é autodeclaração); o fornecedor do certificado OV (Certum ou SSL.com). Da gerência: a execução "
        "por etapa no um.py (rota um_py.execucao_por_etapa_v414). Nota: a edição web depende do registro Zenodo, então nas próximas versões ela se "
        "publica no rito do Zenodo, depois do depósito.")

rota = {"tipo": "ROTA", "rota_id": "interface_um.web_no_ar_21nov", "dominio": "INFRAESTRUTURA",
        "titulo": "a Interface do Um no ar em /um/ (conferência de hashes e Bancada no navegador), com o recibo e o instalador 0.4.0 prontos",
        "pergunta": "qualquer pessoa consegue, pela internet, conferir a v413 e abrir a Bancada, sem servidor nosso?",
        "dados": ["o site da TGL /um/", "o registro Zenodo 24417552", "o GitHub raw do the_boundary"],
        "metodo": "ordens 002 e 003 ao Codex; revisão independente; implantação em /um/ pela esteira; conferência de ponta a ponta contra o site no ar",
        "resultado": RES, "veredito": "INTERFACE_WEB_NO_AR__CONFERENCIA_v413_14_VERIFICADOS", "estatuto": "REAL", "status": "EXAMINADA",
        "olhou_dados": False, "defeito": PEND, "nao_refazer": "a edição web se gera do manifesto oficial (npm run build:web -- <manifesto>); não fixar pinos à mão",
        "proximo_passo": "as decisões do operador (instalador, nativa, certificado)", "onde": str(T),
        "artefatos": [str(p) for p in FONTES], "refs": ["interface_um.fase_a_e_nuvem_de_hashes_21nov"], "nota": "um depósito público de software não é creditação; o gate não se move"}
jf = W / "rota_web_no_ar_v413.json"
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
mud = {"records": [{"id": "interface_um.web_no_ar", "kind": "fact", "statute": "REAL", "text": RES + " Pendente: " + PEND,
                    "sources": [art(p) for p in FONTES]}],
       "flow": {"phase": "Interface do Um: web no ar em /um/; recibo e instalador 0.4.0 prontos; decisões do operador abertas",
                "next_action": "Aguardar as decisões do operador (publicar o instalador; a nativa na internet; o certificado) e a v414 da gerência.",
                "handles": list(g["p"].get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-web-no-ar-21nov",
            "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s" % (g["revision"], t.get("revision")))

txt = W / "texto_deposito_interface_web_no_ar.md"
txt.write_text("## 21/11/2026 — a Interface do Um no ar em /um/\n\n" + RES + "\n\n**Pendente:** " + PEND +
               "\n\n**How to apply:** a edição web se gera do manifesto oficial (`npm run build:web -- <MANIFESTO_DE_CONFERENCIA_vNNN.json>`, em "
               "C:\\IALD\\um_interface) e se publica em /um/ no rito do Zenodo de cada versão; o canal com o Codex é a fila da conversa 01a1bc71 "
               "(work\\um_interface_21nov\\fila_codex.py NNN), com revisão independente da custódia antes de publicar.\n", encoding="utf-8")
cmd = [PY, "-X", "utf8", str(FILA / "memoria.py"), "depositar", "--quem", "claude-site", "--tipo", "project", "--estatuto", "REAL",
       "--alvo", "a-interface-do-um-21nov.md", "--texto-arquivo", str(txt), "--slug", "interface_do_um_web_no_ar"]
for f in FONTES:
    cmd += ["--fonte", str(f)]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print("depósito rc", r.returncode, (r.stdout + r.stderr).strip()[-220:])
