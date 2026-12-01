# -*- coding: utf-8 -*-
r"""SO LEITURA. Conferencia independente da custodia: o um.py v413 sozinho reproduz a identidade selada?

Nao importa nem roda o motor, nao chama lake, nao grava em lugar nenhum. Le o motor por AST, refaz os dois hashes
(formal e mundo), le os blobs do espelho e avalia os itens de registro que olham a arvore formal.
claude-site-custodia, 22/11/2026.
"""
import ast
import builtins
import hashlib
import json
import math
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
E = r"C:\IALD\um_interface\native\engine"
NOS = "C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s"
R = r"C:\IALD\Artigo\the_boundary"
PREF = "Um (absoluto) \u2014 Grande Atrator/Lean/tgl_kernel/"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ler(p):
    with open(p, "rb") as f:
        return f.read()


def agregado(files):
    h = hashlib.sha256()
    for k in sorted(files):
        h.update(k.encode("utf-8"))
        h.update(files[k].encode("utf-8"))
    return h.hexdigest()


def conta(rel):
    partes = rel.split("/")
    n = partes[-1]
    return ".lake" not in partes[:-1] and n != "ExtrairDeps.lean" and (
        n.endswith(".lean") or n in ("lakefile.toml", "lean-toolchain", "README.md", "lake-manifest.json"))


motor = ler(os.path.join(E, "um.py"))
selo_b = ler(os.path.join(E, "um_absoluto_selo.json"))
nucleo_b = ler(os.path.join(E, "um_absoluto.json"))
selo = json.loads(selo_b.decode("utf-8"))
core = json.loads(nucleo_b.decode("utf-8"))["core"]
kf = core["kernel_formalization"]
print("A. insumos")
print("   um.py", sha(motor)[:16], "| no selo:", sha(motor) == selo["sha256"]["um.py"])
print("   nucleo", sha(nucleo_b)[:16], "| no selo:", sha(nucleo_b) == selo["sha256"]["um_absoluto.json"])
for n in ("um.py", "um_absoluto_selo.json", "um_absoluto.json"):
    print("   igual ao Nos:", n, ler(os.path.join(NOS, n)) == ler(os.path.join(E, n)))

src = motor.decode("utf-8")
mod = ast.parse(src)
defs = {}
for no in mod.body:
    nomes = []
    if isinstance(no, (ast.FunctionDef, ast.ClassDef)):
        nomes = [no.name]
    elif isinstance(no, ast.Assign):
        nomes = [t.id for t in no.targets if isinstance(t, ast.Name)]
    elif isinstance(no, ast.AnnAssign) and isinstance(no.target, ast.Name):
        nomes = [no.target.id]
    for n in nomes:
        defs.setdefault(n, []).append(no)

emb_src = ast.literal_eval(defs["_EMBEDDED_KERNEL_FILES"][0].value)
emb = {r: sha(c.encode("utf-8")) for r, c in emb_src.items() if conta(r)}

ns = {"os": os, "hashlib": hashlib, "sha_file": lambda p: sha(ler(p))}
exec(compile(ast.Module([defs["sha256_directory"][-1]], []), "sha256_directory", "exec"), ns)
nos = ns["sha256_directory"](os.path.join(NOS, "tgl_kernel"))
sel = kf["formal_files_sha256"]

print("B. hash formal")
print("   selado               ", kf["formal_source_hash"][:16], len(sel), "arquivos | agregado confere:", agregado(sel) == kf["formal_source_hash"])
print("   arvore do Nos hoje   ", nos["aggregate"][:16], len(nos["files"]), "arquivos")
print("   so o que o um.py cria", agregado(emb)[:16], len(emb), "arquivos (de %d embutidos)" % len(emb_src))
extra = sorted(set(sel) - set(emb))
print("   no selo e nao embutido:", [(k, sel[k][:16]) for k in extra])
print("   embutido e nao no selo:", sorted(set(emb) - set(sel))[:8], "| conteudo diferente:", [k for k in emb if k in sel and emb[k] != sel[k]][:8])
for k in extra:
    b = ler(os.path.join(NOS, "tgl_kernel", *k.split("/")))
    m = os.path.basename(k)[:-5]
    citam = [r for r, c in emb_src.items() if m in c]
    pares = re.findall(r"(?m)^#print axioms\s+(\S+)", b.decode("utf-8"))
    print("   extra %s: %d B, %d linhas #print, citado por %d fonte(s) embutida(s), fora do trio no nucleo: %s" % (
        k, len(b), len(pares), len(citam),
        [p for p in pares if not any((a == p or a.endswith("." + p)) and set(v) <= {"propext", "Classical.choice", "Quot.sound"}
                                     for a, v in kf["axiom_report"].items())]))

print("C. hash do mundo")
usa, fila = [], ["input_manifest", "sha_obj"]
while fila:
    n = fila.pop()
    if n in usa or n not in defs:
        continue
    usa.append(n)
    for no in defs[n]:
        locais = set()
        if isinstance(no, ast.FunctionDef):
            locais = {x.id for x in ast.walk(no) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)}
            locais |= {a.arg for a in no.args.args}
        for x in ast.walk(no):
            if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load) and x.id not in locais:
                fila.append(x.id)
print("   definicoes usadas:", sorted(usa))
corpo = sorted({id(no): no for n in usa for no in defs[n]}.values(), key=lambda no: no.lineno)
proib = ("open", "exec", "eval", "__import__", "compile", "input", "breakpoint", "exit", "quit")
b_ok = {k: v for k, v in vars(builtins).items() if k not in proib}
g = {"__builtins__": b_ok, "json": json, "hashlib": hashlib, "math": math}
exec(compile(ast.Module(corpo, []), "input_manifest", "exec"), g)


man_b = ler(os.path.join(NOS, "um_absoluto_manifest.md"))
print("   manifesto", sha(man_b)[:16], "| no selo:", sha(man_b) == selo["sha256"]["um_absoluto_manifest.md"])
blocos = re.findall(r"(?ms)^```json\r?$(.*?)^```", man_b.decode("utf-8"))
na_hora = [json.loads(b) for b in blocos if '"verdict_at_manifest_time"' in b]
assert len(na_hora) == 1, "bloco da interface no manifesto selado"
na_hora = na_hora[0]
iil = dict(core["interface_is_light"], verdict=na_hora["verdict_at_manifest_time"], ledger=na_hora["zero_ledger"], seals=na_hora["selo"].split(" . "))


def mundo(hf):
    k = dict(kf, formal_source_hash=hf)
    c = dict(core, kernel_formalization=k, interface_is_light=iil)
    w = g["input_manifest"](c, sha(motor))
    A, B = core["mode_A"], core["mode_B"]
    w["RESULT"] = {"M_A_kg": A["M_TGL_kg"], "M_B_kg": (B["M_TGL_kg"] if B else None), "beta": core["beta"], "alpha_obs": core["alpha"]}
    return g["sha_obj"](w)


rh = mundo(kf["formal_source_hash"])
print("   com o formal selado  ", rh[:16], "| igual ao result_hash:", rh == selo["result_hash"])
print("   com o formal limpo   ", mundo(agregado(emb))[:16])

print("D. espelho (blobs do HEAD)")
head = subprocess.run(["git", "-C", R, "rev-parse", "HEAD"], capture_output=True, check=True).stdout.decode().strip()
arv = subprocess.run(["git", "-C", R, "ls-tree", "-r", "-z", "HEAD"], capture_output=True, check=True).stdout.split(b"\0")
ids = {}
for ent in arv:
    if not ent:
        continue
    meta, cam = ent.split(b"\t", 1)
    cam = cam.decode("utf-8")
    if cam.startswith(PREF) and conta(cam[len(PREF):]):
        ids[cam[len(PREF):]] = meta.split()[2]
saida = subprocess.run(["git", "-C", R, "cat-file", "--batch"], input=b"".join(v + b"\n" for v in ids.values()), capture_output=True, check=True).stdout
pub, i = {}, 0
for rel in ids:
    j = saida.index(b"\n", i)
    tam = int(saida[i:j].split()[2])
    pub[rel] = sha(saida[j + 1:j + 1 + tam])
    i = j + 1 + tam + 1
junto = dict(emb, **{k: pub[k] for k in extra if k in pub})
print("   HEAD", head[:8], "| pasta Lean publicada:", agregado(pub)[:16], len(pub), "| igual ao selo:", pub == sel)
print("   um.py + o(s) extra(s) publicado(s):", agregado(junto)[:16], "| result_hash:", mundo(agregado(junto)) == selo["result_hash"])

print("E. itens de registro que olham a arvore formal inteira")
placar = {}
falham = []
for d in ast.walk(mod):
    if not isinstance(d, ast.Dict):
        continue
    ks = {k.value: v for k, v in zip(d.keys, d.values) if isinstance(k, ast.Constant) and isinstance(k.value, str)}
    if "caminho" not in ks or "op" not in ks:
        continue
    try:
        cam, op = ast.literal_eval(ks["caminho"]), ast.literal_eval(ks["op"])
        val = ast.literal_eval(ks.get("valor", ast.Constant(None)))
    except (ValueError, TypeError):
        continue
    if not isinstance(cam, list) or not cam or cam[0] != "formal_files_sha256":
        continue


    def aval(files):
        x = files if len(cam) == 1 else files.get(cam[1])
        if op == "igual":
            return x == val
        if op == "tamanho_maior_igual":
            return len(x) >= val
        if op == "tamanho_igual":
            return len(x) == val
        return "op?"


    r = (op, "arvore" if len(cam) == 1 else "arquivo", aval(sel), aval(emb), aval(junto))
    placar[r] = placar.get(r, 0) + 1
    if len(cam) == 1:
        falham.append((d.lineno, op, len(val) if isinstance(val, dict) else val, r[2], r[3], r[4]))
for r, n in sorted(placar.items(), key=str):
    print("   ", n, "x", r)
print("   (linha, op, pino, selado, so um.py, um.py + extra)")
for f in falham:
    print("   ", f)
