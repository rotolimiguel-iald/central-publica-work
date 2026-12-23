# -*- coding: utf-8 -*-
r"""Emenda ANTES do commit (17/12/2026, claude-site-custodia; precisão 1 da leitura da gerência c1, conferida aqui por medida própria): as duas
portas depositadas no Zenodo cabem num commit só. A PORTA.md depositada é a mesma em três commits seguidos do espelho (a custódia, o manifesto
de conferência e a errata); a PORTA.json depositada só existe no commit do manifesto de conferência. Logo o par depositado é exatamente o
estado da pasta do Um nesse commit, e a frase passa a dizer um commit só (um checkout reproduz as duas).
O que este script faz, tudo medido:
1. Lê do registro guardado (API_RECORD_25323286.json) o md5 das duas portas e acha, pelo git, o commit em que AS DUAS batem; confere pelo
   assunto que é o commit do manifesto de conferência da v418.
2. Troca, uma vez em cada arquivo, a frase dos dois commits pela frase do commit único: na description do depósito no CITATION.cff e na
   entrada nova do LEDGER.md (a última, ainda não commitada: nada publicado é reescrito).
3. Acrescenta o campo portas_no_commit ao REGISTRO_APLICADO_v418.json (o detalhe por porta fica).
Backup de BYTES antes de tocar; temporário, tamanho, os.replace. Sem --aplicar, só mostra."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import textos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
W = Path(__file__).resolve().parent
TB = Path(r"C:\IALD\Artigo\the_boundary")
V = "v418"
PASTA_UM = "Um (absoluto) \u2014 Grande Atrator"


def git(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(TB), *a], capture_output=True)
    return r.returncode, r.stdout


rec = json.loads((W / "API_RECORD_25323286.json").read_text(encoding="utf-8"))
zen = {f["key"]: f["checksum"].split(":", 1)[1] for f in rec["files"] if f["key"].startswith("PORTA")}
assert sorted(zen) == ["PORTA.json", "PORTA.md"], zen
reg_p = W / "REGISTRO_APLICADO_v418.json"
reg = json.loads(reg_p.read_text(encoding="utf-8"))
cm_md, cm_json = reg["portas"]["PORTA.md"], reg["portas"]["PORTA.json"]
# o commit em que as DUAS portas batem: procurado na história da pasta, do mais novo ao mais antigo
rc, out = git("log", "--format=%h", "--abbrev=8", "--", PASTA_UM + "/PORTA.json", PASTA_UM + "/PORTA.md")
assert rc == 0
ambos = []
for c in out.decode().split():
    ok = True
    for nome, h in zen.items():
        r2, b = git("show", "%s:%s/%s" % (c, PASTA_UM, nome))
        ok = ok and r2 == 0 and hashlib.md5(b).hexdigest() == h
    if ok:
        ambos.append(c)
assert ambos == [cm_json], ("as duas portas depositadas batem juntas em %s; esperado só o commit %s" % (ambos, cm_json))
UNICO = ambos[0]
assunto = git("log", "-1", "--format=%s", UNICO)[1].decode("utf-8", "replace").strip()
assert assunto.startswith("conferencia(%s):" % V), assunto[:80]
print("as duas portas depositadas batem por md5 no commit %s (%s)" % (UNICO, assunto[:70]))

TROCAS = [
    (TB / "CITATION.cff",
     "(PORTA.md as of commit %s, PORTA.json as of commit %s)" % (cm_md, cm_json),
     "(the two doors as of commit %s)" % UNICO),
    (TB / "LEDGER.md",
     "(`PORTA.md` as of commit `%s`, the custody commit of %s; `PORTA.json` as of commit `%s`, the commit of the conference manifest of %s)" % (cm_md, V, cm_json, V),
     "(the two doors as of commit `%s`, the commit of the conference manifest of %s)" % (UNICO, V)),
]
ts = time.strftime("%Y%m%d_%H%M%S")
novos = []
for p, a, b in TROCAS:
    raw = p.read_bytes()
    s = raw.decode("utf-8")
    assert s.count(a) == 1, (p.name, "a frase antiga aparece %d vez(es)" % s.count(a))
    if p.name == "LEDGER.md":
        i_ent = s.rindex("### The Zenodo deposit of %s" % V)
        assert s.index(a) > i_ent, "a frase não está na entrada nova do LEDGER"
        assert s.find("\n### ", i_ent + 10) == -1 and s.find("\n## ", i_ent + 10) == -1, "a entrada do depósito não é a última do LEDGER"
        _, head = git("show", "HEAD:LEDGER.md")
        assert raw.startswith(head.rstrip(b"\n")), "o LEDGER do disco não começa pelo LEDGER do HEAD: não é só acréscimo"
    s2 = s.replace(a, b, 1)
    if p.name == "LEDGER.md":
        ent = s2[s2.rindex("### The Zenodo deposit of %s" % V):]
        pin = json.loads((TB / PASTA_UM / "um_absoluto_selo.json").read_text(encoding="utf-8"))["sha256"]["um.py"]
        v = textos.portao(ent, conhecidos={pin[:16], pin}, rotulo="ledger:zenodo_%s" % V)
        assert not v, v
        _, head = git("show", "HEAD:LEDGER.md")
        assert s2.encode("utf-8").startswith(head.rstrip(b"\n")), "depois da troca o LEDGER deixaria de ser só acréscimo"
    else:
        import yaml
        y = yaml.safe_load(s2)
        assert y["version"] == V and y["doi"] == rec["doi"], (y["version"], y["doi"])
    print("%s: %d -> %d bytes | %s  ->  %s" % (p.name, len(raw), len(s2.encode("utf-8")), a, b))
    novos.append((p, raw, s2.encode("utf-8")))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
for p, raw, nb in novos:
    bak = p.with_name(p.name + ".bak_%s_zenodo_%s_portas_num_commit_so" % (ts, V))
    bak.write_bytes(raw)
    assert bak.read_bytes() == raw
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(nb)
    assert tmp.stat().st_size == len(nb)
    os.replace(tmp, p)
    assert p.read_bytes() == nb
    print("gravado", p.name, "| backup", bak.name)
raw = reg_p.read_bytes()
bak = reg_p.with_name(reg_p.name + ".bak_%s" % ts)
bak.write_bytes(raw)
reg["portas_no_commit"] = UNICO
reg["portas_no_commit_nota"] = "as duas portas depositadas batem por md5 neste commit (medido em %s); o detalhe por porta, em «portas», é o primeiro commit com os bytes de cada uma" % ts
nb = (json.dumps(reg, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
tmp = reg_p.with_name(reg_p.name + ".tmp")
tmp.write_bytes(nb)
assert tmp.stat().st_size == len(nb)
os.replace(tmp, reg_p)
print("REGISTRO_APLICADO_v418.json: portas_no_commit =", UNICO)
