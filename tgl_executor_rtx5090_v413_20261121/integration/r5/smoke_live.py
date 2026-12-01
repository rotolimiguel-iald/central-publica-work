"""Parent-only, after GPU3 installation. Two reordered counts and one scope-refusal probe."""
import http.client
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_installed as verify


def workload():
    formulas, answers = [], []
    for sample in range(512):
        for n in (31,25):
            length = 13 + sample % 7
            # Each signed unit fixes one distinct variable. Other variables are free.
            clauses = [[-(i+1) if sample & (1<<i) else i+1] for i in range(length)]
            formulas.append(dict(n=n,clauses=clauses))
            answers.append(1 << (n-length))
    return formulas,answers


def post(payload, config_sha):
    wire = json.dumps(payload,sort_keys=True,separators=(",",":"),allow_nan=False).encode("ascii")
    verify.require(len(wire) <= 2<<20,"Probe exceeds SAT request limit")
    connection = http.client.HTTPConnection("127.0.0.1",18777,timeout=120)
    try:
        connection.request("POST","/api/sat/count",body=wire,headers={
            "Content-Type":"application/json","X-SAT-Policy-SHA256":config_sha})
        response = connection.getresponse()
        raw = response.read((2<<20)+1)
        verify.require(len(raw) <= 2<<20 and response.headers.get_content_type()=="application/json",
                       "Unexpected smoke response format")
        return response.status,json.loads(raw,parse_float=verify.finite,parse_constant=verify.finite)
    finally:
        connection.close()


def private_field(value):
    private = {"host_preparation","preparation_scope","preparation_manifest_sha256","hits","misses",
               "evictions","charged_bytes","normalization_ms"}
    if isinstance(value,dict):
        return any(key in private or private_field(v) for key,v in value.items())
    return isinstance(value,list) and any(private_field(v) for v in value)


def check_batch(body,forms,answers,state):
    identity,cfg,config_sha,_ = state
    public = {"ok","origin","results","groups","limits","evidence","dll_sha256","input_sha256","policy_sha256",
              "timing_ms","canonical_at_delivery"}
    verify.require(set(body) <= public and body.get("ok") is True and verify.contracts(body["canonical_at_delivery"],identity)
                   and body["input_sha256"] == verify.json_pin(forms) and body["policy_sha256"] == config_sha
                   and body["dll_sha256"] == cfg["dll_sha256"] and not private_field(body), "Response identity or privacy")
    results = body["results"]
    verify.require(len(results) == len(forms) == len(answers) == 1024, "Wrong output length")
    for r,k in zip(results,answers,strict=True):
        verify.require(set(r) == {"K","j","mode"} and type(r["K"]) is int and type(r["j"]) is int and
                       (r["K"],r["j"],r["mode"]) == (k,4*k,"C"), "Exact ordered output mismatch")
    seen = []
    group_fields = {"n","mode","size","indices","reason","cuda_ms","native_plan_ms","native_wait_ms",
                    "permutation_sha256","sorting_bytes","max_width","memory_bytes"}
    for group in body["groups"]:
        indices = group["indices"]
        verify.require(set(group) <= group_fields and group["mode"]=="C" and type(group["size"]) is int and group["size"]==len(indices)==64 and
                       all(type(i) is int and 0<=i<len(forms) and forms[i]["n"]==group["n"] for i in indices),
                       "Invalid C64 group or index")
        seen.extend(indices)
    verify.require(sorted(seen)==list(range(len(forms))), "Missing or duplicated output index")
    return dict(ok=True, rows=len(forms),input_sha256=body["input_sha256"],
                ordered_K_sha256=verify.json_pin(answers),c64_groups=len(body["groups"]),private_fields_returned=False)


def probes(report,state,send):
    # Record intent before each dispatch. An exception stops the sequence without retrying.
    attempts = report["post_attempts"] = []
    attempts.append("scope_refusal")
    code,body = send(dict(formulas=[dict(n=0,clauses=[])],preparation_scope="untrusted"),state[2])
    verify.require(code==422 and body.get("erro")=="SAT_EXPECTED_FORMULAS" and
                   verify.contracts(body["canonical_at_delivery"],state[0]) and "results" not in body
                   and not private_field(body), "Injected scope was not specifically refused")
    report["checks"]["scope_refusal"] = dict(ok=True,http=code)
    forms,answers = workload()
    for label in ("original","reversed"):
        if label=="reversed":
            forms.reverse()
            answers.reverse()
        attempts.append(label)
        code,body = send({"formulas":forms},state[2])
        verify.require(code==200, "Smoke count returned HTTP "+str(code))
        report["checks"][label] = check_batch(body,forms,answers,state)
    verify.require(report["checks"]["original"]["input_sha256"] != report["checks"]["reversed"]["input_sha256"],
                   "Reordered input did not change")


def smoke(report):
    plan,old,rows = verify.release_inputs(report["plan_sha256"])
    state = verify.installed_identity(plan,old,rows)
    for path,row in rows.items():
        verify.require(verify.file_check(path,row["after"],row["bytes"])["ok"],"Installed file differs from approved plan")
    first = verify.windows(verify.PROCESS)
    verify.require(first["ok"],"Unexpected Bancada listener")
    status = verify.health(18777,"/api/sat/status",lambda b:dict(ok=verify.check_status(b,state)))
    verify.require(status["ok"],"Unexpected SAT status")
    report["checks"]["sat_status"] = status
    probes(report,state,post)
    last = verify.windows(verify.PROCESS)
    verify.require(last["ok"] and (last["pid"],last["created_utc"])==(first["pid"],first["created_utc"]),
                   "Bancada listener changed during probe")
    report["checks"]["listener"] = dict(ok=True,pid=last["pid"],created_utc=last["created_utc"])


if __name__ == "__main__":
    sys.exit(verify.run_cli(smoke,__doc__))
