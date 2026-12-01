"""Compila uma pedra da oficina do Kimi com o lean.exe 4.31.0 sobre a caixa k411c.

Uso: python compilar_pedra.py <NomeDoModulo> [dir_extra_lean_path]

Log no formato da casa (FONTE/SHA256/LEAN/INICIO/FIM/RC/SAIDA) em build/<nome>.log
e recibo RESULTADO_<nome>.json ao lado da fonte.
"""
from pathlib import Path
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
WORKSHOP = ROOT.parent
LAKE = Path("C:/t/k411c/final/.lake")
LEAN = Path.home() / ".elan/toolchains/leanprover--lean4---v4.31.0/bin/lean.exe"
TRIO = {"propext", "Classical.choice", "Quot.sound"}


def lean_path(extra_first=()):
    libs = [
        *extra_first,
        ROOT / "build",
        LAKE / "build" / "lib" / "lean",
        *(p / ".lake" / "build" / "lib" / "lean" for p in sorted((LAKE / "packages").iterdir())),
        WORKSHOP / "candidatas_c1" / "build",
        WORKSHOP / "candidatas_c1" / "build_sobre_limpas",
    ]
    return os.pathsep.join(str(p) for p in libs if p.is_dir())


def parse_axioms(output: str):
    found = {}
    for line in output.splitlines():
        m = re.match(r"'([^']+)' depends on axioms: \[(.*)\]", line.strip())
        if m:
            found[m.group(1)] = [a.strip() for a in m.group(2).split(",") if a.strip()]
        m2 = re.match(r"'([^']+)' does not depend on any axioms", line.strip())
        if m2:
            found[m2.group(1)] = []
    return found


def main(name: str) -> int:
    source = ROOT / f"{name}.lean"
    extra = [Path(sys.argv[2])] if len(sys.argv) > 2 else []
    env = dict(os.environ, LEAN_PATH=lean_path(extra))
    version = subprocess.check_output([str(LEAN), "--version"], encoding="utf8").strip()
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    started_wall = datetime.datetime.now()
    t0 = time.monotonic()
    result = subprocess.run([str(LEAN), "-j", "2", "-o", f"build/{name}.olean", source.name],
                            cwd=ROOT, env=env, capture_output=True)
    dt = time.monotonic() - t0
    output = (result.stdout + result.stderr).decode("utf8", errors="replace")
    log = (
        f"FONTE: {source}\nSHA256: {digest}\nLEAN: {version}\n"
        f"INICIO: {started_wall:%Y-%m-%d %H:%M:%S}\nFIM: {datetime.datetime.now():%Y-%m-%d %H:%M:%S}\n"
        f"RC: {result.returncode}\nSAIDA:\n{output}"
    )
    (ROOT / "build" / f"{name}.log").write_text(log, encoding="utf8")
    axioms = parse_axioms(output)
    novos = {k: [a for a in v if a not in TRIO] for k, v in axioms.items()}
    novos = {k: v for k, v in novos.items() if v}
    receipt = {
        "fonte": str(source),
        "sha256_fonte": digest,
        "rc": result.returncode,
        "segundos_compilacao": round(dt),
        "lean": version,
        "avisos": [ln.strip() for ln in output.splitlines() if "warning:" in ln],
        "sorry": "sorryAx" in output or re.search(r"\bsorry\b", output) is not None,
        "axiomas_novos": bool(novos),
        "axiomas_por_teorema": axioms,
        "log": str(ROOT / "build" / f"{name}.log"),
        "olean": str(ROOT / "build" / f"{name}.olean") if result.returncode == 0 else None,
    }
    (ROOT / f"RESULTADO_{name}.json").write_text(
        json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf8")
    print(f"{name} | RC {result.returncode} | {dt:.1f}s", flush=True)
    print(output, flush=True)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
