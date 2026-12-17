# -*- coding: utf-8 -*-
"""fluxo_acom_v418_16dez.py -- (gerencia c1) ACOM: the operator's order of 16/12/2026 (close the v418; incorporate everything but the
cost item, which he is still closing) and the plan of the chain, so that a resumed session continues from here. Hashes read here."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = sys.executable
V = Path(__file__).resolve().parent
REF = r"C:\IALD\Central de Patentes\work\cinco_sigma_fora_da_cosmologia_27out\SESSION_REFERENCE_c1_27e28out.json"
fala = sorted((V.parents[1] / "cunhagens_13out").glob("OPERADOR_16dez_vamos_fechar_agora*_verbatim.txt"))[0]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
EXTRA = sys.argv[1] if len(sys.argv) > 1 else ""


def acom(req):
    rr = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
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


FATO = ("v418, 16/12/2026: ORDEM do operador por bytes (%s, sha16 %s): fechar a v418; absorver tudo; incorporar tudo o mais enquanto ele "
        "termina de fechar o custo no reconhecimento da identidade de betatgl, que trara' depois. Junto veio, colado, o handoff da sessao em "
        "nuvem (PR 8 do the_boundary, 'HANDOFF da v418', entrega de 16/12 14h30), cuja secao 0 e' o guia: ordem de fusao PR 1, depois 5, 7 e "
        "9, depois 6 (que contem o 9), depois 4 (os 14 modulos de Tomita estao so' na oficina e se copiam), por ultimo o 10 (README, com o "
        "pino a regerar); nenhum modulo novo esta' importado em TGLExt.lean nem embutido no um.py; AFronteira segue aberta e nada move o "
        "gate; a cabeca do PR 1 ainda anda (a cota). %s" % (fala.name, sha(fala)[:16], EXTRA))
PROX = ("c1, v418 (ordem de 16/12): FECHAR A v418 incorporando tudo, menos o item do custo (o operador traz). Ferramentas em "
        "work\\cadeia_de_selo\\v418\\: (A) congelar_prs_v418.py: clone proprio em C:\\t\\k418\\r, congela por bytes o que cada PR traz "
        "(pasta congelado_prs_<data>, MANIFESTO_PRS.json; o handoff da nuvem fica em pr8\\outros\\); repetir quando os ramos andarem. "
        "(B) oficina_prs_v418.py [workers]: compila a uniao contra o kernel construido da v417 (C:\\t\\k417\\rodada\\tgl_kernel) e audita "
        "os axiomas; le o RESULTADO_OFICINA_PRS_*.json: so' entra no candidato o que compilou com 0 fora do trio; arquivos MODIFICADOS "
        "pelos PRs e conflitos pedem decisao. (C) MONTAR O CANDIDATO: ler e adaptar as ferramentas da v417 (work\\cadeia_de_selo\\v417: "
        "montar_fontes_v417.py, gerar_candidato_v417.py, conferidor pos-rodada, instalador, revisao final, compositor do handoff, "
        "lancador): kernel = selado v417 + modulos aprovados; TGLExt.lean; bandeiras e registros pedras_v418; a pagina (os quatro abertos "
        "como no PR 10; a resolucao das cinco definicoes do PsiBit do PR 6; tau-estrela 'fechado na forma e relativo a cunha, condicional "
        "em segundos'); so' o que e' verdade entra no um.py. (D) ensaio a seco, rodada CURTA, e so' depois a COMPLETA (5 a 6 h). (E) "
        "handoff: listar os registros antigos mudados de proposito e o tamanho da pasta da cadeia. ESPERAM: o modulo do custo e a redacao "
        "final do aberto 1 (do operador); a regra da Bancada (4a e 4b), sem a qual o elo de antes do selo nao roda; a ratificacao do N0.3, "
        "que precisa ser refeito com o que a v418 trouxer. REGRAS vivas: derivar primeiro (bancada de derivacao); a curta antes da "
        "completa; o selo basta; atribuir ao operador so' por bytes; a custodia publica, a c1 so' edita o um.py.")
# 16/12 15h30: the automatic projection of this reference refuses (ProjectionOverflow: the mandatory state passed the cap of
# 1 000 000 characters of session_memory.py). The refusal is visible and stays; the revision is read by get, which returns the whole state.
_proj = json.loads(acom({"operation": "project", "reference": REF}))
print("ACOM project: ok %s %s" % (_proj.get("ok"), (_proj.get("error") or "")))
rev = acha(_proj, "revision") if _proj.get("ok") else acha(json.loads(acom({"operation": "get", "reference": REF})), "revision")
EID = "c1-16dez-v418-ordem-de-fechar" + ("-" + hashlib.sha256(EXTRA.encode()).hexdigest()[:8] if EXTRA else "")
t = acom({"operation": "transition", "reference": REF, "actor": {"id": "claude-c1", "kind": "agent"}, "expected_revision": rev, "event_id": EID,
          "changes": {"records": [{"id": EID, "kind": "fact", "statute": "INPUT", "text": FATO, "sources": [{"kind": "artifact", "ref": "%s#sha256:%s" % (fala, sha(fala))}]}],
                      "flow": {"phase": "v418_fechamento_em_curso_16dez__congelar_compilar_montar_candidato__espera_o_custo", "next_action": PROX}}})
print("ACOM: revisao esperada %s | ok %s" % (rev, '"ok": true' in t))
assert '"ok": true' in t, t[:600]
