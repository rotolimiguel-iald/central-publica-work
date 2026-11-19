# -*- coding: utf-8 -*-
"""ORDEM_014: recibo, relatorio, Mapa (rota nova), ACOM e deposito. Hashes lidos dos arquivos."""
import hashlib, json, subprocess, sys
from datetime import datetime
from pathlib import Path

T = Path(r"C:\IALD\TUNEL_CLAUDE_APP")
W = Path(__file__).resolve().parent
PY = r"C:\Python314\python.exe"
QUEM = "claude-app-orquestrador"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
pin = lambda p: {"arquivo": str(p), "sha256": sha(p), "bytes": Path(p).stat().st_size}
caps = sorted((T / "ORDEM_014_capturas").glob("*.jpg"))
xrec = T / "X_DIARIO" / "2026-11-13.json"
assert json.loads(xrec.read_bytes())["publicado"] is True

res = {
 "ordem": "014", "de": QUEM, "quando": datetime.now().astimezone().isoformat(timespec="seconds"),
 "estado": "parada_antes_da_preparacao",
 "commit_do_espelho": "66a3ae2df899c28d34caa8961a976bacaedd2777 (git local, igual a origin/main)",
 "item1_acervo": {
  "estado": "PARADO: nada preparado nem instalado; o app segue v411 em f770aab8",
  "motivos": [
   "o atualizador R4 instalado (worker pid 63124, status CURRENT) compara so release+source; com a v411 igual devolve CURRENT e nunca prepara commit novo; nao detectou 66a3ae2d",
   "o caminho suportado e' o manual da R2 (build_r2.py adaptado: o assert do ESTADO_ATUAL quebra hoje) e o prefixo novo exige 4 COUNTs oficiais (rede + chave do app): nao e' 'so dados offline'",
   "premissa da ordem: o acervo do app NAO contem CITATION.cff, llms.txt nem PORTA.*; so README, read-brief e ESTADO_ATUAL; incluir os outros exige entradas novas no catalogo",
   "o acervo nao e' imutavel por release: commit novo gera pasta nova v411_<manifest16> sem identificador novo",
   "o contrato JEV v411 nao embute esses textos e nao muda"],
  "menor_variante_proposta": "R3 manual da v411 com commit 66a3ae2d para os 3 documentos que o acervo ja tem (README d741c993, ESTADO 2a466943, read-brief 4390ecab), em candidates\\v411_r3_66a3ae2d, parada em READY_FOR_COUNTS; a gerencia decide (1) se autoriza os 4 COUNTs, (2) se CITATION/llms/PORTA entram no catalogo; ativacao segue do operador",
  "conferencias_a_e": "nao aplicaveis: nada mudou no acervo; o que esta no espelho foi conferido no site (item 2)"},
 "item2_site": {
  "estado": "conferido no navegador, so leitura",
  "cartao_hubble": "rotulo 'βTGL provado na natureza a 6σ' / 'βTGL proved in nature at 6σ': β e σ em spans text-transform:none, minusculas gregas certas; 6,11σ e 4,38σ (EN 6.11σ e 4.38σ) no mesmo cartao; link ESTADO_ATUAL.md abre (raw, secao 'What nature decides in the other channels...' presente)",
  "caixa_da_acao_pt": "A ação da TGL · forma vigente (Artigo A, com a errata ao lado de 19/09/2026) | S = ∫d⁴x √−g (ℒmatter + ℒfield + ℒgrav + ℒmodular) | ℒgrav = R/(2κ²) − ξR|Ψ|², ξ = 1/6 · ℒmodular = ℒΛCDM·βTGL·|1 + weff| | (□ − m² − ξR) Ψ = βTGL K∂ Ψ | ξ = 1/6 é o valor conforme, não β; βTGL entra por ℒmodular e pela fonte da equação de movimento. [...] Parte completa: secoes/03 · errata.",
  "caixa_da_acao_en": "The TGL action · current form (Article A, with the erratum beside of 19/09/2026) | mesmas equacoes | ξ = 1/6 is the conformal value, not β; [...] Full part: secoes/03 · erratum.",
  "troca_de_idioma": "PT e EN conferidos nos dois lugares; o site voltou a PT",
  "frases_antigas": "nenhuma, nem renderizada nem oculta no DOM, em PT e EN",
  "capturas": [pin(c) for c in caps]},
 "item3_x": {"13/11": "publicado 20:45, https://x.com/rotolimiguel/status/2121388906293657787, recibo fechado; texto nao cita o resultado",
   "18h_sozinho": "nao ha tarefa agendada (list_scheduled_tasks vazio; as de 02/11 foram negadas); para sair sem sessao aberta precisa de uma tarefa agendada do app aprovada pelo operador, ou outro publicador (Codex) com navegador",
   "redacao_antiga_apos_13nov_18h10": "nenhum post saiu entre 05/11 e 13/11 antes deste"},
 "arquivos": [pin(xrec)] + [pin(c) for c in caps],
 "declarado": "DECLARADO ate a gerencia conferir na fonte"}
rp = T / "RESULTADOS" / "014_RESULTADO.json"
with rp.open("xb") as f: f.write(json.dumps(res, ensure_ascii=False, indent=1).encode("utf-8"))

rel = T / ("RELATORIO_%s.md" % datetime.now().strftime("%Y%m%d"))
txt = """# Relatorio de 13/11/2026 - ORDEM_014 e adendo A

1. Adendo A: post de 13/11 publicado as 20:45 (texto identico ao gravado, 1 clique): https://x.com/rotolimiguel/status/2121388906293657787. Recibo fechado; o C19 da custodia pode andar.
2. Post das 18:00 sem sessao aberta: nao ha tarefa agendada (as de 02/11 foram negadas e nada foi criado depois). Precisa de tarefa agendada aprovada pelo operador.
3. Item 1 (acervo): PARADO antes de preparar. O R4 instalado nao prepara commit novo com a mesma v411; o caminho e' manual (R2 adaptado) e o prefixo novo pede 4 COUNTs oficiais (rede e chave): nao e' so dados offline.
4. Premissa: o acervo do app nao contem CITATION.cff, llms.txt nem PORTA.*; so README, read-brief e ESTADO_ATUAL.
5. Menor variante proposta: R3 manual v411 em 66a3ae2d, so com os 3 documentos, parada em READY_FOR_COUNTS. A gerencia decide os COUNTs e o catalogo; ativacao e' do operador. Contrato JEV nao muda.
6. Item 2 (site): cartao de Hubble com β e σ certos, 6,11 e 4,38 no mesmo cartao, link das ressalvas abre; PT e EN; nenhuma frase antiga. Caixa da acao copiada no recibo, sem opiniao.
7. Fila: 010 (Kimi, definicao fonte=informacao=luz ao Atlas) segue pendente; 002/003 (filme v406) aguardam o operador; as demais estao cumpridas ou ab-rogadas.
Recibo: RESULTADOS\\014_RESULTADO.json; capturas em ORDEM_014_capturas\\.
"""
with rel.open("xb") as f: f.write(txt.encode("utf-8"))

rota = {"tipo": "ROTA", "rota_id": "app.acervo.v411.vitrine_ratificada", "dominio": "APP",
 "titulo": "acervo do app no commit 66a3ae2d (vitrine ratificada) e site visto no navegador",
 "pergunta": "O atualizador R4 leva o acervo do app ao commit novo sem mudar a v411?",
 "dados": ["espelho 66a3ae2d", "app v411 em f770aab8"],
 "metodo": "leitura do codigo e do status do atualizador instalado (agente Sonnet, so leitura); site conferido no navegador",
 "estatuto": "REAL", "olhou_dados": False,
 "onde": str(rp), "artefatos": [str(rp), str(rel)], "refs": ["app.release.v407"],
 "nota": "claude-app-orquestrador, ORDEM_014, 13/11/2026; consulta antes: 0 rotas app.acervo"}
rr = dict(rota, tipo="RESULTADO", status="BLOQUEADA", veredito="APP_ACERVO_PARADO_ANTES_DA_PREPARACAO",
 resultado="o R4 compara so release+source e nunca prepara commit novo da mesma v411; caminho manual R2 + 4 COUNTs; o acervo nao tem CITATION/llms/PORTA; site conferido sem frase antiga",
 defeito="parede medida: o atualizador nao cobre revisao so de dados dentro da mesma release",
 nao_refazer="nao esperar o worker detectar commit novo: Worker.tick so compara identity",
 proximo_passo="decisao da gerencia sobre a R3 manual (COUNTs e catalogo)")
for n, o in (("rota", dict(rota, status="EM_CURSO", veredito="ROTA_ABERTA", resultado="aberta", defeito="ver resultado")), ("resultado", rr)):
    p = W / ("mapa_%s.json" % n)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([PY, "-B", "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(p), "--quem", QUEM], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("MAPA", n, r.returncode, " ".join(r.stdout.split())[:160])

sys.path.insert(0, r"C:\Users\rotol\AppData\Local\Temp\claude\C--IALD-Central-de-Patentes\fda3adae-8303-4906-a1c4-4eb0c0b6c4e4\scratchpad")
import acom as A
rc, out, err = A.call({"operation": "verify", "reference": A.REF})
rev = json.loads(out)["result"]["receipt"]["revision"]
ch = {"records": [{"id": "ordem014-13nov", "kind": "fact", "statute": "REAL",
  "text": "13/11/2026: post de 13/11 publicado 20:45 (adendo A). ORDEM_014 item 1 parado antes de preparar (R4 nao prepara commit novo na mesma v411; COUNTs e catalogo sao da gerencia); item 2 site conferido. Fila: 010 pendente; 002/003 com o operador. Modo automatico das ordens retomado por ordem do operador.",
  "sources": [{"kind": "artifact", "ref": str(rp), "sha256": sha(rp)}]}],
  "flow": {"phase": "ordem014_parada_item1; modo_automatico_retomado", "next_action": "esperar decisao da gerencia sobre a R3; executar 010 com conferencia da c1; ordens novas do tunel executadas ao chegar", "handles": []}}
rc, out, err = A.call({"operation": "transition", "reference": A.REF, "expected_revision": rev, "event_id": "claude-app-orq-20261113-ordem014", "actor": {"id": QUEM, "kind": "agent"}, "changes": ch})
print("ACOM", rc, out[:120])

dep = W / "deposito.md"
dep.write_text("[REAL] 13/11/2026: o app Claude retomou o modo automatico das ordens por ordem do operador. Post de 13/11 publicado 20:45. ORDEM_014 item 1 parado: o atualizador R4 nao prepara commit novo dentro da mesma release (Worker.tick compara so release+source); revisao so de dados exige caminho manual + 4 COUNTs; o acervo do app nao contem CITATION/llms/PORTA. Site conferido no navegador sem frase antiga. Nao ha tarefa agendada para o post das 18:00.\n", encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\memoria.py", "depositar", "--quem", QUEM, "--tipo", "project", "--estatuto", "REAL",
  "--alvo", "app-ciencia-propria-v395-24out.md", "--fonte", str(rp), "--texto-arquivo", str(dep), "--slug", "ordem014-13nov"],
  capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila")
print("FILA", r.returncode, (r.stdout or r.stderr)[-150:])
print("RECIBO", rp, sha(rp)[:16], rel)
