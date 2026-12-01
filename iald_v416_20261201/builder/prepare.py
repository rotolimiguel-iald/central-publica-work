"""Run from the assigned mission with Python -B. Only the offline candidate is prepared."""
import ast
import hashlib
import os
import subprocess
import sys
from pathlib import Path
from build import WORK, vault, request_path, reference, pin, read, immutable, dump, request_receipt

def invoke(script,*args):
    subprocess.run([sys.executable,"-B","-X","utf8",str(WORK/script),*args],check=True)

def main():
    for script in sorted(WORK.glob("*.py")):
        ast.parse(script.read_bytes(),filename=str(script))
    invoke("build.py","preflight")
    invoke("preview.py")
    request_receipt()
    if not (vault/"CUSTODY_MANIFEST.json").is_file():
        if (WORK/"WAITING_CUSTODY.json").is_file():
            assert read(WORK/"WAITING_CUSTODY.json")["reference"]==pin(reference)
            print("AGUARDA_COFRE",vault/"CUSTODY_MANIFEST.json",flush=True)
            return 2
        info=read(WORK/"PUBLIC_INPUTS.json")
        receipt=read(WORK/"QUALIFIERS_PUBLIC.json")
        immutable(WORK/"WAITING_CUSTODY.json",dump({"status":"AGUARDA_COFRE","identity":info["identity"],
                  "reference":pin(reference),"expected_custody":str(vault/"CUSTODY_MANIFEST.json"),"expected_order":str(request_path),
                  "recorded_at_stage":"qualificadores públicos verificados antes do cofre",
                  "qualifiers":pin(WORK/"QUALIFIERS_PUBLIC.json"),"prefix_appendix":pin(WORK/"PREFIX_APPENDIX.txt"),
                  "bound_units":len(receipt["bound"]),"new_records":receipt["records"],
                  "scripts":[pin(p) for p in sorted(WORK.glob("*.py"))],"continue":[sys.executable,"-B","-X","utf8",str(Path(__file__).resolve())]}))
        print("AGUARDA_COFRE",vault/"CUSTODY_MANIFEST.json",flush=True)
        return 2
    invoke("build.py","build")
    invoke("qualify.py")
    invoke("verify.py")
    # Use only the existing local vocabulary of the installed tokenizer.
    cache=Path(r"C:\Users\rotol\AppData\Local\Temp\data-gym-cache")
    uri=b"https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
    if (cache/hashlib.sha1(uri).hexdigest()).is_file():
        os.environ["TIKTOKEN_CACHE_DIR"]=str(cache)
    invoke("admission.py")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
