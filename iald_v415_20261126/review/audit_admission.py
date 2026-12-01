"""Replay the local fixtures and check the four COUNT receipts without sending requests."""
import hashlib
import json
import sys
from pathlib import Path

from audit_package_sources import B, REVIEW, m

sys.path.insert(0, str(m.R))
from iald_science_snapshot import ScienceSnapshot
import iald_app_providers as providers
import iald_kernel
from claude_profiles import HAIKU, SONNET
from claude_memory_package import load_package


def wire_hash(body):
    raw = (json.dumps(body, ensure_ascii=False, indent=2) + "\n").encode()
    return hashlib.sha256(raw).hexdigest()


def audit():
    c = Path(m.read(m.W / "CANDIDATE_REFERENCE.json")["directory"])
    pkg = c / "package"
    snap = ScienceSnapshot.capture(pkg / "release.json")
    identity = snap.check()
    assert identity == m.read(REVIEW / "PUBLIC_SOURCE_REVIEW.json")["identity"]
    receipts = {}
    for name in ("RECOVERY", "NOVIDADES", "NATIVE_ADMISSION", "SHARED_ADMISSION"):
        receipts[name] = m.read(B / (name + ".json"))
        assert receipts[name]["identity"] == identity
    for doc in receipts["RECOVERY"]["documents"]:
        offset = 0
        h = hashlib.sha256()
        while offset is not None:
            page = snap.fetch(doc["id"], offset, 50000)
            h.update(page["text"].encode())
            offset = page["next_offset"]
        assert h.hexdigest() == doc["sha256"]
    assert len(snap._documents) == len({r["id"] for r in receipts["RECOVERY"]["documents"]})
    messages = [{"role":"user", "content":"Qual a versão científica carregada?"}]
    tools = iald_kernel.tool_definitions()
    native = receipts["NATIVE_ADMISSION"]
    selection = snap.pre_retrieve(messages, max_bytes=20000)["prompt"]
    payload = {"model":"local", "messages":[{"role":"system", "content":snap.native_prefix + selection}, *messages],
               "tools":tools, "max_tokens":4096}
    assert len(selection.encode()) == native["retrieved_bytes"] and wire_hash(payload) == native["request_sha256"]
    assert native["effective_window"] == min(native["configured_window"], native["serving_window"])
    room = native["effective_window"] - native["input_tokens"] - native["framing_allowance"] - native["output_reserve"]
    assert room >= 0 and native["output_reserve"] == payload["max_tokens"]
    shared = receipts["SHARED_ADMISSION"]["providers"]
    assert set(shared) == set(providers.MODELS)
    selection = snap.pre_retrieve(messages, max_bytes=120000)["prompt"]
    for name, spec in providers.MODELS.items():
        wire = providers.wire_messages(messages, snap.prefix + selection, provider=name)
        body = {"model":spec["model"], "messages":wire}
        if name != "kimi":
            body["tools"] = tools
        reserve = providers.output_budget(body, spec["output"])
        body["max_tokens"] = reserve
        row = shared[name]
        assert row["model"] == spec["model"] and row["window"] == providers.WINDOW
        assert wire_hash(body) == row["request_sha256"] and reserve == row["output_reserved"]
        assert providers.check_window(body,reserve) == row["input_utf8_bound"] and row["input_utf8_bound"] + reserve <= row["window"]
    o = m.read(B / "OPENAI_ADMISSION.json")
    assert o["release"] == identity and o["generation_calls"] == 0 and o["source"] == m.evidence(m.R / "iald_web_server.py")
    assert o["previous_release"]["release"] == "v413"
    for group in ("requests","previous_requests"):
        rows = {r["plan"]:r for r in o[group]}
        assert set(rows) == {"assinante","operador","gratuito"} and len(o[group]) == 3
        free = rows["gratuito"]
        assert free["admitted"] is False and "janela" in free["error"]
        for name in ("assinante","operador"):
            r = rows[name]
            assert r["admitted"] and r["complete"] and 0 < r["input"] <= r["window"] - r["output"]
    n = pkg / "native"
    replay = REVIEW / "COUNT_REPLAY_R1"
    replay_pre = m.read(replay / "PREFLIGHT.json")
    assert replay_pre == m.read(n / "PREFLIGHT.json") and replay_pre["identity"] == identity and replay_pre["generation"] is False
    counts = []
    for name, profile in (("haiku55",HAIKU),("sonnet",SONNET)):
        folder = n / name
        assert (replay / name / "prefix.md").read_bytes() == (folder / "prefix.md").read_bytes() == (pkg / "prefix.md").read_bytes()
        load_package(folder, science_snapshot=snap, expected_model=profile.model)
        budget = m.read(folder / "manifest.json")["budget"]
        for phase,metric in (("permanent","permanent_tokens"),("whole_request","request_input_tokens")):
            intent = folder / (phase + "_intent.json")
            row = m.read(intent)
            measured = m.read(folder / (phase + "_result.json"))
            assert row in replay_pre["requests"] and row["model"] == profile.model and row["phase"] == phase and row["package"] == name
            assert m.sha(intent) == measured["intent_sha256"] and 0 < measured["input_tokens"] == budget[metric]
            assert budget["ready"] and budget["fits"]
            counts.append(dict(model=profile.model, phase=phase, input_tokens=budget[metric], request_sha256=row["request_sha256"]))
    assert len(counts) == len(replay_pre["requests"]) == len({r["request_sha256"] for r in counts}) == 4
    return dict(identity=identity, documents=len(snap._documents), native_margin=room,
                native_input=native["input_tokens"], native_request=native["request_sha256"], shared=shared,
                openai=o["requests"], openai_previous=o["previous_requests"], counts=counts,
                source_receipts=[m.evidence(B / (name + ".json")) for name in (*receipts,"OPENAI_ADMISSION")],
                scope="Reconstituição offline dos pedidos COUNT, nativa e compartilhados. Contagens Claude e nativa lidas dos recibos. Configuração e contagens OpenAI conferidas no recibo sintético. A seleção e o histórico de um turno real podem variar.")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Verificação exige asserts habilitados")
    r = audit()
    m.write_new(REVIEW / "ADMISSION_REVIEW.json",r)
    print(r["native_margin"], [(i["model"], i["input_tokens"]) for i in r["counts"]])