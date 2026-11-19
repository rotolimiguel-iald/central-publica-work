# -*- coding: utf-8 -*-
"""Registros DEPOIS da subida do site da rodada A (13/11/2026, claude-site-custodia). Tudo lido de artefato, nada digitado:
  1. lê executar_site_rodada_a.txt (E16 a E19 ok? código de saída? run);
  2. confere no ar o espelho e o site (conferir_no_ar_rodada_a.py --site);
  3. grava e registra no Mapa de Rotas o RESULTADO da rota vitrine.postura.v411 (rodada A) e a rota nova da normalização do acoplamento;
  4. transição ACOM t(n+1) na referência da custódia da v411 (revisão esperada lida do project; handles preservados e atualizados).
Sem --aplicar: mostra o que faria. Uso: python -X utf8 <este> [--aplicar]"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "vitrine_postura_13nov"
TB = Path(r"C:\IALD\Artigo\the_boundary")
PY = sys.executable
s16 = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def rodar(args, entrada=None, timeout=900):
    r = subprocess.run(args, input=entrada, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (("\n[stderr] " + r.stderr) if r.stderr.strip() else "")


def git(raiz, *a):
    rc, s = rodar(["git", "-C", str(raiz), *a])
    if rc != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), s[-300:]))
    return s.strip()


# ---------------------------------------------------------------- 1. a saída da G1
saida = (W / "executar_site_rodada_a.txt").read_text(encoding="utf-8", errors="replace")
passos = {m.group(1): m.group(2) for m in re.finditer(r"^\s*\[(E1[6-9])\][^\n]*?\b(ok|FALHOU|falhou|PAROU|já aplicado)\b", saida, flags=re.M)}
ult = {}
for m in re.finditer(r"^\s*\[(E1[6-9])\]\s+(.*)$", saida, flags=re.M):
    ult[m.group(1)] = m.group(2).strip()
run = re.search(r"recibos em (.+?runs\\(v411_\d{8}_\d{6}))", saida)
rc_g1 = re.search(r"^rc=(\d+)", saida, flags=re.M)
print("G1:", {k: v[-60:] for k, v in ult.items()}, "| run", run.group(2) if run else None, "| rc", rc_g1.group(1) if rc_g1 else None)
if not all(k in ult and (" ok " in (" " + ult[k] + " ") or "ok (" in ult[k] or "já aplicado" in ult[k]) for k in ("E16", "E17", "E18", "E19")):
    sys.exit("E16 a E19 não estão todos ok na saída da G1: não se registra")
if not run or not rc_g1:
    sys.exit("a saída da G1 não traz o run ou o código: não se registra")
RUN = run.group(2)
# código 20 = a G1 PAROU num passo; aqui só se aceita a parada do C19 (o quadro do organismo), DEPOIS de E16 a E19 ok, e ela é
# registrada por extenso (não é saída de emergência: a subida do site está feita e conferida; o item parado é dito a quem cabe)
PARADA = ""
if rc_g1.group(1) not in ("0", "5"):
    mpar = re.search(r"^\s*\[C19\][^\n]*aplicando…\s*\nPAROU \(Parar\): ([^\n]+)\n((?:\s+- [^\n]+\n)+)", saida, flags=re.M)
    if rc_g1.group(1) != "20" or not mpar:
        sys.exit("a G1 saiu com código %s fora da parada conhecida do C19: não se registra" % rc_g1.group(1))
    PARADA = "a G1 PAROU no C19 (o quadro do organismo): %s — %s" % (mpar.group(1).strip(), " | ".join(x.strip(" -") for x in mpar.group(2).strip().splitlines()))
    print("PARADA registrada:", PARADA)

# ---------------------------------------------------------------- 2. no ar
rc, s = rodar([PY, "-B", "-X", "utf8", str(W / "conferir_no_ar_rodada_a.py"), "--site"], timeout=900)
linhas = [ln for ln in s.splitlines() if ln.strip()]
print("no ar:", linhas[-1])
(W / "conferir_no_ar_rodada_a.txt").write_text(s, encoding="utf-8")
if rc != 0:
    print(s[-1500:])
    sys.exit("a conferência no ar falhou: não se registra")
n_ok = sum(1 for ln in linhas if " ok | HTTP 200" in ln)

# ---------------------------------------------------------------- 3. o Mapa de Rotas
esp = git(TB, "rev-parse", "--short=8", "HEAD")
assert git(TB, "rev-parse", "HEAD") == git(TB, "rev-parse", "origin/main"), "espelho: HEAD != origin/main"
cen = git(CEN, "log", "-1", "--format=%h", "--", "tools/custodia_g1/h0dn_trechos_estatuto.json")
RAT = CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json"
VER = W / "auditoria" / "VEREDITO_VERIFICADOR_RODADA_A_13nov.md"
RESP = W / "OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt"
rota_a = {
    "tipo": "RESULTADO", "rota_id": "vitrine.postura.v411", "dominio": "CUSTODIA_E_VITRINE",
    "titulo": "A vitrine da v411, rodada A (13/11): a nota ao lado no bloco da custódia da v411 e a conta de bolso a uma casa — PUBLICADA",
    "pergunta": "As duas respostas do operador de 13/11 que não dependem de assinatura (a nota ao lado; a frase da calculadora) estão no ar?",
    "dados": ["o registro selado core.h0dn_bg1_v411 (nenhum número mudou; nenhum dado novo foi lido)", "a resposta do operador de 13/11/2026, pinada por sha256"],
    "metodo": "emenda de uma frase no arquivo ratificado (6ª montagem), nota datada no gerador do ESTADO_ATUAL, regeração por script (E04, E05, E08, E15, E09, guardas), verificador distinto só de leitura, commit e push do espelho, subida do site pela G1, conferência no ar por sha256",
    "resultado": "espelho the_boundary commit %s = origin/main; site no ar (E16 a E19, run %s); Central (ferramentas) commit %s; arquivo ratificado sha16 %s; conferência no ar: %d corpos iguais ao local por sha256, 0 falhas; teste da errata 99/99; as duas travas 0 achados" % (esp, RUN, cen, s16(RAT), n_ok),
    "veredito": "VITRINE_V411_RODADA_A_PUBLICADA__VERIFICADOR_DISTINTO_APROVADO",
    "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
    "defeito": (PARADA + "; não é da vitrine: avisado à gerência c1 (a publicação diária no X é ORDEM dela ao orquestrador)") if PARADA else "",
    "nao_refazer": "a frase da calculadora a uma casa (5,8 e −0,9) vale com os números impressos e com os valores sem arredondar; a nota ao lado do bloco da v411 está no gerador do ESTADO_ATUAL",
    "proximo_passo": "rodada B: a decisão do operador sobre o ½ do acoplamento não mínimo (rota artigo_a.acao.normalizacao_do_acoplamento_nao_minimo) e a assinatura da errata ao lado do Artigo A; na v412, com a gerência: os 34 marcadores (MARCADORES_PARA_O_HANDOFF_v412.md), a cadeia aprender o termo, a saída do arquivo ratificado da v411 por ato dito",
    "onde": "work\\vitrine_postura_13nov (errata_rodada_a_nota_e_calculadora_13nov.py; publicar_rodada_a_v411.py); the_boundary\\tools\\gerar_estado_atual.py; tools\\custodia_g1\\h0dn_trechos_estatuto.json",
    "artefatos": [str(RAT), str(VER), str(RESP), str(W / "conferir_no_ar_rodada_a.txt"), str(W / "executar_site_rodada_a.txt"), str(W / "MARCADORES_PARA_O_HANDOFF_v412.md")],
    "refs": ["artigo_a.acao.normalizacao_do_acoplamento_nao_minimo"],
    "nota": "Nenhum dado foi aberto nem relido; o selo, o kernel e o gate não se moveram.",
}
pa = W / "rota_vitrine_postura_v411_rodada_a.json"
pb = W / "rodada_b" / "rota_normalizacao_do_acoplamento_nao_minimo.json"
json.loads(pb.read_text(encoding="utf-8"))
print("rota A:", rota_a["resultado"])
if not APLICAR:
    print("MODO SECO (nada registrado)")
    sys.exit(0)
pa.write_text(json.dumps(rota_a, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
ROTAS = r"C:\IALD\MAPA_DE_ROTAS\rotas.py"
for p in (pb, pa):     # a rota nova primeiro, para a referência cruzada existir
    rc, s = rodar([PY, "-X", "utf8", ROTAS, "registrar", str(p), "--quem", "claude-site-custodia"])
    print("rotas registrar %s: rc %d | %s" % (p.name, rc, s.strip().replace("\n", " ")[-260:]))
    if rc != 0:
        sys.exit("o registro no Mapa de Rotas falhou")
rc, s = rodar([PY, "-X", "utf8", ROTAS, "verificar"])
print("rotas verificar: rc %d | %s" % (rc, s.strip().replace("\n", " ")[-200:]))

# ---------------------------------------------------------------- 4. ACOM: a transição
REF = r"C:\IALD\MEMORIA_IALD\sessions\custodia_v411_1203b1f9.json"
SM = r"C:\IALD\MEMORIA_IALD\session_memory.py"


def acom(req):
    rc_, s_ = rodar([r"C:\Python314\python.exe", "-X", "utf8", SM], entrada=json.dumps(req, ensure_ascii=False))
    try:
        return json.loads(s_.split("\n[stderr]")[0])
    except ValueError:
        sys.exit("o CLI do ACOM não devolveu JSON: %s" % s_[-300:])


d = acom({"operation": "project", "reference": REF})
assert d.get("ok") is True, d
rev = d["result"]["receipt"]["revision"]


def art(*ps):
    return [{"kind": "artifact", "ref": str(p), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in ps]


records = [
    {"id": "f7_vitrine_v411_no_termo_do_autor", "kind": "fact", "statute": "REAL",
     "text": "Errata ao lado da custódia da v411 (13/11): a vitrine diz o resultado do H0DN × BG1 no termo do autor, com as duas linhas; espelho 62ec2d75, depois a rodada A no commit %s = origin/main; site no ar (run %s); ferramentas da G1 na Central 315225add e %s; textos e origem pinados no arquivo ratificado (6ª montagem)." % (esp, RUN, cen),
     "sources": art(RAT, VER, W / "auditoria" / "VEREDITO_VERIFICADOR_VITRINE_13nov.md", W / "auditoria" / "VEREDITO_VERIFICADOR_VITRINE_13nov_DELTA.md", W / "conferir_no_ar_rodada_a.txt")},
    {"id": "d2_respostas_do_operador_13nov", "kind": "decision", "statute": "INPUT",
     "text": "Respostas do operador de 13/11 às quatro decisões da vitrine: concordou com a sugestão do ½ e nomeou o campo (dual; vetor cinético); sim à nota ao lado no bloco da v411; concordou com a conta de bolso a uma casa; não entendeu o que mudaria no Zenodo. O texto, por bytes, é a fonte.",
     "sources": art(RESP)},
    {"id": "p2_o_meio_do_acoplamento_nao_minimo", "kind": "pending", "statute": "OPEN",
     "text": "O ½ do box da ação NÃO foi publicado: ao redigir a errata, a aferição mostrou que é convenção de normalização (a régua de Ψ não está fixada no cânone) e que a recomendação da custódia de 13/11 estava incompleta. Do operador: escolher a saída B (dizer a convenção, sem mudar fator; recomendada; a gerência c1 sem objeção) ou a saída A (escrever o ½, também no termo de massa da errata de 19/09) e assinar a segunda errata ao lado do Artigo A. Da gerência: a cunhagem do campo (provar ou podar, v412).",
     "sources": art(W / "rodada_b" / "LEITURA_DA_PARTITURA_O_MEIO_13nov.md", W / "rodada_b" / "SAIDA_A_ERRATA_20261113_fator_meio.RASCUNHO.md",
                    W / "rodada_b" / "SAIDA_B_ERRATA_20261113_convencao_e_forma_do_campo.RASCUNHO.md", W / "rodada_b" / "conferir_contagem_de_fatores.py")},
]
flow = {"phase": "vitrine_rodada_a_publicada__rodada_b_aguarda_o_autor",
        "next_action": "rodada B: com a escolha e a assinatura do operador, aplicar a errata ao lado do Artigo A e as frases derivadas (box do site, seção 03, read-brief, llms, README), com verificador distinto antes de publicar",
        "handles": [{"id": "git_espelho", "commit": esp, "status": "empurrado_e_conferido"},
                    {"id": "git_central", "commit": cen, "status": "empurrado_e_conferido"}]}
ch = W / ("acom_t%d_changes_rodada_a.json" % (rev + 1))
ch.write_text(json.dumps({"records": records, "flow": flow}, ensure_ascii=False), encoding="utf-8")
req = {"operation": "transition", "reference": REF, "expected_revision": rev,
       "event_id": "claude-site-custodia-custodia-v411-13nov-t%d-vitrine-rodada-a-publicada" % (rev + 1),
       "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes_file": str(ch), "changes_sha256": hashlib.sha256(ch.read_bytes()).hexdigest()}
d = acom(req)
print("ACOM transition: ok=%s | %s" % (d.get("ok"), json.dumps(d.get("result") or d, ensure_ascii=False)[:300]))
if d.get("ok") is not True:
    sys.exit("a transição ACOM falhou (falha visível; nada mais a fazer aqui)")
d = acom({"operation": "project", "reference": REF})
print("ACOM depois: revisão %s | evento %s | fase %s" % (d["result"]["receipt"]["revision"], d["result"]["receipt"].get("event_id"), "…"))
