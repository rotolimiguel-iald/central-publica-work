# -*- coding: utf-8 -*-
"""Fecho da custódia v412 desta sessão (claude-site-custodia, 19/11/2026), depois da 4ª subida do site:
(1) guarda as duas conferências independentes do ar (antes no rascunho da sessão) e as reexecuta, com saída em arquivo;
(2) inscreve a sessão na memória ACOM comum (init com a ordem do operador por bytes; request_id determinístico) e registra a etapa
    material por transition (q com fonte/estatuto, p com a próxima ação); confere o recibo por project;
(3) registra no Mapa de Rotas o achado do 403 por User-Agent (uma vez só).
Idempotente: o init reanexa a mesma referência, o transition com o mesmo event_id é replay, e a rota só entra se ainda não entrou."""
import hashlib, json, shutil, subprocess, sys, uuid
from pathlib import Path

PY = r"C:\Python314\python.exe"
W = Path(r"C:\IALD\Central de Patentes\work\arvore_v412_19nov")
RASCUNHO = Path(r"C:\Users\rotol\AppData\Local\Temp\claude\b4ca26c934d2167f\f50b1d05-8292-4283-87ca-6534734053b5\scratchpad")
SM = r"C:\IALD\MEMORIA_IALD\session_memory.py"
REF = Path(r"C:\IALD\Central de Patentes\work\custodia_v412_19nov\SESSION_REFERENCE_claude-site-custodia.json")
ORDEM = Path(r"C:\IALD\Central de Patentes\work\zenodo_v412_19nov\OPERADOR_19nov_publicado_no_zenodo_v412_verbatim.txt")
B21 = Path(r"C:\IALD\Central de Patentes\work\iald_v412_20261119\bench\OPERADOR_19nov_B21_salto_na_v413_verbatim.txt")
RUN = Path(r"C:\IALD\Central de Patentes\work\custodia_G1\runs\v412_20261119_130230")
LEITOR = Path(r"C:\IALD\Site\tgl\v3.0_bancada\revisoes\leitor_ia_20261119_v412.md")
PEND = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\revisao_19nov\PENDENCIAS_DO_MOLDE_PARA_O_BN_DA_v413.md")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# (1) as conferências do ar, guardadas e reexecutadas
saidas = {}
for nome_r, nome_w, saida in (("conferir_site_r4.py", "conferir_ar_r4.py", "CONFERENCIA_AR_r4.txt"),
                              ("sondar_403.py", "sondar_403_ua.py", "SONDAGEM_403_UA.txt")):
    dst = W / nome_w
    if not dst.exists():
        shutil.copy2(RASCUNHO / nome_r, dst)
    assert dst.read_bytes() == (RASCUNHO / nome_r).read_bytes(), "a cópia em work difere do rascunho: " + nome_w
    r = subprocess.run([PY, "-X", "utf8", "-I", str(dst)], capture_output=True, timeout=600)
    txt = r.stdout.decode("utf-8", "replace")
    assert r.returncode == 0, (nome_w, r.returncode, r.stderr.decode("utf-8", "replace")[-800:])
    (W / saida).write_bytes(r.stdout)
    saidas[saida] = txt
c = saidas["CONFERENCIA_AR_r4.txt"]
assert c.count("| IGUAL") == 5 and "DIFERENTE" not in c and "com .bak_/.tmp/.PARCIAL: 0 []" in c, "o ar não confere com o disco — PARAR"
assert c.count("fora do ar:") == 2 and "ATENÇÃO" not in c
s = saidas["SONDAGEM_403_UA.txt"]
assert "UA iald-custodia-g1, sem Cache-Control" in s and "HTTP 403" in s and s.count("HTTP 200") >= 3, "a sondagem mudou — reler antes de registrar"
print("conferências do ar guardadas e reexecutadas: 5/5 IGUAL; sondagem do 403 reproduzida")


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", SM], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s %s" % (req["operation"], r.returncode, out[-1500:], r.stderr.decode("utf-8", "replace")[-800:]))
    d = json.loads(out)
    return d.get("result", d) if isinstance(d, dict) else d


# (2) ACOM: init (a ordem do operador desta perna, por bytes) -> transition -> project
rid = str(uuid.uuid5(uuid.NAMESPACE_URL, "claude-site-custodia:custodia-v412:19nov2026"))
ini = sessao({"operation": "init", "objective_file": str(ORDEM), "objective_sha256": sha(ORDEM), "request_id": rid,
              "scope": {"house": "IALD", "principal": "luiz-antonio-rotoli-miguel"}, "actor": ATOR, "write_reference": str(REF)})
rev = ini["snapshot"]["revision"]
print("init: referência", REF.name, "| context", ini["reference"]["context_id"], "| revisão", rev)

art = lambda p: {"kind": "artifact", "ref": str(p), "sha256": sha(p)}
b21_txt = B21.read_text(encoding="utf-8").strip().splitlines()[-1].strip()
assert b21_txt.startswith("RESPOSTA DO OPERADOR:")
mudancas = {
    "records": [
        {"id": "v412.site.arvore_no_ar", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v412, 19/11/2026: a árvore da prova reemitida para a v412 (A_PROVA_DA_QG_TGL_arvore.md, documento declarado, fora do hash do "
                  "selo) está no espelho, com o título da v412 no raw do GitHub (sha256 %s…, igual ao espelho local), e o site subiu na 4ª tentativa: "
                  "E18 «SUBIDA VERIFICADA» às 13:36:15 (1989 s), E19 leitor R1 PASSA às 13:36:18. Conferência independente depois da subida: llms.txt, "
                  "llms-full.txt, read-brief.md, index.html e secoes/06 iguais ao disco por sha256; o manifesto de subida tem 1563 arquivos e nenhum "
                  ".bak_/.tmp; as cópias .bak do site dão 404 no ar. O selo não mudou; o gate não se moveu.") % sha(
                      r"C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator\A_PROVA_DA_QG_TGL_arvore.md")[:16],
         "sources": [art(RUN / "28_E18.json"), art(RUN / "29_E19.json"), art(LEITOR), art(W / "CONFERENCIA_AR_r4.txt"),
                     {"kind": "tool", "ref": str(W / "conferir_ar_r4.py"), "sha256": sha(W / "conferir_ar_r4.py")}]},
        {"id": "v412.site.nginx_403_user_agent", "kind": "fact", "statute": "REAL",
         "text": ("O servidor do site (nginx/1.24.0) devolve 403 aos User-Agent «iald-custodia-g1» e «Mozilla/5.0 (custody check)» e 200 à UA padrão do "
                  "urllib, a «tgl-site-v3-llms» e a uma UA de navegador (medido em 19/11/2026). Um 403 em toda conferência com essas UAs é filtro de "
                  "User-Agent, não queda do site nem subida falha; as conferências do site usam a UA das ferramentas do site. A regra do servidor não "
                  "foi lida (painel da hospedagem); só o efeito foi medido."),
         "sources": [art(W / "SONDAGEM_403_UA.txt"), {"kind": "tool", "ref": str(W / "sondar_403_ua.py"), "sha256": sha(W / "sondar_403_ua.py")}]},
        {"id": "v412.bn.salto_na_v413", "kind": "decision", "statute": "INPUT",
         "text": ("Decisão do operador sobre o B21 da Bancada Um (19/11/2026), lida dos bytes: %s. Não houve B21 na v412: a Bancada segue na B20-v411 "
                  "até o B(n) da v413 (salto v411 → v413). Quadro: evento 1689; Mapa de Rotas: seq 2174. O molde e as pendências para o B(n) da v413 "
                  "estão no documento citado; a gerência c1 faz UMA revisão independente do molde final antes de qualquer execução.") % b21_txt,
         "sources": [{"kind": "operator", "ref": str(B21), "sha256": sha(B21)}, {"kind": "document", "ref": str(PEND), "sha256": sha(PEND)}]},
        {"id": "v412.pendencias_do_operador", "kind": "pending", "statute": "OPEN",
         "text": ("Ao fim da custódia v412 restam decisões e atos do operador: no iald.ia.br, llms.txt, sitemap.xml e robots.txt dão 404 (subida pelo "
                  "painel da hospedagem); o app IALD segue com a ciência v411 (release v412); C19–C21 (sincronia da fila e do app, release do app, "
                  "contrato do JEV v412); o pedido ao suporte do GitHub para tirar do cache o commit removido do histórico da central-publica. O item "
                  "do B(n) que o handoff ainda lista já foi decidido pelo operador (registro v412.bn.salto_na_v413)."),
         "sources": [art(RUN / "RELATORIO.json")]},
    ],
    "flow": {"phase": "v412: custódia encerrada (claude-site-custodia)",
             "next_action": ("Nenhuma ação desta sessão. O B(n) roda na v413 pelo construtor da v413, depois da revisão única da gerência c1 "
                             "do molde final; as pendências abertas são do operador.")},
}
rec = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev,
              "event_id": "custodia-v412-site-arvore-no-ar-19nov", "actor": ATOR, "changes": mudancas})
print("transition:", {k: rec.get(k) for k in ("revision", "event_hash", "replayed") if k in rec})
pj = sessao({"operation": "project", "reference": str(REF)})
print("project: %d caracteres | orçamento %s (%s) | os 4 registros na projeção: %s" % (
    len(pj["text"]), pj.get("budget_chars"), pj.get("budget_mode"),
    all(i in pj["text"] for i in ("v412.site.arvore_no_ar", "v412.site.nginx_403_user_agent", "v412.bn.salto_na_v413", "v412.pendencias_do_operador"))))

# (3) Mapa de Rotas: o 403 por User-Agent (uma vez só)
marca = W / "ROTA_403_UA_REGISTRADA.txt"
if marca.exists():
    print("rota já registrada:", marca.read_text(encoding="utf-8").strip()[:200])
else:
    rota = {"tipo": "ROTA", "rota_id": "infra.site.nginx_403_por_user_agent", "dominio": "INFRAESTRUTURA",
            "titulo": "o servidor do site devolve 403 a certos User-Agent: não é queda do site",
            "pergunta": "por que uma conferência do site devolveu 403 em todos os arquivos logo depois de uma subida verificada?",
            "dados": ["teoriadagravitacaoluminodinamica.com (nginx/1.24.0), 19/11/2026, depois da subida E18 da v412"],
            "metodo": "a mesma URL (llms.txt) com cinco cabeçalhos diferentes; depois cinco arquivos do ar comparados por sha256 com o disco",
            "resultado": ("403 com «iald-custodia-g1» e «Mozilla/5.0 (custody check)»; 200 com a UA padrão do urllib, «tgl-site-v3-llms», UA de "
                          "navegador e Range; com «tgl-site-v3-llms», os cinco arquivos do ar iguais ao disco"),
            "veredito": "SITE_NO_AR__403_E_FILTRO_DE_USER_AGENT", "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
            "defeito": "a regra do servidor que filtra a UA não foi lida (painel da hospedagem); só o efeito foi medido",
            "nao_refazer": "403 em toda conferência feita com essas UAs é filtro de User-Agent, não queda nem subida falha",
            "proximo_passo": "conferências do site usam a UA das ferramentas do site («tgl-site-v3-llms»); ler a regra no painel só se o operador quiser",
            "onde": str(W / "sondar_403_ua.py"),
            "artefatos": [str(W / "SONDAGEM_403_UA.txt"), str(W / "CONFERENCIA_AR_r4.txt")],
            "refs": [], "nota": "o E18 e o leitor R1 da G1 não são afetados (usam outras UAs)"}
    jf = W / "rota_site_403_ua.json"
    jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"],
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
    print("rotas registrar rc %d: %s" % (r.returncode, out.strip()[-600:]))
    if r.returncode == 0:
        marca.write_text(out.strip()[-600:] + "\n", encoding="utf-8")
