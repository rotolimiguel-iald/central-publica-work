# -*- coding: utf-8 -*-
"""abrir_preparacao_v418.py -- (gerencia c1) opens the preparation of the v418 in the house's records: the memory topic (new file), the
index line of the mission (old line VERBATIM to MEMORY_2.md first; backup of bytes, temporary, check, replace; `memoria.py pinar`), the
route in the Mapa de Rotas and the ACOM flow. Every number and hash is read here from the files of this folder."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = sys.executable
V = Path(__file__).resolve().parent
CEN = V.parents[2]
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
REF = r"C:\IALD\Central de Patentes\work\cinco_sigma_fora_da_cosmologia_27out\SESSION_REFERENCE_c1_27e28out.json"
STAMP = time.strftime("%Y%m%d_%H%M%S")
ENV = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
sha = lambda b: hashlib.sha256(b).hexdigest()   # noqa: E731
s16 = lambda p: sha(Path(p).read_bytes())[:16]  # noqa: E731


def gravar(p, novo, antes):
    assert p.read_bytes() == antes
    bak = p.with_name(p.name + ".bak_" + STAMP + "_c1")
    bak.write_bytes(antes)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(novo)
    assert tmp.read_bytes() == novo and bak.read_bytes() == antes
    tmp.replace(p)
    return bak.name


cong = sorted(p for p in V.glob("congelado_*") if (p / "MANIFESTO_CONGELADO.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_CONGELADO.json").read_text(encoding="utf-8"))
ofi_p = sorted(cong.glob("RESULTADO_OFICINA_*.json"))[-1]
ofi = json.loads(ofi_p.read_text(encoding="utf-8"))
assert ofi["veredito"] == "CANDIDATOS_COMPILAM_CONTRA_O_KERNEL_DA_V417__AXIOMAS_NO_TRIO", ofi["veredito"]
fala = sorted((CEN / "work" / "cunhagens_13out").glob("OPERADOR_14dez_vc_considerou_tudo*_verbatim.txt"))[0]
fala_b = fala.read_bytes()
ordem_txt = fala_b.decode("utf-8").strip().split("\n")[-1]
fbeta = sorted((CEN / "work" / "cunhagens_13out").glob("OPERADOR_14dez_o_coeficiente_constante_e_betatlg_verbatim.txt"))[0]
bres = json.loads((CEN / "work" / "bancada_de_derivacao" / "20261214_o_coeficiente_constante_e_beta" / "RESULTADO.json").read_text(encoding="utf-8"))
lean = [a for a in man["arquivos"] if a.get("no_head") and a["path"].endswith(".lean") and "/TGLExt/" in a["path"]]
aud = {m["modulo"].split(".")[-1]: m for m in ofi["auditoria"]["modulos"]}
n_decl = sum(m["declaracoes"] for m in aud.values())
assert all(m["fora_do_trio"] == 0 for m in aud.values()) and len(aud) == len(lean)
QUE = {"OJNoZeroEOZeroDeZ": "o J de toda CNF é universal e não lê o sentido; o sentido é o coeficiente constante de Z; os dois zeros",
       "ARegraDeBooleNoPsibit": "a regra de Boole lê o sentido sem testemunha; 2ⁿ folhas; o OU apaga",
       "OSeparadorDoGrafo": "o separador reparte o sentido; sem separador, o sentido do todo é o produto",
       "OVacuoNaCunhaTransformada": "o vácuo é cíclico, separante e KMS em toda cunha da família",
       "OFluxoDaCunhaEOModular": "o fluxo da cunha transformada é o fluxo de Tomita dela, sem escolha"}
linhas_mod = "\n".join("- `%s` (%d B, sha16 `%s`; %d declarações, 0 fora do trio): %s" % (
    a["path"].rsplit("/", 1)[-1][:-5], a["bytes"], a["sha256"][:16], aud[a["path"].rsplit("/", 1)[-1][:-5]]["declaracoes"],
    QUE.get(a["path"].rsplit("/", 1)[-1][:-5], "(a ler)")) for a in lean)
SLUG = "v418-preparacao-14dez"
top = MEM / (SLUG + ".md")
TXT = """---
name: %s
description: "A v418 em preparação (ordem do operador de 14/12/2026): incorporar o que o ramo do autor (PR 1 do the_boundary) fez depois da v417; primeiro instantâneo congelado e cinco candidatos compilados contra o kernel da v417"
metadata:
  type: project
---

**A ordem (14/12/2026, por bytes:** `work\\cunhagens_13out\\%s`, sha16 `%s`**):** «%s». Veio depois de ele perguntar se a c1 tinha considerado o que se faz em paralelo no PR 1; a c1 não tinha: derivara contra o kernel selado, sem ler o ramo.

**O ramo** [REAL, lido do GitHub em 14/12]: PR 1 do `the_boundary`, ramo `claude/project-thread-k8kf3f`, aberto, em rascunho; outra instância do Claude tipa nele com o operador. Depois de trazer a `main` da v417, o ramo ganhou cinco módulos Lean e uma bancada.

**O primeiro instantâneo** [REAL]: `work\\cadeia_de_selo\\v418\\%s\\`, no commit `%s`, %d arquivos guardados por bytes, com o blob de cada um igual ao do GitHub (`MANIFESTO_CONGELADO.json`, sha16 `%s`). O ramo segue vivo: congela-se de novo antes de montar o candidato.

**Os cinco candidatos** [REAL: compilam contra o kernel CONSTRUÍDO pela rodada completa da v417, numa oficina à parte, e a auditoria leu %d declarações, todas no trio; `%s`, sha16 `%s`]:
%s

**Lição da oficina:** o Lean resolve uma raiz inteira (`TGLExt`) na primeira pasta do caminho que a tem; a saída da oficina precisa conter os módulos selados (entram por ligação dura). A primeira tentativa falhou por isso, não pelos candidatos.

**Entra também como insumo da v418:** as frases de 14/12 e as bancadas delas ([[instancia-traco-expressao-luz-14dez]]; «%s», derivada contra `TetelestaiStop`: na parada, o que não é Nome pesa no máximo β, com teto exato; bancada em `work\\bancada_de_derivacao\\20261214_o_coeficiente_constante_e_beta\\`, %d fórmulas, %d falhas). A regra de trabalho é [[derivar-primeiro-bancada-de-derivacao-14dez]].

**How to apply:** só a c1 edita o `um.py`; o ramo é a bancada do autor. Antes de montar o candidato: congelar de novo no commit do dia, compilar tudo o que for novo, escolher as bandeiras com o operador onde houver leitura dele, e escrever a página só com o que é verdade. O compositor do handoff lista os registros antigos mudados de propósito e avisa do tamanho da pasta da cadeia. O elo de antes do selo da Bancada roda antes do selo, se a regra nova já estiver decidida ([[bancada-v417-recuperacao]]). A versão anterior: [[handoff-v417-custodia]].
""" % (SLUG, fala.name, sha(fala_b)[:16], ordem_txt, cong.name, man["head"][:8], sum(1 for a in man["arquivos"] if a.get("no_head")),
       s16(cong / "MANIFESTO_CONGELADO.json"), n_decl, ofi_p.name, s16(ofi_p), linhas_mod, fbeta.read_bytes().decode("utf-8").strip(),
       bres["formulas"], sum(bres["falhas"].values()))
assert not top.exists()
with top.open("xb") as g:
    g.write(TXT.encode("utf-8"))
print("topico criado: %s (%d B)" % (top.name, top.stat().st_size))

IND = MEM / "MEMORY.md"
ib = IND.read_bytes()
ls = ib.decode("utf-8").split("\n")
r = [i for i, l in enumerate(ls) if l.startswith("- [Missão: mover a última flag do um.py]")]
assert len(r) == 1
velha = ls[r[0]]
ALVO = "**v417 SELADA 14/12 (completa)** · [preparo](v417-preparacao-01dez.md)"
assert ALVO in velha
ls[r[0]] = velha.replace(ALVO, "**v417 PUBLICADA 14/12; v418 em preparo** · [preparo](%s.md)" % SLUG)
nb = "\n".join(ls).encode("utf-8")
print("MEMORY.md: %d -> %d B, %d linhas" % (len(ib), len(nb), nb.count(b"\n")))
assert len(nb) <= 24000
M2 = MEM / "MEMORY_2.md"
mb = M2.read_bytes()
bloco = ("\n## 14/12/2026 (tarde) — a linha da missão antes de a v418 abrir (íntegra, como estava)\n<!-- c1:indice:linha_da_missao_14dez -->\n\n" + velha + "\n")
print("MEMORY_2.md: backup", gravar(M2, mb + (b"" if mb.endswith(b"\n") else b"\n") + bloco.encode("utf-8"), mb))
print("MEMORY.md: backup", gravar(IND, nb, ib))
p = subprocess.run([PY, "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo", "linha da missao: v417 publicada e v418 em preparo (ordem do operador de 14/12)"],
                   capture_output=True, env=ENV, timeout=300)
assert p.returncode == 0, (p.stdout or p.stderr).decode("utf-8", "replace")[-300:]
print("pinar ok")

rota = {"tipo": "ROTA", "rota_id": "um_py.v418.incorporar_o_ramo_do_autor_pr1", "dominio": "UM_PY",
        "titulo": "v418 em preparacao (14/12/2026): incorporar o que o ramo do autor (PR 1 do the_boundary) fez depois da v417",
        "pergunta": "O que o ramo do autor tem depois do selo da v417, e isso compila contra o kernel selado, com os axiomas no trio?",
        "dados": ["PR 1 do the_boundary, ramo claude/project-thread-k8kf3f, commit %s" % man["head"][:12], "kernel construido pela rodada completa da v417 (C:\\t\\k417\\rodada\\tgl_kernel)"],
        "metodo": "leitura do PR pela API do GitHub; congelamento por bytes com o blob de cada arquivo conferido; compilacao de cada candidato por lean -o numa oficina a parte, lendo os .olean do kernel construido sem escrever nele; auditoria de axiomas de toda declaracao dos modulos candidatos",
        "resultado": "%d modulos Lean novos (%s) compilam contra o kernel da v417; %d declaracoes auditadas, 0 fora do trio; mais uma bancada (J_separador_do_grafo). Primeiro instantaneo em %s." % (len(lean), ", ".join(sorted(aud)), n_decl, cong.name),
        "veredito": ofi["veredito"], "estatuto": "REAL (medido pela gerencia); o ramo segue vivo", "status": "EM_CURSO", "olhou_dados": False,
        "defeito": "a primeira oficina falhou por defeito da ferramenta da gerencia (a raiz TGLExt resolvida na pasta de saida); corrigida por ligacao dura dos modulos selados",
        "nao_refazer": "nao recompilar o instantaneo %s: esta' medido; congelar de novo so' quando o ramo andar" % cong.name,
        "proximo_passo": "acompanhar o ramo; congelar de novo antes de montar o candidato; bandeiras e registro da v418; a pagina; ensaio, rodada curta e so' depois a completa",
        "onde": str(V), "artefatos": [str(cong / "MANIFESTO_CONGELADO.json"), str(ofi_p), str(fala), str(V / "oficina_candidatos_v418.py"), str(V / "congelar_ramo_do_autor_v418.py")],
        "refs": ["um_py.v417.a_meta_de_fechar_p_igual_np_e_o_selo_de_versao_intermediaria"]}
rj = V / "mapa_rota_v418_abertura.json"
rj.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
m = subprocess.run([PY, "-B", "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(rj), "--quem", "gerencia-c1 (claude-code, sessao 6da8f00d)"],
                   capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
mo = m.stdout.decode("utf-8", "replace")
assert m.returncode == 0 and '"ok": true' in mo, (mo[:400], m.stderr.decode("utf-8", "replace")[-300:])
print("Mapa:", [l.strip() for l in mo.splitlines() if '"seq"' in l][:1])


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


rev = acha(json.loads(acom({"operation": "project", "reference": REF})), "revision")
EID = "c1-14dez-v418-preparacao-aberta"
FATO = ("v418, 14/12/2026: PREPARACAO ABERTA por ordem do operador por bytes (%s, sha16 %s). Lido o PR 1 do the_boundary (ramo do autor): "
        "depois da v417 ha' %d modulos Lean novos (%s). Primeiro instantaneo congelado por bytes no commit %s (%s; manifesto sha16 %s). Os "
        "cinco compilam contra o kernel construido pela rodada completa da v417; %d declaracoes auditadas, 0 fora do trio (%s, sha16 %s). "
        "Tambem em 14/12: a frase do operador 'o coeficiente constante e' betatlg' (bytes sha16 %s) derivada contra TetelestaiStop (na parada, "
        "o que nao e' Nome pesa no maximo beta, com teto exato); bancada numerica %d formulas, %d falhas; derivacao independente pelo Sonnet "
        "lancada." % (fala.name, sha(fala_b)[:16], len(lean), ", ".join(sorted(aud)), man["head"][:12], cong.name, s16(cong / "MANIFESTO_CONGELADO.json"),
                      n_decl, ofi_p.name, s16(ofi_p), s16(fbeta), bres["formulas"], sum(bres["falhas"].values())))
PROX = ("c1: v417 PUBLICADA; v418 EM PREPARACAO (ordem de 14/12): acompanhar o ramo do autor (PR 1 do the_boundary, ramo "
        "claude/project-thread-k8kf3f); o primeiro instantaneo (%s, commit %s) tem cinco candidatos que compilam contra o kernel da v417 com "
        "os axiomas no trio. PROXIMO: (1) trazer ao operador a derivacao independente da frase 'o coeficiente constante e' betatlg' quando "
        "chegar e registrar a leitura dele; (2) congelar de novo quando o ramo andar (work\\cadeia_de_selo\\v418\\congelar_ramo_do_autor_v418.py "
        "<base> <head>) e compilar (oficina_candidatos_v418.py); (3) bandeiras, registro pedras_v418 e a pagina; ensaio, rodada curta e so' "
        "depois a completa. REGRA de 14/12: frase do operador se DERIVA primeiro e se testa na bancada (work\\bancada_de_derivacao\\). "
        "ESPERAM A PALAVRA DELE: 4a e 4b (Bancada), 5 (N0.3, que precisa conhecer os modulos das cunhas), 2b ou 2c, e a leitura do "
        "coeficiente constante. Do operador, sem segurar nada: a pagina final da v417; dois depositos sensiveis na fila." % (cong.name, man["head"][:8]))
t = acom({"operation": "transition", "reference": REF, "actor": {"id": "claude-c1", "kind": "agent"}, "expected_revision": rev, "event_id": EID,
          "changes": {"records": [{"id": EID, "kind": "fact", "statute": "REAL", "text": FATO,
                                   "sources": [{"kind": "artifact", "ref": "%s#sha256:%s" % (q, sha(Path(q).read_bytes()))} for q in (cong / "MANIFESTO_CONGELADO.json", ofi_p, fala, fbeta)]}],
                      "flow": {"phase": "v418_em_preparacao_14dez__ramo_do_autor_congelado_e_compilado__v417_publicada", "next_action": PROX}}})
print("ACOM: revisao esperada %s | ok %s" % (rev, '"ok": true' in t))
assert '"ok": true' in t, t[:600]
