"""Offline integration checks through staged HTTP, MCP and authenticated route entry points."""
import copy
from email.message import Message
import http.client
import hashlib
import importlib.util
import io
import json
import math
from pathlib import Path
import sys
import tempfile
import threading
import types
import unittest
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
APP = Path(json.loads((HERE / "BASELINE.json").read_bytes())[-1]["destination"]).parent
sys.path[:0] = [str(HERE / "app"), str(APP)]
import iald_bench_catalog as catalog
import iald_jev_control as jev
import iald_operator_bench as operator


def load_stage(name, source):
    spec = importlib.util.spec_from_file_location(name, HERE / "bancada" / source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ToolRegistry:
    def __init__(self, name):
        self.tools = {}

    def tool(self, **kwargs):
        def register(fn):
            self.tools[fn.__name__] = fn
            return fn
        return register


class Integration(unittest.TestCase):
    def setUp(self):
        self.canonical = dict(ok=True, canonical_version="v413", deployment_id="test-deployment",
                              um_py_sha256="1"*64, seal_sha256="2"*64, canonical_manifest_sha256="3"*64,
                              alpha=0.007, verified_at="fixture")
        self.dlls = {"batch_reader.dll": "4"*64, "frontier_fast.dll": "5"*64}
        self.evidence = {"file": "example/review.json", "sha256": "6"*64}
        self.policy = dict(ok=True, mode="auto", origin="v413", pci="test-device", policy="test-policy", policy_sha256="8"*64,
                           limits={"n_min": 0, "n_max": 24}, dll_sha256=self.dlls, evidence=self.evidence)
        self.batch = {"formulas": [{"n": 2, "clauses": [[-1, 2]]}, {"n": 0, "clauses": [[]]}]}
        self.count = dict(ok=True, origin="v413", results=[dict(K=3,j=12,mode="B"),dict(K=0,j=0,mode="trivial")],
                          groups=[dict(n=0,indices=[1],size=1,mode="trivial",reason="empty"),
                                  dict(n=2,indices=[0],size=1,mode="B",reason="default")],
                          dll_sha256=self.dlls, evidence=self.evidence, policy_sha256="8"*64,
                          input_sha256=hashlib.sha256(operator.canonical(self.batch["formulas"]).encode()).hexdigest(),
                          timing_ms={"request": 1, "selection": 0})
        package = types.ModuleType("bancada")
        self.wrapper = package.sat_exact = Mock()
        self.wrapper.status.side_effect = lambda: copy.deepcopy(self.policy)
        def count(body, *, beta, auto_only, expected_policy_sha256):
            self.assertTrue(auto_only)
            if self.policy["mode"] != "auto" or expected_policy_sha256 not in (None, self.policy["policy_sha256"]):
                raise ValueError("policy mismatch")
            return copy.deepcopy(self.count)
        self.wrapper.count.side_effect = count
        canonical_module = types.ModuleType("bancada.canonical")
        canonical_module.CanonicalError = type("CanonicalError", (RuntimeError,), {})
        canonical_module.canonical_state = Mock()
        canonical_module.require_current = Mock(side_effect=lambda op, root: dict(self.canonical, operation=op))
        self.canon = canonical_module
        fast = types.ModuleType("mcp.server.fastmcp")
        fast.FastMCP = ToolRegistry
        self.enterContext(patch.dict(sys.modules, {"bancada": package, "bancada.canonical": canonical_module,
                                                  "mcp.server.fastmcp": fast}))
        self.enterContext(patch.object(sys, "path", list(sys.path)))
        self.server = load_stage("http_fixture", "um_bancada.py")
        self.server.B = types.SimpleNamespace(quiescing=False, active_requests=0, activity_lock=threading.Lock())
        self.mcp = load_stage("mcp_fixture", "mcp_um.py")
        self.http_calls = []
        self.enterContext(patch.object(http.client, "HTTPConnection", self.connection))
        self.user_record = {"admin": True, "classe_usuario": "operador"}
        self.temp = Path(self.enterContext(tempfile.TemporaryDirectory()))
        store = Mock()
        store.ingest.return_value = {"id": "local-fixture"}
        self.bridge = operator.OperatorBench(self.temp, "luiz", lambda _: self.user_record, store,
                                            catalog=catalog, bench=self.temp / "empty-bench")
        self.plan = dict(operation="sat_count", parameters=self.batch, objective="Teste", hypothesis="H", falsifier="F")

    def http(self, method, path, body=b"", headers=None):
        h = object.__new__(self.server.H)
        h.connection = Mock()
        h.path = path
        h.headers = Message()
        for k, v in {"Host":"127.0.0.1:18777","Content-Type":"application/json",**(headers or {})}.items():
            h.headers[k] = v
        h.headers["Content-Length"] = str(len(body))
        h.rfile, h.wfile = io.BytesIO(body), io.BytesIO()
        h.send_response, h.send_header, h.end_headers = Mock(), Mock(), Mock()
        getattr(h, "do_" + method)()
        self.assertEqual(self.server.B.active_requests, 0)
        return h.send_response.call_args.args[0], json.loads(h.wfile.getvalue())

    def connection(self, host, port, timeout):
        self.assertEqual((host, port), ("127.0.0.1", 18777))
        connection = Mock()
        def request(method, path, body=None, headers=None):
            self.http_calls.append((method, path))
            code, value = self.http(method, path, body or b"", headers)
            response = Mock(status=code)
            response.getheader.return_value = "application/json; charset=utf-8"
            response.read.side_effect = io.BytesIO(json.dumps(value).encode()).read
            connection.getresponse.return_value = response
        connection.request.side_effect = request
        return connection

    def plan_route(self):
        result = self.bridge.execute("bench_plan", self.plan)
        self.assertEqual(result["status"], "PLANNED", result)
        self.wrapper.count.assert_not_called()
        return result["route_id"]

    def run_and_read(self, route):
        self.bridge.execute("bench_run", {"route_id": route})
        return self.bridge.execute("bench_result", {"route_id": route, "wait_seconds": 5})

    def test_operator_route_receipts_dedupe_and_reload(self):
        route = self.plan_route()
        self.assertEqual(self.bridge.execute("bench_plan", self.plan)["route_id"], route)
        self.canonical["verified_at"] = "later"
        result = self.run_and_read(route)
        self.assertEqual(result["status"], "COMPLETED", result)
        self.assertEqual([r["state"] for r in result["events"]],
                         ["PLANNED", "DISPATCHING", "RESULT_RECEIVED", "SOURCE_CHECK", "COMPLETED"])
        self.assertEqual(json.loads(result["text"])["results"], self.count["results"])
        self.wrapper.count.assert_called_once_with(self.batch, beta=self.canonical["alpha"] * math.sqrt(math.e),
                                                   auto_only=True, expected_policy_sha256=self.policy["policy_sha256"])
        self.assertEqual(self.bridge.execute("bench_run", {"route_id": route})["status"], "COMPLETED")
        self.assertEqual(operator.Routes(self.bridge.key).get(route)["state"], "COMPLETED")
        self.assertEqual(self.http_calls.count(("POST","/api/sat/count")), 1)

    def test_common_user_worker_and_revocation(self):
        for record, user in [({}, "luiz"), (self.user_record, "other"),
                             ({**self.user_record, "bloqueado":True}, "luiz"),
                             ({**self.user_record, "acesso_bloqueado":True}, "luiz")]:
            self.assertIsNone(operator.routing_context(record, user))
            scope = types.SimpleNamespace(tools=[])
            self.assertIs(operator.attach(scope, self.temp, user, lambda _:record), scope)
            self.assertEqual(scope.tools, [])
            restricted = operator.OperatorBench(self.temp, user, lambda _:record, Mock(), catalog=catalog)
            for name in operator.NAMES:
                self.assertEqual(restricted.execute(name, {})["status"], "FORBIDDEN")
        for auth, worker in [(False,False),(True,True),(False,True)]:
            self.assertNotIn("operator_bench", jev.questions(auth, worker)["work_path"]["criteria"])
        self.assertIn("operator_bench", jev.questions(True,False)["work_path"]["criteria"])
        self.assertIn("sat", operator.routing_context(self.user_record,"luiz")["bench_families"])
        self.assertEqual(self.http_calls, [])
        route = self.plan_route()
        self.user_record["admin"] = False
        self.assertEqual(self.bridge.execute("bench_run", {"route_id":route})["status"], "FORBIDDEN")
        self.wrapper.count.assert_not_called()

    def test_query_cannot_count_and_status_is_passive(self):
        result = self.bridge.execute("bench_query", {"operation":"sat_count","parameters":self.batch})
        self.assertEqual(result["status"], "BENCH_REFUSED")
        self.assertEqual(self.http_calls, [])
        result = self.bridge.execute("bench_query", {"operation":"sat_status","parameters":{}})
        self.assertEqual(result["dll_sha256"], self.dlls)
        self.wrapper.count.assert_not_called()

    def test_schemas_preserve_order_duplicates_empty_and_limits(self):
        forms = [{"n":24,"clauses":[[24,-24,24],[],[24,-24,24]]}]*64
        self.assertEqual(catalog.normalize("sat_count", {"formulas":forms}), {"formulas":forms})
        for bad in [[], forms + forms[:1], [{"n":True,"clauses":[]}], [{"n":25,"clauses":[]}],
                    [{"n":1,"clauses":[[0]]}], [{"n":1,"clauses":[[-2]]}], [{"n":1,"clauses":[[True]]}],
                    [{"n":1,"clauses":[[1.0]]}], [{"n":1,"clauses":[],"path":"x"}], [{"n":1,"clauses":"x"}]]:
            with self.subTest(bad=str(bad)[:60]), self.assertRaises(catalog.BenchError):
                catalog.normalize("sat_count", {"formulas":bad})
        for key in ("mode","url","arquivo","beta"):
            with self.assertRaises(catalog.BenchError):
                catalog.normalize("sat_count", {**self.batch, key:"x"})
        oversize = {"formulas":[{"n":1,"clauses":[[1]*9000]}]}
        self.assertEqual(self.bridge.execute("bench_plan",{**self.plan,"parameters":oversize})["status"], "BENCH_REFUSED")
        self.assertEqual(self.http_calls, [])

    def test_stale_before_dispatch(self):
        route = self.plan_route()
        self.policy["policy"] = "changed"
        self.assertEqual(self.run_and_read(route)["status"], "STALE_PLAN")
        self.wrapper.count.assert_not_called()

    def test_changed_pins_on_return_are_preserved(self):
        route = self.plan_route()
        self.count["evidence"] = {**self.evidence, "sha256":"7"*64}
        result = self.run_and_read(route)
        self.assertEqual(result["status"], "RESULT_SOURCE_CHANGED", result)
        self.assertIn("RESULT_RECEIVED", [x["state"] for x in result["events"]])

    def test_uncertain_no_retry_on_failure(self):
        route = self.plan_route()
        self.wrapper.count.side_effect = RuntimeError("fixture")
        self.assertEqual(self.run_and_read(route)["status"], "UNCERTAIN")
        self.assertEqual(self.run_and_read(route)["status"], "UNCERTAIN")
        self.wrapper.count.assert_called_once()

    def test_known_admission_refusal_is_terminal(self):
        route = self.plan_route()
        self.wrapper.count.side_effect = ValueError("admission refused")
        self.assertEqual(self.run_and_read(route)["status"], "FAILED")
        self.assertEqual(self.run_and_read(route)["status"], "FAILED")
        self.wrapper.count.assert_called_once()

    def test_reject_partial_or_inconsistent_counts(self):
        for key, value in [("input_sha256", "9"*64), ("results", []), ("results", [dict(K=3,j=16,mode="B"),self.count["results"][1]]),
                           ("results",[dict(K=True,j=4,mode="B"),self.count["results"][1]]),
                           ("groups",[]), ("groups",self.count["groups"]*2),
                           ("groups",[dict(n=2,indices=[1,0],size=2,mode="B")])]:
            with self.subTest(field=key), self.assertRaises(catalog.BenchError):
                catalog._check_sat_count({**self.count, key:value, "canonical_at_delivery":self.canonical},
                                         self.batch["formulas"])

    def test_mcp_tools_use_fixed_local_routes(self):
        with patch.object(self.mcp, "URL", "http://unreachable.invalid"):
            self.assertEqual(self.mcp.mcp.tools["sat_status"]()["mode"], "auto")
            self.assertEqual(self.mcp.mcp.tools["sat_count"](**self.batch)["results"], self.count["results"])
        self.assertEqual(self.http_calls,[("GET","/api/sat/status"),("POST","/api/sat/count")])
        self.assertFalse(self.mcp.sat_count([{"large":"x"*65536}])["ok"])
        self.assertEqual(len(self.http_calls),2)
        self.count["input_sha256"] = "a"*64
        self.assertFalse(self.mcp.sat_count(**self.batch)["ok"])
        self.wrapper.count.side_effect = ValueError("sensitive")
        refused = self.mcp.sat_count(**self.batch)
        self.assertFalse(refused["ok"])
        self.assertFalse(refused["retry"])
        self.assertNotIn("sensitive", str(refused))

    def test_http_guards_maintenance_content_type_origin_and_fields(self):
        path = "/api/sat/count"
        wire = json.dumps(self.batch).encode()
        for headers, body, code in [
            ({"Host":"elsewhere"},wire,403), ({"Origin":"http://elsewhere.invalid"},wire,403),
            ({"Content-Type":"text/plain"},wire,415), ({},b" "*65537,413),
            ({},b"[1]",400), ({},b'{"path":"x"}',422), ({},b'{"formulas":[],"mode":"C"}',422)]:
            self.assertEqual(self.http("POST",path,body,headers)[0],code)
        self.assertEqual(self.http("POST",path+"?mode=B",wire)[0],400)
        self.assertEqual(self.http("GET","/api/sat/status?path=x")[0],400)
        self.server.B.quiescing = True
        self.assertEqual(self.http("POST",path,wire)[0],503)
        self.server.B.quiescing = False
        self.wrapper.count.assert_not_called()
        self.policy["mode"] = "B"
        self.assertEqual(self.http("POST",path,wire)[0],422)

    def test_canonical_rechecked_at_delivery(self):
        def changed(op, root):
            return dict(self.canonical,canonical_manifest_sha256=("7"*64 if op == "http_response" else "3"*64))
        self.canon.require_current.side_effect = changed
        code, body = self.http("POST","/api/sat/count",json.dumps(self.batch).encode())
        self.assertEqual(code,409)
        self.assertNotIn("results",body)
        self.wrapper.count.assert_called_once()


if __name__ == "__main__":
    unittest.main(verbosity=2)
