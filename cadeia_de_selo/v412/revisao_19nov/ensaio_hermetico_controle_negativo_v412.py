# -*- coding: utf-8 -*-
"""Ensaio HERMETICO do controle negativo da v412 (so' no scratchpad): monta uma arvore-espelho com COPIAS de bytes de tudo o que o
conferidor le, reaponta a copia do conferidor (NOS, QUADRO) para dentro dela, e roda a COPIA do mutador ali. Nada e' escrito fora de R;
nenhum script real e' executado; o conferidor real nao roda. O AUT e' montado dos arquivos (sha16 e falas lidos, nada digitado)."""
import hashlib, json, os, shutil, subprocess, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cn412")
assert not os.path.exists(R), "a arvore de ensaio ja existe: " + R
WORK = r"C:\IALD\Central de Patentes\work"
CS = os.path.join(WORK, "cadeia_de_selo")
QUADRO_REAL = r"C:\IALD\PROGRAMA_IALD\eventos.jsonl"
NOS_REAL = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()


def copia(src, rel):
    dst = os.path.join(R, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    assert sha(src) == sha(dst), dst
    return dst


SRV = os.path.join("work", "cadeia_de_selo", "v412", "bancada_B3_servico")
for n in ("evento_c1_b3_v412.py", "recibo_parada_v412.py", "recibo_religamento_v412.py", "conferir_exigencias_servico_v412.py"):
    copia(os.path.join(CS, "v412", "bancada_B3_servico", n), os.path.join(SRV, n))
copia(os.path.join(CS, "v412", "bancada_B3_servico", "controle_negativo", "mutar_conferidor_v412.py"), os.path.join(SRV, "controle_negativo", "mutar_conferidor_v412.py"))
copia(os.path.join(CS, "v412", "ESPERADOS_v412.json"), os.path.join("work", "cadeia_de_selo", "v412", "ESPERADOS_v412.json"))
for n in ("RECIBO_PARADA_v411.json", "RECIBO_RELIGAMENTO_v411.json"):
    copia(os.path.join(CS, "v411", "bancada_B3_servico", n), os.path.join("work", "cadeia_de_selo", "v411", "bancada_B3_servico", n))
for n in os.listdir(os.path.join(CS, "v411", "bancada_B3")):
    if n.startswith("RECIBO_SINCRONIZACAO_v411_") and n.endswith(".json"):
        copia(os.path.join(CS, "v411", "bancada_B3", n), os.path.join("work", "cadeia_de_selo", "v411", "bancada_B3", n))
copia(os.path.join(NOS_REAL, "um.py"), os.path.join("Nos", "um.py"))
# o quadro de ensaio: so' os eventos que os recibos leem (a ordem e o que ela complementa), com os caminhos reapontados para as copias (os bytes copiados sao os mesmos: o sha256 do evento segue valendo)
evs = {}
for linha in open(QUADRO_REAL, encoding="utf-8"):
    linha = linha.strip()
    if linha.startswith("{"):
        try:
            e = json.loads(linha)
        except ValueError:
            continue
        if e.get("seq") in (1686, 1687):
            evs.setdefault(e["seq"], []).append(e)
assert sorted(evs) == [1686, 1687] and all(len(v) == 1 for v in evs.values()), {k: len(v) for k, v in evs.items()}
e87, e86 = evs[1687][0], evs[1686][0]
rel_ordem = os.path.relpath(e87["dados"]["recibo"], WORK); e87["dados"]["recibo"] = copia(e87["dados"]["recibo"], os.path.join("work", rel_ordem))
rel_diag = os.path.relpath(e86["dados"]["diagnostico"]["path"], WORK); e86["dados"]["diagnostico"]["path"] = copia(e86["dados"]["diagnostico"]["path"], os.path.join("work", rel_diag))
DIRETA_REL = os.path.join("iald_v412_20261119", "bench", "OPERADOR_19nov_execute_o_evento_1687_e_devolva_o_recibo_da_B21_verbatim.txt")
dir_c = copia(os.path.join(WORK, DIRETA_REL), os.path.join("work", DIRETA_REL))
qd = os.path.join(R, "PROGRAMA_IALD", "eventos.jsonl"); os.makedirs(os.path.dirname(qd), exist_ok=True)
with open(qd, "w", encoding="utf-8", newline="\n") as fh:
    for e in (e86, e87):
        fh.write(json.dumps(e, ensure_ascii=False) + "\n")
# a copia do conferidor reapontada (so' NOS e QUADRO; V e V14 o mutador reaponta sozinho, para dentro de R)
cp = os.path.join(R, SRV, "conferir_exigencias_servico_v412.py"); t = open(cp, encoding="utf-8").read()
a_nos = 'NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")'; a_q = 'QUADRO = os.path.join("C:" + os.sep, "IALD", "PROGRAMA_IALD", "eventos.jsonl")'
assert t.count(a_nos) == 1 and t.count(a_q) == 1
t = t.replace(a_nos, "NOS = " + repr(os.path.join(R, "Nos"))).replace(a_q, "QUADRO = " + repr(qd))
with open(cp, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(t)
# o AUT, montado dos arquivos (o que a gerencia passara aos recibos)
apr = json.loads(open(e87["dados"]["recibo"], "rb").read().decode("utf-8"))["bench"]["answer"].strip()
q = e87["quando"]; data = "%s/%s/%s" % (q[8:10], q[5:7], q[0:4])
fala = open(dir_c, "rb").read().decode("utf-8").strip()
AUT = ("Autorização do operador de %s ao ciclo da Bancada da v412 (evento %d do quadro; recibo da resposta sha16 %s): «%s». "
       "Ao lado, a ordem direta do operador de %s (verbatim sha16 %s): «%s»." % (data, 1687, sha(e87["dados"]["recibo"])[:16], apr, data, sha(dir_c)[:16], fala))
open(os.path.join(R, "AUT_DO_ENSAIO.txt"), "w", encoding="utf-8").write(AUT + "\n")
env = dict(os.environ); env["V412_AUTORIZACAO_OPERADOR"] = AUT; env["V412_MUTAR_TEMP"] = os.path.join(R, "tmp")
r = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", os.path.join(R, SRV, "controle_negativo", "mutar_conferidor_v412.py")], capture_output=True, text=True, encoding="utf-8", env=env, cwd=R)
print("rc do mutador:", r.returncode)
print(r.stdout[-3000:])
print("stderr:", (r.stderr or "")[-2000:])
os.remove(os.path.join(R, "Nos", "um.py"))   # nao encher o disco: a copia de 50 MB so' servia ao sha16
print("AUT do ensaio:", AUT)
