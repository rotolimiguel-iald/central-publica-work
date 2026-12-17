"""Owner-only local delivery receipts for the existing task flow.

Only host code calls this module. No new callable tools, network, file generation,
tickets or execution. A digest is an integrity check, not a signature.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import json
import re
from urllib.parse import urlsplit

import iald_task_artifacts as formats
from iald_task_checks import (
    CheckFailure, document_metrics, inspect_bytes, inspect_reference, reopen, require, sha,
)


def _enabled(user, scope=None):
    try:
        if type(user) is not str or user != "luiz":
            return False
        if scope is not None and scope.owner != user:
            return False
        import iald_pilot
        if iald_pilot.allowed(user, "tools") is not True:
            return False
        return scope is None or bool(scope.authorize("task"))
    except Exception:
        return False


def _wire(value, *, sort=False):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=sort,
                      separators=(",", ":")).encode("utf-8")


def _receipt(category, status, **fields):
    body = dict(schema="iald.tools.v1", category=category, status=status,
                observed_utc=datetime.now(timezone.utc).isoformat(), **fields)
    return dict(body, receipt_sha256=sha(_wire(body, sort=True)))


def _valid(entry, scope, step=None):
    try:
        body = {k: v for k, v in entry.items() if k != "receipt_sha256"}
        return (body["schema"] == "iald.tools.v1" and body["task_id"] == scope.id
                and body.get("step_sha256") == step
                and entry["receipt_sha256"] == sha(_wire(body, sort=True)))
    except Exception:
        return False


def _measure(user, category, operation, scope=None, *, step=None):
    if not _enabled(user, scope):
        return None
    try:
        status, facts = operation()
    except CheckFailure as exc:
        status, facts = "NOT_VERIFIED", {"reason": exc.args[0]}
    except ImportError:
        status, facts = "NOT_VERIFIED", {"reason": "dependency_unavailable"}
    except Exception:
        # Library errors may include names or source lines. Do not echo them.
        status, facts = "NOT_VERIFIED", {"reason": "unavailable_or_inconsistent"}
    if not _enabled(user, scope):
        return None
    if scope is not None:
        facts["task_id"] = scope.id
    if step is not None:
        facts["step_sha256"] = step
    return _receipt(category, status, **facts)


def verify_artifact(store, user, artifact_id):
    """For the already authenticated and authorized artifact view. No ticket."""
    def measure():
        raw, meta = reopen(store, user, artifact_id)
        return "STRUCTURE_CHECKED", {"artifacts": [inspect_bytes(raw, meta)]}
    return _measure(user, "artifact", measure)


def verify_export(user, extension, raw):
    """For authorized host export bytes only, before constructing the response."""
    def measure():
        require(type(raw) is bytes and 0 < len(raw) <= formats.MAX_ARTIFACT_BYTES, "export_size")
        kind = {"txt": "text", "md": "markdown", "pdf": "pdf"}.get(extension)
        require(kind, "unsupported_export")
        return "STRUCTURE_CHECKED", dict(kind=kind, bytes=len(raw), sha256=sha(raw),
                                         checks=document_metrics(kind, raw), download_verified=False)
    return _measure(user, "document_export", measure)


def _observed_io(field):
    require(type(field) is dict and field.get("truncated") is False and field.get("redacted") is False,
            "partial_execution_evidence")
    raw = field["text"].encode("utf-8")
    require(type(field["original_bytes"]) is int and field["original_bytes"] == len(raw)
            and field["sha256"] == sha(raw), "execution_field_mismatch")
    return bool(raw.strip())


def _execution(scope, args, result):
    require(result.get("state") == "completed" and result.get("success") is True
            and result.get("dispatch_attempted") is True and result.get("error") is None
            and result.get("requires_continuation") is False
            and result.get("exact_code_execution_verified") is False
            and result.get("evidence_status") == "execution_observed", "execution_not_complete")
    refs = result["artifacts"]
    require(type(refs) is list and 3 <= len(refs) <= 11 and len({x["id"] for x in refs}) == len(refs)
            and refs[-1] == result["receipt_artifact"] and refs[-1]["filename"] == "execution.json",
            "execution_references")
    store, user = scope.store, scope.owner
    raw, meta = reopen(store, user, refs[-1]["id"], refs[-1])
    require(meta["kind"] == "json", "execution_receipt_format")
    durable = formats._load_json(raw)
    require(durable["schema_version"] == 1 and durable["execution_id"] == result["execution_id"]
            and re.fullmatch("[0-9a-f]{32}", durable["execution_id"])
            and all(durable[key] is True for key in (
                "response_received", "receipt_persisted", "success", "dispatch_attempted"))
            and durable["state"] == "completed" and durable["error"] is None
            and durable["requires_continuation"] is False and durable["stop_reason"] == "end_turn"
            and durable["evidence_status"] == "execution_observed"
            and durable["exact_code_execution_verified"] is False and durable["tool_errors"] == 0,
            "execution_receipt_mismatch")
    require(durable["evidence_truncated"] is False, "partial_execution_evidence")
    code_pin = sha(args["code"].encode("utf-8"))
    data_pin = sha(_wire(args["data"]))
    require(durable["code_sha256"] == code_pin == refs[0]["sha256"]
            and durable["data_sha256"] == data_pin == refs[1]["sha256"]
            and refs[0]["filename"] == "code.py" and refs[1]["filename"] == "data.json",
            "execution_input_mismatch")
    # The durable JSON includes the preceding execution.json revision, never its
    # own digest. All other references must agree with the current tool result.
    bound = [ref for ref in durable["artifacts"] if ref["name"] != "execution.json"]
    require(bound == [{k: v for k, v in ref.items() if k != "mobile_url"} for ref in refs[:-1]],
            "execution_artifact_mismatch")
    reports = [inspect_reference(store, user, ref) for ref in refs[:-1]]
    reports.append(dict(id=meta["id"], bytes=len(raw), sha256=sha(raw), kind="json",
                        checks={"execution_receipt": True}))
    require(len(durable["files"]) == len(refs) - 3 and
            durable["file_ids"] == [f["file_id"] for f in durable["files"]], "execution_output_count")
    for output, ref in zip(durable["files"], refs[2:-1]):
        require(output["name"] == ref["name"] and output["downloaded_sha256"] == ref["sha256"]
                and output["downloaded_bytes"] == ref["bytes"], "normalized_or_changed_output")
    ids = set()
    bash = set()
    for command in durable["commands"]:
        key = command["id"]
        require(key and key not in ids and command["name"] in
                ("bash_code_execution", "text_editor_code_execution"), "execution_command_mismatch")
        ids.add(key)
        if command["name"] == "bash_code_execution":
            bash.add(key)
        require(_observed_io(command["input"]["command"]), "empty_command")
    stdout, stderr = False, False
    require(bash and len(bash) == len(durable["results"]), "missing_execution_result")
    for entry in durable["results"]:
        require(entry["tool_use_id"] in bash and type(entry["return_code"]) is int
                and entry["return_code"] == 0, "execution_exit_mismatch")
        bash.remove(entry["tool_use_id"])
        stdout |= _observed_io(entry["stdout"])
        stderr |= _observed_io(entry["stderr"])
    require(stdout or durable["files"], "execution_without_output")
    return "EXECUTION_EVIDENCE_CHECKED", dict(
        artifacts=reports, code_sha256=code_pin, data_sha256=data_pin,
        zero_exit_results=len(durable["results"]), stdout_present=stdout, stderr_present=stderr,
        output_files=len(durable["files"]), executed_locally=False, exact_code_execution_verified=False,
        numeric_result_verified=False, tests_verified=False)


def review_step(scope, wire, result):
    """Use the original immutable task snapshot, not mutable executor arguments."""
    name, args = json.loads(wire)
    if name not in {"create_artifact", "read_task_artifact", "delegate_task", "execute_python"}:
        return None

    def measure():
        if name == "execute_python":
            return _execution(scope, args, result)
        if name == "read_task_artifact":
            ref = result["metadata"]
            require(ref["id"] == args["artifact_id"] and ref["sha256"] == result["source_sha256"]
                    and result["offset"] == args["offset"], "read_reference_mismatch")
            raw, meta = reopen(scope.store, scope.owner, ref["id"], ref)
            if result["status"] != "METADATA_ONLY":
                # The task reader uses universal newlines and UTF-8 without BOM stripping.
                text = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
                start, end = args["offset"], result["next_offset"]
                require(start < len(text) and end == min(start + 3500, len(text))
                        and result["total_chars"] == len(text) and result["text"] == text[start:end]
                        and result["status"] == ("PARTIAL" if end < len(text) else "COMPLETE_RANGE"),
                        "read_excerpt_mismatch")
            else:
                require(meta["kind"] in {"png", "pdf", "spreadsheet", "slides"}, "missing_excerpt")
            item = inspect_bytes(raw, meta)
            return "STRUCTURE_CHECKED", dict(artifacts=[item], excerpt_checked="text" in result)
        require(len(result["artifacts"]) == 1, "artifact_count")
        ref = result["artifacts"][0]
        if name == "delegate_task":
            require(result["status"] == "DRAFT_COMPLETED", "draft_not_returned")
            raw, meta = reopen(scope.store, scope.owner, ref["id"], ref)
            text = raw.decode("utf-8")
            require(meta["kind"] == "markdown" and text[:3500] == result["text"]
                    and result["total_chars"] == len(text) and result["partial"] is (len(text) > 3500)
                    and result["next_offset"] == min(len(text), 3500), "draft_excerpt_mismatch")
            return "DRAFT_ONLY", dict(artifacts=[inspect_bytes(raw, meta)], executed=False,
                                      content_verified=False)
        require(result["status"] == "generated", "file_not_generated")
        item = inspect_reference(scope.store, scope.owner, ref, args)
        return "STRUCTURE_CHECKED", {"artifacts": [item]}

    return _measure(scope.owner, name, measure, scope, step=sha(wire))


def present(scope, result, receipt, step):
    """Never cache a pilot field in a reusable result. Recheck on every return."""
    if receipt is None or not _enabled(scope.owner, scope):
        return result
    # Details stay in the task journal. No links, source text or pins added.
    if not _valid(receipt, scope, step):
        receipt = {"status": "NOT_VERIFIED", "category": "task", "reason": "receipt_mismatch"}
    summary = {"status": receipt["status"], "category": receipt["category"],
               "observed_utc": receipt.get("observed_utc"), "content_verified": False}
    if "reason" in receipt:
        summary["reason"] = receipt["reason"]
    if receipt["status"] == "EXECUTION_EVIDENCE_CHECKED":
        summary.update(exact_code_execution_verified=False, numeric_result_verified=False,
                       zero_exit_results=receipt["zero_exit_results"], stderr_present=receipt["stderr_present"])
    elif receipt.get("artifacts"):
        item = receipt["artifacts"][0]
        summary.update(kind=item["kind"], checks=deepcopy(item["checks"]))
    candidate = dict(result, verification=summary)
    # Keep the 24k task bridge ceiling, including the default JSON separators.
    if len(json.dumps(candidate, ensure_ascii=False, allow_nan=False)) > 24_000:
        return result
    return candidate


_RESEARCH = frozenset({"search_tgl", "fetch_tgl", "search_web", "fetch_url"})
_EXTERNAL = "EXTERNAL_SOURCE_NOT_PINNED_SCIENTIFIC_RELEASE"


def _url_pin(value):
    require(type(value) is str and 0 < len(value) <= 4096 and "\\" not in value
            and not any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in value), "invalid_source")
    url = urlsplit(value)
    require(url.scheme in {"https", "http"} and url.hostname and url.username is None
            and url.password is None and url.port != 0, "invalid_source")
    return sha(value.encode("utf-8"))


def _research_facts(scope, name, args, returned):
    require(type(args) is dict and type(returned) is str and len(returned) <= 1_000_000, "research_shape")
    result = formats._load_json(returned)
    require(type(result) is dict and "error" not in result, "research_unavailable")
    if name in {"search_tgl", "fetch_tgl"}:
        snapshot = scope.science_snapshot
        identity = snapshot.check()
        require(result.get("status") == "OK" and result["identity"] == identity, "snapshot_mismatch")
        if name == "search_tgl":
            rows = result["results"]
            require(type(rows) is list and 0 < len(rows) <= 8, "no_search_matches")
            for row in rows:
                page = snapshot.fetch(row["fetch_id"], max_chars=1)
                require(page["document_sha256"] == row["document_sha256"] and page["url"] == row["url"]
                        and page["total_chars"] == row["unit_chars"], "search_reference_mismatch")
            return "DISCOVERY_ONLY", dict(candidates=len(rows), source_read=False)
        require(set(args) <= {"id", "offset", "max_chars"} and type(args.get("id")) is str,
                "invalid_source_request")
        # Same immutable release, local lookup only. No new provider or HTTP call.
        page = snapshot.fetch(**args)
        require(_wire(result, sort=True) == _wire(page, sort=True)
                and result["text"].strip(), "source_excerpt_mismatch")
        for key in ("sha256", "document_sha256"):
            require(re.fullmatch("[a-f0-9]{64}", result[key]), "invalid_source_pin")
        excerpt_pin = sha(result["text"].encode("utf-8"))
        if result["whole_unit"]:
            require(excerpt_pin == result["sha256"], "whole_unit_mismatch")
        facts = dict(source_read=True, document_sha256=result["document_sha256"],
                     unit_sha256=result["sha256"], excerpt_sha256=excerpt_pin,
                     offset=result["offset"], characters=len(result["text"]),
                     whole_unit=result["whole_unit"], claims_verified=False)
        if result.get("url"):
            facts["url_sha256"] = _url_pin(result["url"])
        return "PINNED_EXCERPT_CHECKED", facts

    require(result.get("scope") == _EXTERNAL and type(result.get("result")) is str,
            "external_source_envelope")
    text = result["result"]
    if name == "search_web":
        query = args["query"]
        require(type(query) is str and query.strip() and "\n" not in query and "\r" not in query,
                "search_query_shape")
        head, _, body = text.partition("\n\n")
        require(head in {f"Resultados da busca Google por '{query}':", f"Resultados da busca por '{query}':"},
                "search_unavailable")
        urls = re.findall(r"^   Fonte: (\S+)$", body, re.M)
        require(0 < len(urls) <= 5, "no_search_matches")
        return "DISCOVERY_ONLY", dict(candidates=len({_url_pin(u) for u in urls}), source_read=False)
    first, separator, excerpt = text.partition("\n\n")
    match = re.fullmatch(r"Conteúdo de ([^\r\n]+):", first)
    require(match and separator and excerpt.strip(), "no_web_excerpt")
    final = _url_pin(match[1])
    requested = args["url"].strip()
    require(requested, "invalid_source_request")
    if not requested.startswith(("http://", "https://")):
        requested = "https://" + requested
    return "WEB_EXCERPT_OBSERVED", dict(source_read=True, url_sha256=final,
        url_changed=final != _url_pin(requested), excerpt_sha256=sha(excerpt.encode("utf-8")),
        characters=len(excerpt), whole_document_verified=False, claims_verified=False)


def observe_research(scope, user, name, args, returned):
    """Call once with the direct server result, never a model or client message.

    Side channel only. The server must return the original tool output unchanged.
    """
    if scope is None or type(name) is not str or name not in _RESEARCH:
        return None
    receipt = _measure(user, name, lambda: _research_facts(scope, name, args, returned), scope)
    if receipt is None:
        return None
    with scope.lock:
        if not _enabled(user, scope):
            return None
        history = scope.record.setdefault("research_receipts", [])
        if len(history) >= 128:
            return _receipt(name, "NOT_VERIFIED", reason="research_journal_limit")
        history.append(receipt)
        try:
            scope._save()
        except Exception:
            history.pop()
            return _receipt(name, "NOT_VERIFIED", reason="research_journal_unavailable")
    return dict(receipt) if _enabled(user, scope) else None


def match_citations(scope, user, urls):
    """Exact URL matching against returned source excerpts from this task only."""
    if scope is None:
        return None

    def measure():
        require(type(urls) is list and 1 <= len(urls) <= 100, "citation_count")
        with scope.lock:
            history = tuple(scope.record.get("research_receipts", ()))
        observed = set()
        for entry in history:
            require(_valid(entry, scope), "research_receipt_mismatch")
            if entry["status"] in {"WEB_EXCERPT_OBSERVED", "PINNED_EXCERPT_CHECKED"}:
                observed.add(entry.get("url_sha256"))
        missing = [i for i, url in enumerate(urls) if _url_pin(url) not in observed]
        return ("UNMATCHED_CITATIONS" if missing else "CITATION_URLS_MATCHED"), dict(
            references=len(urls), unmatched_indices=missing, claims_verified=False)

    return _measure(user, "citations", measure, scope)


def delivery_receipts(scope, user):
    """Verified copy for the host before task release. Never return scope.record."""
    if scope is None or not _enabled(user, scope):
        return None
    with scope.lock:
        rows = [(key, step["verification"]) for key, step in scope.steps.items()
                if "verification" in step and step.get("status") == "returned"]
        rows.extend((None, entry) for entry in scope.record.get("research_receipts", ()))
        receipts = [deepcopy(entry) if _valid(entry, scope, key) else
                    _receipt("task", "NOT_VERIFIED", reason="receipt_mismatch")
                    for key, entry in rows]
    return receipts if _enabled(user, scope) else None
