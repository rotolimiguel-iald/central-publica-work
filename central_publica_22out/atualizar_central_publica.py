# -*- coding: utf-8 -*-
"""A CADEIA DA CENTRAL PÚBLICA NUM SÓ COMANDO (23/10/2026, sessão a7; ordem do operador: «atualizei o um.py ... já atualiza tudo
automaticamente»). Encadeia, na ordem em que foram rodados à mão em 22/10, os scripts que levam o estado corrente da Central aos três
repositórios públicos, ao /central/ do site e ao um.acom — e termina medindo o organismo. Cada passo é um script que já existe e já
foi medido; este arquivo só os chama, para e registra. Nada de novo entra no público sem a conferência independente (conferir_delta,
conferir_preparos, conferir_um_acom) e nenhum push ou subida acontece sem --publicar.

Grupos: repos (incrementais -> esteira -> README -> índice -> conferência do delta -> publicação) · site (retrato -> um.acom -> conferência
-> vínculo -> central_extra -> montagem -> conferência -> llms (Kimi, 23/10) -> sitemap -> manifesto -> subida em ensaio -> subida) · fim (estado do organismo).
Uso: atualizar_central_publica.py [--grupo repos|site|tudo] [--desde "AAAA-MM-DD HH:MM:SS"] [--so passo,passo] [--ate passo]
                                   [--publicar] [--titulo "título do commit"] [--listar]
Registro de cada rodada em rodadas/<data>.json (rc, segundos e a última linha de cada passo).
AO LADO (26/11/2026, claude-site-custodia, C18 v415): a ordem dos grupos acima envelheceu. Os três pushes (publicar_*) saíram de logo
depois da conferência do delta e vêm agora DEPOIS de todos os portões, os dos repositórios e os do site: depois de conferir_central e de
conferir_por_dentro_site, antes de llms_site; seguem no grupo repos e antes de subir_ensaio, dentro da chamada do G1, que vai até o
ensaio. Entram dois portões do conferidor por dentro (conferir_por_dentro.py, que não importa gerador nem máscara):
conferir_por_dentro_nucleo, logo depois de conferir_delta_central-publica, e conferir_por_dentro_site, logo depois de conferir_central.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisões 7 e 8 da gerência c1):
  - a ordem: o retrato e o um.acom (retrato, conferir_retrato, acom_anterior, acom, conferir_acom) vêm antes do README, para o README citar
    o um.acom DESTA rodada; depois do readmes, o portão conferir_readme_acom (conferir_readme_acom.py: o sha do um.acom citado nos três
    README = o do um.acom de estágio = o alvo_sha256 do relatório aprovado do conferidor por dentro); depois, a raiz, os índices, os
    portões dos repositórios, o resto do site e os pushes. A ordem inteira:
      incremental_* ×3, esteira_no_work, referenciar_copias_* ×3, retrato, conferir_retrato, acom_anterior, acom, conferir_acom, readmes,
      conferir_readme_acom, indexar_raiz_* ×3, fatiar_indice_* ×3, conferir_delta_central-publica, conferir_por_dentro_nucleo,
      conferir_delta_central-publica-work, conferir_delta_central-publica-bancada, vincular, central_extra, montar, conferir_central,
      conferir_por_dentro_site, publicar_* ×3, llms_site, sitemap, manifesto, subir_ensaio, subir, estado_do_organismo.
    Os grupos de cada passo não mudam; o conferir_readme_acom é do grupo repos.
  - nenhum publicar_* roda se o conferir_por_dentro_site não rodou NESTA rodada com rc 0: --grupo repos --publicar e --so publicar_*
    --publicar PARAM; a chamada do G1 (--so até subir_ensaio --publicar) passa;
  - o passo subir chama subir_com_guarda.py, que confere os relatórios do conferidor por dentro do um.acom e do site contra o manifesto
    da subida e só então roda o subir_site.py, com os mesmos argumentos e o mesmo cwd (guarda que falha: exit 2, nada sobe).
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado CRITICO.10, a parte que ficou parcial no P0b): o passo que imprime as
linhas de pino do construtor do núcleo (REV_USADO e BASE_USADA: o commit lido e de onde veio; o rodar_incremental.py as ecoa com o rótulo
do filho na frente) agora as leva ao console e ao registro da rodada, num campo próprio, linhas_de_pino, que só existe no passo que as
trouxe (e, no incremental_nucleo que saiu com rc 0, mesmo vazio: aí a cadeia avisa, em vez de calar). O resto do registro não muda.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; decisão D6 da gerência c1, ratificada: PARAR): o aviso acima envelheceu. O passo
incremental_nucleo que sai com rc 0 sem a linha REV_USADO ou sem a linha BASE_USADA (qualquer das duas) PARA a cadeia: o registro do passo ganha
estado = parado_sem_linhas_de_pino e a lista faltam, a rodada fica ok falso e sai com exit 1, e nenhum passo seguinte roda."""
import argparse, json, re, shutil, subprocess, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
PY, PYB = r"C:\Python314\python.exe", r"C:\IALD\Central de Patentes\backend\.venv\Scripts\python.exe"
CEN, PUB = Path(r"C:\IALD\Central de Patentes"), Path(r"C:\IALD\Central_publica")
BANC, SITE = Path(r"C:\IALD\Site\tgl\v3.0_bancada"), Path(r"C:\IALD\Site\tgl\v3.0")
REPOS = ("central-publica", "central-publica-work", "central-publica-bancada")
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; CRITICO.10): a linha de pino é a que começa por REV_USADO ou BASE_USADA, direta
# (como o construtor a imprime) ou com o rótulo «[<filho>.py]» na frente (como o rodar_incremental.py a ecoa, com dois espaços antes).
# Uma linha que só CITA a palavra no meio não vale. No máximo 20 linhas de 400 caracteres por passo.
PINO = re.compile(r"^\s*(?:\[[^\]\r\n]{1,80}\]\s+)?(?:REV_USADO|BASE_USADA)\s")
PINO_MAX_LINHAS, PINO_MAX_CHARS = 20, 400
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; decisão D6 da gerência c1: PARAR): a mesma forma de linha, uma expressão por nome, para
# conferir que o incremental_nucleo trouxe AS DUAS NO REGISTRO (a presença se confere nas linhas de pino que o passo grava, depois do teto de 20 linhas).
PINO_REV = re.compile(r"^\s*(?:\[[^\]\r\n]{1,80}\]\s+)?REV_USADO\s")
PINO_BASE = re.compile(r"^\s*(?:\[[^\]\r\n]{1,80}\]\s+)?BASE_USADA\s")
STAMP = time.strftime("%Y%m%d_%H%M%S")
MAN = BANC / "revisoes" / ("manifesto_central_publica_%s.json" % STAMP)
ap = argparse.ArgumentParser()
ap.add_argument("--grupo", default="tudo", choices=("repos", "site", "tudo"))
ap.add_argument("--desde", default=None)
ap.add_argument("--so", default=None)
ap.add_argument("--ate", default=None)
ap.add_argument("--publicar", action="store_true")
ap.add_argument("--titulo", default="Central aberta — atualização pela cadeia (%s)" % time.strftime("%d/%m/%Y"))
ap.add_argument("--listar", action="store_true")
ap.add_argument("--manifesto", default=None, help="manifesto já gerado por rodada anterior (para --so subir em rodada própria; sem ele o passo subir procura o manifesto do carimbo DESTA rodada e, se o passo manifesto não rodou nela, não o acha: lição da v401/v402, 25 e 27/10/2026)")
a = ap.parse_args()
if a.manifesto:
    MAN = Path(a.manifesto)
    if not MAN.is_file():
        sys.exit('--manifesto nao existe: %s' % MAN)


def copiar_acom_anterior():
    src = BANC / "central_publica" / "acom"
    dst = BANC / "central_publica" / ("acom_anterior_" + STAMP)
    shutil.copytree(src, dst)
    return "cópia do um.acom anterior em %s" % dst.name


P = []


def add(nome, grupo, argv=None, cwd=None, py=PY, publica=False, func=None):
    P.append({"nome": nome, "grupo": grupo, "argv": ([py, "-X", "utf8"] + argv) if argv else None, "cwd": str(cwd or W), "publica": publica, "func": func})


desde = ["--desde", a.desde] if a.desde else []
for tipo in ("nucleo", "work", "Chatgpt"):
    add("incremental_" + tipo, "repos", [str(W / "rodar_incremental.py"), tipo] + desde)
add("esteira_no_work", "repos", [str(W / "atualizar_pasta_no_preparo.py"), str(PUB / "central-publica-work"), "central_publica_22out"])
for r in REPOS:   # AO LADO (11/11/2026, decisão do operador: a cópia vira referência, a partir da v411): antes do README, que conta as referências
    add("referenciar_copias_" + r, "repos", [str(W / "copias_referencia.py"), str(PUB / r)])
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 7 da gerência c1): o retrato e o um.acom vêm ANTES do README, que
# cita o um.acom desta rodada (o readmes lê o um_acom_info.json que o passo acom acabou de gravar). Os cinco passos abaixo vinham depois
# dos portões dos repositórios, logo depois de conferir_delta_*; os grupos não mudam.
add("retrato", "site", [str(W / "refazer_retrato.py")])
add("conferir_retrato", "site", [str(W / "conferir_retrato.py")])   # (24/10/2026) PORTAO: exportacao inteira (0 falhas; /api/classes e /api/patents no mapa) ou a rodada para
add("acom_anterior", "site", func=copiar_acom_anterior)
add("acom", "site", [str(W / "gerar_um_acom_publico.py"), str(BANC / "central_publica" / "acom")], cwd=CEN / "backend", py=PYB)
add("conferir_acom", "site", [str(W / "conferir_um_acom_publico.py"), str(BANC / "central_publica" / "acom" / "um.acom")], cwd=CEN / "backend", py=PYB)
add("readmes", "repos", [str(W / "gerar_readmes_publicos.py"), str(PUB)], py=PYB)
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 7): PORTÃO novo, logo depois do readmes: o sha do um.acom citado nos três
# README = o do um.acom de estágio (v3.0_bancada\central_publica\acom\um.acom) = o alvo_sha256 do relatório aprovado do conferidor por dentro
add("conferir_readme_acom", "repos", [str(W / "conferir_readme_acom.py"), str(PUB)])
for r in REPOS:
    add("indexar_raiz_" + r, "repos", [str(W / "indexar_raiz.py"), str(PUB / r)])
for r in REPOS:   # AO LADO (11/11/2026, custódia v410): o índice acima do teto de arquivo do GitHub vai ao git em partes; abaixo dele, nada muda
    add("fatiar_indice_" + r, "repos", [str(W / "indice_partes.py"), str(PUB / r)])
for r in REPOS:
    add("conferir_delta_" + r, "repos", [str(W / "conferir_delta.py"), str(PUB / r)] + ([] if r == "central-publica" else ["regiao"]))
    if r == "central-publica":   # AO LADO (26/11/2026, claude-site-custodia, C18 v415): PORTÃO novo, logo depois do delta do núcleo: o conferidor por dentro abre os FINAL e os manifestos do preparo (exit diferente de 0 PARA a cadeia)
        add("conferir_por_dentro_nucleo", "repos", [str(W / "conferir_por_dentro.py"), "preparo", str(PUB / r)])
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era
# for r in REPOS:
#     add("publicar_" + r, "repos", [str(W / "atualizar_repo_publico.py"), r, str(PUB / r), a.titulo], publica=True)
# Os três pushes vinham aqui, ANTES dos portões do site: se o um.acom ou o /central/ reprovassem, os repositórios já estariam publicados.
# O laço foi para depois de conferir_por_dentro_site, antes de llms_site (abaixo).
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 7): aqui vinham retrato, conferir_retrato, acom_anterior, acom e
# conferir_acom; subiram para antes do readmes (acima), com as mesmas linhas.
add("vincular", "site", [str(W / "vincular_central_no_site.py")], py=PYB)
add("central_extra", "site", [str(W / "gerar_central_extra.py")])   # (24/10/2026) os contratos do organismo, pensamentos e custódias, ANTES do montar que os copia
add("montar", "site", [str(W / "montar_central_no_site.py")])
add("conferir_central", "site", [str(W / "conferir_preparos.py"), str(SITE / "central")])
add("conferir_por_dentro_site", "site", [str(W / "conferir_por_dentro.py"), "site", str(SITE / "central")])   # AO LADO (26/11/2026, claude-site-custodia, C18 v415): PORTÃO novo: o conferidor por dentro no /central/ montado (code.json, exports do manifesto, api/tgl-atlas.txt)
for r in REPOS:   # AO LADO (26/11/2026, claude-site-custodia, C18 v415): os três pushes, DEPOIS de todos os portões (repositórios e site); antes de llms_site e de subir_ensaio, dentro da chamada do G1 até o ensaio
    add("publicar_" + r, "repos", [str(W / "atualizar_repo_publico.py"), r, str(PUB / r), a.titulo], publica=True)
add("llms_site", "site", [str(BANC / "tools" / "gerar_llms_site.py")], cwd=BANC)
add("sitemap", "site", [str(BANC / "tools" / "gerar_sitemap.py"), "--saida", str(SITE / "sitemap.xml"), "--base", str(SITE)], cwd=BANC)
add("manifesto", "site", [str(BANC / "tools" / "gerar_manifesto.py"), "--base", str(SITE), "--saida", str(MAN), "--url-base", "https://teoriadagravitacaoluminodinamica.com/"], cwd=BANC)
add("subir_ensaio", "site", [str(BANC / "tools" / "subir_site.py"), "--manifesto", str(MAN), "--dry-run"], cwd=BANC)
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 8(b) da gerência c1): era
# add("subir", "site", [str(BANC / "tools" / "subir_site.py"), "--manifesto", str(MAN)], cwd=BANC, publica=True)
# O passo subir chama o invólucro subir_com_guarda.py (em W), que confere os relatórios do conferidor por dentro do um.acom e do site contra
# o manifesto da subida e só então roda o subir_site.py, com os mesmos argumentos e o mesmo cwd; guarda que falha: exit 2, nada sobe.
add("subir", "site", [str(W / "subir_com_guarda.py"), "--manifesto", str(MAN)], cwd=BANC, publica=True)
add("estado_do_organismo", "fim", [str(CEN / "tools" / "estado_do_organismo.py")], cwd=CEN)

if a.listar:
    for p in P:
        print("%-36s %-6s %s" % (p["nome"], p["grupo"], "(só com --publicar)" if p["publica"] else ""))
    sys.exit(0)
so = set(a.so.split(",")) if a.so else None
sel = [p for p in P if (a.grupo == "tudo" or p["grupo"] in (a.grupo, "fim")) and (so is None or p["nome"] in so)]
if a.ate:
    sel = sel[: [p["nome"] for p in sel].index(a.ate) + 1]
log = {"rodada": STAMP, "args": vars(a), "passos": []}
(W / "rodadas").mkdir(exist_ok=True)
ok_geral = True
for p in sel:
    t0 = time.time()
    if p["publica"] and not a.publicar:
        print("  [%s] pulado (sem --publicar)" % p["nome"]); log["passos"].append({"nome": p["nome"], "estado": "pulado_sem_publicar"}); continue
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I8.1): nenhum push sem o último portão do site NESTA rodada. Sem esta
    # linha, --grupo repos --publicar e --so publicar_* --publicar empurravam os repositórios sem nenhum portão do site.
    if p["nome"].startswith("publicar_") and not any(x.get("nome") == "conferir_por_dentro_site" and x.get("rc") == 0 for x in log["passos"]):
        print("  [%s] PARADO: o conferir_por_dentro_site não rodou nesta rodada com rc 0 — nenhum push sem os portões do site" % p["nome"])
        log["passos"].append({"nome": p["nome"], "estado": "parado_sem_conferir_por_dentro_site"}); ok_geral = False
        print("PARADO em %s — os passos seguintes não rodaram" % p["nome"]); break
    pino = []   # AO LADO (27/11/2026, P0c; CRITICO.10): as linhas de pino do passo (REV_USADO e BASE_USADA), de qualquer posição da saída
    if p["func"]:
        try:
            msg = p["func"](); rc = 0
        except Exception as e:  # noqa: BLE001
            msg, rc = repr(e), 1
        ult, err = msg, ""
    else:
        r = subprocess.run(p["argv"], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=p["cwd"])
        rc = r.returncode
        linhas = [l for l in (r.stdout or "").splitlines() if l.strip() and not l.startswith(("Multiple definitions", "EOF marker"))]
        ult, err = (linhas[-1] if linhas else ""), (r.stderr or "")[-1200:]
        pino = [l.strip()[:PINO_MAX_CHARS] for l in (r.stdout or "").splitlines() if PINO.match(l)][:PINO_MAX_LINHAS]
    dt = time.time() - t0
    informativo = p["nome"] == "estado_do_organismo"   # rc 1/2 ali é medida, não falha da cadeia
    print("  [%s] rc=%d %.0f s | %s" % (p["nome"], rc, dt, ult[:300]), flush=True)
    for l in pino:
        print("      %s" % l, flush=True)
    reg_passo = {"nome": p["nome"], "rc": rc, "segundos": round(dt), "ultima_linha": ult[:400], "stderr": err if rc else ""}
    if pino or (p["nome"] == "incremental_nucleo" and rc == 0 and p["argv"]):
        reg_passo["linhas_de_pino"] = pino   # o campo próprio; no incremental_nucleo que deu certo, vazio também fica dito
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; decisão D6 da gerência c1): era um AVISO («AVISO: o incremental_nucleo saiu com rc 0 sem
    # as linhas REV_USADO e BASE_USADA — o commit lido não ficou no registro») e a cadeia seguia. Agora PARA: o incremental_nucleo com rc 0 a que falta
    # uma das duas linhas (ou as duas) não deixou no registro o commit que leu nem de onde veio a base; nenhum passo seguinte roda, o registro da
    # rodada diz o estado e quais linhas faltaram, e a rodada sai com exit 1 (ok falso: o G1 não a reaproveita). A conferência é sobre as linhas que
    # o registro GRAVA (pino, já com o teto de 20 linhas de 400 caracteres): uma linha que a saída trouxe e o teto cortou não está no registro.
    faltam_pino = [n for n, rx in (("REV_USADO", PINO_REV), ("BASE_USADA", PINO_BASE)) if not any(rx.match(l) for l in pino)] \
        if (p["nome"] == "incremental_nucleo" and rc == 0 and p["argv"]) else []
    if faltam_pino:
        reg_passo["estado"] = "parado_sem_linhas_de_pino"
        reg_passo["faltam"] = faltam_pino
    log["passos"].append(reg_passo)
    if faltam_pino:
        print("      PARADO: o incremental_nucleo saiu com rc 0 sem a(s) linha(s) %s — o commit lido e a base não ficaram no registro" % " e ".join(faltam_pino),
              flush=True)
        ok_geral = False
        print("PARADO em %s — os passos seguintes não rodaram" % p["nome"]); break
    if rc != 0 and not informativo:
        print(err); ok_geral = False
        print("PARADO em %s — os passos seguintes não rodaram" % p["nome"]); break
log["ok"] = ok_geral
(W / "rodadas" / (STAMP + ".json")).write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
print("rodada %s: %s | %d passo(s) | registro em rodadas/%s.json" % (STAMP, "COMPLETA" if ok_geral else "PARADA", len(log["passos"]), STAMP))
sys.exit(0 if ok_geral else 1)
