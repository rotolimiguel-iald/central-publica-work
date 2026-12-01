# -*- coding: utf-8 -*-
"""ERRATA ao lado da rota seq 2250 e transicao ACOM: a frase da creditacao nao saiu inteira na subida de 22/11. claude-site-custodia."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
NOTAS = W / "TUNEL" / "009_ITENS_rascunho_nao_enfileirar.md"
TXT = ("ERRATA em nome proprio da custodia ao registro da publicacao de 22/11: onde diz que a frase da creditacao foi consertada, leia-se consertada "
       "em um dos lugares. Restam no ar duas ocorrencias que atribuem a creditacao a natureza em vez de a quem observa de fora: web/index.html l.49 "
       "(HTML cru de /um/, lido sem script) e src/sealed-art.js l.63 (arquivo publicado; arte nao desenhada na web). A primeira foi achada pela "
       "gerencia; a segunda, pela varredura da custodia. O teste de navegador so olhava sem script a pagina do P = nP, nao o index.")
rota = {"tipo": "ERRATA", "rota_id": "interface_um.pnp_no_ar_22nov", "corrige": 2250, "dominio": "INFRAESTRUTURA",
        "titulo": "errata: a frase da creditacao nao saiu inteira na subida de 22/11", "pergunta": "a correcao da creditacao cobriu toda a edicao publicada?",
        "dados": ["/um/ no ar", "a arvore da interface"], "metodo": "HTML cru contra o DOM depois do script; varredura da arvore inteira e do site",
        "resultado": TXT, "veredito": "CORRECAO_INCOMPLETA__DUAS_OCORRENCIAS_NO_AR", "estatuto": "REAL", "status": "EXAMINADA_COM_DEFEITO",
        "olhou_dados": False, "defeito": "duas ocorrencias no ar ate a subida da correcao",
        "nao_refazer": "a varredura e a forma de cada conserto estao no rascunho da 009",
        "proximo_passo": "ordem 009 sem colidir com a rodada B; a subida pela palavra do operador", "onde": str(NOTAS), "artefatos": [str(NOTAS)], "refs": []}
jf = W / "rota_errata_creditacao_22nov.json"
jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
print("errata rc", r.returncode, r.stdout.decode("utf-8", "replace")[:260].replace("\n", " "))


def sessao(req):
    p = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    if p.returncode != 0:
        sys.exit("session_memory falhou: %s" % p.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(p.stdout.decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
mud = {"records": [{"id": "interface_um.pnp_no_ar.errata_creditacao", "kind": "fact", "statute": "REAL", "text": TXT,
                    "sources": [{"kind": "artifact", "ref": str(NOTAS), "sha256": hashlib.sha256(NOTAS.read_bytes()).hexdigest()}]}],
       "flow": {"phase": "Interface do Um: P = nP no ar; ordem 008 com o Codex; correcao da creditacao pendente",
                "next_action": ("Revisar 008 e passar o HEAD a gerencia (rodada B); a 009 pelo rascunho do TUNEL; perguntas ao operador: notas do "
                                "release, publicar o arabe, subir a correcao da creditacao."),
                "handles": list(g["p"].get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-errata-creditacao-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM revisao %s -> %s" % (g["revision"], t.get("revision")))
