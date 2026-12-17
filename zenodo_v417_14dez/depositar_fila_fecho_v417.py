# -*- coding: utf-8 -*-
r"""Os dois depósitos na fila da memória sobre o fecho da custódia v417 (claude-site-custodia, 14/12/2026; molde:
work\zenodo_v413_21nov\depositar_fila_zenodo_v413.py): (1) o depósito Zenodo registrado; (2) as lições da custódia. Só a gerência c1 promove:
nada é escrito no MEMORY.md nem nos tópicos. Os números e os pinos são lidos dos recibos e do git aqui; sem --aplicar, só mostra."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
DEP = MEM / "fila" / "depositos" / "claude-site"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = CEN / "work" / "zenodo_v417_14dez"
WR = CEN / "work" / "readme_ia_13dez" / "v417"
WC = CEN / "work" / "custodia_v417_14dez"
DEC = CEN / "work" / "custodia_G1" / "decisoes"
PRIV = Path(r"C:\IALD\Central_publica\_registros_privados_v417")
VERB = CEN / "work" / "cunhagens_13out" / "OPERADOR_14dez_segue_a_publicacao_do_zenodo_v417_doi_25188940_verbatim.txt"
RUN_ZENODO = CEN / "work" / "custodia_G1" / "runs" / "v417_20261214_105602" / "RELATORIO.json"
RUN_FECHO = CEN / "work" / "custodia_G1" / "runs" / "v417_20261214_113130" / "RELATORIO.json"
agora = datetime.now().astimezone()
ts = agora.strftime("%Y%m%d_%H%M%S")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fonte(p):
    assert Path(p).is_file(), "fonte ausente: %s" % p
    return "  - %s  sha256:%s" % (p, sha(p))


def git(repo, *a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True)
    assert r.returncode == 0, (a, r.stderr[-300:])
    return r.stdout.decode("utf-8", "replace").strip()


reg = json.loads((W / "REGISTRO_APLICADO_v417.json").read_text(encoding="utf-8"))
med = json.loads((W / "MEDIDA_NO_AR_ZENODO_v417.json").read_text(encoding="utf-8"))
assert not med["diferem_do_local_ou_sem_200"]
log = git(TB, "log", "-12", "--format=%h %s", "--abbrev=8").splitlines()
ZEN = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("zenodo(v417):")]
CONFS = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("conferencia(v417):")]
ERR = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("errata(v417):")]
assert len(ZEN) == 1 and len(CONFS) == 2 and len(ERR) == 1
ZEN, CONF_DOI, ERR = ZEN[0], CONFS[0], ERR[0]
cen = git(CEN, "log", "-1", "--format=%h %s", "--abbrev=8")
assert cen.split(" ", 1)[1].startswith("ferramentas(14/12):")
CEN_FERR = cen.split()[0]
verb16 = sha(VERB)[:16]
quadro = json.loads((CEN / "organismo" / "ESTADO_DO_ORGANISMO.json").read_text(encoding="utf-8"))
res = quadro["resumo"]
acom = subprocess.run([r"C:\Python314\python.exe", "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"],
                      input=json.dumps({"operation": "get", "reference": r"C:\IALD\MEMORIA_IALD\sessions\custodia_v417_702baa7a.json"}).encode("utf-8"),
                      capture_output=True, timeout=300)
rev = json.loads(acom.stdout.decode("utf-8"))["result"]["revision"]
n_esp = sum(1 for m in med["medidas"] if m["onde"] == "espelho")
n_site = sum(1 for m in med["medidas"] if m["onde"] == "site")

cab = "---\nquem: claude-site\ncasa: Central de Patentes\ntipo: %s\nestatuto: REAL\nalvo_sugerido: %s\ndepositado_em: %s\nfontes:\n%s\n---\n"

corpo1 = """## 14/12/2026 — Zenodo: o depósito citável passa a ser a v417 (%(doi)s); a custódia v417 FECHOU

O operador depositou a v417 e avisou o DOI à custódia (fala por bytes em `work\\cunhagens_13out\\`, sha16 `%(verb16)s`). Registrado no espelho no commit `%(zen)s`; o manifesto de conferência com o DOI está no commit `%(conf)s` = origin/main; site subido e verificado.

**Fatos [REAL, lidos por script da API pública do Zenodo, do git e dos recibos]:**
- Registro «Um: Absoluto», versão «417», publicado em 2026-12-14, acesso aberto, Dataset; DOI de conceito `10.5281/zenodo.20999494` (o mesmo).
- Os **%(n)d arquivos** conferem por md5: %(nos)d com o Nós (`um.py` sha256 `702baa7a6266896c…`) e 2 portas da pasta «Um (absoluto) — Grande Atrator», as duas no commit `%(portas)s` (o do manifesto de conferência da v417).
- `CITATION.cff` cita a v417; a v416 (`10.5281/zenodo.24718254`) vira a versão anterior e a v415 passa a `an earlier Zenodo version`; o resumo traz a escada 25011/25011 e as 101670 declarações, lidas do README e do PRIMORDIAL. LEDGER com a entrada datada (só acréscimo); nota ao lado no ESTADO (`decisoes\\NOTA_AO_LADO_ESTADO_v417.json`); README, portas, `read-brief`, `llms`, `secoes/` e `LEITURA/` regerados por script.
- Site: E16 a E19 pela G1 (run `v417_20261214_105602`): subida verificada e leitor de IA. Medido no ar depois: %(pag)d páginas (%(esp)d do espelho, %(site)d do site) iguais às locais por sha256, todas com o DOI novo; o DOI da v416 só no `CITATION.cff` e no `ESTADO_ATUAL.md`, como versão anterior.
- A gerência c1 leu os quatro textos escritos pela custódia antes do push: sem objeção; duas precisões adotadas (as duas portas num commit só; a nota entra pelo gerador).
- Medida final (C19, quadro de %(qem)s): OK %(ok)d, INFO %(info)d, dispensado pelo operador %(disp)d, pendente do operador %(pend)d, nenhum defasado; no quadro, Zenodo = selo corrente. C17C: transição ACOM t3; revisão ACOM hoje %(rev)s. Rotas: `custodia.v417.zenodo_14dez` e `custodia.v417.errata_partes_e_revisao_14dez`.
- Central (privada): as ferramentas da custódia no commit `%(ferr)s` = origin/main.

**O que NÃO é da custódia e segue aberto:** do operador, a leitura da página na forma final, as respostas do RESPONDER_AQUI e os três arquivos do `iald.ia.br` (404); do executor (Codex), a Bancada na v417 e a Interface do Um apontada ao manifesto de conferência da v417. O `Acom_v17_mirror.py` público segue o antigo no `main` (decisão do operador, pela nota do signo).

**How to apply:** o depósito de uma versão futura repete `work\\zenodo_v417_14dez\\`: `conferir_registro_zenodo_v417.py`; `registrar_zenodo_v417.py` (seco, depois `--aplicar`); `gravar_nota_ao_lado_v417.py`; `regerar_superficies_v417.py` (sem o E13); `publicar_zenodo_v417.py`; depois `custodiar.py executar --publicar --ate E19`, que agora faz o E12B (o manifesto com o DOI) sozinha.
<!-- zenodo:v417:registrado -->
""" % {"doi": reg["doi"], "verb16": verb16, "zen": ZEN, "conf": CONF_DOI, "n": reg["n_arquivos"], "nos": reg["do_nos"], "portas": reg["portas_no_commit"],
       "pag": len(med["medidas"]), "esp": n_esp, "site": n_site, "qem": quadro["medido_em"], "ok": res.get("OK", 0), "info": res.get("INFO", 0),
       "disp": res.get("DISPENSADO_PELO_OPERADOR", 0), "pend": res.get("PENDENTE_OPERADOR", 0), "rev": rev, "ferr": CEN_FERR}
assert res.get("DEFASADO", 0) == 0 and res.get("FALHA", 0) == 0, res

corpo2 = """Lições da custódia v417 (14/12/2026, sessão site da Central). Os fatos estão nos recibos (`C:\\IALD\\Central_publica\\_registros_privados_v417\\`) e nas decisões (`work\\custodia_G1\\decisoes\\`).

1. O E03 exige a árvore do espelho limpa: um remendo em arquivo rastreado do espelho (o `tools/gerar_portas.py`), aplicado antes da primeira chamada, parou a G1. Remendo em arquivo do espelho entra depois do E03 e antes do E08, e tem de ser idempotente.
2. Dispensa de guarda só com a palavra do operador, por bytes. A guarda de permissões recusou gravar a dispensa do B(n) como leitura da custódia; a recusa estava certa, e a pergunta foi a ele (`BN_DISPENSADO_v417.json`).
3. O hospedeiro derruba leituras depois de duas leituras inteiras do site em seguida: oito GETs de vídeos iguais caíram, 280 MB entraram na fila, o SFTP caiu e a subida reverteu sozinha. O `subir_site.py` passou a insistir só em falha de transporte, com orçamento de espera, e a conferir pelo docroot (bytes e sha256) o arquivo com HEAD 200, tamanho igual e GET derrubado, sem reenviar. Teste em seco T1 a T11.
4. O C3 para quando a cadeia de selo sai de ±50%% da anterior (2.291 arquivos contra 494): examina-se, declara-se e relança-se; a cópia parcial do cofre se renomeia, não se apaga. Uma frase do meu exame recebeu errata ao lado (achado da gerência): os congelados guardam os ORIGINAIS da biblioteca de terceiros; o kernel guarda a forma INTEGRADA.
5. O C4 parou no S8 porque um registro antigo mudou de veredito de propósito (`arquivo_unico_v414`): proposta da custódia, revisão da gerência (construtor ≠ revisor), `SEMANTICA_CUSTODIA.rev1.json` no cofre. E o `_ja_c4` contava a existência do arquivo da medição: uma medição reprovada lia «já aplicado»; agora lê o resultado.
6. A v417 trouxe 850 módulos novos (161 da casa e 689 arquivos de CLRS-Lean) e o assunto do commit do espelho saiu com 28.314 bytes. A história não se reescreve sem ordem; o gerador ganhou teto de 12 nomes e conta a biblioteca de terceiros à parte.
7. A revisão independente das ferramentas achou uma frase PUBLICADA errada: «partes de até 80.000 bytes» valia para o conteúdo da parte, não para o arquivo (151 de 293 passavam). Errata nos geradores, espelho `%(err)s`, site subido. Número em frase publicada se mede no arquivo que o leitor baixa.
8. O rito do Zenodo depois da custódia: o E13 (`atualizar_dados_selo_site.py`) não roda de novo com o site já na versão corrente (pede o backup da própria versão); quem carimba os links do DOI no index é o E14; o manifesto de conferência precisa ganhar o DOI, e a G1 passou a ver isso sozinha (`_ja_e12b`).
9. As duas portas depositadas batem num commit só (`%(portas)s`): procurar o commit em que AS DUAS batem, não o primeiro de cada uma. E a hora do registro não diz de que estado os arquivos saíram: o registro foi criado 24 minutos depois do commit da errata e traz a `PORTA.json` de antes dela (precisão da gerência; eu tinha dito a ordem errada numa mensagem, nunca em texto publicado).
10. Fim de linha se mede nos bytes com Python (contar `\\r\\n`), não com `grep` no Git Bash, que contou CRLF num arquivo LF. E o heredoc do Bash colapsou barras invertidas mais duas vezes: os remendos falharam sem estrago porque cada troca exige uma ocorrência exata.
11. Para o molde da v418: a linha `citable deposit` do ESTADO traz a citação sem `(Version NNN)`, e a citação que o Zenodo emite traz.
<!-- custodia:v417:licoes -->
""" % {"err": ERR, "portas": reg["portas_no_commit"]}

f1 = [W / "CONFERENCIA_REGISTRO_ZENODO_v417.json", W / "registrar_zenodo_v417.py", W / "commit_espelho_zenodo_v417.txt", W / "MEDIDA_NO_AR_ZENODO_v417.json",
      VERB, DEC / "NOTA_AO_LADO_ESTADO_v417.json", RUN_ZENODO, RUN_FECHO]
f2 = [PRIV / "PENDENCIAS_E_NOTAS_DA_CUSTODIA_v417.md", DEC / "BN_DISPENSADO_v417.json", DEC / "CADEIA_DE_SELO_FORA_DA_FAIXA_v417.json",
      DEC / "ERRATA_AO_LADO_CADEIA_DE_SELO_v417.json", WR / "teste_subir_site_iguais_no_docroot.py", WR / "remendo_e12b_doi_do_deposito_v417.py",
      WC / "commit_ferramentas_14dez.txt"]
saidas = [("%s_zenodo_v417_registrado_e_custodia_fechada.md" % ts, cab % ("project", "handoff-v417-custodia.md", agora.isoformat(timespec="seconds"), "\n".join(fonte(p) for p in f1)) + "\n" + corpo1),
          ("%s_licoes_custodia_v417.md" % ts, cab % ("feedback", "novo:licoes-custodia-v417-14dez", agora.isoformat(timespec="seconds"), "\n".join(fonte(p) for p in f2)) + "\n" + corpo2)]
for nome, txt in saidas:
    b = txt.encode("utf-8")
    print("==== %s (%d B)" % (nome, len(b)))
    if not APLICAR:
        print(txt[txt.index("---\n", 4) + 4:][:900])
        continue
    p = DEP / nome
    if p.exists():
        sys.exit("já existe: %s" % p)
    tmp = p.with_suffix(".md.tmp")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        sys.exit("temporário truncado")
    tmp.replace(p)
    print("depositado", p.name, len(b), "B, sha16", sha(p)[:16])
if not APLICAR:
    print("MODO SECO (use --aplicar)")
