"""Offline checks; bundle a byte-level receipt, never write the production tree."""
import difflib
import json
from pathlib import Path
import subprocess
import sys
import re
from build_acom import ROOT, APP, baseline, save_json, save, sha

stage = ["iald_pilot_wire.py","iald_wire_bases.py","iald_chat_jobs.py","app/iald_pilot_wire.mjs"]


def pinned():
    files = [ROOT / "stage" / name for name in stage]
    files.extend(path for folder in ("tests", "integration") for path in sorted((ROOT/folder).iterdir())
                 if path.is_file() and ".bak_" not in path.name)
    files.extend(ROOT / name for name in ("PACKS.json","BASELINE.json","BENCHMARK.json"))
    return {f.relative_to(ROOT).as_posix():sha(f.read_bytes()) for f in files}


def generate_diff():
    base = (APP/"app/iald.js").read_bytes().decode()
    src = base
    anchor1 = "      byteTransport = negotiated;"
    anchor2 = "    await verifyAccount(scope, signal);"
    anchor3 = "    const prepared = byteTransport"
    start, stop = src.index("  async function submit(record,"),src.index("  async function cancel(record)")
    assert src.count(anchor1) == 1 and src.count(anchor2,start,stop) == src.count(anchor3,start,stop) == 1
    frag = (ROOT/"integration/iald.js.fragment").read_text("utf-8")
    frag = frag[frag.index("    let prepared;"):].rstrip()
    def newline(index):
        return "\r\n" if src[src.index("\n",index)-1]=="\r" else "\n"
    i = src.index(anchor3,start)
    end = src.index(";",src.index(" : { body: fullJSON }",i)) + 1
    src = src[:i] + frag.replace("\n",newline(i)) + src[end:]
    j = src.index(anchor2,start)
    src = src[:j] + "    const wireSession = await verifyAccount(scope, signal);" + src[j+len(anchor2):]
    k = src.index("    }",src.index(anchor1) + len(anchor1)) + 5
    src = src[:k] + newline(k) + "    return session;" + src[k:]
    assert src.count("const wireSession =") == 1 and src.count("    return session;") > 0
    subprocess.run(["node","--input-type=module","--check"],input=src.encode(),check=True,cwd=ROOT)
    delta = "".join(difflib.unified_diff(base.splitlines(True),src.splitlines(True),
                    fromfile="a/app/iald.js",tofile="b/app/iald.js"))
    return delta.encode()


def check():
    ref = json.loads((ROOT/"BASELINE.json").read_bytes())
    assert baseline() == ref
    delta = generate_diff()
    if "--save" in sys.argv:
        save("integration/iald.js.diff",delta)
    else:
        assert (ROOT/"integration/iald.js.diff").read_bytes()==delta
    initial = pinned()
    for name in stage:
        if name.endswith(".py"):
            compile((ROOT/"stage"/name).read_bytes(),name,"exec")
    py = subprocess.run([sys.executable,"-B","-X","utf8","tests/test_server.py"],
                        cwd=ROOT,capture_output=True)
    if py.returncode:
        raise ValueError(py.stderr.decode("utf8","replace"))
    tests = re.findall(r"^(test_[a-zA-Z_]+) .* \.\.\. ok",py.stderr.decode(),re.M)
    assert len(tests) == 19
    js = subprocess.run(["node","tests/test_client.mjs"],cwd=ROOT,stdout=subprocess.PIPE,check=True)
    result = json.loads(js.stdout)
    assert len(result["passed"])==12 and baseline()==ref and initial==pinned()
    return dict(status="PASS_SYNTHETIC_ONLY",python=sys.version.split()[0],server=tests,
                client=result,artifacts=initial,baseline_unchanged=True,
                limits="No live network, accounts, model, store, app restart or hardware. Synthetic Flask gates and durable storage. Timing scenario only.")


if __name__ == "__main__":
    result = check()
    print(json.dumps({k:result[k] for k in ("status","client","baseline_unchanged")}))
    if "--save" in sys.argv:
        save_json("RESULTS_R2.json", result)

