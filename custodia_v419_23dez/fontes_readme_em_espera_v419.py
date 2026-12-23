# -*- coding: utf-8 -*-
r"""As três fontes do README da v419 (já aplicadas e conferidas pela gerência c1) saem do espelho durante o E03 e voltam depois,
byte a byte (claude-site-custodia, 23/12/2026).

Por quê: a pré-condição do E03 (tools\custodia_g1\espelho.py, _pre_e03) exige a árvore do espelho limpa, para que meio-trabalho
alheio não entre no commit. Estas três fontes não são alheias: são o trabalho do README da própria custódia, revisado pela c1, e
entram no commit custodia(v419), como nas v417 e v418. Nas versões anteriores elas eram mexidas depois do E03; aqui foram aplicadas
antes, para a c1 ler cedo. A guarda não muda: o E03 roda com a árvore limpa, e as fontes voltam depois dele, com os mesmos bytes.

Uso:
    python fontes_readme_em_espera_v419.py guardar   # copia os bytes para a pasta de espera, confere, e só então limpa a árvore
    python fontes_readme_em_espera_v419.py repor     # devolve os bytes, por temporário, e confere cada sha256
    python fontes_readme_em_espera_v419.py ver       # só mostra o estado
Sem --fazer, guardar e repor só mostram o que fariam."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
TB = Path(r"C:\IALD\Artigo\the_boundary")
ESPERA = Path(r"C:\IALD\Central de Patentes\work\custodia_v419_23dez\fontes_readme_em_espera")
MANIFESTO = ESPERA / "MANIFESTO.json"
# os sha16 que a gerência c1 conferiu (CONFERENCIA_C1_README_APLICADO_v419_23dez.txt e o registro ACOM da revisão 42)
FONTES = {
    "tools/readme_pinado/readme_template.md": ("rastreado", "7d9a14dadca36b9d"),
    "tools/readme_pinado/readme_partes/p_igual_np.md": ("rastreado", "dca359cc0afb4b40"),
    "tools/readme_pinado/readme_partes/luz_e_lorentz.md": ("novo", "8327810a1ea451ce"),
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*a):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("PARAR: git %s -> %s %s" % (" ".join(a), r.returncode, r.stderr.strip()))
    return r.stdout


def estado():
    st = git("status", "--porcelain=v1", "--untracked-files=all")
    print("git status do espelho:")
    print(st if st.strip() else "   (limpo)")
    for rel in FONTES:
        p = TB / rel
        print("  %-55s %s" % (rel, ("%d B %s" % (p.stat().st_size, sha(p.read_bytes())[:16])) if p.is_file() else "ausente"))
    if MANIFESTO.is_file():
        print("manifesto de espera:", MANIFESTO, len(MANIFESTO.read_bytes()), "B")
    return st


def guardar(fazer):
    st = estado()
    linhas = [l for l in st.splitlines() if l.strip()]
    esperadas = {" M " + r for r, (k, _) in FONTES.items() if k == "rastreado"} | {"?? " + r for r, (k, _) in FONTES.items() if k == "novo"}
    if set(linhas) != esperadas:
        raise SystemExit("PARAR: o espelho não está exatamente com as três fontes pendentes: %r" % linhas)
    man = {}
    for rel, (k, s16) in FONTES.items():
        b = (TB / rel).read_bytes()
        if sha(b)[:16] != s16:
            raise SystemExit("PARAR: %s tem sha16 %s, não o conferido pela c1 (%s)" % (rel, sha(b)[:16], s16))
        man[rel] = {"tipo": k, "tamanho": len(b), "sha256": sha(b)}
    if not fazer:
        print("SECO: guardaria", json.dumps(man, ensure_ascii=False, indent=1))
        return
    ESPERA.mkdir(parents=True, exist_ok=False)
    for rel, m in man.items():
        dst = ESPERA / rel.replace("/", "__")
        b = (TB / rel).read_bytes()
        tmp = dst.with_name(dst.name + ".tmp")
        tmp.write_bytes(b)
        os.replace(tmp, dst)
        if sha(dst.read_bytes()) != m["sha256"]:
            raise SystemExit("PARAR: a cópia de %s não confere" % rel)
    mb = (json.dumps({"schema": "iald.custodia.fontes_readme_em_espera/v1", "versao": "v419", "quem": "claude-site-custodia",
                      "por_que": "pré-condição do E03 (árvore limpa); as fontes voltam depois do E03 com os mesmos bytes",
                      "fontes": man}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    MANIFESTO.write_bytes(mb)
    print("copiado e conferido em", ESPERA)
    # só depois das cópias conferidas: a árvore volta ao HEAD
    git("checkout", "--", *[r for r, (k, _) in FONTES.items() if k == "rastreado"])
    for rel, (k, _) in FONTES.items():
        if k == "novo":
            (TB / rel).unlink()
    st2 = git("status", "--porcelain=v1", "--untracked-files=all")
    print("espelho depois:", "(limpo)" if not st2.strip() else st2)
    if st2.strip():
        raise SystemExit("PARAR: o espelho não ficou limpo")


def repor(fazer):
    man = json.loads(MANIFESTO.read_text(encoding="utf-8"))["fontes"]
    st = estado()
    for rel, m in man.items():
        src = ESPERA / rel.replace("/", "__")
        b = src.read_bytes()
        if sha(b) != m["sha256"]:
            raise SystemExit("PARAR: a cópia em espera de %s não confere" % rel)
        p = TB / rel
        if m["tipo"] == "novo" and p.exists():
            raise SystemExit("PARAR: %s já existe no espelho" % rel)
        if m["tipo"] == "rastreado":
            atual = p.read_bytes()
            cabeca = subprocess.run(["git", "-C", str(TB), "show", "HEAD:" + rel], capture_output=True).stdout
            if atual != cabeca:
                raise SystemExit("PARAR: %s mudou no espelho desde o HEAD; não sobrescrevo" % rel)
        if not fazer:
            print("SECO: reporia", rel, m["tamanho"], m["sha256"][:16])
            continue
        tmp = p.with_name(p.name + ".tmp_repor")
        tmp.write_bytes(b)
        if tmp.stat().st_size != m["tamanho"]:
            raise SystemExit("PARAR: tamanho do temporário de %s" % rel)
        os.replace(tmp, p)
        if sha(p.read_bytes()) != m["sha256"]:
            raise SystemExit("PARAR: %s não confere depois de reposto" % rel)
        print("reposto e conferido:", rel, m["tamanho"], m["sha256"][:16])
    if fazer:
        estado()


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "ver"
    fazer = "--fazer" in sys.argv
    if modo == "guardar":
        guardar(fazer)
    elif modo == "repor":
        repor(fazer)
    else:
        estado()
