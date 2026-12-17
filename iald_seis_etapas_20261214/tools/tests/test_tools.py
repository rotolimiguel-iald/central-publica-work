"""Hermetic task fixtures. All host stores and temporary files stay below tests/."""
from __future__ import annotations

from contextlib import nullcontext
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True
tempfile.tempdir = str(HERE)
os.environ.update(TEMP=str(HERE), TMP=str(HERE), TMPDIR=str(HERE))
sys.path[:0] = [str(ROOT / "stage"), str(ROOT / "baseline")]
# The existing app fallback supplies python-pptx, never import the app itself.
sys.path.append(str(Path(r"C:\IALD\projetos_pyhton\IALD\.iald_runtime\task_dependencies")))
sys.modules["iald_app_memory"] = SimpleNamespace(
    operation=lambda *a, **kw: nullcontext(None), current=lambda: None, project_messages=lambda m: m)
sys.modules["iald_task_policy"] = SimpleNamespace(capabilities=lambda: {"test": True})
pilot = SimpleNamespace(allowed=Mock())
sys.modules["iald_pilot"] = pilot

import iald_task_artifacts as artifacts
import iald_task_bridge as bridge
import iald_task_checks as checks
import iald_task_verification as verify
from iald_task_session import TaskSession

OWNER = "luiz"  # Literal required by the host contract. No account record is loaded.
SOURCE = "https://example.invalid/public"
TEXT = {"kind": "text", "name": "relatório", "payload": {"content": "Dado sintético.\n"}}
SHEET = {"kind": "spreadsheet", "name": "Dados", "payload": {"sheets": [
    {"name": "Dados", "headers": ["Texto", "Valor"], "rows": [["=literal", 2], ["a", 3], ["Total", None]],
     "formulas": {"B4": "=sum( B2:B3 )"}}
]}}
SLIDES = {"kind": "slides", "name": "Palestra", "payload": {"slides": [
    {"title": "Abertura", "bullets": ["Primeiro", "Segundo"]}, {"title": "Encerramento", "bullets": []}
]}}
CALC = {"code": "print(6 * 7)", "data": {"z": 2, "a": 3}}


def pin(raw):
    return hashlib.sha256(raw).hexdigest()


class Snapshot:
    prefix = "synthetic"
    text = "Amostra pública sintética."
    identity = {"release": "fixture"}

    def check(self):
        return dict(self.identity)

    def fetch(self, id, offset=0, max_chars=4000):
        if id != "unit":
            raise ValueError
        text = self.text[offset:offset + max_chars]
        return dict(status="OK", id=id, identity=self.check(), text=text, offset=offset, url=SOURCE,
                    sha256=pin(self.text.encode()), document_sha256=pin(self.text.encode()),
                    total_chars=len(self.text), whole_unit=text == self.text)


class SyntheticClient:
    def __init__(self, stdout="42\n", exit_code=0, stop="end_turn", output=None):
        self.calls = 0
        self.messages = self
        self.stdout, self.exit_code, self.stop = stdout, exit_code, stop
        self.output = output
        self.files = self
        self.with_streaming_response = self

    def retrieve_metadata(self, file_id):
        return dict(id=file_id, filename="output.txt", size_bytes=len(self.output), downloadable=True)

    def download(self, file_id):
        return nullcontext(SimpleNamespace(iter_bytes=lambda chunk_size: iter([self.output])))

    def with_options(self, **kwargs):
        if kwargs["max_retries"] != 0:
            raise RuntimeError
        return self

    def count_tokens(self, **kwargs):
        return {"input_tokens": 43}

    def create(self, **kwargs):
        self.calls += 1
        return dict(stop_reason=self.stop, usage={"input_tokens": 45, "output_tokens": 8}, content=[
            dict(type="server_tool_use", id="demo1", name="bash_code_execution", input={"command": "python code.py"}),
            dict(type="bash_code_execution_tool_result", tool_use_id="demo1", content=dict(
                type="bash_code_execution_result", return_code=self.exit_code, stdout=self.stdout,
                stderr="", content=[] if self.output is None else [{"file_id": "file_demo"}]))
        ])


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=HERE)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.store = artifacts.ArtifactStore(self.root)
        pilot.allowed = Mock(side_effect=lambda u, f: u == OWNER and f == "tools")
        self.scope = self.new_scope()
        self.snapshot = self.scope.science_snapshot

    def new_scope(self, user=OWNER, delegate=None):
        task = TaskSession(self.root, user, self.store, lambda *_: True, delegate, None,
                           artifacts.TOOL_DEFINITION)
        task.science_snapshot = Snapshot()
        return task

    def calculation(self, **kwargs):
        sdk = SyntheticClient(**kwargs)
        guard = SimpleNamespace(reserve=lambda *a, **kw: "fixture", settle=lambda *a, **kw: None)
        config = SimpleNamespace(modelo="fixture", janela=50_000, precos=lambda m: (1, 1, 1),
                                 cota_operador_usd=1, cota_global_usd=1)
        scope = bridge.make_scope(root=self.root, user=OWNER, authorize=lambda *a: True,
            options=lambda: [], package=lambda: self.snapshot, evaluation=None, providers=None, router=None,
            sandbox_config=lambda: config, client_factory=lambda _: sdk, guard_factory=lambda: guard,
            ledger=SimpleNamespace(registrar=lambda *a, **kw: None), science_snapshot=self.snapshot)
        return scope, sdk, scope.execute("execute_python", CALC)

    def create(self, request=TEXT):
        result = self.scope.execute("create_artifact", request)
        self.assertEqual(result.get("status"), "generated", result.get("notice"))
        return result

    def last(self, scope=None):
        body = json.loads((scope or self.scope).path.read_bytes())
        return list(body["steps"].values())[-1]["verification"]

    def observe(self, name, args, result):
        return verify.observe_research(self.scope, OWNER, name, args, json.dumps(result, ensure_ascii=False))

    def web(self, text, url=SOURCE):
        return self.observe("fetch_url", {"url": url}, {"scope": verify._EXTERNAL, "result": text})

    def test_non_owner_no_pilot_even_with_bad_gate(self):
        pilot.allowed = Mock(return_value=True)
        scope = self.new_scope("fixture")
        result = scope.execute("create_artifact", TEXT)
        self.assertEqual(set(result), {"status", "artifacts"})
        self.assertNotIn("verification", scope.path.read_text())
        self.assertIsNone(verify.verify_export("fixture", "txt", b"test"))
        self.assertIsNone(verify.observe_research(scope, OWNER, "fetch_url", {}, "{}"))
        pilot.allowed.assert_not_called()

    def test_missing_gate_and_invalid_truthy_value(self):
        with patch.dict(sys.modules, {"iald_pilot": None}):
            self.assertEqual(set(self.create()), {"status", "artifacts"})
        for decision in (1, "yes", False, None):
            pilot.allowed = Mock(return_value=decision)
            self.assertIsNone(verify.verify_export(OWNER, "txt", b"text"))
        pilot.allowed = Mock(side_effect=RuntimeError("private diagnostic"))
        self.assertIsNone(verify.verify_export(OWNER, "txt", b"text"))

    def test_gate_off_does_not_read_or_mutate_journal(self):
        pilot.allowed = Mock(return_value=False)
        with patch.object(self.store, "resolve", side_effect=AssertionError) as read:
            result = self.create()
            self.assertIsNone(verify.verify_artifact(self.store, OWNER, result["artifacts"][0]["id"]))
            read.assert_not_called()
        self.assertNotIn("verification", self.scope.path.read_text())
        self.assertNotIn("verification", result)

    def test_gate_revoked_between_measurement_and_return(self):
        pilot.allowed = Mock(side_effect=[True, False])
        self.assertNotIn("verification", self.create())
        self.assertNotIn("verification", self.scope.path.read_text())

    def test_revocation_on_cached_return_no_second_write(self):
        first = self.create()
        self.assertEqual(first["verification"]["status"], "STRUCTURE_CHECKED")
        pilot.allowed = Mock(return_value=False)
        second = self.create()
        self.assertNotIn("verification", second)
        self.assertEqual(first["artifacts"], second["artifacts"])
        self.assertEqual(self.scope.counts["create_artifact"], 1)

    def test_owner_document_reopened_digest_bounded_private(self):
        result = self.create()
        ref = result["artifacts"][0]
        receipt = self.last()
        facts = receipt["artifacts"][0]
        self.assertEqual(facts["sha256"], pin(TEXT["payload"]["content"].encode()))
        self.assertTrue(facts["compared_to_tool_input"])
        self.assertEqual(facts["bytes"], ref["bytes"])
        digest = receipt.pop("receipt_sha256")
        body = json.dumps(receipt, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
        self.assertEqual(digest, pin(body))
        for forbidden in (ref["filename"], ref["mobile_url"], ref["app_url"], TEXT["payload"]["content"].strip(), OWNER):
            self.assertNotIn(forbidden, json.dumps(receipt, ensure_ascii=False))
        self.assertTrue(bridge.encode_task_result(result))
        pilot.allowed.assert_called_with(OWNER, "tools")

    def test_no_ticket_on_view_and_expired_ticket_stays_expired(self):
        with patch.object(artifacts.time, "time", return_value=1_000):
            ref = self.create()["artifacts"][0]
        with patch.object(artifacts.time, "time", return_value=2_000):
            info = verify.verify_artifact(self.store, OWNER, ref["id"])
            self.assertEqual(info["status"], "STRUCTURE_CHECKED")
            self.assertFalse(info["artifacts"][0]["compared_to_tool_input"])
            with self.assertRaises(artifacts.ArtifactError):
                self.store.resolve_ticket(ref["id"], ref["mobile_url"].rsplit("/", 1)[-1])

    def test_tampered_bytes_and_wrong_account(self):
        other = self.store.create("other", **TEXT)["artifacts"][0]
        self.assertEqual(verify.verify_artifact(self.store, OWNER, other["id"])["status"], "NOT_VERIFIED")
        own = self.create()["artifacts"][0]
        path, _ = self.store.resolve(OWNER, own["id"])
        path.write_bytes(b"x" * own["bytes"])
        for identifier in (own["id"], "../x"):
            receipt = verify.verify_artifact(self.store, OWNER, identifier)
            self.assertEqual(receipt["status"], "NOT_VERIFIED")
            self.assertNotIn(str(self.root), str(receipt))

    def test_changed_result_metadata_fails_without_retry(self):
        original = self.store.create
        def changed(*a, **kw):
            result = original(*a, **kw)
            result["artifacts"][0]["sha256"] = pin(b"different")
            return result
        with patch.object(self.store, "create", side_effect=changed) as create:
            first = self.create()
            self.assertEqual(first["verification"]["reason"], "reference_mismatch")
            self.assertEqual(first, self.create())
            self.assertEqual(create.call_count, 1)

    def test_read_page_including_universal_newlines(self):
        ref = self.create(dict(TEXT, payload={"content": "a\r\n" + "b" * 3600}))["artifacts"][0]
        read = self.scope.execute("read_task_artifact", {"artifact_id": ref["id"]})
        self.assertEqual(read["status"], "PARTIAL")
        self.assertTrue(self.last()["excerpt_checked"])
        beyond = self.scope.execute("read_task_artifact", {"artifact_id": ref["id"], "offset": 7000})
        self.assertEqual(beyond["verification"]["status"], "NOT_VERIFIED")

    def test_static_python_and_syntax_negative(self):
        for code, expected in [("raise Exception('must not execute')", "STRUCTURE_CHECKED"),
                               ("def bad(:", "NOT_VERIFIED"), ("# only", "NOT_VERIFIED")]:
            result = self.create(dict(kind="python", name="test", payload={"content": code}))
            self.assertEqual(result["verification"]["status"], expected)
            if expected == "STRUCTURE_CHECKED":
                self.assertFalse(result["verification"]["checks"]["executed_locally"])
                self.assertFalse(result["verification"]["checks"]["tests_run"])

    def test_spreadsheet_cells_formulas_and_read(self):
        result = self.create(SHEET)
        self.assertEqual(result["verification"]["status"], "STRUCTURE_CHECKED")
        metrics = result["verification"]["checks"]
        self.assertEqual((metrics["cells"], metrics["formulas"]), (8, 1))
        self.assertFalse(metrics["recalculated"])
        read = self.scope.execute("read_task_artifact", {"artifact_id": result["artifacts"][0]["id"]})
        self.assertEqual(read["status"], "METADATA_ONLY")
        self.assertFalse(self.last()["excerpt_checked"])

    def test_spreadsheet_indirect_cycle_and_range_cycle(self):
        for cells, formulas in [([[None, None]], {"A2": "=B2", "B2": "=A2"}),
                                ([[2, None]], {"B2": "=SUM(A2:B2)"})]:
            data = {"sheets": [{"name": "Data", "headers": ["X", "Y"], "rows": cells, "formulas": formulas}]}
            result = self.create(dict(SHEET, payload=data))
            self.assertEqual(result["verification"]["reason"], "circular_formula")

    def test_spreadsheet_changed_payload_and_out_of_scope_formula(self):
        ref = self.create(SHEET)["artifacts"][0]
        other = deepcopy(SHEET)
        other["payload"]["sheets"][0]["rows"][0][1] = 99
        with self.assertRaisesRegex(checks.CheckFailure, "sheet_value_mismatch"):
            checks.inspect_reference(self.store, OWNER, ref, other)
        other["payload"]["sheets"][0]["formulas"]["B4"] = "=Z400"
        self.assertEqual(self.scope.execute("create_artifact", other)["status"], "FAILED_OR_UNCERTAIN")

    def test_slides_text_and_wrong_body(self):
        result = self.create(SLIDES)
        self.assertEqual(result["verification"]["checks"]["slides"], 2)
        self.assertFalse(result["verification"]["checks"]["rendered"])
        changed = deepcopy(SLIDES)
        changed["payload"]["slides"][0]["bullets"][0] = "different"
        with self.assertRaisesRegex(checks.CheckFailure, "slide_text_mismatch"):
            checks.inspect_reference(self.store, OWNER, result["artifacts"][0], changed)

    def test_website_static_text_and_active_markup(self):
        page = dict(kind="website", name="home", payload={"title": "A & B",
                    "sections": [{"heading": "Topic", "text": "Body"}]})
        result = self.create(page)
        self.assertEqual(result["verification"]["checks"]["headings"], 2)
        self.assertFalse(result["verification"]["checks"]["published"])
        blank = self.create(dict(page, payload={"html": "<div> </div>"}))
        self.assertEqual(blank["verification"]["reason"], "empty_page")
        active = dict(page, payload={"html": "<script>bad()</script>"})
        self.assertEqual(self.scope.execute("create_artifact", active)["status"], "FAILED_OR_UNCERTAIN")

    def test_csv_json_and_empty_text(self):
        result = self.create(dict(kind="csv", name="a", payload={"headers": ["a"], "rows": [["=1+1"]]}))
        self.assertEqual(result["verification"]["checks"]["columns"], 1)
        result = self.create(dict(kind="json", name="a", payload={"data": {"k": True}}))
        self.assertTrue(result["verification"]["checks"]["parsed"])
        self.assertEqual(self.create(dict(TEXT, payload={"content": "  "}))["verification"]["status"], "NOT_VERIFIED")

    def test_document_exports_and_markdown(self):
        for ext in ("txt", "md"):
            self.assertEqual(verify.verify_export(OWNER, ext, "Ação".encode())["status"], "STRUCTURE_CHECKED")
        for ext, raw in [("txt", b"\xff"), ("md", b""), ("docx", b"other"), ("pdf", b"%PDF-1.4\nbroken")]:
            self.assertEqual(verify.verify_export(OWNER, ext, raw)["status"], "NOT_VERIFIED")
        ref = self.store.ingest(OWNER, "notes.md", b"# Title")
        self.assertEqual(verify.verify_artifact(self.store, OWNER, ref["id"])["status"], "STRUCTURE_CHECKED")

    def test_document_pdf_page_count_not_content(self):
        from pypdf import PdfWriter
        stream = io.BytesIO()
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        writer.write(stream)
        receipt = verify.verify_export(OWNER, "pdf", stream.getvalue())
        self.assertEqual(receipt["status"], "STRUCTURE_CHECKED")
        self.assertEqual(receipt["checks"]["pages"], 1)
        self.assertFalse(receipt["checks"]["page_content_verified"])
        ref = self.store.ingest(OWNER, "page.pdf", stream.getvalue())
        self.assertEqual(verify.verify_artifact(self.store, OWNER, ref["id"])["status"], "STRUCTURE_CHECKED")

    def test_delegate_draft_is_not_execution(self):
        def delegate(*args):
            ref = self.store.ingest(OWNER, "draft.md", b"print(123)")
            return dict(status="DRAFT_COMPLETED", artifacts=[ref], text="print(123)", partial=False,
                        total_chars=10, next_offset=10)
        task = self.new_scope(delegate=delegate)
        result = task.execute("delegate_task", dict(role="implement", objective="demo"))
        self.assertEqual(result["verification"]["status"], "DRAFT_ONLY")
        self.assertFalse(self.last(task)["executed"])

    def test_calculation_bridge_full_durable_evidence(self):
        scope, sdk, result = self.calculation()
        self.assertEqual(result["state"], "completed")
        self.assertEqual(result["verification"]["status"], "EXECUTION_EVIDENCE_CHECKED")
        receipt = self.last(scope)
        self.assertFalse(receipt["exact_code_execution_verified"])
        self.assertFalse(receipt["numeric_result_verified"])
        self.assertEqual(receipt["zero_exit_results"], 1)
        self.assertEqual(receipt["data_sha256"], pin(b'{"a":3,"z":2}'))
        self.assertEqual(scope.execute("execute_python", CALC), result)
        self.assertEqual(sdk.calls, 1)

    def test_calculation_exit_pause_empty_partial(self):
        for option in (dict(exit_code=1), dict(stop="pause_turn"), dict(stdout=""), dict(stdout="x"*9000)):
            with self.subTest(option=list(option)):
                scope, sdk, result = self.calculation(**option)
                expected = ("tool_failed" if "exit_code" in option else
                            "requires_continuation" if "stop" in option else "completed")
                self.assertEqual(result["state"], expected)
                self.assertEqual(self.last(scope)["status"], "NOT_VERIFIED")
                self.assertEqual(sdk.calls, 1)
                self.assertNotIn("execution_excerpt", self.last(scope))

    def test_calculation_mismatched_request_or_receipt(self):
        scope, _, result = self.calculation()
        self.assertEqual(result["verification"]["status"], "EXECUTION_EVIDENCE_CHECKED")
        for args, data in ((dict(CALC, code="print(43)"), result),
                           (CALC, dict(result, execution_id="bad")),
                           (CALC, dict(result, artifacts=result["artifacts"][:-1])),
                           (CALC, dict(result, exact_code_execution_verified=True))):
            wire = json.dumps(["execute_python", args], sort_keys=True).encode()
            self.assertEqual(verify.review_step(scope, wire, data)["status"], "NOT_VERIFIED")

    def test_web_excerpt_match_no_plain_text_in_receipt(self):
        receipt = self.web("Conteúdo de " + SOURCE + ":\n\nFixture body")
        self.assertEqual(receipt["status"], "WEB_EXCERPT_OBSERVED")
        self.assertEqual(receipt["excerpt_sha256"], pin(b"Fixture body"))
        journal = self.scope.path.read_text()
        self.assertNotIn("Fixture body", journal)
        self.assertNotIn(SOURCE, journal)
        self.assertEqual(verify.match_citations(self.scope, OWNER, [SOURCE])["status"], "CITATION_URLS_MATCHED")
        result = verify.match_citations(self.scope, OWNER, [SOURCE, SOURCE + "/other"])
        self.assertEqual(result["unmatched_indices"], [1])
        self.assertFalse(result["claims_verified"])

    def test_web_redirect_only_final_url_matches(self):
        final = SOURCE + "/final"
        receipt = self.web(f"Conteúdo de {final}:\n\nSample")
        self.assertTrue(receipt["url_changed"])
        result = verify.match_citations(self.scope, OWNER, [SOURCE, final])
        self.assertEqual(result["unmatched_indices"], [0])

    def test_search_is_discovery_only(self):
        returned = {"scope": verify._EXTERNAL,
                    "result": f"Resultados da busca por 'demo':\n\n1. Title\n   Body\n   Fonte: {SOURCE}\n\n"}
        result = self.observe("search_web", {"query": "demo"}, returned)
        self.assertEqual(result["status"], "DISCOVERY_ONLY")
        self.assertFalse(result["source_read"])
        self.assertEqual(verify.match_citations(self.scope, OWNER, [SOURCE])["status"], "UNMATCHED_CITATIONS")
        returned["result"] = "BUSCA NA INTERNET INDISPONÍVEL AGORA"
        self.assertEqual(self.observe("search_web", {"query": "demo"}, returned)["status"], "NOT_VERIFIED")

    def test_no_external_source_from_errors_or_arbitrary_text(self):
        for value in ["Erro: indisponível", "claimed valid", f"Conteúdo de {SOURCE}:\n\n",
                      "Conteúdo de file:///example:\n\nText"]:
            self.assertEqual(self.web(value)["status"], "NOT_VERIFIED")
        self.assertEqual(self.observe("fetch_url", {"url": SOURCE}, {"result": SOURCE})["status"], "NOT_VERIFIED")
        self.assertIsNone(self.observe("other", {}, {}))

    def test_pinned_excerpt_full_and_partial(self):
        for params in (dict(id="unit"), dict(id="unit", offset=1, max_chars=5)):
            page = self.snapshot.fetch(**params)
            receipt = self.observe("fetch_tgl", params, page)
            self.assertEqual(receipt["status"], "PINNED_EXCERPT_CHECKED")
            self.assertEqual(receipt["whole_unit"], page["whole_unit"])
            self.assertEqual(receipt["excerpt_sha256"], pin(page["text"].encode()))

    def test_wrong_release_or_excerpt_or_offset(self):
        page = self.snapshot.fetch("unit")
        for variation in (dict(text="edited"), dict(identity={}), dict(offset=1), dict(sha256=pin(b"fake"))):
            receipt = self.observe("fetch_tgl", {"id": "unit"}, dict(page, **variation))
            self.assertEqual(receipt["status"], "NOT_VERIFIED")

    def test_snapshot_search_reference(self):
        row = dict(fetch_id="unit", unit_chars=len(self.snapshot.text), url=SOURCE,
                   document_sha256=pin(self.snapshot.text.encode()))
        answer = dict(status="OK", identity=self.snapshot.identity, results=[row])
        result = self.observe("search_tgl", {"query": "example"}, answer)
        self.assertEqual(result["status"], "DISCOVERY_ONLY")
        row["url"] += "/wrong"
        self.assertEqual(self.observe("search_tgl", {"query": "example"}, answer)["status"], "NOT_VERIFIED")

    def test_research_scope_changed_journal_or_gate(self):
        self.web(f"Conteúdo de {SOURCE}:\n\nFragment")
        other = self.new_scope()
        self.assertEqual(verify.match_citations(other, OWNER, [SOURCE])["status"], "UNMATCHED_CITATIONS")
        self.scope.record["research_receipts"][0]["url_sha256"] = "wrong"
        self.assertEqual(verify.match_citations(self.scope, OWNER, [SOURCE])["reason"], "research_receipt_mismatch")
        pilot.allowed = Mock(return_value=False)
        self.assertIsNone(verify.match_citations(self.scope, OWNER, [SOURCE]))
        self.assertIsNone(self.web(f"Conteúdo de {SOURCE}:\n\nFragment"))
        self.assertEqual(len(self.scope.record["research_receipts"]), 1)

    def test_research_journal_io_failure_and_limit(self):
        with patch.object(self.scope, "_save", side_effect=OSError("do not echo")):
            receipt = self.web(f"Conteúdo de {SOURCE}:\n\nFragment")
        self.assertEqual(receipt["reason"], "research_journal_unavailable")
        self.assertEqual(self.scope.record["research_receipts"], [])
        self.scope.record["research_receipts"] = [{}] * 128
        self.assertEqual(self.web("stop")["reason"], "research_journal_limit")

    def test_calculation_output_file_reopened(self):
        scope, sdk, result = self.calculation(stdout="", output=b"sample output")
        self.assertEqual(sdk.calls, 1)
        self.assertEqual(result["verification"]["status"], "EXECUTION_EVIDENCE_CHECKED")
        report = self.last(scope)
        self.assertEqual(report["output_files"], 1)
        self.assertEqual(report["artifacts"][2]["sha256"], pin(b"sample output"))
        self.assertFalse(report["stdout_present"])

    def test_swapped_receipt_cannot_validate_a_cached_step(self):
        self.create()
        self.create(dict(TEXT, name="other"))
        first, second = self.scope.steps.values()
        first["verification"] = second["verification"]
        self.assertEqual(self.create()["verification"]["reason"], "receipt_mismatch")
        snapshot = verify.delivery_receipts(self.scope, OWNER)
        self.assertEqual(snapshot[0]["status"], "NOT_VERIFIED")
        self.assertEqual(snapshot[1]["status"], "STRUCTURE_CHECKED")
        self.assertEqual(self.scope.counts["create_artifact"], 2)

    def test_receipt_snapshot_and_summary_are_detached(self):
        reply = self.create()
        reply["verification"]["checks"]["lines"] = -1
        self.web(f"Conteúdo de {SOURCE}:\n\nFragment")
        rows = verify.delivery_receipts(self.scope, OWNER)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["artifacts"][0]["checks"]["lines"], 1)
        rows[0]["artifacts"].clear()
        self.assertEqual(len(verify.delivery_receipts(self.scope, OWNER)[0]["artifacts"]), 1)
        self.assertIsNone(verify.delivery_receipts(self.scope, "other"))
        pilot.allowed = Mock(return_value=False)
        self.assertIsNone(verify.delivery_receipts(self.scope, OWNER))

    def test_task_result_ceiling_keeps_original(self):
        self.create()
        receipt = self.last()
        base = {"text": "x" * 23985}
        self.assertIs(verify.present(self.scope, base, receipt, receipt["step_sha256"]), base)
        self.assertTrue(bridge.encode_task_result(base))


if __name__ == "__main__":
    import openpyxl, pptx, pypdf
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(DeliveryTests)
    cases = [case.id().rsplit(".", 1)[-1] for case in suite]
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    evidence = {
        "utc": datetime.now(timezone.utc).isoformat(),
        "suite": "offline_synthetic", "python": sys.version.split()[0],
        "packages": {module.__name__: module.__version__ for module in (openpyxl, pptx, pypdf)},
        "ran": result.testsRun, "cases": cases, "failed": [t.id() for t, _ in result.failures],
        "errors": [t.id() for t, _ in result.errors], "skipped": len(result.skipped),
        "files": {str(file.relative_to(ROOT)): pin(file.read_bytes()) for file in
                  [*sorted((ROOT / "stage").glob("*.py")), *sorted((ROOT / "baseline").glob("*.py")), Path(__file__)]},
        "result": "PASS" if result.wasSuccessful() and not result.skipped else "FAIL",
    }
    name = datetime.now(timezone.utc).strftime("RESULT_%Y%m%d_%H%M%S_%f.json")
    with (HERE / name).open("xb") as stream:
        stream.write((json.dumps(evidence, indent=2) + "\n").encode())
    print(name)
    sys.exit(0 if evidence["result"] == "PASS" else 1)
