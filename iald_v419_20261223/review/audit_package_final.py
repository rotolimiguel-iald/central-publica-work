"""Read-only independent audit for a submitted v419 package. Never binds or accepts."""
import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

from audit_public import (APP, CATALOG, FILES, PUBLICATION, REFERENCE, REVIEW, WORK, audit, blob,
                          check, digest, evidence, hash_file, inside, public_path, read, unique)

BUILDER = WORK / "builder"
RECEIPT = REVIEW / "PUBLIC_REVIEW_R1.json"
CANDIDATES = APP / ".iald_runtime/science_update/candidates"
REVIEWER = "codex-revisor-independente-package-v419"
FIXTURE = [{"role": "user", "content": "Qual a versão científica carregada?"}]


def mission():
    cmd = [sys.executable, "-B", "-X", "utf8", "C:/IALD/MEMORIA_IALD/mission_cli.py"]
    payload = {"operation": "project", "reference": str(REFERENCE), "max_chars": 100000}
    p = subprocess.run(cmd, input=json.dumps(payload).encode(), capture_output=True, check=True)
    envelope = json.loads(p.stdout)
    check(envelope["ok"] is True, "Projeção da missão")
    result = envelope["result"]
    check(result["receipt"]["context_id"] == read(REFERENCE)["context_id"], "Contexto")
    tasks = result["projection"]["active"] + result["projection"]["settled"]
    task, = [t for t in tasks if t["id"] == "package"]
    return result, task


def page_hash(snap, ident):
    h = hashlib.sha256()
    offset = 0
    while True:
        page = snap.execute_tool("fetch_tgl", {"id": ident, "offset": offset, "max_chars": 50000})
        check(page["identity"] == snap.check() and page["offset"] == offset, ident)
        h.update(page["text"].encode())
        end = offset + len(page["text"])
        if page["next_offset"] is None:
            check(end == page["total_chars"], ident)
            return h.hexdigest()
        check(page["next_offset"] == end > offset, ident)
        offset = end


def science(c, report):
    from iald_science_snapshot import ScienceSnapshot
    pkg = c / "package"
    snap = ScienceSnapshot.capture(pkg / "release.json")
    ident = snap.check()
    commit = report["commit"]
    rows = report["sources"]
    manifest = read(pkg / "release.json")
    desc = read(c / "candidate.json")
    srcpath = inside(c / "source", "source_manifest.json")
    src = read(srcpath)
    check(Path(desc["source_manifest"]).resolve() == srcpath and desc["source_manifest_sha256"] ==
          manifest["source_manifest_sha256"] == hash_file(srcpath), "Manifesto do catálogo de fontes")
    check(ident["release"] == "v419" and ident["commit"] == src["source_commit"] == desc["commit"] == commit
          and ident["source_sha256"] == rows["program"]["sha256"] and ident["cluster_sha256"] ==
          rows["result"]["sha256"], "Identidade das fontes")
    for row in src["source_artifacts"]:
        path = inside(srcpath.parent, row["path"])
        check(path.stat().st_size == row["bytes"] and hash_file(path) == row["sha256"], row["path"])
    docs = snap._documents
    expected_docs = report["public_catalog_entries"]
    entries = unique(src["entries"], "id")
    check(set(entries) == set(expected_docs), "Cobertura de documentos públicos")
    check(set(docs) == set(entries) | {"programa_integral", "memoria_mae_integral", "nucleo_operacional_integral"},
          "Inventário documental")
    for key, row in entries.items():
        public = expected_docs[key]
        check(public_path(row["url"], commit) == public["path"] and docs[key]["url"] == row["url"] and
              docs[key]["sha256"] == row["public_sha256"] == public["sha256"] ==
              hash_file(inside(srcpath.parent, row["path"])), key)
    for key in FILES:
        row = src["published_evidence"][key]
        name = "evidence/" + key + Path(row["path"]).suffix
        check(public_path(row["url"], commit) == rows[key]["path"] and row["public_sha256"] ==
              rows[key]["sha256"] == hash_file(inside(pkg, name)) == hash_file(inside(srcpath.parent, row["path"])), key)
    check(docs["programa_integral"]["sha256"] == rows["program"]["sha256"], "Programa recuperável")
    for key, doc in (("mother_instruction", "memoria_mae_integral"), ("operational_core", "nucleo_operacional_integral")):
        check(docs[doc]["sha256"] == src[key]["sha256"], key)
    check(docs["memoria_mae_integral"]["sha256"] == read(CATALOG)["mother_instruction"]["sha256"], "Instrução-mãe")
    check(docs["nucleo_operacional_integral"]["sha256"] == ident["operational_core_sha256"], "Núcleo")
    proof = json.loads(blob(commit, rows["proof_manifest"]["path"]))
    formal = proof["formal_files_sha256"]
    check(set(snap.catalog.records) == set(formal), "Cobertura formal")
    for name, pin in formal.items():
        check(hash_file(inside(pkg / "kernel", name)) == pin, name)
    for row in src["published_evidence"]["hypothesis_sources"]:
        check(digest(blob(commit, public_path(row["url"], commit))) == formal[row["catalog_path"]], row["catalog_path"])
    core = json.loads(blob(commit, rows["result"]["path"]))["core"]
    topics = unique([u for u in snap._units if "json_pointer" in u], "label")
    check(set(topics) == set(core), "Cobertura dos tópicos")
    unique(snap._units, "id")
    for key in topics:
        u = topics[key]
        check(json.loads(u["text"]) == {"core": {key: core[key]}} and page_hash(snap, u["id"]) == u["sha256"], key)
    for key in report["added_records"]:
        hits = snap.execute_tool("search_tgl", {"query": key, "limit": 8})["results"]
        check(any(r["fetch_id"] == topics[key]["id"] for r in hits), "Busca " + key)
    for key, doc in docs.items():
        check(page_hash(snap, key) == doc["sha256"], key)
    check(all(e in docs["estado_atual_publico_integral"]["text"] for e in report["erratum"]), "Errata ao lado")
    h0 = core["h0dn_bg1_v411"]
    required = h0["ressalvas_secao8"] + h0["o_que_o_teste_nao_decide"]
    section, = [u for u in snap._units if u["document_id"] == "estado_atual_publico_integral"
                and u["text"].startswith("## The H0DN × BG1 test: the seven reservations")
                and all(s in u["text"] for s in required)]
    for u in snap._units:
        if re.search(r"(?<!\d)6[.,]11(?!\d)", u["text"]):
            check(re.search(r"(?<!\d)4[.,]38(?!\d)", u["text"]), u["id"])
        elif "h0dn" not in (u["text"] + u.get("label", "")).casefold():
            continue
        check(any(r["unit_id"] == section["id"] and r["sha256"] == section["sha256"] and
                  r["document_sha256"] == docs[section["document_id"]]["sha256"] and
                  r["url"] == docs[section["document_id"]]["url"] and r["required_for"] == "ANY_H0DN_USE"
                  for r in u.get("related_sources", [])), "Vínculo H0DN " + u["id"])
    required += [report["gate"], report["four_degrees"], 
                 "[OPEN]", section["text"], docs[section["document_id"]]["url"], *(topics[k]["id"] for k in report["added_records"])]
    for key in report["source_limits"]:
        required += [core[key]["estatuto"], core[key]["verdict"], *core[key]["limites"]]
    required += [report["clrs"][k] for k in ("library", "repository", "commit")]
    panel, = [u for u in snap._units if u["id"] == "readme_publico_integral_section_0"]
    required.extend([panel["text"], "QUALIFICADORES DO SELO v419", ident["source_sha256"],
                     "Dependência de terceiros herdada da v417, conforme o selo desta versão.",
                     json.dumps(report["clrs"], ensure_ascii=False)])
    check(len(h0["ressalvas_secao8"]) == 7 and len(h0["o_que_o_teste_nao_decide"]) == 5, "Sete ressalvas e cinco limites")
    for prefix in (snap.prefix, snap.native_prefix):
        check(len(prefix.encode()) <= 150000 and all(q in prefix for q in required), "Prefixo e ressalvas")
    jev = snap.jev_control
    check(ident["jev_sha256"] == hash_file(inside(pkg, manifest["jev_file"])) == hash_file(pkg / "jev.json")
          and jev["core_record"] == core["iald_executive_runtime"] and jev["result_sha256"] == ident["cluster_sha256"]
          and jev["proof_manifest_sha256"] == rows["proof_manifest"]["sha256"], "JEV")
    node, = [n for n in ast.parse(docs["programa_integral"]["text"].lstrip("\ufeff")).body
             if isinstance(n, ast.FunctionDef) and n.name == jev["source"]["symbol"]]
    check(jev["source"]["lines"] == [node.lineno, node.end_lineno], "Endereço do símbolo JEV")
    packet, meta = snap.routing_memory()
    check(meta["science_identity"] == ident and meta["packet_sha256"] == digest(packet.encode()), "Roteamento")
    check(desc["identity"]=={k:ident[k] for k in desc["identity"]} and set(desc["identity"])=={"release","commit","source_sha256"}, "Identidade da candidata")
    check(manifest["limits"]["provider_limits_unchanged"] is True and
          manifest["limits"]==read(Path(report["previous"]["release"]["path"]))["limits"], "Limites contratados")
    admitted=unique(read(c/"admitted.json")["files"],"name")
    coverage=unique(manifest["admitted_corpus_coverage"],"source_name")
    check(set(admitted)==set(coverage), "Correspondência do acervo admitido")
    for name,row in coverage.items():
        check(row["status"]=="PUBLIC_PINNED" and Path(admitted[name]["source"])==Path(desc["repository"])/row["path"]
              and digest(blob(commit,row["path"]))==row["sha256"], "Fonte admitida "+name)
    return snap


def four_counts(pkg, snap, *, pre_only=False):
    import iald_kernel, iald_fontes_publicas, iald_core_indexado, iald_app_memory
    from claude_context_snapshot import native_tools_sha256
    from claude_profiles import HAIKU, SONNET, context_budget, reasoning_parameters
    from claude_native_counter import native_count_parameters
    from iald_motor_claude import converter_pedido
    tools = (iald_kernel.tool_definitions() + iald_fontes_publicas.tool_definitions() +
             iald_core_indexado.tool_definitions() + iald_app_memory.tool_definitions())
    native = pkg / "native"
    pre = read(native / "PREFLIGHT.json")
    check(pre["endpoint"] == "https://api.anthropic.com/v1/messages/count_tokens" and
          pre["generation"] is False and pre["identity"] == snap.check(), "PREFLIGHT COUNT")
    requests = unique(pre["requests"], "request_sha256")
    check(len(requests) == 4, "Quatro COUNT distintos")
    used = {}
    for name, profile, effort in (("haiku55", HAIKU, "medium"), ("sonnet", SONNET, "high")):
        folder = native / name
        cert = None if pre_only else read(folder / "manifest.json")
        prefix = snap.prefix
        pin = digest(prefix.encode())
        check(hash_file(folder / "prefix.md") == pin and (pre_only or (pin == cert["prefix_sha256"] and
              cert["deployment"] == snap.check() and cert["model"] == profile.model)), name)
        cfg = SimpleNamespace(modelo=profile.model, max_saida=profile.default_output, cache_ttl="5m", esforco_claude=effort)
        prompt = [{"role": "system", "content": prefix}, {"role": "user", "content": "Explique o alcance documentado da " + snap.identity["release"] + "."}]
        body = converter_pedido(cfg, {"model": profile.model, "max_completion_tokens": profile.default_output,
                                     "messages": prompt, "tools": tools}, prefixo=prefix)
        params = reasoning_parameters(profile.model, profile.default_output)
        body.update(params)
        minimal = {"model": profile.model, "system": body["system"], "messages": [{"role": "user", "content": "."}], **params}
        counts = {}
        for phase, wire in (("permanent", minimal), ("whole_request", body)):
            sha = digest(json.dumps(native_count_parameters(wire), sort_keys=True, ensure_ascii=False).encode())
            intent = folder / (phase + "_intent.json")
            check((pre_only or read(intent) == requests[sha]) and requests[sha] == {"model": profile.model, "package": name, "phase": phase,
                  "prefix_sha256": pin, "request_sha256": sha}, "Intenção COUNT")
            if pre_only:
                used[sha]={"model":profile.model,"phase":phase,"prefix_sha256":pin,"package":name}
                continue
            result = read(folder / (phase + "_result.json"))
            tokens = result["input_tokens"]
            check(result["intent_sha256"] == hash_file(intent) and type(tokens) is int and tokens > 0, "Resultado COUNT")
            counts[phase] = tokens
            used[sha] = tokens
        if pre_only:
            continue
        budget = context_budget(profile.model, counted_model=profile.model, permanent_tokens=counts["permanent"],
                                request_input_tokens=counts["whole_request"], reserved_output_tokens=profile.default_output,
                                bounded_versioned=True)
        check(budget == cert["budget"] and budget["ready"] and budget["fits"] and
              cert["tools_sha256"] == native_tools_sha256(body["tools"][:7]), "Capacidade " + name)
    check(len(pre["requests"]) == len(used) and set(used) == set(requests), "Cobertura dos quatro COUNT")
    return used


def wire_hash(body):
    return digest((json.dumps(body, ensure_ascii=False, indent=2) + "\n").encode())


def admissions(snap, previous):
    from iald_app_providers import MODELS, WINDOW, check_window, output_budget, wire_messages
    from iald_kernel import tool_definitions
    shared = {}
    recovered = snap.pre_retrieve(FIXTURE, max_bytes=120000)["prompt"]
    for provider, spec in MODELS.items():
        note = "Modelo de inferência: "+spec["label"]+". Preserve o regime IALD e os estatutos das fontes. "
        note += r"Use LaTeX com delimitadores \( \) ou \[ \]. Nunca altere uma fórmula apenas para mudar sua apresentação."
        messages = wire_messages(FIXTURE, snap.prefix, note+recovered, provider=provider)
        check(snap.prefix in messages[0]["content"] and recovered in messages[0]["content"], "Contexto "+provider)
        payload = {"model": spec["model"], "messages": messages}
        if provider != "kimi":
            payload["tools"] = tool_definitions()
        reserve = output_budget(payload, spec["output"])
        payload["max_tokens"] = reserve
        bound = check_window(payload, reserve)
        check(bound <= WINDOW - reserve, "Limite por bytes " + provider)
        shared[provider] = {"model":spec["model"], "utf8_bound":bound, "reserve":reserve,
                            "window":WINDOW, "synthetic_request_sha256":wire_hash(payload)}
    from audit_routes import verify
    return {"shared_synthetic": shared, "other_routes":verify(snap, FIXTURE, recovered, previous)}


def local_execution():
    import os
    cache = Path("C:/Users/rotol/AppData/Local/Temp/data-gym-cache")
    if cache.is_dir():
        os.environ["TIKTOKEN_CACHE_DIR"] = str(cache)

    def guard(event, args):
        if event == "exec" and Path(args[0].co_filename).name.lower() in ("um.py", "program.py"):
            raise RuntimeError("Execução de ciência vedada")
        if event in ("socket.connect", "socket.getaddrinfo", "socket.bind"):
            raise RuntimeError("Auditoria sem rede, inclusive loopback")
        if event == "open" and isinstance(args[0], str):
            name = Path(args[0]).name.lower()
            if ".env" in name or "credential" in name or name.startswith(("iald_psion_state", "iald_stack_v7")) or name in ("owner.json", "um.pyc") or name.endswith((".sqlite", ".sqlite3", ".db")) or name == ".env" or name.startswith(".env.") or name in ("iald_stack_v7.py", "iald_psion_state.json"):
                raise RuntimeError("Arquivo confidencial fora da revisão")
            if args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
                raise RuntimeError("Auditoria somente leitura")
    sys.addaudithook(guard)


def plan(c, snap, previous):
    pkg = c / "package"
    manifest = read(pkg / "release.json")
    ident = snap.check()
    target = (APP / "canonical_releases" / ("v419_" + ident["manifest_sha256"][:16])).resolve()
    p = read(c / "install_plan.json")
    check(target.parent == (APP/"canonical_releases").resolve(), "Destino fora do diretório de releases")
    check(not target.exists() and p["target_name"] == target.name and p["identity"] == ident and
          p["historical_catalog_retained"] is True and p["runtime_updates"] is False and
          Path(p["mutable_pointer"]).resolve() == CATALOG, "Plano antes da troca")
    hist = inside(c, "historical_catalog.json")
    pointer = inside(c, "next_catalog.json")
    check(hist.read_bytes() == CATALOG.read_bytes() and read(hist)["selected_science_identity"] == previous, "Histórico")
    allowed = {}
    def add(rel):
        src = inside(pkg, rel)
        dst = (target / rel).resolve()
        check(dst.is_relative_to(target) and dst not in allowed, str(dst))
        allowed[dst] = src
    docs = {r["path"] for r in manifest["documents"]}
    proof = read(inside(pkg, "evidence/proof_manifest.json"))
    fixed = {"release.json", "mother.txt", "operational_core.md", "jev.json", "jev_control_v419.json", "units.json",
             "prefix.md", "native_prefix.md", "kernel/kernel_manifest.json", "kernel_verification.json",
             "evidence/program.py", "evidence/seal.json", "evidence/result.json", "evidence/proof_manifest.json"}
    expected = docs | {"kernel/" + n for n in proof["formal_files_sha256"]} | fixed
    actual = set(unique(manifest["artifacts"], "path")) | {"release.json"}
    check(actual == expected, f"Inventário de dados: {sorted(actual ^ expected)}")
    for rel in actual:
        add(rel)
    for name in ("haiku55", "sonnet"):
        for file in ("manifest.json", "prefix.md", "permanent_intent.json", "permanent_result.json",
                     "whole_request_intent.json", "whole_request_result.json"):
            add(f"native/{name}/{file}")
    allowed[target / hist.name] = hist
    allowed[CATALOG] = pointer
    seen = set()
    for row in p["files"]:
        dst = Path(row["destination"]).resolve()
        src = Path(row["source"]).resolve(strict=True)
        check(dst not in seen and allowed.get(dst) == src and row["bytes"] == src.stat().st_size and
              row["sha256"] == hash_file(src) and row["baseline"] == (hash_file(CATALOG) if dst == CATALOG else None),
              str(dst))
        seen.add(dst)
    check(seen == set(allowed) and len(seen) == len(p["files"]), "Plano incompleto")
    certs = unique(p["capacity_certificates"], "path")
    cert_paths = [pkg / "native" / name / "manifest.json" for name in ("haiku55", "sonnet")]
    check(certs == {str(f): evidence(f) for f in cert_paths}, "Certificados do plano")
    nxt = read(pointer)
    check(nxt["selected_science_identity"] == ident and nxt["science_snapshot"]["path"] == str(target / "release.json")
          and nxt["science_snapshot"]["sha256"] == ident["manifest_sha256"] and
          nxt["historical_catalog"]["path"] == str(target / hist.name) and nxt["historical_catalog"]["sha256"] == hash_file(hist)
          and nxt["jev_control"]["path"] == str(target / manifest["jev_file"])
          and nxt["jev_control"]["sha256"] == ident["jev_sha256"], "Ponteiro futuro")
    for name in ("haiku55", "sonnet"):
        row = nxt["science_snapshot"]["packages"][name]
        check(Path(row["path"]) == target / "native" / name and row["manifest_sha256"] ==
              hash_file(pkg / "native" / name / "manifest.json"), "Certificado " + name)
    check(nxt["operational_core"]["current_release"] == nxt["jev_control"]["release"] == ident["release"] and
          nxt["operational_core"]["release_source_sha256"] == ident["source_sha256"] and
          nxt["operational_core"]["sha256"] == ident["operational_core_sha256"], "Qualificação do catálogo")
    active = read(c / "expected_active.json")
    check(all(active[k] == previous[k] for k in ("release", "source_sha256")), "Baseline esperada")
    return len(allowed)


def custody(public):
    receipt = read(WORK / "CUSTODIA_CONFERIDA.json")
    vault = WORK.parents[1] / "vault/originals_copy/um_unificado_v419"
    manifest = vault / "CUSTODY_MANIFEST.json"
    check(receipt["manifest"] == evidence(manifest) and receipt["publication"] == evidence(PUBLICATION), "Custódia")
    cm = read(manifest)
    check(cm["version"] == receipt["versao"] == "v419" and cm["custodia"] and cm["mismatches"] == 0 and
          cm["gate"] == public["gate"] and cm["gate_quatro_degraus"] == public["four_degrees"], "Cofre/gates")
    entries = unique(cm["artifacts"], "file")
    recorded = {str(inside(vault, name)): r["sha256"] for name, r in entries.items()}
    check(recorded == {p: r["sha256"] for p, r in unique(receipt["files"], "path").items()} and
          len(entries) == cm["n_artifacts"] == receipt["total"] == receipt["ok"], "Inventário custodiado")
    check(all(hash_file(Path(path)) == pin for path, pin in recorded.items()), "Bytes do cofre")
    desc = read(CANDIDATES/"419"/"candidate.json")
    check(Path(desc["vault"]).resolve() == vault.resolve() and desc["custody_sha256"] == hash_file(manifest)
          and desc["seal_sha256"] == public["sources"]["seal"]["sha256"], "Candidato e cofre")
    for role, name in FILES.items():
        check(recorded[str(vault / name)] == public["sources"][role]["sha256"], role)
    return evidence(manifest)


def submitted(p, task):
    check(len(task["evidence"]) == len(unique(task["evidence"],"path")), "Evidências únicas")
    check(not p["projection"]["hold"] and task["status"] == "review_pending" and
          task["submitted_by"] and task["submitted_by"] != REVIEWER, "Aguarda submit independente")
    sub = read(WORK / "PACKAGE_SUBMISSION.json")
    check(sub["receipt"]["context_id"] == p["receipt"]["context_id"] and
          all(sub["task"][k] == task[k] for k in ("id", "epoch", "submitted_by", "evidence")), "Submissão vigente")
    ref = read(WORK / "CANDIDATE_REFERENCE.json")
    c = Path(ref["directory"]).resolve(strict=True)
    check(c == CANDIDATES.resolve()/"419" and c.parent == CANDIDATES.resolve() and ref["session_reference"] == evidence(REFERENCE) and
          ref["candidate_session_reference"] == evidence(inside(c, "SESSION_REFERENCE.json")) and
          (c / "SESSION_REFERENCE.json").read_bytes() == REFERENCE.read_bytes() and
          ref["original_order"] == evidence(WORK / "ORIGINAL.txt"), "Origem")
    reqfile = inside(c, "REVIEW_REQUEST_V419.json")
    req = read(reqfile)
    check(req["requirement"] == "package" and req["status"] == "REVIEW_PENDING" and Path(req["candidate"]) == c and
          Path(req["reference"]) == c / "SESSION_REFERENCE.json" and ref["manifest"] == evidence(c / "package/release.json")
          and req["identity"]["manifest_sha256"] == ref["manifest"]["sha256"] and
          ref["commit"] == req["identity"]["commit"] == read(PUBLICATION)["remote_main"], "Pedido")
    final = unique(req["final_pins"], "path")
    expected = {"candidate.json", "SESSION_REFERENCE.json", "package/release.json", "package/jev_control_v419.json",
                "source/source_manifest.json", "install_plan.json", "historical_catalog.json", "next_catalog.json",
                "expected_active.json", "package/native/PREFLIGHT.json"}
    for name in ("haiku55", "sonnet"):
        for file in ("manifest.json", "prefix.md", "permanent_intent.json", "permanent_result.json",
                     "whole_request_intent.json", "whole_request_result.json"):
            expected.add(f"package/native/{name}/{file}")
    check({str(c / rel) for rel in expected} <= set(final), "Pinos finais obrigatórios")
    check(len(expected) == len(final) == 22 and len(task["evidence"]) == 27, "Superfície da submissão")
    for path, row in final.items():
        check(row in task["evidence"] and row == evidence(inside(c, path)), "Pino final " + path)
    for f in (reqfile, PUBLICATION, WORK / "CUSTODIA_CONFERIDA.json", WORK / "CANDIDATE_REFERENCE.json",
              WORK / "PRESERVATION_BASELINE.json"):
        check(evidence(f) in task["evidence"], "Falta na submissão: " + f.name)
    return c, req


def main():
    p, task = mission()
    if task["status"] != "review_pending":
        print(json.dumps({"status": "AWAITING_REVIEWABLE_SUBMISSION", "task": task["status"],
                          "revision": p["receipt"]["revision"], "context_id": p["receipt"]["context_id"]}))
        return 2
    c, req = submitted(p, task)
    public = audit()
    check(public == read(RECEIPT), "Baseline alterada desde a revisão preliminar")
    cm = custody(public)
    local_execution()
    sys.path.insert(0, str(APP))
    snap = science(c, public)
    pre = read(REVIEW/"PRE_REVISAO_R1.json")
    check(pre["candidate_identity"] == snap.check() and pre["preflight"] == evidence(c/"package/native/PREFLIGHT.json"), "Candidata mudou desde a revisão prévia")
    check(snap.check() == req["identity"], "Identidade da submissão")
    count = four_counts(c / "package", snap)
    check(set(count)==set(pre["preflight_reconstructed"]), "Vínculo com pré-contagem")
    limits = admissions(snap, public["previous"]["identity"])
    n = plan(c, snap, public["previous"]["identity"])
    from audit_context import compare
    memory_cost = compare(c)
    approval = WORK/"ACEITE_CONTAGENS.json"
    certification = read(approval)
    ledger = read(WORK/"COUNTS.json")
    check(certification["preflight"] == evidence(c/"package/native/PREFLIGHT.json") and
          "count_tokens" in certification["escopo"] and "v419" in certification["texto"] and
          ledger["approval"] == evidence(approval), "Escopo das quatro contagens")
    results = {}
    for branch in ("haiku55", "sonnet"):
        for phase in ("permanent","whole_request"):
            f = c/"package/native"/branch/(phase+"_result.json")
            i = read(f.with_name(phase+"_intent.json"))
            results[str(f)] = (i["model"],phase,count[i["request_sha256"]],evidence(f))
    check(len(ledger["items"]) == 4 and results == {x["result"]["path"]:(x["model"],x["phase"],x["tokens"],x["result"])
          for x in ledger["items"]}, "Contagens do integrador")
    current, t = mission()
    check(t == task and current["receipt"]["revision"] == p["receipt"]["revision"], "Missão alterada")
    submitted(current, t)
    print(json.dumps({"status": "CHECKED_REQUIRES_REVIEWER_DECISION", "identity": snap.check(), "counts": count,
                      "admissions": limits, "memory": memory_cost, "files": n, "authorization":evidence(approval), "ledger":evidence(WORK/"COUNTS.json"), "custody_manifest": cm, "submission": evidence(WORK/"PACKAGE_SUBMISSION.json"),
                      "revision": p["receipt"]["revision"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    if not __debug__ or not sys.dont_write_bytecode:
        sys.exit("Execute com python -B e verificações habilitadas.")
    sys.exit(main())
