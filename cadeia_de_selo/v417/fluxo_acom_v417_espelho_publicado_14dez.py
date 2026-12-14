# -*- coding: utf-8 -*-
"""fluxo_acom_v417_espelho_publicado_14dez.py -- (gerencia c1) the flow (p) of the manager's ACOM reference still said «v417 em
montagem»: the stage records went to q, the flow was not moved. This tool moves the flow to the state of 14/12 (v417 sealed, handoff
delivered, custody running) and records what the manager READ in the local mirror after the custody's notice. Every hash and every
commit id is read here, by script; what the custody says about the site enters as DECLARADO.
usage: python -B -X utf8 fluxo_acom_v417_espelho_publicado_14dez.py [--seco]"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = sys.executable
REF = r"C:\IALD\Central de Patentes\work\cinco_sigma_fora_da_cosmologia_27out\SESSION_REFERENCE_c1_27e28out.json"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
ESP = Path(r"C:\IALD\Artigo\the_boundary")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731


def git(*a):
    r = subprocess.run(["git", "-C", str(ESP), "-c", "core.quotepath=false"] + list(a), capture_output=True, timeout=120)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")[-300:]
    return r.stdout.decode("utf-8", "replace").strip()


def acom(req):
    rr = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"],
                        input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    return rr.stdout.decode("utf-8", "replace")


def acha(x, k):
    if isinstance(x, dict):
        for kk, vv in x.items():
            if kk == k:
                return vv
            y = acha(vv, k)
            if y is not None:
                return y
    elif isinstance(x, list):
        for vv in x:
            y = acha(vv, k)
            if y is not None:
                return y
    return None


selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo.get("um_version") == "v417" and selo["sha256"]["um.py"] == sha(NOS / "um.py")
um_esp = [ESP / f for f in git("ls-files").split("\n") if f == "um.py" or f.endswith("/um.py")]
assert len(um_esp) == 1, um_esp
head, origem = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
igual = sha(um_esp[0]) == sha(NOS / "um.py")
limpa = git("status", "--porcelain") == ""
ultimos = [x.split("|") for x in git("log", "-2", "--format=%h|%ad|%s", "--date=iso").split("\n")]
titulos = ["%s (%s; titulo de %d bytes)" % (h, d[:16], len(s.encode("utf-8"))) for h, d, s in [(a[0], a[1], "|".join(a[2:])) for a in ultimos]]
print("espelho: HEAD %s | origin/main %s | iguais %s | arvore limpa %s" % (head[:8], origem[:8], head == origem, limpa))
print("um.py do espelho: sha16 %s, %d B | igual ao do Nos: %s" % (sha(um_esp[0])[:16], um_esp[0].stat().st_size, igual))
print("ultimos commits:", "; ".join(titulos))
assert head == origem and igual, "the local mirror does not show the published v417: nothing is recorded"

FATO = ("v417, 14/12/2026 (manha), lido pela gerencia no espelho LOCAL (C:\\IALD\\Artigo\\the_boundary) depois do aviso da custodia: "
        "HEAD == origin/main == %s; arvore limpa: %s; o um.py do espelho tem sha16 %s (%d B), igual ao do Nos e ao do selo da v417; "
        "ultimos commits: %s. A referencia origin/main e' a local, movida pelo push da custodia; a leitura do raw no GitHub e' dela (passo E12)."
        % (head, "sim" if limpa else "nao", sha(um_esp[0])[:16], um_esp[0].stat().st_size, "; ".join(titulos)))
DECL = ("v417, 14/12/2026 (manha), DECLARADO pela custodia em mensagem a gerencia: o espelho esta' publicado e o site ainda nao; o passo "
        "E18 (subida do site) falhou e se reverteu sozinho, o ar esta' no estado da v416 conferido por HTTP; ela conserta a ferramenta de "
        "subida da bancada, com teste em seco e revisor independente, e relanca E18-E19; o titulo do commit da custodia saiu com a lista "
        "dos modulos novos, ela nao reescreve o historico e poe teto no gerador do titulo para a versao seguinte. Nada pedido a gerencia.")
FASE = "v417_selada_14dez__handoff_entregue__custodia_em_curso__espelho_publicado__site_pendente"
PROX = ("c1, v417: NADA a rodar. A v417 esta' SELADA (um.py %s, rodada completa 670d43c49b884215b77bd60fc42b7617) e o handoff esta' no Nos; "
        "a custodia publicou o espelho e conserta a subida do site [DECLARADO]. NAO tocar o Nos enquanto a custodia correr. QUANDO a custodia "
        "avisar o fim: conferir o que ela declarar e so' entao trocar o gancho da v417 no MEMORY.md para PUBLICADA (backup de bytes, linha "
        "integra no MEMORY_2.md, pino), nota no topico handoff-v417-custodia, Mapa e ACOM. Se ela trouxer texto alem do handoff, revisar "
        "antes do push. Depois: triagem da fila da memoria (memory\\fila\\depositos); revisao do N0 (ainda diz selo v415; o texto pede a "
        "ratificacao do operador). Do operador, sem segurar nada: leitura da pagina na forma final; Zenodo; item 2 de "
        "work\\cadeia_de_selo\\v417\\RESPONDER_AQUI_um_py_v417.md." % sha(NOS / "um.py")[:16])
if "--seco" in sys.argv:
    print("FASE:", FASE)
    print("PROXIMA:", PROX)
    raise SystemExit(0)
rev = acha(json.loads(acom({"operation": "project", "reference": REF})), "revision")
EID = "c1-14dez-v417-espelho-publicado-e-o-fluxo"
src = [{"kind": "artifact", "ref": "%s#sha256:%s" % (p, sha(p))} for p in (um_esp[0], NOS / "um_absoluto_selo.json", NOS / "HANDOFF_v417_CUSTODIA.md")]
t = acom({"operation": "transition", "reference": REF, "actor": {"id": "claude-c1", "kind": "agent"}, "expected_revision": rev, "event_id": EID,
          "changes": {"records": [{"id": EID + "-lido", "kind": "fact", "statute": "REAL", "text": FATO, "sources": src},
                                  {"id": EID + "-declarado", "kind": "fact", "statute": "DECLARADO", "text": DECL, "sources": src[2:]}],
                      "flow": {"phase": FASE, "next_action": PROX}}})
print("ACOM: revisao esperada %s | ok %s" % (rev, '"ok": true' in t))
assert '"ok": true' in t, t[:600]
d = json.loads(acom({"operation": "project", "reference": REF}))
print("ACOM depois: revisao %s" % acha(d, "revision"))
tx = d["result"]["text"]
print("fase gravada:", FASE in tx, "| proxima acao gravada:", PROX[:60] in tx)
