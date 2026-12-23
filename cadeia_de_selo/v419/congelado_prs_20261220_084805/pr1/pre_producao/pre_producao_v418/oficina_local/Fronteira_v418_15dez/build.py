"""Compile the local frontier bridge without changing the canonical kernel."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys

here = Path(__file__).resolve().parent
reference = Path(r"C:\IALD\Central de Patentes\work\tres_zeros_estrela_v418_14dez\cota\LenteInteira_3_execution.json")
build = json.loads(reference.read_text(encoding="utf-8"))
lean = Path(build["lean"])
vao = Path(r"C:\IALD\Artigo\Chatgpt\Vao_v418_15dez")
palavra = Path(r"C:\IALD\Artigo\Chatgpt\Palavra_v418_15dez")
paths = [here, vao, palavra, build["paths"][7], build["paths"][0], *build["paths"][1:7], *build["paths"][8:]]
missing = [str(p) for p in paths if not Path(p).is_dir()]
if missing:
    raise RuntimeError("Missing Lean paths: " + repr(missing))
env = dict(os.environ, LEAN_PATH=os.pathsep.join(str(Path(p).resolve()) for p in paths))
stem = sys.argv[1] if len(sys.argv) == 2 else "Fronteira"
source = here / f"{stem}.lean"
result = subprocess.run([str(lean), "-o", f"{stem}.olean", source.name], cwd=here,
                        env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
log = result.stdout or b"(no output)\n"
(here / f"{stem}.log").write_bytes(log)
text = log.decode("utf-8")
receipt = {
    "rc": result.returncode,
    "lean": subprocess.check_output([str(lean), "--version"], text=True).strip(),
    "source": hashlib.sha256(source.read_bytes()).hexdigest(),
    "log": hashlib.sha256(log).hexdigest(),
    "olean": hashlib.sha256((here / f"{stem}.olean").read_bytes()).hexdigest()
             if result.returncode == 0 else None,
}
(here / f"{stem}.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
print(text, end="")
if result.returncode or "sorryAx" in text or ": error:" in text or "warning:" in text:
    raise SystemExit(1)
print(f"OK Fronteira418.{stem}", flush=True)
