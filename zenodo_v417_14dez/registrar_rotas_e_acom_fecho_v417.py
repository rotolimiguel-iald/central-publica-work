# -*- coding: utf-8 -*-
r"""As duas rotas do fecho da custódia v417 no Mapa de Rotas (o rito do Zenodo; a errata das partes da LEITURA com a revisão das ferramentas)
e a transição ACOM na referência da custódia v417, DEPOIS do C17C (t3) da G1 (claude-site-custodia, 14/12/2026; molde:
work\zenodo_v413_21nov\registrar_rota_e_acom_zenodo_v413.py). Consulta feita antes (rotas.py consultar "zenodo v417": 0 rotas; "custodia.v417":
a rota da G1). Os números vêm dos recibos e do git, lidos aqui; nada digitado de memória. Sem --aplicar, só mostra o que registraria."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = CEN / "work" / "zenodo_v417_14dez"
WR = CEN / "work" / "readme_ia_13dez" / "v417"
WC = CEN / "work" / "custodia_v417_14dez"
RUNS = CEN / "work" / "custodia_G1" / "runs"
REF = Path(r"C:\IALD\MEMORIA_IALD\sessions\custodia_v417_702baa7a.json")
VERB = CEN / "work" / "cunhagens_13out" / "OPERADOR_14dez_segue_a_publicacao_do_zenodo_v417_doi_25188940_verbatim.txt"
CONF = W / "CONFERENCIA_REGISTRO_ZENODO_v417.json"
COMMIT = W / "commit_espelho_zenodo_v417.txt"
MEDIDA = W / "MEDIDA_NO_AR_ZENODO_v417.json"
REG = W / "REGISTRO_APLICADO_v417.json"
RUN_ERRATA = RUNS / "v417_20261214_083459" / "RELATORIO.json"      # R12: a errata no site
RUN_ZENODO = RUNS / "v417_20261214_105602" / "RELATORIO.json"      # R13: E12B e o site com o depósito
RUN_QUADRO = RUNS / "v417_20261214_112743" / "RELATORIO.json"      # R14: C19, a medida final
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
for p in (REF, VERB, CONF, COMMIT, MEDIDA, REG, RUN_ERRATA, RUN_ZENODO, RUN_QUADRO):
    assert p.is_file(), "falta %s" % p


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(repo, *a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True)
    assert r.returncode == 0, (a, r.stderr[-300:])
    return r.stdout.decode("utf-8", "replace").strip()


# ---------- os fatos, lidos
reg = json.loads(REG.read_text(encoding="utf-8"))
med = json.loads(MEDIDA.read_text(encoding="utf-8"))
conf = json.loads(CONF.read_text(encoding="utf-8"))
assert not conf["inconsistentes"] and conf["n_arquivos"] == reg["n_arquivos"]
assert not med["diferem_do_local_ou_sem_200"], med["diferem_do_local_ou_sem_200"]
n_esp = sum(1 for m in med["medidas"] if m["onde"] == "espelho")
n_site = sum(1 for m in med["medidas"] if m["onde"] == "site")
assert all(m["doi_novo"] > 0 for m in med["medidas"]), "há página do ar sem o DOI novo"
com_anterior = sorted(m["arquivo"] for m in med["medidas"] if m["doi_anterior"] > 0)
log = git(TB, "log", "-12", "--format=%h %s", "--abbrev=8").splitlines()
c_zen = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("zenodo(v417):")]
c_conf = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("conferencia(v417):")]
c_err = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("errata(v417):")]
assert len(c_zen) == 1 and len(c_err) == 1 and len(c_conf) == 2, (c_zen, c_conf, c_err)
ZEN, CONF_DOI, ERR = c_zen[0], c_conf[0], c_err[0]            # o git log vem do mais novo: c_conf[0] é o manifesto com o DOI
assert git(TB, "rev-parse", "HEAD") == git(TB, "rev-parse", "origin/main") and not git(TB, "status", "--porcelain")
man = json.loads((TB / "MANIFESTO_DE_CONFERENCIA_v417.json").read_text(encoding="utf-8"))
assert man["doi"] == reg["doi"]
cen_head = git(CEN, "log", "-1", "--format=%h %s", "--abbrev=8")
assert cen_head.split(" ", 1)[1].startswith("ferramentas(14/12):"), cen_head[:60]
CEN_FERR = cen_head.split()[0]
assert git(CEN, "rev-parse", "HEAD") == git(CEN, "rev-parse", "origin/main")
subidas = sorted(p.name for p in (Path(r"C:\IALD\Site\tgl\v3.0_bancada\subidas")).iterdir() if re.fullmatch(r"20261214_\d{6}", p.name))
e18 = json.loads((RUN_ZENODO.parent / "18_E18.json").read_text(encoding="utf-8"))
assert e18["saida"]["veredito"] == "SUBIDA VERIFICADA" and e18["saida"]["nao_reenviados_iguais_no_docroot"] == 0
e18e = json.loads((RUN_ERRATA.parent / "18_E18.json").read_text(encoding="utf-8"))
assert e18e["saida"]["veredito"] == "SUBIDA VERIFICADA"
SUB_ERR, SUB_ZEN = subidas[-2], subidas[-1]
c19 = json.loads((RUN_QUADRO.parent / "00_C19.json").read_text(encoding="utf-8"))["saida"]["resumo"]
quadro = json.loads((CEN / "organismo" / "ESTADO_DO_ORGANISMO.json").read_text(encoding="utf-8"))
zq = [i for i in quadro["itens"] if i.get("superficie") == "Zenodo"]
assert len(zq) == 1 and zq[0]["estado"] == "OK", zq
print("fatos: espelho zenodo %s, manifesto com o DOI %s, errata %s | Central %s | subidas %s e %s | quadro %s | Zenodo no quadro: %s = %s"
      % (ZEN, CONF_DOI, ERR, CEN_FERR, SUB_ERR, SUB_ZEN, c19, zq[0]["achado"], zq[0]["esperado"]))

ROTAS = [
    {"marca": W / "ROTA_ZENODO_v417_REGISTRADA.txt", "arquivo": W / "rota_zenodo_v417.json", "rota": {
        "tipo": "ROTA", "rota_id": "custodia.v417.zenodo_14dez", "dominio": "CUSTODIA",
        "titulo": "o depósito Zenodo da v417 (%s) registrado no espelho, no manifesto de conferência, no site e na memória" % reg["doi"],
        "pergunta": "o depósito que o operador fez é byte a byte a v417 selada, e todas as superfícies citam o DOI novo?",
        "dados": ["a API pública do Zenodo (registro 25188940)", "o Nós (%d arquivos selados)" % reg["do_nos"],
                  "o the_boundary (as 2 portas da pasta do Um no commit %s)" % reg["portas_no_commit"]],
        "metodo": ("md5 de cada um dos %d arquivos do registro contra o disco e contra o commit; CITATION.cff e LEDGER (só acréscimo) por script; nota ao lado "
                   "no ESTADO; E05, E08, E14, E15 e E09 pelas funções da G1 (o E13 fica de fora: não roda de novo com o site já na versão corrente); os quatro "
                   "textos lidos pela gerência c1 antes do push; commit e push do espelho; E12B (o manifesto de conferência com o DOI) e E16 a E19 pela G1; "
                   "medida no ar por sha256 contra o local" % reg["n_arquivos"]),
        "resultado": ("%d/%d batem por md5; espelho %s (o registro) e %s (o manifesto de conferência com o DOI) = origin/main; site com subida verificada (%s) "
                      "e leitor de IA; no ar, %d páginas (%d do espelho, %d do site) iguais às locais, todas com o DOI novo; o DOI do depósito anterior (%s) só "
                      "em %s, como versão anterior; no quadro do organismo (C19, %s), Zenodo: versão depositada %s = selo corrente"
                      % (reg["n_arquivos"], reg["n_arquivos"], ZEN, CONF_DOI, SUB_ZEN, len(med["medidas"]), n_esp, n_site, med["versao_anterior"],
                         " e ".join(com_anterior), quadro["medido_em"], zq[0]["achado"])),
        "veredito": "REGISTRADO__%d_DE_%d_POR_MD5__ESPELHO_MANIFESTO_E_SITE_COM_O_DOI_DA_v417" % (reg["n_arquivos"], reg["n_arquivos"]),
        "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
        "defeito": "a Interface do Um (/um/ no site) ainda não aponta para o manifesto de conferência da v417: é do executor (Codex), fora da custódia",
        "nao_refazer": ("o caminho está em work\\zenodo_v417_14dez: conferir, registrar a seco e --aplicar, a nota ao lado, regerar (sem o E13), emendar as "
                        "portas num commit só, publicar, e depois a G1 até o E19, que agora faz o E12B sozinha quando o CITATION.cff já cita o depósito"),
        "proximo_passo": "a gerência promove os depósitos da fila; no molde da v418, a citação da linha do depósito no ESTADO com a versão, como o Zenodo emite",
        "onde": str(W), "artefatos": [str(CONF), str(COMMIT), str(VERB), str(MEDIDA), str(RUN_ZENODO), str(W / "registrar_zenodo_v417.py")],
        "refs": ["custodia.v417"], "nota": "um depósito é arquivo, não creditação; o depósito não move o gate"}},
    {"marca": WR / "ROTA_ERRATA_E_REVISAO_v417_REGISTRADA.txt", "arquivo": WR / "rota_errata_e_revisao_v417.json", "rota": {
        "tipo": "ROTA", "rota_id": "custodia.v417.errata_partes_e_revisao_14dez", "dominio": "CUSTODIA",
        "titulo": "errata da custódia v417 (as partes da LEITURA têm até 80.000 bytes de CONTEÚDO, não de arquivo) e a revisão independente das ferramentas",
        "pergunta": "a frase publicada sobre o tamanho das partes da LEITURA confere com os arquivos, e as ferramentas mudadas na custódia da v417 têm defeito?",
        "dados": ["os arquivos parte_*.md de LEITURA/ no the_boundary", "os diffs das ferramentas da custódia (tools\\custodia_g1 e v3.0_bancada\\tools)"],
        "metodo": ("revisão independente por agentes (três revisores e céticos; quem constrói não aprova); medida do tamanho de cada parte por script; troca "
                   "exata da frase nos três geradores; regeneração pelo laço do E08; commit e push do espelho; subida do site pela G1; segunda leitura, por "
                   "um revisor, dos remendos da tarde (E12B, a frase do subir_em_lotes.py, o comentário do subir_site.py)"),
        "resultado": ("medido antes da errata: 151 de 293 partes passavam de 80.000 B (a maior, 81.215 B): a frase valia para o conteúdo; errata publicada no "
                      "espelho %s e no site (subida %s, verificada); cinco achados médios sustentados e tratados (a frase; o _ja_c4 que contava a existência "
                      "do arquivo da medição; os moldes que despejavam a lista inteira dos módulos; a queda do HEAD, mantida conservadora de propósito; o "
                      "aviso dos não reenviados, que não chegava ao recibo); segunda leitura sem achado alto nem médio; ferramentas no git da Central %s"
                      % (ERR, SUB_ERR, CEN_FERR)),
        "veredito": "ERRATA_PUBLICADA__CINCO_ACHADOS_MEDIOS_TRATADOS__SEGUNDA_LEITURA_SEM_ACHADO_ALTO_NEM_MEDIO",
        "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
        "defeito": ("o assunto do commit 70b6fb00 do espelho tem 28.314 bytes (a lista inteira dos 850 módulos): a história não se reescreve sem ordem do "
                    "operador; o gerador ganhou teto daqui em diante"),
        "nao_refazer": ("os achados e os consertos estão em work\\readme_ia_13dez\\v417 (cada remendo com o porquê no cabeçalho e backup de bytes ao lado), no "
                        "teste em seco da subida (T1 a T11) e no commit das ferramentas da Central"),
        "proximo_passo": ("propostas não aplicadas: a natureza INTOCADO para a pasta de subida com NADA ENVIADO; o 0,012031 digitado na descrição do topo do "
                          "gerar_llms_site.py passar a ser calculado em runtime"),
        "onde": str(WR), "artefatos": [str(WR / "errata_partes_80000_patch.py"), str(WR / "remendo_achados_da_revisao_v417.py"),
                                         str(WR / "remendo_e12b_doi_do_deposito_v417.py"), str(WR / "teste_subir_site_iguais_no_docroot.py"),
                                         str(WC / "commit_ferramentas_14dez.txt"), str(RUN_ERRATA)],
        "refs": ["custodia.v417"], "nota": "errata em nome próprio da custódia; nenhuma destas mudanças move o gate"}},
]
for r in ROTAS:
    for a in r["rota"]["artefatos"]:
        assert Path(a).is_file(), "artefato ausente: %s" % a
    print("== rota %s\n   resultado: %s" % (r["rota"]["rota_id"], r["rota"]["resultado"]))


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s" % (req["operation"], r.returncode, out[-1500:]))
    d = json.loads(out)
    if d.get("ok") is False:
        sys.exit("session_memory %s recusou: %s" % (req["operation"], out[-1500:]))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
rev = g["revision"]
eventos = json.dumps(g, ensure_ascii=False)
print("ACOM: revisão %s | t3 da G1 presente: %s" % (rev, "t3" in eventos))
if not APLICAR:
    print("MODO SECO: nada foi registrado (use --aplicar)")
    sys.exit(0)
assert rev >= 3, "a transição t3 da G1 (C17C) ainda não rodou: revisão %s" % rev
for r in ROTAS:
    if r["marca"].exists():
        print("rota já registrada:", r["marca"].read_text(encoding="utf-8").strip()[:160])
        continue
    r["arquivo"].write_text(json.dumps(r["rota"], ensure_ascii=False, indent=1), encoding="utf-8")
    x = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(r["arquivo"]), "--quem", "claude-site-custodia"],
                       capture_output=True, timeout=300)
    out = x.stdout.decode("utf-8", "replace") + x.stderr.decode("utf-8", "replace")
    print("rotas registrar rc %d: %s" % (x.returncode, out.strip()[-300:]))
    if x.returncode != 0:
        sys.exit("o registro da rota %s falhou" % r["rota"]["rota_id"])
    r["marca"].write_text(out.strip()[-600:] + "\n", encoding="utf-8")

handles = list((g.get("p") or {}).get("handles", []))
for rid, run, res in (("g1-executar-v417-20261214_083459", RUN_ERRATA, "E16 a E19: a errata das partes da LEITURA no site (subida %s, verificada)" % SUB_ERR),
                      ("g1-executar-v417-20261214_105602", RUN_ZENODO, "E12B (o manifesto de conferência com o DOI, %s) e E16 a E19: o site com o depósito da v417 (subida %s, verificada)" % (CONF_DOI, SUB_ZEN)),
                      ("g1-executar-v417-20261214_112743", RUN_QUADRO, "C19: a medida final (%s)" % json.dumps(c19, ensure_ascii=False))):
    if not any(h.get("id") == rid for h in handles):
        handles.append({"id": rid, "status": "returned", "no_repeat": True, "resultado": res, "recibo": str(run), "recibo_sha256": sha(run)})
mud = {"records": [
    {"id": "v417.custodia.zenodo", "kind": "fact", "statute": "REAL",
     "text": ("14/12/2026: o operador depositou a v417 no Zenodo (%s) e avisou a custódia. Os %d arquivos do registro batem por md5 (%d com o Nós; as 2 portas "
              "da pasta do Um no commit %s). O espelho cita o DOI novo no commit %s (CITATION.cff, LEDGER só acréscimo, nota ao lado no ESTADO, superfícies "
              "regeradas pela G1) e o manifesto de conferência traz o DOI no commit %s; o site subiu de novo com subida verificada (%s) e leitor de IA. "
              "Medido no ar: %d páginas iguais às locais, todas com o DOI novo; o do depósito anterior só como versão anterior. A gerência c1 leu os quatro "
              "textos antes do push, sem objeção. Rota custodia.v417.zenodo_14dez. Um depósito é arquivo, não creditação; o depósito não move o gate."
              % (reg["doi"], reg["n_arquivos"], reg["do_nos"], reg["portas_no_commit"], ZEN, CONF_DOI, SUB_ZEN, len(med["medidas"]))),
     "sources": [{"kind": "operator", "ref": str(VERB), "sha256": sha(VERB)}, {"kind": "artifact", "ref": str(CONF), "sha256": sha(CONF)},
                 {"kind": "artifact", "ref": str(COMMIT), "sha256": sha(COMMIT)}, {"kind": "artifact", "ref": str(MEDIDA), "sha256": sha(MEDIDA)},
                 {"kind": "artifact", "ref": str(RUN_ZENODO), "sha256": sha(RUN_ZENODO)}]},
    {"id": "v417.custodia.errata_e_revisao", "kind": "fact", "statute": "REAL",
     "text": ("14/12/2026: errata em nome próprio da custódia: as partes da LEITURA têm até 80.000 bytes de CONTEÚDO, não de arquivo (medido antes da errata: "
              "151 de 293 partes passavam de 80.000 B); publicada no espelho %s e no site (subida %s, verificada). A revisão independente das ferramentas "
              "sustentou cinco achados médios, todos tratados; a segunda leitura, dos remendos da tarde, não achou defeito alto nem médio. As ferramentas da "
              "custódia estão no git da Central no commit %s. Rota custodia.v417.errata_partes_e_revisao_14dez." % (ERR, SUB_ERR, CEN_FERR)),
     "sources": [{"kind": "artifact", "ref": str(WR / "errata_partes_80000_patch.py"), "sha256": sha(WR / "errata_partes_80000_patch.py")},
                 {"kind": "artifact", "ref": str(WC / "commit_ferramentas_14dez.txt"), "sha256": sha(WC / "commit_ferramentas_14dez.txt")},
                 {"kind": "artifact", "ref": str(RUN_ERRATA), "sha256": sha(RUN_ERRATA)}]}],
    "flow": {"phase": "v417: custódia fechada (C17C), com o depósito Zenodo registrado, a errata publicada e as ferramentas no git da Central",
             "next_action": ("Nada pendente da custódia. Fora dela: a leitura da página, as respostas do RESPONDER_AQUI e os três arquivos do iald.ia.br são do "
                             "operador; a Bancada na v417 e a Interface do Um apontada ao manifesto da v417 são do executor (Codex). A v418 sai de "
                             "tools\\custodiar.py com a ordem que valer."),
             "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev, "event_id": "custodia-v417-zenodo-errata-e-fecho-14dez",
            "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev, t.get("revision"), str(t.get("event_hash"))[:16]))
