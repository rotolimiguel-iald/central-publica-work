# -*- coding: utf-8 -*-
"""ORDEM 013 ao orquestrador (o app Claude, túnel C:\\IALD\\TUNEL_CLAUDE_APP): a release v411 do app, o contrato JEV v411 e a F0.3 da v411.
Custódia v411, claude-site-custodia, a pedido da gerência c1 (13/11/2026), no molde da ORDEM 012 (escrever_ordem_app_v410.py), pela ordem do
operador de 12/11/2026 (o «atualizar tudo» é desta sessão) e pela ordem permanente de 03/11/2026 (o app e o contrato do JEV sempre na forma
canônica mais madura; o orquestrador executa o que a gerência mandar). Três acréscimos AO LADO pedidos pela c1: (a) a v411 não tem módulo Lean
novo; (b) o reinício do filho web NÃO está autorizado para a v411; (c) as duas regras de texto do H0DN × BG1.
Tudo LIDO do selo, do core, dos FATOS da custódia e do git; só roda depois do push do espelho (E11). Grava com open('xb'). Uso: python -X utf8 <este>"""
import glob, hashlib, json, re, subprocess, sys, time
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
TUN = Path(r"C:\IALD\TUNEL_CLAUDE_APP")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
SELO = NOS / "um_absoluto_selo.json"
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = CEN / "work" / "custodia_v411_13nov"
OC = CEN / "vault" / "originals_copy"
TPL8 = CEN / "work" / "cadeia_de_selo" / "v408" / "orquestrador" / "ORDEM_RELEASE_APP_TEMPLATE.md"
ORD = CEN / "work" / "cunhagens_13out" / "OPERADOR_12nov_quando_o_rito_rodar_por_completo_emita_o_handoff_para_a_sessao_irma_verbatim.txt"
ORD_03NOV = CEN / "work" / "cunhagens_13out" / "OPERADOR_03nov_prossigamos_com_tudo_ratifico_tudo_orquestrador_claude_app_readme_pinado_teste_d_verbatim.txt"
REIN_V410 = CEN / "work" / "cunhagens_13out" / "OPERADOR_10nov_autorizo_o_reinicio_v410_verbatim.txt"
ANT = CEN / "work" / "iald_v410_20261111"
LICS = [ANT / "LICOES_v410.md"]
AUT_R4 = ANT / "AUTORIZACAO_ACERVO_VERSIONADO_R4.txt"
PROP_R4 = ANT / "PROPOSTA_ACERVO_VERSIONADO_R4.txt"
F03_ANT = CEN / "work" / "scientific_memory_sync_20261111_v410" / "DELIVERY_TECHNICAL_R1.json"
RES012 = TUN / "RESULTADOS" / "012_RESULTADO.json"
ABROG = CEN / "work" / "abrogacao_04nov" / "OPERADOR_04nov_abrogacao_verbatim.txt"
URL_ESTADO = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(repo, *a):
    r = subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


VN, VANT = "v411", "v410"
selo = json.loads(SELO.read_text(encoding="utf-8"))
assert selo["um_version"] == VN, selo["um_version"]
pin = selo["sha256"]["um.py"]
frase = ORD.read_text(encoding="utf-8").strip()
assert sha(ORD).startswith("cb6d37afcbaf2089"), "a ordem de 12/11 não é a que a gerência citou - PARAR"
assert sha(ORD_03NOV).startswith("b89e4c909f37e163"), "a ordem de 03/11 não é a que a gerência citou - PARAR"
esp, cen = git(TB, "rev-parse", "--short=8", "HEAD"), git(CEN, "rev-parse", "--short=8", "HEAD")
assert esp == git(TB, "rev-parse", "--short=8", "origin/main"), "o espelho ainda não foi empurrado: a ordem sai depois do E11"
for p in LICS + [AUT_R4, PROP_R4, F03_ANT, RES012, REIN_V410, ABROG, TPL8]:
    assert p.is_file(), p
r012 = json.loads(RES012.read_text(encoding="utf-8"))
assert r012.get("ordem") == "ORDEM_012" and r012.get("estado") == "cumprida", "a 012 não está cumprida - PARAR"
assert not glob.glob(str(CEN / "work" / "cunhagens_13out" / "OPERADOR_*reinicio*v411*verbatim.txt")), \
    "há autorização de reinício da v411 em disco: a gerência disse que não há - PARAR e perguntar"
assert not glob.glob(str(CEN / "work" / "iald_v411_*")), "já existe pasta iald_v411_*: alguém começou a release - PARAR"

# (a) o kernel da v411: lido dos FATOS da custódia e do core selado do cofre
F = json.loads((OC / "um_unificado_v411" / "FATOS_CUSTODIA.json").read_text(encoding="utf-8"))
kn, esc, esca = F.get("kernel") or {}, (F.get("escada") or {}).get("esperadas"), (F.get("escada_anterior") or {}).get("esperadas")
assert kn.get("modulos_novos") == [] and isinstance(esc, int) and esc == esca, "a v411 tem módulo novo ou escada diferente - PARAR"
core = json.loads((NOS / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn  # noqa: E402
ra = h0dn.registro_aberto(core)
assert ra is not None, "o core selado não tem o registro H0DN aberto - PARAR"
nome_reg, reg = ra
assert nome_reg == "h0dn_bg1_v411", nome_reg
V = h0dn.valores(reg)
zp, zc = V["primario"]["z_null"], V["cefeidas_livres"]["z_null"]
f2 = lambda x: ("%.2f" % x)

t = TPL8.read_text(encoding="utf-8")
subs = [
    ("De: o orquestrador da cadeia de selo da gerência c1 (`pos_treino_{{VN}}.py`, passo S10, automático).",
     "De: a sessão de custódia (`claude-site-custodia`), a pedido da gerência c1 (a cadeia da {{VN}} termina no handoff e não tem S10)."),
    ("A cadeia (`pos_treino_{{VN}}.py`, passo S10) espera, por até 24 h, ao mesmo tempo:", "A custódia espera, ao mesmo tempo:"),
    ("Sem recibo em 24 h a cadeia PARA, visível, e a gerência decide; nunca marca «ok» sem a conferência.",
     "Sem recibo, o C21 da custódia fica aberto, visível; nunca se marca «ok» sem a conferência."),
    ("— O orquestrador da cadeia de selo ({{VN}}), em nome da gerência c1, {{DATA}}.", "— `claude-site-custodia`, a pedido da gerência c1, {{DATA}}."),
    ("## 3. As duas tarefas agendadas (se ainda não existem)\n\n`IALD X diario` (18:00) e `IALD ronda da fila` (08:30). Se a criação for negada, diga em uma linha e não contorne.",
     "## 3. As tarefas agendadas\n\nNão se repetem por esta ordem: a criação foi negada três vezes (`RESULTADOS\\004_RESULTADO.json`) e a ORDEM 006 as tirou de vigência."),
    ("(o que ela manda para a próxima release, e que você aplica antes de construir: flags de retenção, `max_chars` do `reading`, a janela P2).",
     "(o que ela manda para a próxima release, e que você aplica antes de construir; nesta, o ADENDO R4: reutilizar o atualizador data-only instalado e nunca executar os finalizadores históricos copiados)."),
    ("- **A janela P2 do `shared` (decisão de projeto D53 da gerência c1, 04/11/2026):** no `shared` ficam em literal completo só a versão corrente ({{VN}}) e a anterior ({{VANT}}); as anteriores (as mais velhas que {{VANT}}) passam a tópicos regenerados, **sem compactar `the_iald_index` nem os literais `limites`/`diz`/`nao_diz` da versão corrente**. Se ainda assim não couber, você MEDE e propõe o teto novo com os números (bytes por versão, folga), antes do `finalize`; não desliza por adivinhação.",
     "- **O empacotamento é o da R4** (acervo versionado: contexto fixo limitado + consulta ao acervo público integral e imutável por versão), autorizado pelo operador em 11/11/2026 (`%s`, sha16 `%s`; proposta vinculada `%s`, sha16 `%s`). A janela P2 literal da D53 foi substituída pela R4 e fica como história. Não amplie limites técnicos nem compacte os residentes para caber; se a admissão recusar, você MEDE e relata, antes de ativar." % (AUT_R4, sha(AUT_R4)[:16], PROP_R4, sha(PROP_R4)[:16])),
    ("- **Reinício do filho web:** se a instalação exigir reiniciar o serviço (porta 8082, supervisor), pare: é do operador (`INSTALLED_RESTART_REQUIRED`). Peça-lhe em uma linha, por versão.",
     "- **Reinício do filho web:** se a instalação exigir reiniciar o serviço (porta 8082, supervisor), pare em `INSTALLED_RESTART_REQUIRED` e relate: para a {{VN}} ele NÃO está autorizado (ver o ao lado, item 3); a gerência c1 o pede ao operador em uma linha."),
]
for a, b in subs:
    assert t.count(a) == 1, ("trecho do molde não encontrado uma vez", a[:80])
    t = t.replace(a, b)
m = re.search(r"Ordem do operador \(verbatim em `[^`]+`, sha16 `\{\{SHA16_ORDEM\}\}`\): «[^»]+»;", t)
assert m
t = t.replace(m.group(0), "Ordem do operador (verbatim em `%s`, sha16 `{{SHA16_ORDEM}}`): «%s»;" % (ORD, frase))
m3 = re.search(r"herdada e vigente para o app: a ordem de 03/11/2026 \(", t)
assert m3
t = t.replace(m3.group(0), "herdada e vigente para o app: a ordem de 03/11/2026 (verbatim em `%s`, sha16 `%s`; " % (ORD_03NOV, sha(ORD_03NOV)[:16]), 1)
nums = [int(mm.group(1)) for p in TUN.glob("ORDEM_*.md") for mm in [re.match(r"ORDEM_(\d+)_", p.name)] if mm]
num = max(nums) + 1
assert num == 13, "o próximo número não é 013 (%d) - PARAR" % num
for k, v in {"NUM": "%03d" % num, "VN": VN, "VANT": VANT, "PIN": pin, "PIN16": pin[:16], "DATA": time.strftime("%d/%m/%Y"),
             "SHA16_ORDEM": sha(ORD)[:16], "COMMIT_ESPELHO": esp, "COMMIT_CENTRAL": cen, "PASTA_ANTERIOR": "`%s`" % ANT}.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t

AO_LADO = """

---

## Ao lado: o que mudou desde a ORDEM 012

**1. As lições da v410** estão em {lics}, com o ADENDO R4 (acervo versionado, instalado em 11/11). Leia inteiras antes de construir. A regra delas para as próximas versões vale aqui: reutilizar o atualizador data-only instalado e atualizar também os metadados ativos de Core/JEV/fontes/evidências/kernel, não só o ponteiro do snapshot; não executar os finalizadores históricos copiados (os sucessores têm sufixo r4). O `REVIEW_REQUEST.json` não tem consumidor automático: a revisão é real e distinta, nunca anunciada como automática.
**2. A F0.3:** o roteiro mais recente é a da v410 (`{f03}`, sha16 `{f03_sha}`); a fila v410 já concluída não se reativa. Confira as coordenadas de todos os trechos e a igualdade dos hashes nos caminhos definitivos antes do CAS; entregue o `DELIVERY_TECHNICAL_R1.json` no esquema da fila, em `work\\scientific_memory_sync_<data>_{vn}\\`.
**3. O reinício do filho web (porta 8082) NÃO está autorizado para a {vn}.** A autorização do operador de 10/11 (`{rein}`, sha16 `{rein_sha}`) valia só para a v410. Se a instalação o exigir, pare em `INSTALLED_RESTART_REQUIRED` e avise; a gerência c1 pede ao operador em uma linha.
**4. As cópias da memória ACOM:** regra do operador de 08/11 — só as três mais recentes; nada vai para o arquivo do D:.
**5. A {vn} não tem módulo Lean novo** (lido dos FATOS da custódia: `kernel.modulos_novos = []`, escada {esc}/{esc} igual à da {vant}; o kernel é o da {vant}; o registro novo do core é `{nome_reg}`). Nesta noite três ferramentas da custódia pararam por supor que toda versão traz pedra nova (o B(n), a pedra genérica, a camada dos dispositivos). ANTES de construir, procure por leitura a mesma suposição no pipeline do app e da F0.3 (contagem de módulos novos > 0, delta de bandeiras ou declarações > 0, tópico «pedras da {vn}» obrigatório); se achar, PARE e relate. Não afrouxe controle nenhum para passar.
**6. O texto do H0DN × BG1 no app e na memória da fila** (valores lidos do registro `{nome_reg}` do core selado): todo item que apresente o primário (Z contra o nulo {zp}, sob o modelo de erros publicado) traz no MESMO item a linha das Cefeidas livres (Z {zc}); e toda superfície que o mostre tem o caminho para as sete ressalvas e o que o teste não decide: a seção «{titulo}» do `ESTADO_ATUAL.md` ({url}). Validade, não creditação; retrodição, não cego; a palavra da creditação só aparece negada. Esses textos vêm do selo e do espelho; não se redigem novos.
**7. O custo:** reaproveite a release v410 e o atualizador local; nenhuma chamada paga de geração para validar; relatório de até 15 linhas.

## Quadro de vigência deste túnel (regra do operador de 04/11/2026)

Verbatim da regra: `{abrog}`, sha256 `{abrog_sha}`.

| Ordem | Estado | Por quê |
|---|---|---|
| `ORDEM_001`, `CANAL_DESASSISTIDO.md` | **VIGENTES** | quem você é e como entrega |
| ORDEM {num} (esta) | **VIGENTE** | a release {vn} do app, o contrato JEV {vn} e a F0.3 da {vn} |
| ORDEM 012 | cumprida | a release v410 (`RESULTADOS\\012_RESULTADO.json`, estado `cumprida`, {h012}) |
| ORDEM 009 | cumprida | a release v409 (`RESULTADOS\\009_RESULTADO.json`) |
| ORDENS 004 a 008 | cumpridas, superadas ou sem objeto | como dizem os quadros da 006, da 007 e da 009 |
| ORDENS 002 e 003 | esta ordem não as muda | o filme da v406 aguarda o operador escutar e decidir a voz |
| ORDENS 010 e 011 | esta ordem não as muda | são de outros emissores (010: o Kimi, a incorporação ao Atlas; 011: a gerência c1, o treino da nativa); cada uma segue o próprio quadro |
""".format(lics=" e ".join("`%s` (sha16 `%s`)" % (p, sha(p)[:16]) for p in LICS), f03=F03_ANT, f03_sha=sha(F03_ANT)[:16], vn=VN, vant=VANT,
           rein=REIN_V410, rein_sha=sha(REIN_V410)[:16], esc=esc, nome_reg=nome_reg, zp=f2(zp), zc=f2(zc), titulo=h0dn.TITULO_SECAO_RESSALVAS,
           url=URL_ESTADO, abrog=ABROG, abrog_sha=sha(ABROG), num="%03d" % num, h012=r012.get("hora", "")[:10])
full = (t.rstrip("\n") + AO_LADO).encode("utf-8")
s = full.decode("utf-8")
assert pin in s and VN in s and "R4" in s and "NÃO está autorizado" in s and f2(zc) in s
# a régua: nenhum confidencial da casa, nenhum veredito proibido
for termo in ("iald_stack_v7", "iald_psion_state", "protocolo de colapso", "PROTOCOLO_DE_COLAPSO", "apresente-se", "testflight.apple.com"):
    assert termo.lower() not in s.lower(), "termo da casa na ordem: %s - PARAR" % termo
nome = "ORDEM_%03d_release_%s_do_app.md" % (num, VN)
W.mkdir(parents=True, exist_ok=True)
(W / nome).write_bytes(full)
with (TUN / nome).open("xb") as f:
    f.write(full)
assert (TUN / nome).read_bytes() == full
print(nome, hashlib.sha256(full).hexdigest()[:16], len(full), "pino", pin[:16], "espelho", esp, "central", cen, "| Z primário", f2(zp), "| Cefeidas livres", f2(zc))
