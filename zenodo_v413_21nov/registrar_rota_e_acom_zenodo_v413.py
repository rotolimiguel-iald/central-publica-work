# -*- coding: utf-8 -*-
"""A rota do depósito Zenodo da v413 no Mapa de Rotas e a transição ACOM na referência da custódia v413 (claude-site-custodia, 21/11/2026)."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "zenodo_v413_21nov"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
RUN = CEN / "work" / "custodia_G1" / "runs" / "v413_20261121_084314" / "RELATORIO.json"
VERB = W / "OPERADOR_21nov_publicado_no_zenodo_atualize_tudo_v413_verbatim.txt"
CONF = W / "CONFERENCIA_REGISTRO_ZENODO_v413.json"
COMMIT = W / "commit_espelho_zenodo_v413.txt"
ATOR = {"id": "claude-site-custodia", "kind": "agent"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


marca = W / "ROTA_ZENODO_v413_REGISTRADA.txt"
if marca.exists():
    print("rota já registrada:", marca.read_text(encoding="utf-8").strip()[:200])
else:
    rota = {"tipo": "ROTA", "rota_id": "custodia.v413.zenodo_21nov", "dominio": "INFRAESTRUTURA",
            "titulo": "o depósito Zenodo da v413 (10.5281/zenodo.24417552) registrado no espelho, no site e na memória",
            "pergunta": "o depósito que o operador fez é byte a byte a v413 selada, e todas as superfícies citam o DOI novo?",
            "dados": ["a API pública do Zenodo (registro 24417552)", "o Nós (13 arquivos selados)", "o the_boundary (as 2 portas no commit ca295d55)"],
            "metodo": ("md5 de cada um dos 15 arquivos do registro contra o disco e contra o commit; o molde da v412 adaptado só nas constantes "
                       "(CITATION.cff, LEDGER só acréscimo, E05/E08/E15/E09 pela G1); commit e push do espelho; E16 a E19 pela G1; medida no ar"),
            "resultado": ("15/15 batem por md5; espelho 33d68ee8 = origin/main (277 arquivos); site com subida verificada e R1; no ar, o DOI novo "
                          "no README raw (10), CITATION.cff (3, com o da v412 como versão anterior), index.md (2), llms-full.txt (4), llms.txt (1), "
                          "estado.txt (1), e o DOI antigo em nenhum outro lugar"),
            "veredito": "REGISTRADO__15_DE_15_POR_MD5__ESPELHO_E_SITE_COM_O_DOI_DA_v413", "estatuto": "REAL", "status": "EXAMINADA",
            "olhou_dados": False,
            "defeito": "a medida final (C19) segue esperando a release v413 do app, que é do Codex do app; não é parte do depósito",
            "nao_refazer": "o caminho está em work\\zenodo_v413_21nov (conferir, registrar a seco e --aplicar, regerar, publicar, depois a G1)",
            "proximo_passo": "a gerência promove os dois depósitos da fila (o tópico do handoff e a linha do índice)",
            "onde": str(W), "artefatos": [str(CONF), str(COMMIT), str(VERB), str(RUN), str(W / "registrar_zenodo_v413.py")],
            "refs": ["custodia.v413"], "nota": "um depósito é arquivo, não creditação; o gate não se moveu"}
    jf = W / "rota_zenodo_v413.json"
    jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
    print("rotas registrar rc %d: %s" % (r.returncode, out.strip()[-300:]))
    if r.returncode == 0:
        marca.write_text(out.strip()[-600:] + "\n", encoding="utf-8")


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s" % (req["operation"], r.returncode, out[-1500:]))
    d = json.loads(out)
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
rev = g["revision"]
handles = list(g["p"].get("handles", []))
handles.append({"id": "g1-executar-v413-20261121_084314", "status": "returned", "no_repeat": True,
                "resultado": "E16 a E19 (o site com o DOI da v413) aplicados; parou no C19, só nos itens da release v413 do app",
                "recibo": str(RUN), "recibo_sha256": sha(RUN)})
mud = {"records": [{"id": "v413.custodia.zenodo", "kind": "fact", "statute": "REAL",
                    "text": ("21/11/2026: o operador depositou a v413 no Zenodo (10.5281/zenodo.24417552) e pediu «atualize tudo». Os 15 arquivos do registro "
                             "batem por md5 (13 com o Nós, 2 portas no commit ca295d55). O espelho cita o DOI novo no commit 33d68ee8 (CITATION.cff, LEDGER "
                             "e superfícies regeradas pela G1); o site subiu de novo com subida verificada e R1; medido no ar, o DOI novo em todas as "
                             "superfícies e o antigo só como «versão anterior» no CITATION.cff. Rota custodia.v413.zenodo_21nov; dois depósitos na fila "
                             "(o tópico do handoff e a linha do índice) para a gerência promover."),
                    "sources": [{"kind": "operator", "ref": str(VERB), "sha256": sha(VERB)}, {"kind": "artifact", "ref": str(CONF), "sha256": sha(CONF)},
                                {"kind": "artifact", "ref": str(COMMIT), "sha256": sha(COMMIT)}, {"kind": "artifact", "ref": str(RUN), "sha256": sha(RUN)}]}],
       "flow": {"phase": "v413: custódia publicada e o depósito Zenodo registrado; a medida final (C19) espera a release v413 do app",
                "next_action": ("O vigia do app (vigia_app_v413.py, de 15 em 15 min até 23/11 07:00) retoma a G1 em C19, C20, C21 e C17C quando o app chegar à "
                                "v413; se ele parar com a sessão, rodar custodiar.py executar --versao v413 --publicar."),
                "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev, "event_id": "custodia-v413-zenodo-21nov", "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev, t.get("revision"), str(t.get("event_hash"))[:16]))
