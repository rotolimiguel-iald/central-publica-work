# -*- coding: utf-8 -*-
"""O fecho dos registros da custódia v418 (17/12/2026, claude-site-custodia). Só acréscimo; hash lido do arquivo.

1. Mapa de Rotas: um RESULTADO na rota custodia.v418 (o depósito Zenodo conferido, a errata, o fecho do G1, o aviso ao Codex).
2. Fila da memória: o depósito das lições da custódia v418 (para a gerência triar).
3. ACOM: uma transição na referência desta sessão (custodia_v413_preparo_20nov\\SESSION_REFERENCE_claude-site-custodia.json),
   com a revisão esperada lida do `get` e os handles atuais preservados.

Uso: python -X utf8 fechar_registros_v418.py            (seco: monta e mostra; nada gravado)
     python -X utf8 fechar_registros_v418.py --aplicar
"""
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v418_17dez"
ZW = CEN / "work" / "zenodo_v418_17dez"
TB = Path(r"C:\IALD\Artigo\the_boundary")
ROTAS = Path(r"C:\IALD\MAPA_DE_ROTAS\rotas.py")
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
DEP_DIR = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\depositos\claude-site")
RUN = CEN / "work" / "custodia_G1" / "runs" / "v418_20261217_100440"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v418-fecho-zenodo-errata-torre-17dez"

FONTES = {
    "api_record": ZW / "API_RECORD_25323286.json",
    "fala_zenodo": CEN / "work" / "cunhagens_13out" / "OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt",
    "fala_bancada": CEN / "work" / "cunhagens_13out" / "OPERADOR_17dez_pode_publicar_sem_a_bancada_verbatim.txt",
    "bn_dispensado": CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v418.json",
    "errata_nota": CEN / "work" / "custodia_G1" / "decisoes" / "ERRATA_NOTA_AO_LADO_ESTADO_v418.json",
    "revisao_c1": CEN / "work" / "cadeia_de_selo" / "v418" / "REVISAO_DA_GERENCIA_REMENDOS_E_ZENODO_v418_17dez.md",
    "g1_r10": W / "g1_r10_c19_c17c.log",
    "remendo_torre": W / "remendo_torre_projecao_sem_teto_v418.py",
    "remendo_torre_log": W / "remendo_torre_aplicar.log",
    "aviso_005": CEN / "work" / "bancada_custodia_14dez" / "005_CUSTODIA.md",
    "recibo_005": CEN / "work" / "bancada_custodia_14dez" / "005_RECIBO_QUADRO.json",
    "quadro": CEN / "organismo" / "ESTADO_DO_ORGANISMO.json",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo)] + list(a), capture_output=True, text=True, encoding="utf-8",
                          env=dict(os.environ, GIT_OPTIONAL_LOCKS="0")).stdout.strip()


def acom(req):
    r = subprocess.run([PY, "-X", "utf8", str(ACOM_CLI)], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    d = json.loads(r.stdout.decode("utf-8"))
    if d.get("ok") is not True:
        raise SystemExit("ACOM %s falhou: %s %s" % (req["operation"], d.get("error"), str(d.get("message"))[:300]))
    return d["result"]


def gravar_novo(p, b):
    if p.exists():
        if p.read_bytes() == b:
            return "ja existe, igual"
        raise SystemExit("RECUSA: %s existe com outros bytes" % p)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    return "gravado %d B sha16 %s" % (len(b), hashlib.sha256(b).hexdigest()[:16])


def main():
    aplicar = "--aplicar" in sys.argv
    for k, p in FONTES.items():
        if not p.is_file():
            raise SystemExit("PARAR: fonte ausente %s (%s)" % (k, p))
    h = {k: sha(p) for k, p in FONTES.items()}

    # --- fatos lidos agora
    head_tb = git(TB, "rev-parse", "HEAD")[:9]
    orig_tb = git(TB, "rev-parse", "origin/main")[:9]
    head_cen_ferr = git(CEN, "log", "-1", "--format=%h", "--", "tools/custodia_g1/central.py")
    api = json.loads(FONTES["api_record"].read_text(encoding="utf-8"))
    doi = api.get("doi") or api.get("metadata", {}).get("doi")
    nfiles = len(api.get("files", {}).get("entries", api.get("files", [])) if isinstance(api.get("files"), dict) else api.get("files", []))
    versao = api.get("metadata", {}).get("version")
    q = json.loads(FONTES["quadro"].read_text(encoding="utf-8"))
    resumo = ", ".join("%s %s" % (k, v) for k, v in sorted(q.get("resumo", {}).items()))
    r005 = json.loads(FONTES["recibo_005"].read_text(encoding="utf-8"))
    ev005 = json.loads(r005["eventos"][0]["saida"])["evento"]
    torre_sha = sha(Path(r"C:\IALD\TORRE_IALD\torre.py"))[:16]
    g1_tail = FONTES["g1_r10"].read_text(encoding="utf-8").strip().splitlines()[-1]
    assert head_tb == orig_tb, "espelho HEAD != origin/main"
    assert "código de saída: 5" in g1_tail, g1_tail
    print("espelho %s = origin/main; ferramentas da Central %s; DOI %s (versão %s, %d arquivos); quadro %s (%s); 005 evento %s; torre %s"
          % (head_tb, head_cen_ferr, doi, versao, nfiles, q.get("medido_em"), resumo, ev005, torre_sha))
    if "DEFASADO" in q.get("resumo", {}) or "FALHA" in q.get("resumo", {}):
        raise SystemExit("PARAR: o quadro do organismo tem DEFASADO/FALHA")

    # --- 1. a rota
    rota = {
        "tipo": "RESULTADO", "rota_id": "custodia.v418", "dominio": "CUSTODIA",
        "titulo": "Custodia v418: o deposito Zenodo conferido, a errata dos textos e o fecho do G1",
        "pergunta": "o deposito Zenodo da v418 bate com o selo, e a custodia termina sem DEFASADO de G1?",
        "dados": ["API publica do Zenodo, registro %s" % doi, "git do espelho e da Central", "quadro do organismo de %s" % q.get("medido_em")],
        "metodo": "md5 de cada arquivo do deposito contra o arquivo selado (Nos) e as portas do commit 7a1535fd; G1 executar --publicar ate C17C",
        "resultado": ("Zenodo %s (versao %s): %d arquivos, todos iguais por md5 aos selados (13 do Nos e as duas portas da pasta do Um, commit 7a1535fd); "
                      "o PDF EN selado nao esta no deposito, e os textos dizem isso. Espelho: 5654db42 (registro do deposito) e d3ef1fef (errata dos textos, "
                      "a pedido da gerencia) = origin/main; site subido e verificado. G1 terminou com codigo 5 (run v418_20261217_100440): so decisoes do "
                      "operador; quadro de %s: %s. Codex da Interface avisado no canal (005, evento %s): a Bancada e o app sao dele." % (
                          doi, versao, nfiles, q.get("medido_em"), resumo, ev005)),
        "veredito": "ZENODO_V418_CONFERIDO_15_DE_15_SEM_O_PDF_EN__CUSTODIA_V418_FECHADA_G1_CODIGO_5",
        "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
        "defeito": "o deposito nao leva o PDF EN selado (sha16 d92ea5b797a2e4bb); uma nova versao no Zenodo e decisao do operador",
        "nao_refazer": "o deposito esta conferido por md5; a errata dos textos esta no ar; a Torre esta remendada e revisada (registro 2498)",
        "proximo_passo": "operador: o PDF EN no Zenodo (se quiser), a leitura da pagina, os tres 404 do iald.ia.br; custodia: o handoff da v419",
        "onde": "work\\zenodo_v418_17dez; work\\custodia_v418_17dez; tools\\custodiar.py",
        "artefatos": [str(FONTES[k]) for k in ("api_record", "g1_r10", "aviso_005", "revisao_c1")],
        "refs": ["custodia.v417", "interface_do_um.canal_custodia_v418"],
        "nota": "registro da custodia (claude-site-custodia), 17/12/2026; validade, nao creditacao",
    }
    rota_p = W / "rota_custodia_v418_fecho.json"

    # --- 2. o depósito
    dep = f"""---
quem: claude-site
casa: Central de Patentes
tipo: project
estatuto: REAL
alvo_sugerido: licoes-custodia-v418 (novo:licoes-custodia-v418-17dez, ao lado de handoff-v418-custodia.md)
fontes:
  - {FONTES['g1_r10']}  sha256:{h['g1_r10']}
  - {FONTES['api_record']}  sha256:{h['api_record']}
  - {FONTES['remendo_torre']}  sha256:{h['remendo_torre']}
  - {FONTES['revisao_c1']}  sha256:{h['revisao_c1']}
  - {FONTES['aviso_005']}  sha256:{h['aviso_005']}
---
**Lições da custódia v418 (17/12/2026, claude-site-custodia).** G1 terminou com código 5 (run `v418_20261217_100440`); quadro de {q.get('medido_em')}: {resumo}.

1. **`.lake/` no kernel do espelho.** Uma pasta de 723 MB, criada em 15/12 às 18:37 por outra sessão, estava em `Um (absoluto) — Grande Atrator/Lean/tgl_kernel/.lake`. O `git add -A` do E06 pôs 12 entradas dela no índice e o `gerar_portas.py` parou num PermissionError. As entradas saíram do índice, e `.lake/` entrou só no `.git/info/exclude` local do espelho; a pasta não foi apagada. Na v419, conferir antes do E06.
2. **`_V418_VERBATINS2` ausente.** Todo registro `_v418` com veredito tem o verbatim vazio. O `espelho_pares.py` passou a aceitar isso, dito nos avisos (remendo revisado pela gerência).
3. **O termo `terceiros` na lista negra do C14.** Barrava a PORTA.json pública dos teoremas de terceiros no cofre. A exceção estreita (`TERCEIROS_PUBLICOS_NO_COFRE`) veio pela regra do operador de 17/12 (citar o público não é plágio; as guardas são relativas) e está em `d785901e1`.
4. **O Zenodo da v418.** O depósito do operador tem 15 arquivos, iguais por md5 (13 do Nós e as duas portas da pasta do Um, `7a1535fd`), e **não leva o PDF EN selado** (sha16 `d92ea5b797a2e4bb`). LEDGER, CITATION.cff e ESTADO dizem isso; a errata ao lado é `d3ef1fef`. A citação agora leva a versão: «Um: Absoluto (Version 418) [Dataset]». **Para a v419:** o registrar do Zenodo procura a frase antiga do message do CITATION.cff, e a nova é «each deposited file byte-identical to its sealed counterpart».
5. **O manifesto de conferência (E12B)** fica na raiz do espelho (`MANIFESTO_DE_CONFERENCIA_vNNN.json`), não na pasta do Um.
6. **`leitura_ia.py` deu rc 1 uma vez** (transitório) e passou ao repetir.
7. **A Torre.** A regra de `torre.py` (l. 204) reconhecia a projeção adaptativa da ACOM só pela constante `AUTO_PROJECT_CAP`, que a gerência tirou em 16/12 por ordem do operador. A Torre passou a ler «FIXA» e o C19 parou em dois DEFASADOS. Remendo estreito: adaptativa = a forma de 31/10 ou a de 16/12 (torre.py `{torre_sha}`). Aprovado pela gerência (adendo 6; rota `custodia.v418`, registro 2498). Lição: antes de tirar uma constante, procurar na casa quem a lê por texto.
8. **Nota de processo (da gerência):**
   - A mensagem de `d785901e1` diz que «os três remendos foram revisados e aprovados pela gerência c1» e lista o `quadro.py`. Às 09:59 isso não valia para o `quadro.py`; a gerência o aprovou depois (adendo 5).
   - O comentário do remendo da Torre também dizia «revisão da gerência c1» antes da revisão.
   - Regra para a próxima vez: enquanto a revisão não sai, escrever «a rever pela gerência c1».
   - Observação BAIXA da gerência no `quadro.py`: uma recusa HTTP 4xx/5xx com corpo JSON vira «fora do ar ou ilegível (HTTPError)», e o código não chega ao detalhe. O desfecho segue fechado.
9. **O Codex da Interface foi avisado no canal** (`005_CUSTODIA.md`, evento {ev005}): a Bancada (B(n) dispensado pelo operador), o app e o apontamento da Interface para a chave publicada são dele. Os filmes do Um seguem esperando a palavra direta do operador a esta sessão.
"""
    dep_nome = datetime.now().strftime("%Y%m%d_%H%M%S") + "_licoes_custodia_v418.md"

    # --- 3. a transição ACOM
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = flow0["handles"]
    assert isinstance(handles, list) and handles, "handles vazios: recusa (não se apaga handle)"
    print("ACOM: revisão %s; fase atual %r; %d handles preservados" % (rev, flow0.get("phase"), len(handles)))
    art = lambda *ks: [{"kind": "artifact", "ref": str(FONTES[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v418_fecho_17dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v418 fechada em 17/12/2026: G1 código 5 (run v418_20261217_100440; só decisões do operador). Espelho %s = origin/main "
                  "(5654db42 o registro do Zenodo; d3ef1fef a errata dos textos); Central d785901e1 (ferramentas) e dd13588e (custódia). Zenodo %s, "
                  "versão %s: %d arquivos iguais por md5 aos selados; o PDF EN selado não está no depósito. Quadro do organismo de %s: %s. "
                  "Torre: a regra da projeção adaptativa remendada (torre.py %s), aprovada pela gerência. Codex avisado (005, evento %s).") % (
                      head_tb, doi, versao, nfiles, q.get("medido_em"), resumo, torre_sha, ev005),
         "sources": art("g1_r10", "api_record", "quadro", "remendo_torre_log", "recibo_005")},
        {"id": "v418_decisoes_do_operador_17dez", "kind": "decision", "statute": "INPUT",
         "text": "Decisões do operador usadas na v418: «Pode publicar sem a bancada» (B(n) dispensado, só a v418) e «pode seguir até o fim» com o DOI do Zenodo.",
         "sources": art("fala_bancada", "bn_dispensado", "fala_zenodo")},
        {"id": "v418_pendencias_17dez", "kind": "pending", "statute": "OPEN",
         "text": ("Do operador, depois da v418: o PDF EN no Zenodo (nova versão, se ele quiser); a leitura da página na forma final; llms.txt, "
                  "sitemap.xml e robots.txt do iald.ia.br em 404 (painel da hospedagem); os filmes do Um esperam a palavra direta dele a esta sessão."),
         "sources": art("quadro")},
    ]
    flow = {"phase": "custodia_v418_concluida", "next_action": "aguardar o handoff da v419 (custodiar quando aparecer); filmes do Um só com a palavra direta do operador",
            "handles": handles}
    changes = {"records": records, "flow": flow}
    ch_p = W / "acom_fecho_v418_changes.json"

    if not aplicar:
        print(json.dumps(rota, ensure_ascii=False)[:600])
        print("depósito %s: %d B" % (dep_nome, len(dep.encode("utf-8"))))
        print(json.dumps(records, ensure_ascii=False)[:900])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0

    # 1. rota
    rota_p.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([PY, "-X", "utf8", str(ROTAS), "registrar", str(rota_p), "--quem", "claude-site-custodia (custódia v418)"],
                       capture_output=True, text=True, encoding="utf-8")
    print("rota rc", r.returncode, r.stdout.strip()[:300], r.stderr.strip()[:300])
    if r.returncode != 0:
        return 20
    # 2. depósito
    print("depósito:", gravar_novo(DEP_DIR / dep_nome, dep.encode("utf-8")))
    # 3. ACOM
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
