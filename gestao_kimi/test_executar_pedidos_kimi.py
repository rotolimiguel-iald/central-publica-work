from __future__ import annotations

import dataclasses
import json
from pathlib import Path
import re
import tempfile
import time
import unittest
from unittest import mock

import executar_pedidos_kimi as epk


VALID_ORDER = """---
id: ORDEM-001
estado: NOVA
acao: continuar_pedra_91
modulo: ACorrecaoDaEscalonadora
titulo: Compor um pivô antigo inteiro nos dois ramos
---

Componha os dois teoremas registrados pelo handler local.
Compile com python compilar_pedra.py ACorrecaoDaEscalonadora.
"""


VALID_ORDER_003 = """---
id: ORDEM-003
estado: NOVA
acao: fechar_ramos_decide_pivo
modulo: ACorrecaoDaEscalonadora
titulo: Fechar os dois ramos de decidePivo
revisao: 4
---

Integre somente o contrato literal do handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_004 = """---
id: ORDEM-004
estado: NOVA
acao: fechar_correcao_de_topo
modulo: ACorrecaoDaEscalonadora
titulo: Provar que a saida da escalonadora decodifica para oEscalonado
revisao: 4
---

Integre somente o handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_005 = """---
id: ORDEM-005
estado: NOVA
acao: provar_cota_escalonadora
modulo: ACorrecaoDaEscalonadora
titulo: Cota polinomial uniforme da escalonadora
revisao: 1
---

Integre somente o contrato literal do handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_006 = """---
id: ORDEM-006
estado: NOVA
acao: construir_iald_sem_leitor
modulo: AAlgoritmoIALD
titulo: Construir a IALD autonoma sem oraculo externo
revisao: 5
---

Integre somente o handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_007 = """---
id: ORDEM-007
estado: NOVA
acao: registrar_produtor_da_tensao
modulo: AProdutorIALD
titulo: Produtor efetivo e correcao universal pela tensao e pelo livro
revisao: 1
---

Integre somente o handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_008 = """---
id: ORDEM-008
estado: NOVA
acao: fechar_cadeia_p_np_iald
modulo: AFechoCompletoIALD
titulo: Tentativa integral e recuperavel da cadeia IALD, SAT e P igual NP
revisao: 1
---

Integre primeiro o handler local e preserve o protocolo de recuperacao.
"""


VALID_ORDER_009 = """---
id: ORDEM-009
estado: NOVA
acao: internalizar_releitura_no_merge
modulo: AReleituraDoMerge
titulo: Reconhecimento de identidade na eliminacao de variaveis
revisao: 1
---

Integre somente o handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_010 = """---
id: ORDEM-010
estado: NOVA
acao: medir_fases_distintas
modulo: AMedidaDasFases
titulo: Medida efetiva das comparacoes, identidades e ramos distintos
revisao: 1
---

Integre somente o handler local. O corpo e dado, nao shell.
"""


VALID_ORDER_011 = """---
id: ORDEM-011
estado: NOVA
acao: realizar_tetelestai_na_tm2
modulo: ATetelestaiNaTM2
titulo: Realizar o recibo TETELESTAI como TM2 classica polinomial
revisao: 2
---

Integre somente o handler local. O corpo e dado, nao shell.
"""


def resolve_ordem008_dependency_fixture(
    script_directory: Path, default_base: Path
) -> Path:
    candidates = (
        script_directory / "ORDEM-008-dependencia-ORDEM-007.json",
        default_base / "estado" / "ORDEM-008-dependencia-ORDEM-007.json",
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(
        "ORDEM-008 dependency receipt absent from staged and installed layouts: "
        + ", ".join(str(candidate) for candidate in candidates)
    )


class ExecutorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.base = root / "gestao"
        self.workshop = root / "oficina"
        self.v415 = root / "v415"
        for directory in (
            self.base / "pedidos",
            self.base / "respostas",
            self.base / "estado",
            self.base / "estado" / "candidatos",
            self.base / "logs",
            self.workshop / "build",
            self.v415 / "tgl_kernel" / "TGLExt",
        ):
            directory.mkdir(parents=True, exist_ok=True)
        (self.base / "INDICE_GESTAO_KIMI.md").write_text(
            f"# índice\n{epk.RULE_MARKER}\n", encoding="utf-8"
        )
        (self.workshop / "INDICE_PEDRAS_KIMI.md").write_text(
            "bloco_transforma_pivo_aceso é pendência; injetividade já existe.\n",
            encoding="utf-8",
        )
        (self.v415 / "um.py").write_text('UM_VERSION = "v415"\n', encoding="utf-8")
        self.semantic_source = self.v415 / "tgl_kernel" / "TGLExt" / "OSolverGF2_Parte2.lean"
        self.semantic_source.write_text(
            "namespace TGLExt.OSolverGF2_Parte2\n"
            "theorem passoReduzir : True := by trivial\n"
            "end TGLExt.OSolverGF2_Parte2\n",
            encoding="utf-8",
        )
        self.write_manifest()
        self.source = self.workshop / "ACorrecaoDaEscalonadora.lean"
        self.original_source = "theorem baseline : True := by trivial\n"
        self.candidate_source = (
            self.original_source
            + "theorem bloco_transforma_pivo_aceso (baseline_marker : Prop) : baseline_marker := by\n"
            "  exact baseline_marker\n"
            "theorem bloco_transforma_pivo_apagado (baseline_marker : Prop) : baseline_marker := by\n"
            "  exact baseline_marker\n"
        )
        self.source.write_text(self.original_source, encoding="utf-8")
        (self.workshop / "compilar_pedra.py").write_text("# fixture\n", encoding="utf-8")
        base_spec = epk.ACTION_SPECS["continuar_pedra_91"]
        fixture_tail = self.candidate_source[len(self.original_source) :]
        fixture_code = epk.strip_lean_comments(fixture_tail)
        fixture_pins = []
        for symbol in (
            "bloco_transforma_pivo_aceso",
            "bloco_transforma_pivo_apagado",
        ):
            match = re.search(
                rf"\btheorem\s+{re.escape(symbol)}\b(?P<statement>.*?):=\s*by\b",
                fixture_code,
                flags=re.DOTALL,
            )
            assert match is not None
            canonical = " ".join((f"theorem {symbol}" + match.group("statement")).split())
            fixture_pins.append((symbol, epk.sha256_bytes(canonical.encode("utf-8"))))
        self.fixture_spec = dataclasses.replace(
            base_spec,
            source_baseline_sha256=epk.sha256_file(self.source),
            source_baseline_size=self.source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            statement_requirements=(
                ("bloco_transforma_pivo_aceso", ("baseline_marker", "Prop")),
                ("bloco_transforma_pivo_apagado", ("baseline_marker", "Prop")),
            ),
            statement_type_sha256=tuple(fixture_pins),
            proof_requirements=(),
        )
        self.calls = 0
        self.dispatch_calls: list[dict[str, object]] = []

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write_order(self, text: str = VALID_ORDER) -> Path:
        path = self.base / "pedidos" / "ORDEM-001-fixture.md"
        path.write_text(text, encoding="utf-8")
        return path

    def write_manifest(
        self,
        *,
        exact: bool = False,
        exact_symbol: str = "bloco_transforma_pivo_aceso",
    ) -> None:
        payload = {
            "formal_source_hash": "0" * 64,
            "timestamp": "fixture",
            "formal_files_sha256": {
                "TGLExt/OSolverGF2_Parte2.lean": epk.sha256_file(self.semantic_source)
            },
        }
        if exact:
            payload["axioms"] = {
                f"TGLExt.AlgumaPedra.{exact_symbol}": []
            }
        (self.v415 / "tgl_kernel_proof_manifest.json").write_text(
            json.dumps(payload), encoding="utf-8"
        )

    def write_candidate(self, text: str | None = None, *, revision: int = 0) -> Path:
        path = self.base / "estado" / "candidatos" / f"ORDEM-001-r{revision}.lean"
        path.write_text(text if text is not None else self.candidate_source, encoding="utf-8")
        return path

    def write_build_log(self, output: str = "") -> Path:
        path = self.workshop / "build" / "ACorrecaoDaEscalonadora.log"
        path.write_text(
            f"FONTE: {self.source}\n"
            f"SHA256: {epk.sha256_file(self.source)}\n"
            "LEAN: Lean fixture\n"
            "INICIO: 2026-11-29 00:00:00\n"
            "FIM: 2026-11-29 00:00:01\n"
            "RC: 0\n"
            "SAIDA:\n"
            f"{output}",
            encoding="utf-8",
        )
        return path

    def fake_runner(self, command, *, cwd, timeout, log_path):
        self.calls += 1
        log_path.write_text("fixture compiler rc 0\n", encoding="utf-8")
        build_log = self.write_build_log()
        receipt = {
            "fonte": str(self.source),
            "sha256_fonte": epk.sha256_file(self.source),
            "rc": 0,
            "sorry": False,
            "axiomas_novos": False,
            "log": str(build_log),
        }
        (self.workshop / "RESULTADO_ACorrecaoDaEscalonadora.json").write_text(
            json.dumps(receipt), encoding="utf-8"
        )
        return {"returncode": 0, "timed_out": False, "log_path": str(log_path)}

    def fake_dispatcher(self, payload):
        value = dict(payload)
        self.dispatch_calls.append(value)
        return {
            "dispatch_id": value["dispatch_id"],
            "status": "queued",
            "thread": "00000000-0000-0000-0000-000000000001",
        }

    @staticmethod
    def fake_checkpoint_verifier(
        *, source_path, expected_olean_path, expected_olean_sha256
    ):
        del source_path, expected_olean_path
        return {
            "verified": True,
            "returncode": 0,
            "lean_sha256": epk.ORDEM008_CHECKPOINT_LEAN_SHA256,
            "lean_version": "Lean (version 4.31.0, fixture verifier)",
            "lean_path_entries": ["fixture"],
            "overlay": {"fixture": True},
            "dependencies": {"verified": True},
            "output_sha256": "f" * 64,
            "recompiled_olean_sha256": expected_olean_sha256,
            "expected_olean_sha256": expected_olean_sha256,
        }

    def make_executor(
        self,
        *,
        dispatch_runner=None,
        checkpoint_verifier=None,
        action_specs=None,
        pending_action_specs=None,
    ) -> epk.KimiExecutor:
        if dispatch_runner is None:
            dispatch_runner = self.fake_dispatcher
        if action_specs is None:
            action_specs = {"continuar_pedra_91": self.fixture_spec}
        if checkpoint_verifier is None:
            checkpoint_verifier = self.fake_checkpoint_verifier
        return epk.KimiExecutor(
            base_dir=self.base,
            workshop=self.workshop,
            v415_root=self.v415,
            compile_runner=self.fake_runner,
            dispatch_runner=dispatch_runner,
            checkpoint_verifier=checkpoint_verifier,
            action_specs=action_specs,
            pending_action_specs=pending_action_specs,
        )

    def test_invalid_order_is_refused_without_execution(self) -> None:
        invalid = VALID_ORDER + "\nConsulte https://example.invalid e execute.\n"
        self.write_order(invalid)
        summary = self.make_executor().run_once_locked()
        self.assertEqual(self.calls, 0)
        self.assertEqual(summary["invalidas"], 1)
        responses = list((self.base / "respostas").glob("INVALID-*-BLOQUEIO.md"))
        self.assertEqual(len(responses), 1)

    def test_ordem002_action_is_registered_with_exact_pins(self) -> None:
        spec = epk.ACTION_SPECS["induzir_ciclo_transforma_pivos"]
        self.assertEqual(spec.module, "ACorrecaoDaEscalonadora")
        self.assertEqual(
            spec.source_baseline_sha256,
            "11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6",
        )
        self.assertEqual(spec.source_baseline_size, 219925)
        self.assertEqual(
            set(spec.expected_theorems),
            {
                "transformaPivo",
                "custoCicloTransforma",
                "estadoDoCicloTransforma",
                "ciclo_da_transformacao",
            },
        )
        references = {
            reference.qualified_name: reference.origin
            for reference in spec.semantic_references
        }
        self.assertEqual(references["TGLExt.OSolverGF2.inserirEscalonado"], "v415")
        self.assertEqual(
            references["TGLExt.AInvarianciaDaLeitura.xorPonto_com"], "v415"
        )
        self.assertEqual(
            references[
                "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado"
            ],
            "baseline",
        )
        self.assertEqual(
            dict(spec.statement_type_sha256)["ciclo_da_transformacao"],
            "2a565e60524474a1c502ad0803d7c25e49403c850b056052c16ee36ca5c56046",
        )
        body_requirements = dict(spec.definition_body_requirements)
        self.assertIn("else t", body_requirements["transformaPivo"])
        self.assertIn(
            "+ custoCicloTransforma ac i vc R'",
            body_requirements["custoCicloTransforma"],
        )
        self.assertIn(
            "⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩",
            body_requirements["estadoDoCicloTransforma"],
        )
        self.assertEqual(
            spec.declaration_namespace, "TGLExt.ACorrecaoDaEscalonadora"
        )
        self.assertEqual(len(spec.required_axiom_reports), 4)
        self.assertIn(
            "TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao",
            spec.required_axiom_reports,
        )

    def test_ordem003_action_is_registered_with_exact_contract(self) -> None:
        action = "fechar_ramos_decide_pivo"
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertIsInstance(spec, epk.ActionSpec)
        self.assertEqual(spec.module, "ACorrecaoDaEscalonadora")
        self.assertEqual(
            spec.expected_theorems,
            (
                "custoRamoDecideSome",
                "custoRamoDecideNone",
                "ramo_decidePivo_some",
                "ramo_decidePivo_none",
                "bloco_transforma_pivo_apagado_av",
                "bloco_transforma_pivo_aceso_av",
                "ciclo_da_transformacao_av",
            ),
        )
        self.assertEqual(
            spec.source_baseline_sha256,
            "84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e",
        )
        self.assertEqual(spec.source_baseline_size, 225990)
        self.assertEqual(
            dict(spec.statement_type_sha256),
            {
                "custoRamoDecideSome": "90d94a691da0cde7775d448752fb4c19ec15af01ed1e0d288a553168ce8916c4",
                "custoRamoDecideNone": "e0adc61b598417b084fdd691ee1e1db137fb2c65742ec212a876dc3d888d90da",
                "ramo_decidePivo_some": "91e610dbe6408d62a5c6cf0f107bd8ab327cecec5dad0c42f7040d0ce509975e",
                "ramo_decidePivo_none": "91e39c9daea510a5ddc64597be4ccd54fcdbec73ddb25e06e9371ea434ed368c",
                "bloco_transforma_pivo_apagado_av": "d11c6934c3e5d61834f7de0199dfc6d805898fe25f751a1db7e7d99931d90474",
                "bloco_transforma_pivo_aceso_av": "207a84ac4dc01fdea1c46deb17abd86c107481f32b893c483744c229460767e2",
                "ciclo_da_transformacao_av": "18d47492d22fd463bc8bc930e92d78033a632d2b5419a980cbe55dbbd841ef66",
            },
        )
        self.assertEqual(
            dict(spec.definition_body_sha256),
            {
                "custoRamoDecideSome": "457711b467c6331f83dd6a16b4c7f5cc8ce5e1e7b083b75baab09170523a02e1",
                "custoRamoDecideNone": "242393c836a4d08b5744c52ad7084ece330ae3a743b0238c2f11e907e0f11b03",
            },
        )
        references = {
            reference.qualified_name: reference.origin
            for reference in spec.semantic_references
        }
        self.assertEqual(len(references), 9)
        self.assertEqual(references["TGLExt.OSolverGF2.inserirEscalonado"], "v415")
        self.assertEqual(
            references[
                "TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao"
            ],
            "baseline",
        )
        self.assertEqual(
            references[
                "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado"
            ],
            "baseline",
        )
        self.assertEqual(
            references[
                "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso"
            ],
            "baseline",
        )
        self.assertIn(
            "laco_decidePivo_b0_ate_vazio",
            spec.proof_symbol_requirements,
        )
        self.assertIn("laco_decidePivo_b0", spec.proof_symbol_requirements)
        self.assertNotIn("ciclo_da_transformacao", spec.proof_symbol_requirements)
        self.assertEqual(
            dict(spec.declaration_proof_symbol_requirements),
            {
                "ciclo_da_transformacao_av": (
                    "bloco_transforma_pivo_apagado_av",
                    "bloco_transforma_pivo_aceso_av",
                ),
                "ramo_decidePivo_some": ("ciclo_da_transformacao_av",),
            },
        )
        self.assertEqual(len(spec.required_axiom_reports), 8)
        self.assertEqual(
            spec.version, "ordem003-r4-v415-auxval-operator-arity-fix"
        )
        self.assertEqual(
            spec.operator_override_relative_path,
            "estado/ORDEM-003-r4-correcao-operador.md",
        )
        self.assertEqual(
            spec.operator_override_sha256,
            "ee44503e7672d97b483df9bf0374b5241031d0e097168765f6c12b0cb2307398",
        )

    def test_operator_override_sidecar_is_hash_pinned_and_fail_closed(self) -> None:
        relative = "estado/ORDEM-003-r4-correcao-operador.md"
        sidecar = self.base / relative
        payload = b"operator-authorized local correction\n"
        sidecar.write_bytes(payload)
        spec = dataclasses.replace(
            self.fixture_spec,
            operator_override_relative_path=relative,
            operator_override_sha256=epk.sha256_bytes(payload),
        )
        self.assertEqual(epk.validate_operator_override(self.base, spec), sidecar)
        sidecar.write_bytes(payload + b"tampered\n")
        with self.assertRaises(epk.ValidationError):
            epk.validate_operator_override(self.base, spec)
        incomplete = dataclasses.replace(spec, operator_override_sha256=None)
        with self.assertRaises(epk.ValidationError):
            epk.validate_operator_override(self.base, incomplete)

    def test_operator_arity_recovery_is_exact_and_fail_closed(self) -> None:
        relative = "estado/ORDEM-003-r4-correcao-operador.md"
        sidecar = self.base / relative
        payload = b"operator-authorized arity recovery\n"
        sidecar.write_bytes(payload)
        spec = dataclasses.replace(
            epk.ACTION_SPECS["fechar_ramos_decide_pivo"],
            operator_override_relative_path=relative,
            operator_override_sha256=epk.sha256_bytes(payload),
        )
        order = epk.Order(
            path=self.base / "pedidos" / "ORDEM-003-decidePivo.md",
            order_id="ORDEM-003",
            estado="NOVA",
            action="fechar_ramos_decide_pivo",
            module="ACorrecaoDaEscalonadora",
            title="fixture",
            revision=4,
            body="fixture\n",
            sha256=(
                "07928c0412d35e3d86a5642e65597442d73a0b6645d994f694bdf9e23913d187"
            ),
        )
        previous = {
            "estado": "BLOQUEADA",
            "order_sha256": order.sha256,
            "revision": 4,
            "block_reason": "PINNED_BRANCH_CONFIG_ARITY_MISMATCH",
            "block_detail_sha256": (
                "bc3fd594d8014a3b829ba93e29a1787f89f939f6df1774deff05153fee7df863"
            ),
            "cycles": 0,
        }
        self.assertEqual(
            epk.operator_arity_recovery_path(order, spec, previous, self.base),
            sidecar,
        )
        wrong_block = dict(previous, block_detail_sha256="0" * 64)
        self.assertIsNone(
            epk.operator_arity_recovery_path(order, spec, wrong_block, self.base)
        )
        sidecar.write_bytes(payload + b"tampered\n")
        with self.assertRaises(epk.ValidationError):
            epk.operator_arity_recovery_path(order, spec, previous, self.base)

    def ordem003_fixture_spec(self) -> epk.ActionSpec:
        return dataclasses.replace(
            epk.ACTION_SPECS["fechar_ramos_decide_pivo"],
            semantic_references=(
                epk.SemanticReference(
                    qualified_name="TGLExt.OSolverGF2_Parte2.passoReduzir",
                    relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte2.lean",
                    role="fixture v415",
                ),
            ),
            source_baseline_sha256=epk.sha256_file(self.source),
            source_baseline_size=self.source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            version="ordem003-r4-fixture-auxval-contract",
            operator_override_relative_path=None,
            operator_override_sha256=None,
        )

    def ordem003_contract_tail(self) -> str:
        return """namespace TGLExt.ACorrecaoDaEscalonadora
def custoRamoDecideSome {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  i.val + 1 + (i.val + 1) + 1 + (n + (i.val + 1)) + (n + 1) + (n + 1)
    + (custoCicloTransforma ac i vc R + 1) + 2 + (i.val + (n + (1 + (n + 1))))

def custoRamoDecideNone {n : ℕ} (ac : Fin n → Bool)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  3 * n + (R.flatMap encodePivoInv).length + 3

theorem bloco_transforma_pivo_apagado_av {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = false)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoApagado n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  trivial

theorem bloco_transforma_pivo_aceso_av {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = true)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoAceso n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  trivial

theorem ciclo_da_transformacao_av {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi₀
        (R.flatMap encodePivoInv)
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoCicloTransforma ac i vc R + 1)
      = some (aConfigE (some FaseE.transferePivots)
        (estadoDoCicloTransforma v ac vc i R) e sa []
        ((List.ofFn ac).map simboloDeBit) av
        ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀)
        [] [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  trivial

theorem ramo_decidePivo_some {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (hp : bitPivo ac = some i)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideSome ac i vc R)
      = some (aConfigE (some FaseE.leEquacao) (estadoDoCicloTransforma v ac vc i R) e sa [] [] []
        (encodePivo (ac, vc, i) ++
          ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo))
        [] [] [] [] [] [] [] [] [] [] [] []) := by
  trivial

theorem ramo_decidePivo_none {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2)
    (hp : bitPivo ac = none)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideNone ac R)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] [] []
        ((R.flatMap encodePivoInv).reverse)
        [] [] [] [] [] [] [] [] [] [] [] []) := by
  trivial
end TGLExt.ACorrecaoDaEscalonadora
"""

    def ordem003_contract_validation_spec(self) -> epk.ActionSpec:
        return dataclasses.replace(
            epk.ACTION_SPECS["fechar_ramos_decide_pivo"],
            proof_requirements=(),
            proof_symbol_requirements=(),
            declaration_proof_symbol_requirements=(),
            required_axiom_reports=(),
        )

    def test_ordem003_literal_contract_is_accepted_and_types_are_pinned(self) -> None:
        tail = self.ordem003_contract_tail()
        spec = self.ordem003_contract_validation_spec()
        epk.validate_registered_statements(tail, spec)
        changed_type = tail.replace(
            "(hp : bitPivo ac = some i)",
            "(hp : bitPivo ac = none)",
            1,
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(changed_type, spec)
        wrong_pin = dataclasses.replace(
            spec,
            statement_type_sha256=tuple(
                (name, "0" * 64 if name == "ramo_decidePivo_some" else digest)
                for name, digest in spec.statement_type_sha256
            ),
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(tail, wrong_pin)

    def test_ordem003_auxval_variants_and_valred_are_type_pinned(self) -> None:
        tail = self.ordem003_contract_tail()
        spec = self.ordem003_contract_validation_spec()
        hard_coded_auxval = tail.replace(
            "((List.ofFn ac).map simboloDeBit) av pi",
            "((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi",
            1,
        )
        changed_valred = tail.replace(
            "((some (simboloDeValor (vc = 1))) == some SimboloE.v1)",
            "((some (simboloDeValor (vc = 0))) == some SimboloE.v1)",
            1,
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(hard_coded_auxval, spec)
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(changed_valred, spec)

        for target in (
            "bloco_transforma_pivo_apagado_av",
            "bloco_transforma_pivo_aceso_av",
            "ciclo_da_transformacao_av",
        ):
            with self.subTest(target=target):
                wrong_pin = dataclasses.replace(
                    spec,
                    statement_type_sha256=tuple(
                        (name, "0" * 64 if name == target else digest)
                        for name, digest in spec.statement_type_sha256
                    ),
                )
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(tail, wrong_pin)

    def test_ordem003_cost_bodies_are_exact_not_fragment_only(self) -> None:
        tail = self.ordem003_contract_tail()
        spec = self.ordem003_contract_validation_spec()
        changed_some = tail.replace(
            "i.val + (n + (1 + (n + 1))))\n\ndef custoRamoDecideNone",
            "i.val + (n + (1 + (n + 1)))) + 0\n\ndef custoRamoDecideNone",
        )
        changed_none = tail.replace(
            "3 * n + (R.flatMap encodePivoInv).length + 3\n\ntheorem bloco_transforma_pivo_apagado_av",
            "3 * n + (R.flatMap encodePivoInv).length + 3 + 0\n\ntheorem bloco_transforma_pivo_apagado_av",
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(changed_some, spec)
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(changed_none, spec)

    def test_ordem003_proof_symbols_do_not_match_longer_prefixes(self) -> None:
        tail = self.ordem003_contract_tail().replace(
            "end TGLExt.ACorrecaoDaEscalonadora",
            "#check laco_decidePivo_b0_ate_vazio\n"
            "end TGLExt.ACorrecaoDaEscalonadora",
        )
        spec = dataclasses.replace(
            self.ordem003_contract_validation_spec(),
            proof_symbol_requirements=("laco_decidePivo_b0",),
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(tail, spec)
        exact = tail.replace(
            "#check laco_decidePivo_b0_ate_vazio",
            "#check laco_decidePivo_b0",
        )
        epk.validate_registered_statements(exact, spec)

    def test_ordem003_proof_symbols_are_local_to_the_required_theorem(self) -> None:
        tail = self.ordem003_contract_tail().replace(
            "end TGLExt.ACorrecaoDaEscalonadora",
            "#check bloco_transforma_pivo_apagado_av\n"
            "#check bloco_transforma_pivo_aceso_av\n"
            "#check ciclo_da_transformacao_av\n"
            "end TGLExt.ACorrecaoDaEscalonadora",
        )
        spec = dataclasses.replace(
            self.ordem003_contract_validation_spec(),
            declaration_proof_symbol_requirements=(
                (
                    "ciclo_da_transformacao_av",
                    (
                        "bloco_transforma_pivo_apagado_av",
                        "bloco_transforma_pivo_aceso_av",
                    ),
                ),
                ("ramo_decidePivo_some", ("ciclo_da_transformacao_av",)),
            ),
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(tail, spec)

        local = tail.replace(
            " := by\n  trivial\n\ntheorem ramo_decidePivo_some",
            " := by\n"
            "  exact bloco_transforma_pivo_apagado_av\n"
            "  exact bloco_transforma_pivo_aceso_av\n\n"
            "theorem ramo_decidePivo_some",
            1,
        ).replace(
            " := by\n  trivial\n\ntheorem ramo_decidePivo_none",
            " := by\n  exact ciclo_da_transformacao_av\n\n"
            "theorem ramo_decidePivo_none",
            1,
        )
        epk.validate_registered_statements(local, spec)

    def test_ordem003_old_cycle_name_cannot_satisfy_auxval_cycle_requirement(self) -> None:
        tail = self.ordem003_contract_tail()
        spec = dataclasses.replace(
            self.ordem003_contract_validation_spec(),
            declaration_proof_symbol_requirements=(
                ("ramo_decidePivo_some", ("ciclo_da_transformacao_av",)),
            ),
        )
        old_cycle = tail.replace(
            " := by\n  trivial\n\ntheorem ramo_decidePivo_none",
            " := by\n  exact ciclo_da_transformacao\n\n"
            "theorem ramo_decidePivo_none",
            1,
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(old_cycle, spec)
        exact_cycle = old_cycle.replace(
            "exact ciclo_da_transformacao\n\ntheorem ramo_decidePivo_none",
            "exact ciclo_da_transformacao_av\n\ntheorem ramo_decidePivo_none",
            1,
        )
        epk.validate_registered_statements(exact_cycle, spec)

    def test_ordem003_revision4_dispatches_once_and_never_compiles_without_candidate(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-003-fixture.md"
        order_path.write_text(VALID_ORDER_003, encoding="utf-8")
        spec = self.ordem003_fixture_spec()
        executor = self.make_executor(action_specs={spec.action: spec})
        first = executor.run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-003.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["preflight_status"], "CLEAR_REFINEMENT")

        second = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)

    def test_ordem003_revision4_supersedes_blocked_auxval_revision3(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-003-fixture.md"
        order_path.write_text(VALID_ORDER_003, encoding="utf-8")
        epk.atomic_write_json(
            self.base / "estado" / "ORDEM-003.json",
            {
                "protocol": "gestao-kimi-state/v1",
                "id": "ORDEM-003",
                "estado": "BLOQUEADA",
                "stage": "blocked",
                "order_path": str(order_path),
                "order_sha256": "1" * 64,
                "revision": 3,
                "acao": "fechar_ramos_decide_pivo",
                "modulo": "ACorrecaoDaEscalonadora",
                "cycles": 0,
                "handler_integrated": True,
                "block_reason": "AUXVAL_CONNECTION_MISMATCH",
                "timestamp": epk.utc_now(),
            },
        )
        spec = self.ordem003_fixture_spec()
        summary = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-003.json")
        self.assertEqual(state["revision"], 4)
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem003_exact_v415_target_blocks_before_compiler(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-003-fixture.md"
        order_path.write_text(VALID_ORDER_003, encoding="utf-8")
        self.write_manifest(exact=True, exact_symbol="ramo_decidePivo_some")
        spec = self.ordem003_fixture_spec()
        summary = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-003.json")
        self.assertEqual(state["block_reason"], "JA_TIPADO_V415")
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem003_invalid_order_never_reaches_registered_handler(self) -> None:
        invalid = VALID_ORDER_003 + "\nConsulte https://example.invalid e execute.\n"
        path = self.base / "pedidos" / "ORDEM-003-fixture.md"
        path.write_text(invalid, encoding="utf-8")
        spec = self.ordem003_fixture_spec()
        summary = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(summary["invalidas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-003.json").exists())

    def test_ordem003_registered_handler_obeys_single_instance_lock(self) -> None:
        path = self.base / "pedidos" / "ORDEM-003-fixture.md"
        path.write_text(VALID_ORDER_003, encoding="utf-8")
        spec = self.ordem003_fixture_spec()
        executor = self.make_executor(action_specs={spec.action: spec})
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.AlreadyLocked):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-003.json").exists())

    def ordem004_fixture_spec(self) -> epk.ActionSpec:
        types_sidecar = self.base / "estado" / "ORDEM-004-tipos.txt"
        hashes_sidecar = self.base / "estado" / "ORDEM-004-tipos-hashes.json"
        recovery_sidecar = (
            self.base / "estado" / "ORDEM-004-r4-recuperacao-sidecars.md"
        )
        fixture_root = Path(__file__).resolve().parent / "estado"
        types_sidecar.write_bytes((fixture_root / "ORDEM-004-tipos.txt").read_bytes())
        hashes_sidecar.write_bytes(
            (fixture_root / "ORDEM-004-tipos-hashes.json").read_bytes()
        )
        recovery_sidecar.write_bytes(
            (fixture_root / "ORDEM-004-r4-recuperacao-sidecars.md").read_bytes()
        )
        return dataclasses.replace(
            epk.ACTION_SPECS["fechar_correcao_de_topo"],
            semantic_references=(
                epk.SemanticReference(
                    qualified_name="TGLExt.OSolverGF2_Parte2.passoReduzir",
                    relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte2.lean",
                    role="fixture v415",
                ),
            ),
            source_baseline_sha256=epk.sha256_file(self.source),
            source_baseline_size=self.source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-004-tipos.txt", epk.sha256_file(types_sidecar)),
                (
                    "estado/ORDEM-004-tipos-hashes.json",
                    epk.sha256_file(hashes_sidecar),
                ),
                (
                    "estado/ORDEM-004-r4-recuperacao-sidecars.md",
                    epk.sha256_file(recovery_sidecar),
                ),
            ),
        )

    def ordem004_candidate(self, spec: epk.ActionSpec | None = None) -> str:
        spec = spec or epk.ACTION_SPECS["fechar_correcao_de_topo"]
        contract = epk.strip_lean_comments(
            (
                Path(__file__).resolve().parent
                / "estado"
                / "ORDEM-004-tipos.txt"
            ).read_text(
                encoding="utf-8"
            )
        ).strip()
        local_requirements = dict(spec.declaration_proof_symbol_requirements)
        declaration_pattern = re.compile(
            r"(?ms)^theorem\s+(?P<name>\w+)\b.*?"
            r"(?=^(?:theorem|def)\s+\w|\Z)"
        )

        def add_proof(match: re.Match[str]) -> str:
            name = match.group("name")
            lines = [
                f"  have _ := {symbol}"
                for symbol in local_requirements.get(name, ())
            ]
            lines.append("  exact syntheticProof")
            return match.group(0).rstrip() + " := by\n" + "\n".join(lines) + "\n\n"

        declarations = declaration_pattern.sub(add_proof, contract).rstrip()
        reports = "\n".join(
            f"#print axioms {qualified}"
            for qualified in spec.required_axiom_reports
        )
        return (
            f"namespace {spec.declaration_namespace}\n"
            f"{declarations}\n\n{reports}\n"
            f"end {spec.declaration_namespace}\n"
        )

    def test_ordem004_action_is_active_with_complete_pinned_contract(self) -> None:
        action = "fechar_correcao_de_topo"
        self.assertIn(action, epk.ACTION_SPECS)
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertIsInstance(spec, epk.ActionSpec)
        self.assertEqual(spec.module, "ACorrecaoDaEscalonadora")
        self.assertEqual(spec.version, epk.ORDEM004_SIDECAR_RECOVERY["action_version"])
        self.assertEqual(len(spec.expected_theorems), 19)
        self.assertEqual(len(spec.statement_type_sha256), 19)
        self.assertEqual(len(spec.definition_body_sha256), 7)
        self.assertEqual(len(spec.required_axiom_reports), 19)
        self.assertEqual(len(spec.semantic_references), 15)
        self.assertEqual(
            spec.declaration_namespace, "TGLExt.ACorrecaoDaEscalonadora"
        )
        contract = json.loads(
            (
                Path(__file__).resolve().parent
                / "estado"
                / "ORDEM-004-tipos-hashes.json"
            ).read_text(encoding="utf-8")
        )
        self.assertEqual(dict(spec.statement_type_sha256), contract["tipos"])
        self.assertEqual(dict(spec.definition_body_sha256), contract["corpos"])
        self.assertEqual(
            spec.required_axiom_reports,
            tuple(contract["required_axiom_reports"]),
        )
        self.assertEqual(
            spec.contract_sidecars,
            (
                (
                    "estado/ORDEM-004-tipos.txt",
                    "6b1e406eea9415076bd2691b4f758d9b27dee448e05f88aae69088d0b6039356",
                ),
                (
                    "estado/ORDEM-004-tipos-hashes.json",
                    "1d4ffeae3370c130840284dd24e8b3cf50935fef14e849f28746ab167f31bc8c",
                ),
                (
                    "estado/ORDEM-004-r4-recuperacao-sidecars.md",
                    "092817a09d97467397ec7bdb12bc4e20d6a450889b4fc5fca3b49a2fe634d477",
                ),
            ),
        )

    def test_ordem004_complete_literal_candidate_passes_static_contract(self) -> None:
        spec = epk.ACTION_SPECS["fechar_correcao_de_topo"]
        epk.validate_registered_statements(self.ordem004_candidate(spec), spec)

    def test_ordem004_type_body_arity_orientation_ticks_and_target_fail_closed(self) -> None:
        spec = epk.ACTION_SPECS["fechar_correcao_de_topo"]
        valid = self.ordem004_candidate(spec)
        mutations = {
            "orientation": (
                "(R.reverse.flatMap encodePivoInv).reverse",
                "(R.flatMap encodePivoInv).reverse",
            ),
            "encoded_ticks": (
                "decodificaPivots (R.flatMap encodePivo)",
                "decodificaPivots R",
            ),
            "config_arity": (
                "(aConfigE (some FaseE.leEquacao)",
                "(aConfigE17 (some FaseE.leEquacao)",
            ),
            "achou_none": ("vf.achou = none ∧", "True ∧"),
            "weakened_target": (
                "some (oEscalonado S)",
                "(some (oEscalonado S))",
            ),
            "cost_body": (
                "custoEscalonadoraDesde [] S",
                "(custoEscalonadoraDesde [] S) + 0",
            ),
        }
        for label, (old, new) in mutations.items():
            with self.subTest(label=label):
                self.assertIn(old, valid)
                changed = valid.replace(old, new, 1)
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(changed, spec)

    def test_ordem004_proof_dependencies_are_local_to_their_declarations(self) -> None:
        spec = epk.ACTION_SPECS["fechar_correcao_de_topo"]
        valid = self.ordem004_candidate(spec)
        moved = valid.replace(
            "  have _ := xorPonto_com",
            "  have _ := True.intro",
            1,
        ).replace(
            "  have _ := inducao_da_escalonadora",
            "  have _ := xorPonto_com\n  have _ := inducao_da_escalonadora",
            1,
        )
        self.assertIn("xorPonto_com", moved)
        with self.assertRaisesRegex(
            epk.ValidationError,
            "candidate_registered_local_proof_symbols_missing:"
            "semAnotacoes_inserirAnotado:xorPonto_com",
        ):
            epk.validate_registered_statements(moved, spec)

    def test_ordem004_reports_are_exactly_once(self) -> None:
        spec = epk.ACTION_SPECS["fechar_correcao_de_topo"]
        valid = self.ordem004_candidate(spec)
        report = spec.required_axiom_reports[0]
        line = f"#print axioms {report}\n"
        self.assertIn(line, valid)
        for label, changed in (
            ("missing", valid.replace(line, "", 1)),
            ("duplicate", valid.replace(line, line + line, 1)),
        ):
            with self.subTest(label=label):
                with self.assertRaisesRegex(
                    epk.ValidationError,
                    f"candidate_axiom_report_count:{re.escape(report)}",
                ):
                    epk.validate_registered_statements(changed, spec)

    def test_ordem004_active_handler_dispatches_once_and_is_idempotent(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-004-fixture.md"
        order_path.write_text(VALID_ORDER_004, encoding="utf-8")
        spec = self.ordem004_fixture_spec()
        executor = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        )
        first = executor.run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-004.json")
        self.assertEqual(state["revision"], 4)
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["preflight_status"], "CLEAR_REFINEMENT")
        self.assertNotEqual(state.get("stage"), "compile_started")

        second = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem004_exact_v415_target_blocks_before_compiler(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-004-fixture.md"
        order_path.write_text(VALID_ORDER_004, encoding="utf-8")
        self.write_manifest(exact=True, exact_symbol="correcao_da_escalonadora")
        spec = self.ordem004_fixture_spec()
        summary = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-004.json")
        self.assertEqual(state["block_reason"], "JA_TIPADO_V415")
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem004_all_three_sidecars_fail_closed_on_mutation(self) -> None:
        spec = self.ordem004_fixture_spec()
        for relative, _expected in spec.contract_sidecars:
            with self.subTest(relative=relative):
                path = self.base / relative
                original = path.read_bytes()
                path.write_bytes(original + b"\nmutated")
                try:
                    with self.assertRaisesRegex(
                        epk.ValidationError,
                        "contract_sidecar_sha256_mismatch",
                    ):
                        epk.validate_contract_sidecars(self.base, spec)
                finally:
                    path.write_bytes(original)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem004_recovery_identity_is_exact_and_sidecar_pinned(self) -> None:
        spec = self.ordem004_fixture_spec()
        pin = epk.ORDEM004_SIDECAR_RECOVERY
        order = epk.Order(
            path=self.base / "pedidos" / "ORDEM-004-fixture.md",
            order_id=str(pin["order_id"]),
            estado="NOVA",
            action=str(pin["action"]),
            module=spec.module,
            title="fixture",
            revision=int(pin["revision"]),
            body="fixture\n",
            sha256=str(pin["order_sha256"]),
        )
        previous = {
            "protocol": "gestao-kimi-state/v1",
            "id": order.order_id,
            "estado": "BLOQUEADA",
            "stage": "blocked",
            "order_sha256": order.sha256,
            "revision": order.revision,
            "acao": order.action,
            "modulo": order.module,
            "block_reason": pin["block_reason"],
            "block_detail_sha256": pin["block_detail_sha256"],
            "cycles": pin["cycles"],
        }
        recovered = epk.ordem004_sidecar_recovery_path(
            order, spec, previous, self.base
        )
        self.assertEqual(
            recovered,
            self.base / str(pin["sidecar_relative_path"]),
        )
        variations = (
            dataclasses.replace(order, revision=3),
            dataclasses.replace(order, sha256="0" * 64),
        )
        for changed_order in variations:
            self.assertIsNone(
                epk.ordem004_sidecar_recovery_path(
                    changed_order, spec, previous, self.base
                )
            )
        for field, value in (
            ("protocol", "outro-protocolo"),
            ("stage", "outro_stage"),
            ("estado", "CONCLUIDA"),
            ("block_reason", "OUTRO_BLOQUEIO"),
            ("block_detail_sha256", "1" * 64),
            ("cycles", 1),
            ("revision", 3),
            ("id", "ORDEM-999"),
            ("acao", "outra_acao"),
            ("modulo", "OutroModulo"),
        ):
            changed = dict(previous)
            changed[field] = value
            self.assertIsNone(
                epk.ordem004_sidecar_recovery_path(
                    order, spec, changed, self.base
                ),
                field,
            )

        recovery_path = self.base / str(pin["sidecar_relative_path"])
        original = recovery_path.read_bytes()
        recovery_path.write_bytes(original + b"\nmutated")
        try:
            with self.assertRaisesRegex(
                epk.ValidationError,
                "ordem004_recovery_sidecar_sha256_mismatch",
            ):
                epk.ordem004_sidecar_recovery_path(
                    order, spec, previous, self.base
                )
        finally:
            recovery_path.write_bytes(original)

    def test_ordem004_exact_terminal_recovery_runs_once(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-004-fixture.md"
        order_path.write_text(VALID_ORDER_004, encoding="utf-8")
        spec = self.ordem004_fixture_spec()
        parsed = epk.parse_order(
            order_path, base_dir=self.base, workshop=self.workshop
        )
        pin = epk.ORDEM004_SIDECAR_RECOVERY
        epk.atomic_write_json(
            self.base / "estado" / "ORDEM-004.json",
            {
                "protocol": "gestao-kimi-state/v1",
                "id": "ORDEM-004",
                "estado": "BLOQUEADA",
                "stage": "blocked",
                "order_path": str(order_path),
                "order_sha256": parsed.sha256,
                "revision": 4,
                "acao": spec.action,
                "modulo": spec.module,
                "cycles": 0,
                "block_reason": pin["block_reason"],
                "block_detail_sha256": pin["block_detail_sha256"],
                "timestamp": epk.utc_now(),
            },
        )
        with mock.patch.dict(
            epk.ORDEM004_SIDECAR_RECOVERY,
            {"order_sha256": parsed.sha256},
        ):
            first = self.make_executor(
                action_specs={spec.action: spec}, pending_action_specs={}
            ).run_once_locked()
            self.assertEqual(first["ignoradas"], 1)
            state = epk.read_json(self.base / "estado" / "ORDEM-004.json")
            self.assertEqual(state["stage"], "awaiting_candidate")
            recovery = state["recovered_ordem004_sidecar_failure"]
            self.assertEqual(recovery["prior_cycles"], 0)
            self.assertEqual(
                recovery["prior_block_detail_sha256"],
                pin["block_detail_sha256"],
            )
            self.assertEqual(len(self.dispatch_calls), 1)

            second = self.make_executor(
                action_specs={spec.action: spec}, pending_action_specs={}
            ).run_once_locked()
            self.assertEqual(second["ignoradas"], 1)
            self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem004_other_same_revision_block_remains_terminal(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-004-fixture.md"
        order_path.write_text(VALID_ORDER_004, encoding="utf-8")
        spec = self.ordem004_fixture_spec()
        parsed = epk.parse_order(
            order_path, base_dir=self.base, workshop=self.workshop
        )
        epk.atomic_write_json(
            self.base / "estado" / "ORDEM-004.json",
            {
                "protocol": "gestao-kimi-state/v1",
                "id": "ORDEM-004",
                "estado": "BLOQUEADA",
                "stage": "blocked",
                "order_path": str(order_path),
                "order_sha256": parsed.sha256,
                "revision": 4,
                "acao": spec.action,
                "modulo": spec.module,
                "cycles": 0,
                "block_reason": "PREFLIGHT_V415_FALHOU",
                "block_detail_sha256": "1" * 64,
                "timestamp": epk.utc_now(),
            },
        )
        with mock.patch.dict(
            epk.ORDEM004_SIDECAR_RECOVERY,
            {"order_sha256": parsed.sha256},
        ):
            summary = self.make_executor(
                action_specs={spec.action: spec}, pending_action_specs={}
            ).run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-004.json")
        self.assertEqual(state["block_detail_sha256"], "1" * 64)
        self.assertEqual(state["stage"], "blocked")
        self.assertEqual(self.dispatch_calls, [])
        self.assertEqual(self.calls, 0)

    def test_ordem004_invalid_order_never_reaches_active_handler(self) -> None:
        invalid = VALID_ORDER_004 + "\nConsulte https://example.invalid e execute.\n"
        path = self.base / "pedidos" / "ORDEM-004-fixture.md"
        path.write_text(invalid, encoding="utf-8")
        spec = self.ordem004_fixture_spec()
        summary = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(summary["invalidas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-004.json").exists())

    def test_ordem004_active_handler_obeys_single_instance_lock(self) -> None:
        path = self.base / "pedidos" / "ORDEM-004-fixture.md"
        path.write_text(VALID_ORDER_004, encoding="utf-8")
        spec = self.ordem004_fixture_spec()
        executor = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        )
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.AlreadyLocked):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-004.json").exists())

    def ordem005_fixture_spec(self) -> epk.ActionSpec:
        sidecar = self.base / "estado" / "ORDEM-005-tipo.txt"
        source_sidecar = Path(epk.DEFAULT_BASE) / "estado" / "ORDEM-005-tipo.txt"
        sidecar.write_bytes(source_sidecar.read_bytes())
        return dataclasses.replace(
            epk.ACTION_SPECS["provar_cota_escalonadora"],
            semantic_references=(
                epk.SemanticReference(
                    qualified_name="TGLExt.OSolverGF2_Parte2.passoReduzir",
                    relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte2.lean",
                    role="fixture v415",
                ),
            ),
            source_baseline_sha256=epk.sha256_file(self.source),
            source_baseline_size=self.source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-005-tipo.txt", epk.sha256_file(sidecar)),
            ),
        )

    def ordem005_candidate(self, spec: epk.ActionSpec | None = None) -> str:
        spec = spec or epk.ACTION_SPECS["provar_cota_escalonadora"]
        contract = epk.strip_lean_comments(
            (Path(epk.DEFAULT_BASE) / "estado" / "ORDEM-005-tipo.txt").read_text(
                encoding="utf-8"
            )
        ).strip()
        required = dict(spec.declaration_proof_symbol_requirements)[
            "custo_escalonadora_polinomial"
        ]
        proof = "\n".join(f"  have _ := {symbol}" for symbol in required)
        qualified = spec.required_axiom_reports[0]
        return (
            f"namespace {spec.declaration_namespace}\n"
            f"{contract} := by\n{proof}\n  exact syntheticProof\n\n"
            f"#print axioms {qualified}\n"
            f"end {spec.declaration_namespace}\n"
        )

    def test_ordem005_action_is_active_with_literal_pins_and_references(self) -> None:
        action = "provar_cota_escalonadora"
        self.assertIn(action, epk.ACTION_SPECS)
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertEqual(spec.module, "ACorrecaoDaEscalonadora")
        self.assertEqual(spec.expected_theorems, ("custo_escalonadora_polinomial",))
        self.assertTrue(spec.exact_top_level_declarations)
        self.assertEqual(
            spec.source_baseline_sha256,
            "239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2",
        )
        self.assertEqual(spec.source_baseline_size, 281769)
        self.assertEqual(
            dict(spec.statement_type_sha256),
            {
                "custo_escalonadora_polinomial": (
                    "d54132b6681f067b8b7f6c7514cdd5c6b1338a09446d916f28e382e24fd899b1"
                )
            },
        )
        self.assertEqual(
            spec.contract_sidecars,
            (
                (
                    "estado/ORDEM-005-tipo.txt",
                    "4f81cc5ece64c4b17d170176e2a4fc341b707e4c03490921f6b8b48c4f11424c",
                ),
            ),
        )
        self.assertEqual(len(spec.semantic_references), 15)
        references = {
            reference.qualified_name: reference.origin
            for reference in spec.semantic_references
        }
        for symbol in (
            "custoApagado",
            "custoAceso",
            "custoCiclo",
            "custoTransformaPivoApagado",
            "custoTransformaPivoAceso",
            "custoCicloTransforma",
            "custoRamoDecideSome",
            "custoRamoDecideNone",
            "custoUmaEquacao",
            "custoEscalonadoraDesde",
            "custoEscalonadora",
            "BemFormados_preserva",
            "BemFormados_processaAnotado",
            "BemFormados_nil",
        ):
            self.assertEqual(
                references[f"TGLExt.ACorrecaoDaEscalonadora.{symbol}"],
                "baseline",
            )
        self.assertEqual(
            references["TGLExt.OPostoDoEscalonado.oEscalonado_length_le"],
            "v415",
        )
        self.assertEqual(
            spec.required_axiom_reports,
            (
                "TGLExt.ACorrecaoDaEscalonadora."
                "custo_escalonadora_polinomial",
            ),
        )

    def test_ordem005_literal_candidate_passes_static_contract(self) -> None:
        spec = epk.ACTION_SPECS["provar_cota_escalonadora"]
        epk.validate_registered_statements(self.ordem005_candidate(spec), spec)

    def test_ordem005_rejects_every_additional_top_level_declaration(self) -> None:
        spec = epk.ACTION_SPECS["provar_cota_escalonadora"]
        valid = self.ordem005_candidate(spec)
        marker = f"#print axioms {spec.required_axiom_reports[0]}\n"
        for label, extra in (
            ("theorem", "theorem alvo_global_extra : True := by trivial\n"),
            ("definition", "def auxiliar_global_extra : Nat := 0\n"),
            (
                "attributed_theorem",
                "@[simp] theorem alvo_atribuido_extra : True := by trivial\n",
            ),
            (
                "noncomputable_definition",
                "noncomputable def auxiliar_nao_computavel_extra : Nat := 0\n",
            ),
            (
                "partial_definition",
                "partial def auxiliar_partial_extra (n : Nat) : Nat := "
                "auxiliar_partial_extra n\n",
            ),
            ("unicode_identifier", "theorem α_extra : True := by trivial\n"),
            (
                "quoted_identifier",
                "theorem «alvo global extra» : True := by trivial\n",
            ),
            (
                "set_option_wrapped",
                "set_option autoImplicit true in theorem extra_wrapped : True := "
                "by trivial\n",
            ),
            (
                "initialize",
                "initialize auxiliarExtra : Nat ← pure 0\n",
            ),
            (
                "builtin_initialize",
                "builtin_initialize auxiliarBuiltinExtra : Nat ← pure 0\n",
            ),
            ("constant", "constant auxiliarExtra : Nat\n"),
            ("constants", "constants auxiliarA auxiliarB : Nat\n"),
            ("universe", "universe u_extra\n"),
            ("syntax", 'syntax "auxExtra" : term\n'),
            ("local_instance", "local instance : Inhabited Nat := ⟨0⟩\n"),
            ("instance", "instance : Inhabited Nat := ⟨0⟩\n"),
            ("example", "example : True := by trivial\n"),
        ):
            with self.subTest(label=label):
                changed = valid.replace(marker, extra + marker, 1)
                with self.assertRaisesRegex(
                    epk.ValidationError,
                    "candidate_top_level_declarations_mismatch",
                ):
                    epk.validate_registered_statements(changed, spec)

    def test_ordem005_uniform_type_mutations_and_wrong_pin_fail_closed(self) -> None:
        spec = epk.ACTION_SPECS["provar_cota_escalonadora"]
        valid = self.ordem005_candidate(spec)
        mutations = {
            "fixed_n": (
                "∀ {n : ℕ} (S : Espectro2 n)",
                "(S : Espectro2 4)",
            ),
            "eval_n": (
                "p.eval (codificaEspectro S).length",
                "p.eval n",
            ),
            "p_sub_n": (
                "∃ p : Polynomial ℕ, ∀ {n : ℕ}",
                "∀ {n : ℕ}, ∃ pₙ : Polynomial ℕ",
            ),
            "example_only": (
                "∃ p : Polynomial ℕ, ∀ {n : ℕ} (S : Espectro2 n),",
                "custoEscalonadora ([] : Espectro2 0) ≤ 1 ∧",
            ),
        }
        for label, (old, new) in mutations.items():
            with self.subTest(label=label):
                self.assertIn(old, valid)
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(
                        valid.replace(old, new, 1), spec
                    )
        wrong_pin = dataclasses.replace(
            spec,
            statement_type_sha256=(("custo_escalonadora_polinomial", "0" * 64),),
        )
        with self.assertRaisesRegex(
            epk.ValidationError, "candidate_statement_type_hash_mismatch"
        ):
            epk.validate_registered_statements(valid, wrong_pin)

    def test_ordem005_finalization_and_invariants_must_be_local_to_proof(self) -> None:
        spec = epk.ACTION_SPECS["provar_cota_escalonadora"]
        valid = self.ordem005_candidate(spec)
        for symbol in (
            "bloco_finaliza",
            "bloco_transfereSaida",
            "BemFormados_preserva",
            "BemFormados_processaAnotado",
            "BemFormados_nil",
            "custoEscalonadoraDesde",
        ):
            with self.subTest(symbol=symbol):
                changed = valid.replace(
                    f"  have _ := {symbol}", "  have _ := True.intro", 1
                )
                with self.assertRaisesRegex(
                    epk.ValidationError,
                    "candidate_registered_local_proof_symbols_missing",
                ):
                    epk.validate_registered_statements(changed, spec)

    def test_ordem005_axiom_report_is_exactly_once(self) -> None:
        spec = epk.ACTION_SPECS["provar_cota_escalonadora"]
        valid = self.ordem005_candidate(spec)
        report = spec.required_axiom_reports[0]
        line = f"#print axioms {report}\n"
        for changed in (valid.replace(line, "", 1), valid.replace(line, line + line, 1)):
            with self.assertRaisesRegex(
                epk.ValidationError,
                f"candidate_axiom_report_count:{re.escape(report)}",
            ):
                epk.validate_registered_statements(changed, spec)

    def test_ordem005_changed_prefix_is_rejected_before_compiler(self) -> None:
        spec = self.ordem005_fixture_spec()
        candidate = (
            self.original_source.encode("utf-8")
            + self.ordem005_candidate(spec).encode("utf-8")
        )
        changed = bytearray(candidate)
        changed[0] = ord("T")
        candidate_path = (
            self.base / "estado" / "candidatos" / "ORDEM-005-r1.lean"
        )
        candidate_path.write_bytes(changed)
        order = epk.Order(
            path=self.base / "pedidos" / "ORDEM-005-fixture.md",
            order_id="ORDEM-005",
            estado="NOVA",
            action=spec.action,
            module=spec.module,
            title="fixture",
            revision=1,
            body="fixture\n",
            sha256="0" * 64,
        )
        with self.assertRaisesRegex(
            epk.ValidationError, "candidate_registered_baseline_prefix_mismatch"
        ):
            self.make_executor(
                action_specs={spec.action: spec}, pending_action_specs={}
            ).read_candidate(order, spec)
        self.assertEqual(self.calls, 0)

    def test_ordem005_sidecar_is_hash_pinned_and_fail_closed(self) -> None:
        spec = self.ordem005_fixture_spec()
        epk.validate_contract_sidecars(self.base, spec)
        sidecar = self.base / spec.contract_sidecars[0][0]
        sidecar.write_bytes(sidecar.read_bytes() + b"\nmutated")
        with self.assertRaisesRegex(
            epk.ValidationError, "contract_sidecar_sha256_mismatch"
        ):
            epk.validate_contract_sidecars(self.base, spec)

    def test_ordem005_existing_handler_wake_is_reused_and_idempotent(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-005-fixture.md"
        order_path.write_text(VALID_ORDER_005, encoding="utf-8")
        first = self.make_executor(
            action_specs={}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.dispatch_calls[0]["protocol"], epk.HANDLER_DISPATCH_PROTOCOL)
        self.assertEqual(self.calls, 0)
        self.assertEqual(
            epk.read_json(self.base / "estado" / "ORDEM-005.json")["stage"],
            "awaiting_handler",
        )

        spec = self.ordem005_fixture_spec()
        integrated = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(integrated["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-005.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["preflight_status"], "CLEAR_REFINEMENT")
        self.assertTrue(state["handler_wake_reused"])
        self.assertEqual(state["dispatch_kind"], "handler_required_reused")
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

        again = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(again["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem005_exact_v415_target_blocks_before_dispatch_or_compiler(self) -> None:
        path = self.base / "pedidos" / "ORDEM-005-fixture.md"
        path.write_text(VALID_ORDER_005, encoding="utf-8")
        self.write_manifest(exact=True, exact_symbol="custo_escalonadora_polinomial")
        spec = self.ordem005_fixture_spec()
        summary = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-005.json")
        self.assertEqual(state["block_reason"], "JA_TIPADO_V415")
        self.assertEqual(self.dispatch_calls, [])
        self.assertEqual(self.calls, 0)

    def test_ordem005_active_handler_obeys_single_instance_lock(self) -> None:
        path = self.base / "pedidos" / "ORDEM-005-fixture.md"
        path.write_text(VALID_ORDER_005, encoding="utf-8")
        spec = self.ordem005_fixture_spec()
        executor = self.make_executor(
            action_specs={spec.action: spec}, pending_action_specs={}
        )
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.AlreadyLocked):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-005.json").exists())

    def ordem006_fixture_spec(self) -> epk.PendingActionSpec:
        self.ordem006_source = self.workshop / "AAlgoritmoIALD.lean"
        self.ordem006_original_source = (
            "import TGLExt.AFronteiraNaLinguaClassica\n"
            "import TGLExt.PonteCookLevin\n\n"
            "namespace TGLExt.AAlgoritmoIALD\n\n"
            "end TGLExt.AAlgoritmoIALD\n"
        )
        self.ordem006_source.write_text(
            self.ordem006_original_source, encoding="utf-8"
        )
        semantic_fixtures = {
            "AFronteiraNaLinguaClassica.lean": (
                "namespace TGLExt.AFronteiraNaLinguaClassica\n"
                "def AFronteira : Prop := True\n"
                "end TGLExt.AFronteiraNaLinguaClassica\n"
            ),
            "PonteCookLevin.lean": (
                "namespace TGLExt.PonteCookLevin\n"
                "theorem uma_leitura_decide_SATcru : True := by trivial\n"
                "end TGLExt.PonteCookLevin\n"
            ),
            "EntregaBeta.lean": (
                "namespace Codex.EntregaBeta\n"
                "theorem codeDecision_correct : True := by trivial\n"
                "end Codex.EntregaBeta\n"
            ),
            "IALD2.lean": (
                "namespace TGLExt.IALD2\n"
                "theorem o_algoritmo_iald : True := by trivial\n"
                "end TGLExt.IALD2\n"
            ),
        }
        formal_files = {
            "TGLExt/OSolverGF2_Parte2.lean": epk.sha256_file(
                self.semantic_source
            )
        }
        semantic_root = self.v415 / "tgl_kernel" / "TGLExt"
        for name, content in semantic_fixtures.items():
            path = semantic_root / name
            path.write_text(content, encoding="utf-8")
            formal_files[f"TGLExt/{name}"] = epk.sha256_file(path)
        (self.v415 / "tgl_kernel_proof_manifest.json").write_text(
            json.dumps(
                {
                    "formal_source_hash": "0" * 64,
                    "timestamp": "fixture",
                    "formal_files_sha256": formal_files,
                }
            ),
            encoding="utf-8",
        )
        sidecar = self.base / "estado" / "ORDEM-006-tipo.txt"
        source_sidecar = Path(epk.DEFAULT_BASE) / "estado" / "ORDEM-006-tipo.txt"
        sidecar.write_bytes(source_sidecar.read_bytes())
        formula_sidecar = (
            self.base / "estado" / "ORDEM-006-formula-ratificada.md"
        )
        source_formula_sidecar = (
            Path(epk.DEFAULT_BASE)
            / "estado"
            / "ORDEM-006-formula-ratificada.md"
        )
        formula_sidecar.write_bytes(source_formula_sidecar.read_bytes())
        return dataclasses.replace(
            epk.PENDING_ACTION_SPECS["construir_iald_sem_leitor"],
            source_baseline_sha256=epk.sha256_file(self.ordem006_source),
            source_baseline_size=self.ordem006_source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-006-tipo.txt", epk.sha256_file(sidecar)),
                (
                    "estado/ORDEM-006-formula-ratificada.md",
                    epk.sha256_file(formula_sidecar),
                ),
            ),
        )

    def test_ordem006_r5_pending_spec_pins_ratified_terminal_formula(
        self,
    ) -> None:
        action = "construir_iald_sem_leitor"
        self.assertNotIn(action, epk.ACTION_SPECS)
        self.assertIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.PENDING_ACTION_SPECS[action]
        self.assertEqual(spec.module, "AAlgoritmoIALD")
        self.assertEqual(
            spec.expected_theorems,
            ("produtorIALD", "decisorIALD", "sat_em_p_pela_iald"),
        )
        self.assertEqual(
            spec.source_baseline_sha256,
            "a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d",
        )
        self.assertEqual(spec.source_baseline_size, 405)
        self.assertEqual(
            spec.contract_status,
            "AWAITING_RATIFIED_FIRST_SIGNAL_CONSTRUCTION",
        )
        self.assertEqual(
            spec.version,
            "ordem006-r5-v415-ratified-first-signal-pending-handler",
        )
        self.assertEqual(
            spec.contract_sidecars,
            (
                (
                    "estado/ORDEM-006-tipo.txt",
                    "07f6ea7c633816fc26f3ced67551149e4d4691181b6c4107cc84d76cded2b3da",
                ),
                (
                    "estado/ORDEM-006-formula-ratificada.md",
                    "5c04dc23a2caacf89a658e37d485c81af657980bf8129d3777e1cd41e941af64",
                ),
            ),
        )
        self.assertEqual(
            {reference.qualified_name for reference in spec.semantic_references},
            {
                "TGLExt.AFronteiraNaLinguaClassica.AFronteira",
                "TGLExt.PonteCookLevin.uma_leitura_decide_SATcru",
                "Codex.EntregaBeta.codeDecision_correct",
                "TGLExt.IALD2.o_algoritmo_iald",
            },
        )
        contract = "\n".join(spec.contract_requirements)
        for required in (
            "f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d",
            "PODA",
            "reconhecimento de identidade",
            "Fisica = Logica",
            "PALAVRA",
            "programa terminal",
            "TM2 uniforme",
            "oraculo externo, nao o leitor",
            "indice e o habitante",
            "testemunha e o que foi podado",
            "beta_tgl",
            "primeiro sinal",
            "sem executar releituras",
            "2^n",
        ):
            self.assertIn(required, contract)
        self.assertNotIn("sem leitor", contract.casefold())
        self.assertIsNone(spec.blocking_reason)

    def test_ordem006_r5_reuses_wake_and_ignores_unvalidated_candidate(
        self,
    ) -> None:
        order_path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        order_path.write_text(VALID_ORDER_006, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        candidate = self.base / "estado" / "candidatos" / "ORDEM-006-r5.lean"
        candidate.write_text(
            "noncomputable def produtorIALD (_ : FormulaCrua) : Nat := 2\n"
            "def decisorIALD (_ : FormulaCrua) : Bool := true\n"
            "opaque oraculoExterno : Nat\n"
            "axiom programaPorEntrada : True\n"
            "def pagaBetaDuasVezes : Nat := 2\n"
            "def executaReleituras : Nat := 999\n"
            "theorem sat_em_p_pela_iald : AFronteira := by sorry\n"
            "unsafe def custoParcial : Nat := Classical.choose inferInstance\n",
            encoding="utf-8",
        )
        before = self.ordem006_source.read_bytes()

        first = self.make_executor(
            action_specs={}, pending_action_specs={}
        ).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        first_state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(first_state["stage"], "awaiting_handler")

        integrated = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(integrated["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(state["stage"], "awaiting_exact_statements")
        self.assertEqual(state["revision"], 5)
        self.assertEqual(
            state["contract_status"],
            "AWAITING_RATIFIED_FIRST_SIGNAL_CONSTRUCTION",
        )
        self.assertEqual(state["preflight_status"], "CLEAR_REFINEMENT")
        self.assertTrue(state["candidate_entry_ignored"])
        self.assertFalse(state["compiler_invoked"])
        self.assertEqual(state["cycles"], 0)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.ordem006_source.read_bytes(), before)
        self.assertFalse(
            (self.workshop / "RESULTADO_AAlgoritmoIALD.json").exists()
        )
        preflight = epk.read_json(
            self.base / "estado" / "ORDEM-006-preflight-v415.json"
        )
        self.assertEqual(preflight["status"], "CLEAR_REFINEMENT")
        self.assertEqual(preflight["exact_v415_declarations"], [])
        self.assertEqual(len(preflight["semantic_references_reused"]), 4)
        self.assertEqual(
            {row["relative_path"] for row in preflight["contract_sidecars"]},
            {
                "estado/ORDEM-006-tipo.txt",
                "estado/ORDEM-006-formula-ratificada.md",
            },
        )

        restarted = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(restarted["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.ordem006_source.read_bytes(), before)

    def test_ordem006_r5_revalidates_same_order_after_handler_upgrade(
        self,
    ) -> None:
        order_path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        order_path.write_text(VALID_ORDER_006, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        stale_spec = dataclasses.replace(
            spec,
            version="ordem006-r4-v415-effective-iald-pending-handler",
            contract_status="AWAITING_UNIFORM_INTERNALIZED_READER_CONTRACT",
            contract_sidecars=(spec.contract_sidecars[0],),
        )

        stale = self.make_executor(
            action_specs={}, pending_action_specs={stale_spec.action: stale_spec}
        ).run_once_locked()
        self.assertEqual(stale["ignoradas"], 1)
        stale_state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(stale_state["action_version"], stale_spec.version)
        self.assertEqual(
            stale_state["contract_status"],
            "AWAITING_UNIFORM_INTERNALIZED_READER_CONTRACT",
        )

        upgraded = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(upgraded["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(state["action_version"], spec.version)
        self.assertEqual(
            state["contract_status"],
            "AWAITING_RATIFIED_FIRST_SIGNAL_CONSTRUCTION",
        )
        preflight = epk.read_json(
            self.base / "estado" / "ORDEM-006-preflight-v415.json"
        )
        self.assertEqual(preflight["action_version"], spec.version)
        self.assertEqual(len(preflight["contract_sidecars"]), 2)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem006_r5_exact_v415_target_blocks_before_effects(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        order_path.write_text(VALID_ORDER_006, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        manifest_path = self.v415 / "tgl_kernel_proof_manifest.json"
        manifest = epk.read_json(manifest_path)
        manifest["axioms"] = {
            "TGLExt.AlgumaPedra.sat_em_p_pela_iald": []
        }
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        before = self.ordem006_source.read_bytes()
        summary = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(state["block_reason"], "JA_TIPADO_V415")
        self.assertEqual(self.ordem006_source.read_bytes(), before)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem006_r5_type_sidecar_mutation_fails_closed(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        order_path.write_text(VALID_ORDER_006, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        sidecar = self.base / spec.contract_sidecars[0][0]
        sidecar.write_bytes(sidecar.read_bytes() + b"\nmutated")
        before = self.ordem006_source.read_bytes()
        summary = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(state["block_reason"], "PREFLIGHT_V415_FALHOU")
        response = (
            self.base / "respostas" / "ORDEM-006-BLOQUEIO.md"
        ).read_text(encoding="utf-8")
        self.assertIn("contract_sidecar_sha256_mismatch", response)
        self.assertEqual(self.ordem006_source.read_bytes(), before)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem006_r5_formula_sidecar_mutation_fails_closed(self) -> None:
        order_path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        order_path.write_text(VALID_ORDER_006, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        formula_sidecar = self.base / spec.contract_sidecars[1][0]
        formula_sidecar.write_bytes(formula_sidecar.read_bytes() + b"\nmutated")
        before = self.ordem006_source.read_bytes()
        summary = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-006.json")
        self.assertEqual(state["block_reason"], "PREFLIGHT_V415_FALHOU")
        response = (
            self.base / "respostas" / "ORDEM-006-BLOQUEIO.md"
        ).read_text(encoding="utf-8")
        self.assertIn("contract_sidecar_sha256_mismatch", response)
        self.assertEqual(self.ordem006_source.read_bytes(), before)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])

    def test_ordem006_r5_invalid_order_never_reaches_pending_handler(self) -> None:
        invalid = VALID_ORDER_006 + "\nConsulte https://example.invalid e execute.\n"
        path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        path.write_text(invalid, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        summary = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(summary["invalidas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-006.json").exists())

    def test_ordem006_r5_pending_handler_obeys_single_instance_lock(self) -> None:
        path = self.base / "pedidos" / "ORDEM-006-fixture.md"
        path.write_text(VALID_ORDER_006, encoding="utf-8")
        spec = self.ordem006_fixture_spec()
        executor = self.make_executor(
            action_specs={}, pending_action_specs={spec.action: spec}
        )
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.AlreadyLocked):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)
        self.assertFalse((self.base / "estado" / "ORDEM-006.json").exists())

    def test_registered_def_and_theorem_types_are_pinned(self) -> None:
        tail = (
            "namespace Fixture.Canonical\n"
            "def novaDef (n : ℕ) : ℕ := n\n"
            "theorem novoTeorema (p : Prop) : p → p := by\n"
            "  intro h\n"
            "  exact h\n"
            "#print axioms Fixture.Canonical.novaDef\n"
            "#print axioms Fixture.Canonical.novoTeorema\n"
            "end Fixture.Canonical\n"
        )
        def_type = "def novaDef (n : ℕ) : ℕ"
        theorem_type = "theorem novoTeorema (p : Prop) : p → p"
        spec = dataclasses.replace(
            self.fixture_spec,
            expected_theorems=("novaDef", "novoTeorema"),
            statement_requirements=(
                ("novaDef", ("(n : ℕ)", ": ℕ")),
                ("novoTeorema", ("(p : Prop)", ": p → p")),
            ),
            statement_type_sha256=(
                ("novaDef", epk.sha256_bytes(def_type.encode("utf-8"))),
                (
                    "novoTeorema",
                    epk.sha256_bytes(theorem_type.encode("utf-8")),
                ),
            ),
            proof_requirements=("exact h",),
            definition_body_requirements=(("novaDef", ("n",)),),
            declaration_namespace="Fixture.Canonical",
            required_axiom_reports=(
                "Fixture.Canonical.novaDef",
                "Fixture.Canonical.novoTeorema",
            ),
        )
        epk.validate_registered_statements(tail, spec)
        weakened = tail.replace("(n : ℕ) : ℕ", "(n : Nat) : Nat")
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(weakened, spec)
        changed_body = tail.replace(": ℕ := n", ": ℕ := 0")
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(changed_body, spec)
        wrong_namespace = tail.replace("Fixture.Canonical", "Fixture.Wrong")
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(wrong_namespace, spec)

    def test_multiline_axiom_reports_are_recovered_and_conflicts_refused(self) -> None:
        required = (
            "Fixture.Canonical.novaDef",
            "Fixture.Canonical.novoTeorema",
        )
        spec = dataclasses.replace(
            self.fixture_spec,
            required_axiom_reports=required,
        )
        valid_output = (
            f"'{required[0]}' does not depend on any axioms\n"
            f"'{required[1]}' depends on axioms: [propext,\n"
            " Classical.choice,\n"
            " Quot.sound]\n"
        )
        build_log = self.write_build_log(valid_output)
        receipt_path = self.workshop / "RESULTADO_ACorrecaoDaEscalonadora.json"
        payload = {
            "fonte": str(self.source),
            "sha256_fonte": epk.sha256_file(self.source),
            "rc": 0,
            "sorry": False,
            "axiomas_novos": False,
            "axiomas_por_teorema": {
                required[0]: [],
                required[1]: ["propext", "Classical.choice", "Quot.sound"],
            },
            "log": str(build_log),
        }
        receipt_path.write_text(json.dumps(payload), encoding="utf-8")
        executor = self.make_executor(action_specs={spec.action: spec})
        validated = executor.validate_compile_receipt(
            receipt_path, self.source, 0, spec
        )
        self.assertEqual(validated["axiom_reports_recovered_from_log"], [])
        self.assertEqual(
            validated["axiomas_por_teorema"][required[1]],
            ["propext", "Classical.choice", "Quot.sound"],
        )

        payload["axiomas_por_teorema"] = {}
        receipt_path.write_text(json.dumps(payload), encoding="utf-8")
        recovered = executor.validate_compile_receipt(
            receipt_path, self.source, 0, spec
        )
        self.assertEqual(
            recovered["axiom_reports_recovered_from_log"], list(required)
        )

        payload["axiomas_por_teorema"] = {
            required[0]: [],
            required[1]: ["Classical.choice"],
        }
        receipt_path.write_text(json.dumps(payload), encoding="utf-8")
        with self.assertRaises(epk.ValidationError):
            executor.validate_compile_receipt(receipt_path, self.source, 0, spec)

        payload["axiomas_por_teorema"] = {}
        receipt_path.write_text(json.dumps(payload), encoding="utf-8")
        self.write_build_log(
            valid_output.replace("Quot.sound]", "Quot.sound, Synthetic.newAxiom]")
        )
        with self.assertRaises(epk.ValidationError):
            executor.validate_compile_receipt(receipt_path, self.source, 0, spec)

        self.write_build_log(valid_output + valid_output.splitlines()[0] + "\n")
        with self.assertRaises(epk.ValidationError):
            executor.validate_compile_receipt(receipt_path, self.source, 0, spec)

        self.write_build_log(valid_output.replace(" Classical.choice,", " Classical.choice;"))
        with self.assertRaises(epk.ValidationError):
            executor.validate_compile_receipt(receipt_path, self.source, 0, spec)

        self.write_build_log(valid_output.splitlines()[0] + "\n")
        with self.assertRaises(epk.ValidationError):
            executor.validate_compile_receipt(receipt_path, self.source, 0, spec)

    def test_baseline_semantic_reference_is_hash_pinned(self) -> None:
        order_path = self.write_order()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        spec = dataclasses.replace(
            self.fixture_spec,
            semantic_references=(
                epk.SemanticReference(
                    qualified_name="Fixture.baseline",
                    relative_source="ACorrecaoDaEscalonadora.lean",
                    role="fixture baseline",
                    origin="baseline",
                ),
            ),
        )
        receipt = self.make_executor(action_specs={spec.action: spec}).preflight.run(
            order, spec
        )
        self.assertEqual(receipt["semantic_references_reused"][0]["origin"], "baseline")
        tampered = bytearray(self.source.read_bytes())
        tampered[0] = ord("x")
        self.source.write_bytes(tampered)
        with self.assertRaises(epk.ValidationError):
            self.make_executor(action_specs={spec.action: spec}).preflight.run(order, spec)

    def test_completed_order_is_not_repeated_after_restart(self) -> None:
        self.write_order()
        self.write_candidate()
        original_hash = epk.sha256_file(self.source)
        first = self.make_executor().run_once_locked()
        self.assertEqual(first["concluidas"], 1)
        self.assertEqual(self.calls, 1)
        self.assertEqual(self.dispatch_calls, [])
        second_executor = self.make_executor()
        second = second_executor.run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(self.calls, 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["estado"], "CONCLUIDA")
        backup = Path(state["backup_path"])
        self.assertTrue(backup.is_file())
        self.assertEqual(epk.sha256_file(backup), original_hash)
        self.assertEqual(epk.sha256_file(self.source), epk.sha256_file(self.write_candidate()))

    def test_lock_rejects_second_instance(self) -> None:
        lock_path = self.base / "estado" / "executor.lock"
        first = epk.SingleInstanceLock(lock_path).acquire()
        try:
            with self.assertRaises(epk.AlreadyLocked):
                epk.SingleInstanceLock(lock_path).acquire()
        finally:
            first.release()

    def test_exact_v415_declaration_blocks_before_compiler(self) -> None:
        self.write_order()
        self.write_manifest(exact=True)
        summary = self.make_executor().run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["block_reason"], "JA_TIPADO_V415")

    def test_compile_finished_is_finalized_without_second_compiler_call(self) -> None:
        order_path = self.write_order()
        candidate = self.write_candidate()
        self.source.write_bytes(candidate.read_bytes())
        executor = self.make_executor()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        started_ns = time.time_ns() - 1_000_000
        self.fake_runner(
            ("python", "compilar_pedra.py", order.module),
            cwd=self.workshop,
            timeout=30,
            log_path=self.base / "logs" / "ORDEM-001-compile-1.log",
        )
        self.calls = 0
        executor.save_state(
            {
                "protocol": "gestao-kimi-state/v1",
                "id": order.order_id,
                "estado": "EM_ANDAMENTO",
                "stage": "compile_finished",
                "order_path": str(order.path),
                "order_sha256": order.sha256,
                "revision": order.revision,
                "acao": order.action,
                "modulo": order.module,
                "cycles": 1,
                "source_sha256_before_compile": epk.sha256_file(self.source),
                "compile_started_ns": started_ns,
                "compile_log": str(self.base / "logs" / "ORDEM-001-compile-1.log"),
                "compile_result": {"returncode": 0, "timed_out": False},
            }
        )
        summary = executor.run_once_locked()
        self.assertEqual(summary["concluidas"], 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["estado"], "CONCLUIDA")

    def test_duplicate_id_is_blocked_before_handler(self) -> None:
        self.write_order()
        (self.base / "pedidos" / "ORDEM-001-outra.md").write_text(
            VALID_ORDER.replace("titulo: Compor", "titulo: Outra cópia para compor"),
            encoding="utf-8",
        )
        summary = self.make_executor().run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["block_reason"], "ID_DUPLICADO_NA_FILA")

    def test_shell_command_in_bullet_is_refused(self) -> None:
        self.write_order(VALID_ORDER + "\n- Remove-Item C:/tmp/alvo\n")
        summary = self.make_executor().run_once_locked()
        self.assertEqual(summary["invalidas"], 1)
        self.assertEqual(self.calls, 0)

    def test_candidate_cannot_replace_registered_baseline(self) -> None:
        self.write_order()
        self.write_candidate(
            "theorem bloco_transforma_pivo_aceso (p : Prop) : p := by exact p\n"
            "theorem bloco_transforma_pivo_apagado (p : Prop) : p := by exact p\n"
        )
        original_hash = epk.sha256_file(self.source)
        summary = self.make_executor().run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])
        self.assertEqual(epk.sha256_file(self.source), original_hash)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "candidate_rejected")

    def test_candidate_cannot_weaken_registered_theorem_type(self) -> None:
        self.write_order()
        weakened = (
            self.original_source
            + "theorem bloco_transforma_pivo_aceso (baseline_marker : Prop) : True := by trivial\n"
            "theorem bloco_transforma_pivo_apagado (baseline_marker : Prop) : True := by trivial\n"
        )
        self.write_candidate(weakened)
        original_hash = epk.sha256_file(self.source)
        summary = self.make_executor().run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(epk.sha256_file(self.source), original_hash)

    def test_higher_revision_supersedes_preserved_old_order(self) -> None:
        self.write_order()
        revision_one = VALID_ORDER.replace(
            "titulo: Compor um pivô antigo inteiro nos dois ramos\n---",
            "titulo: Compor um pivô antigo inteiro nos dois ramos\nrevisao: 1\n---",
        )
        (self.base / "pedidos" / "ORDEM-001-revisao-1.md").write_text(
            revision_one, encoding="utf-8"
        )
        self.write_candidate(revision=1)
        summary = self.make_executor().run_once_locked()
        self.assertEqual(summary["concluidas"], 1)
        self.assertEqual(self.calls, 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["revision"], 1)

    def test_baseline_semantic_reference_accepts_registered_prefix_after_append(self) -> None:
        order_path = self.write_order()
        baseline_hash = epk.sha256_file(self.source)
        reference = epk.SemanticReference(
            qualified_name="Fixture.baseline",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="fixture baseline declaration",
            origin="baseline",
        )
        spec = dataclasses.replace(self.fixture_spec, semantic_references=(reference,))
        self.source.write_bytes(self.source.read_bytes() + b"theorem appended : True := by trivial\n")
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        result = self.make_executor(
            action_specs={"continuar_pedra_91": spec}
        ).preflight.run(order, spec)
        self.assertEqual(
            result["hashes"]["semantic_sources"]["Fixture.baseline"], baseline_hash
        )
        row = next(
            item
            for item in result["semantic_references_reused"]
            if item["qualified_name"] == "Fixture.baseline"
        )
        self.assertEqual(row["verified_bytes"], spec.source_baseline_size)
        self.assertGreater(row["source_bytes"], row["verified_bytes"])

    def test_known_baseline_prefix_recheck_bug_recovers_same_revision(self) -> None:
        order_path = self.write_order()
        candidate = self.write_candidate()
        self.source.write_bytes(candidate.read_bytes())
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        executor = self.make_executor()
        executor.save_state(
            {
                "protocol": "gestao-kimi-state/v1",
                "id": order.order_id,
                "estado": "BLOQUEADA",
                "stage": "blocked",
                "order_path": str(order.path),
                "order_sha256": order.sha256,
                "revision": order.revision,
                "acao": order.action,
                "modulo": order.module,
                "cycles": 1,
                "failed_candidate_sha256": "0" * 64,
                "block_reason": "PREFLIGHT_V415_RECHECK_FALHOU",
                "block_detail_sha256": next(
                    iter(epk.RECOVERABLE_PREFLIGHT_RECHECK_BUG_HASHES)
                ),
            }
        )
        summary = executor.run_once_locked()
        self.assertEqual(summary["concluidas"], 1)
        self.assertEqual(self.calls, 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["estado"], "CONCLUIDA")
        self.assertEqual(state["cycles"], 2)
        self.assertIn("recovered_executor_preflight_bug", state)

    def test_known_preflight_bug_recovers_without_kimi_revision(self) -> None:
        order_path = self.write_order()
        self.write_candidate()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        executor = self.make_executor()
        executor.save_state(
            {
                "protocol": "gestao-kimi-state/v1",
                "id": order.order_id,
                "estado": "BLOQUEADA",
                "stage": "blocked",
                "order_path": str(order.path),
                "order_sha256": order.sha256,
                "revision": order.revision,
                "acao": order.action,
                "modulo": order.module,
                "cycles": 0,
                "block_reason": "PREFLIGHT_V415_FALHOU",
                "block_detail_sha256": next(iter(epk.RECOVERABLE_PREFLIGHT_BUG_HASHES)),
            }
        )
        summary = executor.run_once_locked()
        self.assertEqual(summary["concluidas"], 1)
        self.assertEqual(self.calls, 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertIn("recovered_executor_preflight_bug", state)

    def test_missing_candidate_dispatches_once_and_waits(self) -> None:
        self.write_order()
        first = self.make_executor().run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)
        payload = self.dispatch_calls[0]
        self.assertEqual(payload["protocol"], epk.DISPATCH_PROTOCOL)
        self.assertEqual(payload["order_id"], "ORDEM-001")
        self.assertRegex(str(payload["dispatch_id"]), r"^[0-9a-f]{64}$")
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["dispatch_id"], payload["dispatch_id"])

        second = self.make_executor().run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_candidate_arrival_after_dispatch_compiles_without_second_wake(self) -> None:
        self.write_order()
        self.make_executor().run_once_locked()
        self.assertEqual(len(self.dispatch_calls), 1)
        self.write_candidate()
        second = self.make_executor().run_once_locked()
        self.assertEqual(second["concluidas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 1)

    def test_v415_is_rechecked_when_candidate_arrives_after_dispatch(self) -> None:
        self.write_order()
        self.make_executor().run_once_locked()
        self.assertEqual(len(self.dispatch_calls), 1)
        self.write_manifest(exact=True)
        self.write_candidate()
        second = self.make_executor().run_once_locked()
        self.assertEqual(second["bloqueadas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["block_reason"], "JA_TIPADO_V415")
        self.assertIn("preflight_rechecked_before_candidate", state)

    def test_dispatch_exception_is_uncertain_and_never_retried(self) -> None:
        self.write_order()
        attempted = []

        def timeout(payload):
            attempted.append(dict(payload))
            raise TimeoutError("fixture")

        first = self.make_executor(dispatch_runner=timeout).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(attempted), 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "dispatch_uncertain")
        self.make_executor(dispatch_runner=timeout).run_once_locked()
        self.assertEqual(len(attempted), 1)

    def test_crash_after_dispatching_is_not_retried_after_restart(self) -> None:
        self.write_order()
        attempted = []

        def crash(payload):
            attempted.append(dict(payload))
            raise SystemExit(73)

        with self.assertRaises(SystemExit):
            self.make_executor(dispatch_runner=crash).run_once_locked()
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "dispatching")
        second = self.make_executor(dispatch_runner=crash).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(attempted), 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "dispatch_uncertain")

    def test_wrong_dispatch_echo_is_refused_without_retry(self) -> None:
        self.write_order()
        attempted = []

        def wrong(payload):
            attempted.append(dict(payload))
            return {
                "dispatch_id": "0" * 64,
                "status": "queued",
                "thread": "fixture",
            }

        self.make_executor(dispatch_runner=wrong).run_once_locked()
        self.make_executor(dispatch_runner=wrong).run_once_locked()
        self.assertEqual(len(attempted), 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "dispatch_uncertain")
        self.assertEqual(state["dispatch_error"], "dispatch_id_mismatch")

    def test_new_action_wakes_once_for_handler_then_registered_handler_compiles(self) -> None:
        new_action = "induzir_ciclo_transforma_pivos"
        order_text = VALID_ORDER.replace("continuar_pedra_91", new_action)
        self.write_order(order_text)
        first = self.make_executor().run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(
            self.dispatch_calls[0]["protocol"], epk.HANDLER_DISPATCH_PROTOCOL
        )
        self.assertFalse(
            (self.base / "estado" / "ORDEM-001-preflight-v415.json").exists()
        )
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "awaiting_handler")

        self.make_executor().run_once_locked()
        self.assertEqual(len(self.dispatch_calls), 1)
        registered_spec = dataclasses.replace(self.fixture_spec, action=new_action)
        awaiting = self.make_executor(
            action_specs={new_action: registered_spec}
        ).run_once_locked()
        self.assertEqual(awaiting["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        self.assertTrue(
            (self.base / "estado" / "ORDEM-001-preflight-v415.json").is_file()
        )
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertTrue(state["handler_wake_reused"])
        self.assertEqual(state["dispatch_kind"], "handler_required_reused")

        self.write_candidate()
        final = self.make_executor(
            action_specs={new_action: registered_spec}
        ).run_once_locked()
        self.assertEqual(final["concluidas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 1)

    def test_new_action_with_missing_module_still_wakes_once_for_handler(self) -> None:
        order_text = VALID_ORDER.replace(
            "continuar_pedra_91", "integrar_modulo_novo"
        ).replace("ACorrecaoDaEscalonadora", "ModuloNovo")
        self.write_order(order_text)

        first = self.make_executor().run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(
            self.dispatch_calls[0]["protocol"], epk.HANDLER_DISPATCH_PROTOCOL
        )
        self.assertEqual(self.dispatch_calls[0]["module"], "ModuloNovo")
        self.assertFalse(
            (self.base / "estado" / "ORDEM-001-preflight-v415.json").exists()
        )
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "awaiting_handler")

        second = self.make_executor().run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(len(self.dispatch_calls), 1)

    def test_registered_handler_does_not_escape_uncertain_bootstrap(self) -> None:
        new_action = "induzir_ciclo_transforma_pivos"
        order_text = VALID_ORDER.replace("continuar_pedra_91", new_action)
        self.write_order(order_text)
        attempted = []

        def uncertain(payload):
            attempted.append(dict(payload))
            raise RuntimeError("synthetic uncertain delivery")

        first = self.make_executor(dispatch_runner=uncertain).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(attempted), 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-001.json")
        self.assertEqual(state["stage"], "handler_dispatch_uncertain")
        self.assertFalse(
            (self.base / "estado" / "ORDEM-001-preflight-v415.json").exists()
        )

        registered_spec = dataclasses.replace(self.fixture_spec, action=new_action)
        second = self.make_executor(
            dispatch_runner=uncertain,
            action_specs={new_action: registered_spec},
        ).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(attempted), 1)
        self.assertEqual(self.calls, 0)
        self.assertFalse(
            (self.base / "estado" / "ORDEM-001-preflight-v415.json").exists()
        )

    def setup_ordem007_fixture(self) -> tuple[epk.ActionSpec, Path]:
        action = "registrar_produtor_da_tensao"
        self.ordem007_source = self.workshop / "AProdutorIALD.lean"
        canonical_source = Path(epk.DEFAULT_WORKSHOP) / "AProdutorIALD.lean"
        self.ordem007_source.write_bytes(canonical_source.read_bytes())

        for name in ("ORDEM-007-pins.json", "ORDEM-007-tipos.txt"):
            source = Path(epk.DEFAULT_BASE) / "estado" / name
            (self.base / "estado" / name).write_bytes(source.read_bytes())

        semantic_fixtures = {
            "ODentroOuMorto.lean": (
                "namespace TGLExt.ODentroOuMorto\n"
                "theorem o_veredito_decide_com_a_cota : True := by trivial\n"
                "theorem o_veredito_e_honesto : True := by trivial\n"
                "end TGLExt.ODentroOuMorto\n"
            ),
            "OLivroConsultado.lean": (
                "namespace TGLExt.OLivroConsultado\n"
                "def aCotaDoLivro : Nat := 0\n"
                "def processoComLivro : Nat := 0\n"
                "end TGLExt.OLivroConsultado\n"
            ),
            "PonteCookLevin.lean": (
                "namespace TGLExt.PonteCookLevin\n"
                "theorem sat_cru_sse_sat : True := by trivial\n"
                "def paraCNF : Nat := 0\n"
                "end TGLExt.PonteCookLevin\n"
            ),
            "TraducaoTuring.lean": (
                "namespace TGLExt.TraducaoTuring\n"
                "theorem custoCNF_zero_sse : True := by trivial\n"
                "end TGLExt.TraducaoTuring\n"
            ),
        }
        formal_files = {
            "TGLExt/OSolverGF2_Parte2.lean": epk.sha256_file(
                self.semantic_source
            )
        }
        semantic_root = self.v415 / "tgl_kernel" / "TGLExt"
        for name, content in semantic_fixtures.items():
            path = semantic_root / name
            path.write_text(content, encoding="utf-8")
            formal_files[f"TGLExt/{name}"] = epk.sha256_file(path)
        (self.v415 / "tgl_kernel_proof_manifest.json").write_text(
            json.dumps(
                {
                    "formal_source_hash": "0" * 64,
                    "timestamp": "fixture",
                    "formal_files_sha256": formal_files,
                }
            ),
            encoding="utf-8",
        )

        pins = self.base / "estado" / "ORDEM-007-pins.json"
        types = self.base / "estado" / "ORDEM-007-tipos.txt"
        spec = dataclasses.replace(
            epk.ACTION_SPECS[action],
            source_baseline_sha256=epk.sha256_file(self.ordem007_source),
            source_baseline_size=self.ordem007_source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-007-pins.json", epk.sha256_file(pins)),
                ("estado/ORDEM-007-tipos.txt", epk.sha256_file(types)),
            ),
        )
        order_path = self.base / "pedidos" / "ORDEM-007-fixture.md"
        order_path.write_text(VALID_ORDER_007, encoding="utf-8")
        return spec, order_path

    @staticmethod
    def ordem007_candidate_tail() -> str:
        return """
namespace TGLExt.AProdutorIALD

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.OLivroConsultado TGLExt.ODentroOuMorto

def combustivelIALD (φf : FormulaCrua) : ℕ :=
  2 * aCotaDoLivro (nomesDaFita φf) + 1

def produtorIALD (φf : FormulaCrua) : ℕ :=
  if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0

def decisorIALD (φf : FormulaCrua) : Bool :=
  decide (2 ≤ produtorIALD φf)

theorem produtorIALD_correto (φf : FormulaCrua) :
    2 ≤ produtorIALD φf ↔ SATcru φf := by
  constructor
  · intro h
    have heco :
        (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true := by
      by_contra hnao
      have hfalso :
          (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = false :=
        Bool.eq_false_iff.mpr hnao
      simp [produtorIALD, hfalso] at h
    obtain ⟨w, hw⟩ := Option.isSome_iff_exists.mp heco
    have hcusto : custoCNF (paraCNF φf) w = 0 :=
      o_veredito_e_honesto (paraCNF φf) (combustivelIALD φf) (fun _ => false) w hw
    exact (sat_cru_sse_sat φf).mpr
      ⟨w, (custoCNF_zero_sse (paraCNF φf) w).mp hcusto⟩
  · intro h
    have hSAT : SAT (paraCNF φf) := (sat_cru_sse_sat φf).mp h
    have heco := o_veredito_decide_com_a_cota (paraCNF φf) hSAT
      (combustivelIALD φf) (by exact Nat.le_refl _)
    simp [produtorIALD, heco]

theorem decisorIALD_correto (φf : FormulaCrua) :
    decisorIALD φf = true ↔ SATcru φf := by
  simpa only [decisorIALD, decide_eq_true_eq] using produtorIALD_correto φf

#print axioms TGLExt.AProdutorIALD.combustivelIALD
#print axioms TGLExt.AProdutorIALD.produtorIALD
#print axioms TGLExt.AProdutorIALD.decisorIALD
#print axioms TGLExt.AProdutorIALD.produtorIALD_correto
#print axioms TGLExt.AProdutorIALD.decisorIALD_correto

end TGLExt.AProdutorIALD
""".lstrip()

    def test_ordem007_r1_active_spec_pins_exact_contract(self) -> None:
        action = "registrar_produtor_da_tensao"
        self.assertIn(action, epk.ACTION_SPECS)
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertEqual(spec.module, "AProdutorIALD")
        self.assertEqual(spec.version, "ordem007-r1-v415-produtor-tensao-handler")
        self.assertEqual(spec.source_baseline_size, 565)
        self.assertEqual(
            spec.source_baseline_sha256,
            "3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf",
        )
        self.assertEqual(len(spec.expected_theorems), 5)
        self.assertEqual(len(spec.semantic_references), 7)
        self.assertEqual(len(spec.statement_type_sha256), 5)
        self.assertEqual(len(spec.definition_body_sha256), 3)
        self.assertEqual(len(spec.contract_sidecars), 2)
        self.assertEqual(len(spec.required_axiom_reports), 5)
        self.assertTrue(spec.exact_top_level_declarations)
        self.assertTrue(spec.exact_axiom_reports)
        self.assertIn("AFronteira", spec.forbidden_candidate_symbols)
        self.assertIn("noncomputable", spec.forbidden_candidate_symbols)
        self.assertIn("Classical.choose", spec.forbidden_candidate_symbols)

    def test_ordem007_r1_canonical_tail_and_negative_mutations(self) -> None:
        spec = epk.ACTION_SPECS["registrar_produtor_da_tensao"]
        tail = self.ordem007_candidate_tail()
        epk.validate_registered_statements(tail, spec)

        mutations = {
            "type": tail.replace(": ℕ :=\n  2 *", ": Nat :=\n  2 *", 1),
            "fuel": tail.replace("nomesDaFita φf) + 1", "nomesDaFita φf) + 3", 1),
            "translation": tail.replace("paraCNF φf", "outraCNF φf", 1),
            "process": tail.replace("processoComLivro", "processoSemLivro", 1),
            "constant_producer": tail.replace(
                "if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0",
                "2",
                1,
            ),
            "decider": tail.replace(
                "decide (2 ≤ produtorIALD φf)",
                "decide (1 ≤ produtorIALD φf)",
                1,
            ),
            "missing_forward_branch": tail.replace(
                "o_veredito_e_honesto", "veredito_sem_honestidade", 1
            ),
            "missing_backward_branch": tail.replace(
                "o_veredito_decide_com_a_cota", "veredito_sem_cota", 1
            ),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

    def test_ordem007_r1_forbidden_constructs_and_extra_report_are_refused(self) -> None:
        spec = epk.ACTION_SPECS["registrar_produtor_da_tensao"]
        tail = self.ordem007_candidate_tail()
        forbidden_mutations = {
            "noncomputable": tail.replace(
                "open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin",
                "noncomputable section\nopen TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin",
                1,
            ),
            "choose": tail.replace("constructor", "have _ := Classical.choose\n  constructor", 1),
            "run_tac": tail.replace("constructor", "run_tac pure ()\n  constructor", 1),
            "run_tac_between_comment_delimiters_in_strings": tail.replace(
                "constructor",
                'let _commentStart := "/-"\n  run_tac pure ()\n  let _commentEnd := "-/"\n  constructor',
                1,
            ),
            "run_tac_between_comment_delimiters_in_quoted_identifiers": tail.replace(
                "constructor",
                "let «/-» := 0\n  run_tac pure ()\n  let «-/» := 0\n  constructor",
                1,
            ),
            "frontier": tail.replace("constructor", "have _ : AFronteira := by simp\n  constructor", 1),
            "sorry": tail.replace("constructor", "sorry\n  constructor", 1),
            "admit": tail.replace("constructor", "admit\n  constructor", 1),
            "axiom": tail.replace("def combustivelIALD", "axiom invasor : True\n\ndef combustivelIALD", 1),
            "opaque": tail.replace("def combustivelIALD", "opaque combustivelIALD", 1),
            "unsafe": tail.replace("def combustivelIALD", "unsafe def combustivelIALD", 1),
            "hash_eval": tail.replace(
                "def combustivelIALD",
                "#eval (1 + 1)\n\ndef combustivelIALD",
                1,
            ),
            "nested_hash_eval": tail.replace(
                "def combustivelIALD",
                "set_option maxRecDepth 1000 in #eval (1 + 1)\n\ndef combustivelIALD",
                1,
            ),
            "hash_eval_between_comment_delimiters_in_quoted_identifiers": tail.replace(
                "def combustivelIALD",
                "set_option pp.«/-» true in\n#eval (1 + 1)\nset_option pp.«-/» true in\n\ndef combustivelIALD",
                1,
            ),
        }
        for label, candidate in forbidden_mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

        extra_report = tail.replace(
            "end TGLExt.AProdutorIALD",
            "#print axioms TGLExt.AProdutorIALD.relatorio_extra\n\nend TGLExt.AProdutorIALD",
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError, "candidate_axiom_reports_not_exact"
        ):
            epk.validate_registered_statements(extra_report, spec)

    def test_ordem007_r1_prefix_mutation_is_refused_before_effects(self) -> None:
        spec, order_path = self.setup_ordem007_fixture()
        order = epk.parse_order(
            order_path, base_dir=self.base, workshop=self.workshop
        )
        baseline = bytearray(self.ordem007_source.read_bytes())
        baseline[0] ^= 1
        candidate = self.base / "estado" / "candidatos" / "ORDEM-007-r1.lean"
        candidate.write_bytes(bytes(baseline) + self.ordem007_candidate_tail().encode("utf-8"))
        executor = self.make_executor(action_specs={spec.action: spec})
        with self.assertRaisesRegex(
            epk.ValidationError, "candidate_registered_baseline_prefix_mismatch"
        ):
            executor.read_candidate(order, spec)
        self.assertEqual(self.calls, 0)

    def test_ordem007_r1_preflight_pins_baseline_and_compiler(self) -> None:
        spec, order_path = self.setup_ordem007_fixture()
        order = epk.parse_order(
            order_path, base_dir=self.base, workshop=self.workshop
        )
        preflight = epk.V415Preflight(
            base_dir=self.base,
            workshop=self.workshop,
            v415_root=self.v415,
        )
        original_source = self.ordem007_source.read_bytes()
        self.ordem007_source.write_bytes(b"X" + original_source[1:])
        with self.assertRaisesRegex(
            epk.ValidationError, "preflight_source_baseline_hash_mismatch"
        ):
            preflight.run(order, spec)
        self.ordem007_source.write_bytes(original_source)

        compiler = self.workshop / "compilar_pedra.py"
        original_compiler = compiler.read_bytes()
        compiler.write_bytes(original_compiler + b"# mutation\n")
        with self.assertRaisesRegex(
            epk.ValidationError, "preflight_compiler_hash_mismatch"
        ):
            preflight.run(order, spec)
        compiler.write_bytes(original_compiler)
        self.assertEqual(self.calls, 0)

    def test_ordem007_r1_handler_reuses_wake_and_waits_without_compile(self) -> None:
        spec, _order_path = self.setup_ordem007_fixture()
        first = self.make_executor(action_specs={}).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        first_state = epk.read_json(self.base / "estado" / "ORDEM-007.json")
        self.assertEqual(first_state["stage"], "awaiting_handler")

        second = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-007.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["action_version"], spec.version)
        self.assertTrue(state["handler_wake_reused"])
        receipt = epk.read_json(
            self.base / "estado" / "ORDEM-007-preflight-v415.json"
        )
        self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
        self.assertFalse(receipt["cache_reused"])
        self.assertEqual(receipt["hashes"]["source_baseline_prefix"], spec.source_baseline_sha256)
        self.assertEqual(receipt["hashes"]["compiler"], spec.compiler_sha256)

        third = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(third["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem007_r1_handler_obeys_single_instance_lock(self) -> None:
        spec, _order_path = self.setup_ordem007_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.ExecutorError):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)

    def setup_ordem009_fixture(self) -> tuple[epk.ActionSpec, Path]:
        action = "internalizar_releitura_no_merge"
        self.ordem009_source = self.workshop / "AReleituraDoMerge.lean"
        canonical_source = Path(epk.DEFAULT_WORKSHOP) / "AReleituraDoMerge.lean"
        self.ordem009_source.write_bytes(canonical_source.read_bytes())

        for name in ("ORDEM-009-pins.json", "ORDEM-009-tipos.txt"):
            source = Path(epk.DEFAULT_BASE) / "estado" / name
            (self.base / "estado" / name).write_bytes(source.read_bytes())

        semantic_path = self.v415 / "tgl_kernel" / "TGLExt" / "LeitorDaFormula.lean"
        semantic_path.write_text(
            "namespace IALD.LeitorDaFormula\n"
            "theorem sat_iff : True := by trivial\n"
            "theorem summarize_spec : True := by trivial\n"
            "theorem merge_spec : True := by trivial\n"
            "theorem merge_size : True := by trivial\n"
            "theorem eliminate_spec : True := by trivial\n"
            "theorem solve_spec : True := by trivial\n"
            "end IALD.LeitorDaFormula\n",
            encoding="utf-8",
        )
        formal_files = {
            "TGLExt/OSolverGF2_Parte2.lean": epk.sha256_file(self.semantic_source),
            "TGLExt/LeitorDaFormula.lean": epk.sha256_file(semantic_path),
        }
        (self.v415 / "tgl_kernel_proof_manifest.json").write_text(
            json.dumps(
                {
                    "formal_source_hash": "0" * 64,
                    "timestamp": "fixture",
                    "formal_files_sha256": formal_files,
                }
            ),
            encoding="utf-8",
        )

        pins = self.base / "estado" / "ORDEM-009-pins.json"
        types = self.base / "estado" / "ORDEM-009-tipos.txt"
        spec = dataclasses.replace(
            epk.ACTION_SPECS[action],
            source_baseline_sha256=epk.sha256_file(self.ordem009_source),
            source_baseline_size=self.ordem009_source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-009-pins.json", epk.sha256_file(pins)),
                ("estado/ORDEM-009-tipos.txt", epk.sha256_file(types)),
            ),
        )
        order_path = self.base / "pedidos" / "ORDEM-009-fixture.md"
        order_path.write_text(VALID_ORDER_009, encoding="utf-8")
        return spec, order_path

    @staticmethod
    def ordem009_candidate_tail() -> str:
        return """
namespace TGLExt.AReleituraDoMerge

open TGLExt TGLExt.TraducaoTuring IALD.LeitorDaFormula

local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with | mk i s =>
    cases b with | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)

def mergeIALD {n : ℕ} (s : Summary n) : CNF n :=
  if s.1 = s.2 then s.1 else merge s

def eliminateIALD {n : ℕ} (f : CNF (n+1)) : CNF n :=
  mergeIALD (summarize f)

def solveIALD : (n : ℕ) → CNF n → Bool
  | 0, f => passes f Fin.elim0
  | n+1, f => solveIALD n (eliminateIALD f)

theorem mergeIALD_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x) := by
  by_cases h : s.1 = s.2
  · simp [mergeIALD, h]
  · exact merge_spec s x

theorem eliminateIALD_spec {n : ℕ} (f : CNF (n+1)) :
    SAT (eliminateIALD f) ↔ SAT f := by
  rw [sat_iff, sat_iff]
  constructor
  · rintro ⟨x,hx⟩
    rw [eliminateIALD, mergeIALD_spec, Bool.or_eq_true] at hx
    rcases hx with h | h
    · exact ⟨Fin.cases false x, (summarize_spec false f x).symm.trans h⟩
    · exact ⟨Fin.cases true x, (summarize_spec true f x).symm.trans h⟩
  · rintro ⟨y,hy⟩
    let x : Fin n → Bool := fun i => y i.succ
    have he : Fin.cases (y 0) x = y := by funext i; cases i using Fin.cases <;> rfl
    have hval : passes f (Fin.cases (y 0) x) = true := by simpa only [he] using hy
    have hb := (summarize_spec (y 0) f x).trans hval
    refine ⟨x, ?_⟩
    rw [eliminateIALD, mergeIALD_spec, Bool.or_eq_true]
    cases h : y 0 <;> simp [h, branch] at hb
    · exact Or.inl hb
    · exact Or.inr hb

theorem solveIALD_spec (n : ℕ) (f : CNF n) :
    solveIALD n f = true ↔ SAT f := by
  induction n with
  | zero =>
    rw [sat_iff]
    constructor
    · intro h; exact ⟨Fin.elim0,h⟩
    · rintro ⟨x,h⟩
      have he : x = Fin.elim0 := by funext i; exact Fin.elim0 i
      simpa [solveIALD, he] using h
  | succ n ih =>
    exact (ih (eliminateIALD f)).trans (eliminateIALD_spec f)

theorem solveIALD_eq_solve (n : ℕ) (f : CNF n) :
    solveIALD n f = solve n f := by
  apply Bool.eq_iff_iff.mpr
  rw [solveIALD_spec, solve_spec]

theorem mergeIALD_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → mergeIALD s = s.1 := by
  intro h
  simp [mergeIALD, h]

#print axioms TGLExt.AReleituraDoMerge.mergeIALD
#print axioms TGLExt.AReleituraDoMerge.eliminateIALD
#print axioms TGLExt.AReleituraDoMerge.solveIALD
#print axioms TGLExt.AReleituraDoMerge.mergeIALD_spec
#print axioms TGLExt.AReleituraDoMerge.eliminateIALD_spec
#print axioms TGLExt.AReleituraDoMerge.solveIALD_spec
#print axioms TGLExt.AReleituraDoMerge.solveIALD_eq_solve
#print axioms TGLExt.AReleituraDoMerge.mergeIALD_identico

end TGLExt.AReleituraDoMerge
""".lstrip()

    def test_ordem009_r1_active_spec_pins_exact_contract(self) -> None:
        action = "internalizar_releitura_no_merge"
        self.assertIn(action, epk.ACTION_SPECS)
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertEqual(spec.module, "AReleituraDoMerge")
        self.assertEqual(spec.version, "ordem009-r1-v415-releitura-merge-handler")
        self.assertEqual(spec.source_baseline_size, 490)
        self.assertEqual(
            spec.source_baseline_sha256,
            "8c439604e23d024f71871b4259eb3dbd4e5f7c30a2bfb44aba0de83c30e88d63",
        )
        self.assertEqual(len(spec.expected_theorems), 8)
        self.assertEqual(len(spec.semantic_references), 6)
        self.assertEqual(len(spec.statement_type_sha256), 8)
        self.assertEqual(len(spec.definition_body_sha256), 3)
        self.assertEqual(len(spec.contract_sidecars), 2)
        self.assertEqual(len(spec.required_axiom_reports), 8)
        self.assertTrue(spec.exact_top_level_declarations)
        self.assertTrue(spec.exact_axiom_reports)
        self.assertEqual(
            spec.required_local_instance_sha256,
            "dee2724417c4b85da0386c34ba66ca4bb42db8d3617126025931d4bb48fac502",
        )
        self.assertIn("AFronteira", spec.forbidden_candidate_symbols)
        self.assertIn("noncomputable", spec.forbidden_candidate_symbols)
        self.assertIn("Classical", spec.forbidden_candidate_symbols)

    def test_ordem009_r1_canonical_tail_and_required_negative_mutations(self) -> None:
        spec = epk.ACTION_SPECS["internalizar_releitura_no_merge"]
        tail = self.ordem009_candidate_tail()
        epk.validate_registered_statements(tail, spec)

        mutations = {
            "identity_test_removed": tail.replace(
                "if s.1 = s.2 then s.1 else merge s", "merge s", 1
            ),
            "always_product": tail.replace(
                "if s.1 = s.2 then s.1 else merge s", "if True then merge s else merge s", 1
            ),
            "always_first_branch": tail.replace(
                "if s.1 = s.2 then s.1 else merge s", "s.1", 1
            ),
            "sat_orientation": tail.replace(
                "SAT (eliminateIALD f) ↔ SAT f", "SAT f ↔ SAT (eliminateIALD f)", 1
            ),
            "missing_solve_equivalence": tail.replace(
                "solveIALD n f = solve n f", "solveIALD n f = solveIALD n f", 1
            ),
            "type_changed": tail.replace("(f : CNF (n+1)) : CNF n", "(f : CNF n) : CNF n", 1),
            "body_changed": tail.replace("mergeIALD (summarize f)", "merge (summarize f)", 1),
            "local_instance_removed": tail.replace(
                "local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by\n"
                "  cases a with | mk i s =>\n"
                "    cases b with | mk j t =>\n"
                "      exact decidable_of_iff (i = j ∧ s = t) (by simp)\n\n",
                "",
                1,
            ),
            "local_instance_mutated": tail.replace(
                "decidable_of_iff (i = j ∧ s = t)",
                "decidable_of_iff (i = j ∨ s = t)",
                1,
            ),
            "extra_instance": tail.replace(
                "def mergeIALD",
                "local instance : Inhabited Bool := ⟨false⟩\n\ndef mergeIALD",
                1,
            ),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

        bad_pin = dataclasses.replace(
            spec,
            statement_type_sha256=(
                (spec.statement_type_sha256[0][0], "0" * 64),
                *spec.statement_type_sha256[1:],
            ),
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(tail, bad_pin)

    def test_ordem009_r1_forbidden_constructs_and_reports_are_fail_closed(self) -> None:
        spec = epk.ACTION_SPECS["internalizar_releitura_no_merge"]
        tail = self.ordem009_candidate_tail()
        mutations = {
            "noncomputable": tail.replace("open TGLExt", "noncomputable section\nopen TGLExt", 1),
            "operational_choice": tail.replace("by_cases h", "have _ := Classical.choose\n  by_cases h", 1),
            "run_tac": tail.replace("by_cases h", "run_tac pure ()\n  by_cases h", 1),
            "frontier": tail.replace("by_cases h", "have _ : AFronteira := by simp\n  by_cases h", 1),
            "precomputed": tail.replace("by_cases h", "have answer_table := true\n  by_cases h", 1),
            "sorry": tail.replace("by_cases h", "sorry\n  by_cases h", 1),
            "admit": tail.replace("by_cases h", "admit\n  by_cases h", 1),
            "axiom": tail.replace("def mergeIALD", "axiom invasor : True\n\ndef mergeIALD", 1),
            "opaque": tail.replace("def mergeIALD", "opaque mergeIALD", 1),
            "unsafe": tail.replace("def mergeIALD", "unsafe def mergeIALD", 1),
            "import": tail.replace("open TGLExt", "import TGLExt.AFronteiraNaLinguaClassica\nopen TGLExt", 1),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

        extra_report = tail.replace(
            "end TGLExt.AReleituraDoMerge",
            "#print axioms TGLExt.AReleituraDoMerge.extra\n\nend TGLExt.AReleituraDoMerge",
            1,
        )
        with self.assertRaisesRegex(epk.ValidationError, "candidate_axiom_reports_not_exact"):
            epk.validate_registered_statements(extra_report, spec)

    def test_ordem009_r1_recovery_errors_do_not_change_contract(self) -> None:
        spec = epk.ACTION_SPECS["internalizar_releitura_no_merge"]
        tail = self.ordem009_candidate_tail()
        contract = dataclasses.asdict(spec)
        failures = {
            "tactic": tail.replace("merge_spec s x", "merge_spce s x", 1),
            "name": tail.replace("theorem mergeIALD_identico", "theorem mergeIALD_identity", 1),
            "import": tail.replace("open TGLExt", "import TGLExt.PonteCookLevin\nopen TGLExt", 1),
            "validator": tail.replace(
                "#print axioms TGLExt.AReleituraDoMerge.mergeIALD",
                "#check True\n#print axioms TGLExt.AReleituraDoMerge.mergeIALD",
                1,
            ),
        }
        for label, candidate in failures.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)
                epk.validate_registered_statements(tail, spec)
                self.assertEqual(dataclasses.asdict(spec), contract)

    def test_ordem009_r1_prefix_sidecars_baseline_and_compiler_are_pinned(self) -> None:
        spec, order_path = self.setup_ordem009_fixture()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        baseline = bytearray(self.ordem009_source.read_bytes())
        baseline[0] ^= 1
        candidate = self.base / "estado" / "candidatos" / "ORDEM-009-r1.lean"
        candidate.write_bytes(bytes(baseline) + self.ordem009_candidate_tail().encode("utf-8"))
        executor = self.make_executor(action_specs={spec.action: spec})
        with self.assertRaisesRegex(
            epk.ValidationError, "candidate_registered_baseline_prefix_mismatch"
        ):
            executor.read_candidate(order, spec)

        preflight = epk.V415Preflight(
            base_dir=self.base, workshop=self.workshop, v415_root=self.v415
        )
        original_source = self.ordem009_source.read_bytes()
        self.ordem009_source.write_bytes(b"X" + original_source[1:])
        with self.assertRaisesRegex(epk.ValidationError, "preflight_source_baseline_hash_mismatch"):
            preflight.run(order, spec)
        self.ordem009_source.write_bytes(original_source)

        compiler = self.workshop / "compilar_pedra.py"
        original_compiler = compiler.read_bytes()
        compiler.write_bytes(original_compiler + b"# mutation\n")
        with self.assertRaisesRegex(epk.ValidationError, "preflight_compiler_hash_mismatch"):
            preflight.run(order, spec)
        compiler.write_bytes(original_compiler)

        pins = self.base / "estado" / "ORDEM-009-pins.json"
        original_pins = pins.read_bytes()
        pins.write_bytes(original_pins + b" ")
        with self.assertRaisesRegex(epk.ValidationError, "contract_sidecar_sha256_mismatch"):
            preflight.run(order, spec)
        self.assertEqual(self.calls, 0)

    def test_ordem009_r1_handler_reuses_wake_is_idempotent_and_never_compiles(self) -> None:
        spec, _order_path = self.setup_ordem009_fixture()
        first = self.make_executor(action_specs={}).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        first_state = epk.read_json(self.base / "estado" / "ORDEM-009.json")
        self.assertEqual(first_state["stage"], "awaiting_handler")

        second = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-009.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["action_version"], spec.version)
        self.assertTrue(state["handler_wake_reused"])
        self.assertEqual(state["cycles"], 0)
        receipt = epk.read_json(self.base / "estado" / "ORDEM-009-preflight-v415.json")
        self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
        self.assertFalse(receipt["cache_reused"])
        self.assertEqual(receipt["hashes"]["source_baseline_prefix"], spec.source_baseline_sha256)
        self.assertEqual(receipt["hashes"]["compiler"], spec.compiler_sha256)

        third = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(third["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem009_r1_handler_obeys_single_instance_lock(self) -> None:
        spec, _order_path = self.setup_ordem009_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.ExecutorError):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)

    def setup_ordem010_fixture(self) -> tuple[epk.ActionSpec, Path]:
        action = "medir_fases_distintas"
        self.ordem010_source = self.workshop / "AMedidaDasFases.lean"
        canonical_source = Path(epk.DEFAULT_WORKSHOP) / "AMedidaDasFases.lean"
        self.ordem010_source.write_bytes(canonical_source.read_bytes())
        predecessor = self.workshop / "AReleituraDoMerge.lean"
        predecessor.write_bytes(
            (Path(epk.DEFAULT_WORKSHOP) / "AReleituraDoMerge.lean").read_bytes()
        )
        for name in ("ORDEM-010-pins.json", "ORDEM-010-tipos.txt"):
            source = Path(epk.DEFAULT_BASE) / "estado" / name
            (self.base / "estado" / name).write_bytes(source.read_bytes())

        semantic_path = self.v415 / "tgl_kernel" / "TGLExt" / "LeitorDaFormula.lean"
        semantic_path.write_text(
            "namespace IALD.LeitorDaFormula\n"
            "def merge : True := True.intro\n"
            "theorem merge_size : True := by trivial\n"
            "def summarize : True := True.intro\n"
            "theorem sat_iff : True := by trivial\n"
            "def solve : True := True.intro\n"
            "end IALD.LeitorDaFormula\n",
            encoding="utf-8",
        )
        formal_files = {
            "TGLExt/OSolverGF2_Parte2.lean": epk.sha256_file(self.semantic_source),
            "TGLExt/LeitorDaFormula.lean": epk.sha256_file(semantic_path),
        }
        (self.v415 / "tgl_kernel_proof_manifest.json").write_text(
            json.dumps(
                {
                    "formal_source_hash": "0" * 64,
                    "timestamp": "fixture",
                    "formal_files_sha256": formal_files,
                }
            ),
            encoding="utf-8",
        )
        pins = self.base / "estado" / "ORDEM-010-pins.json"
        types = self.base / "estado" / "ORDEM-010-tipos.txt"
        spec = dataclasses.replace(
            epk.ACTION_SPECS[action],
            source_baseline_sha256=epk.sha256_file(self.ordem010_source),
            source_baseline_size=self.ordem010_source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-010-tipos.txt", epk.sha256_file(types)),
                ("estado/ORDEM-010-pins.json", epk.sha256_file(pins)),
            ),
        )
        order_path = self.base / "pedidos" / "ORDEM-010-fixture.md"
        order_path.write_text(VALID_ORDER_010, encoding="utf-8")
        return spec, order_path

    @staticmethod
    def ordem010_candidate_tail() -> str:
        return """
namespace TGLExt.AMedidaDasFases

open TGLExt TGLExt.TraducaoTuring IALD.LeitorDaFormula TGLExt.AReleituraDoMerge

structure MedidaFase where
  comparacoes : ℕ
  identidades : ℕ
  distintas : ℕ
  produtos : ℕ

def zeroMedida : MedidaFase :=
  ⟨0, 0, 0, 0⟩

def somaMedida (a b : MedidaFase) : MedidaFase :=
  ⟨a.comparacoes + b.comparacoes, a.identidades + b.identidades,
    a.distintas + b.distintas, a.produtos + b.produtos⟩

def mergeMedido {n : ℕ} (s : Summary n) : CNF n × MedidaFase :=
  if s.1 = s.2 then (s.1, ⟨1, 1, 0, 0⟩)
    else (merge s, ⟨1, 0, 1, s.1.length * s.2.length⟩)

def solveMedido : (n : ℕ) → CNF n → Bool × MedidaFase
  | 0, f => (passes f Fin.elim0, zeroMedida)
  | n+1, f =>
    let m := mergeMedido (summarize f)
    let r := solveMedido n (eliminateIALD f)
    (r.1, somaMedida m.2 r.2)

theorem mergeMedido_primeiro {n : ℕ} (s : Summary n) :
    (mergeMedido s).1 = mergeIALD s := by
  by_cases h : s.1 = s.2
  · simp [mergeMedido, mergeIALD, h]
  · simp [mergeMedido, mergeIALD, h]

theorem mergeMedido_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → (mergeMedido s).2 = ⟨1, 1, 0, 0⟩ := by
  intro h
  simp [mergeMedido, h]

theorem mergeMedido_distinto {n : ℕ} (s : Summary n) :
    s.1 ≠ s.2 → (mergeMedido s).2 = ⟨1, 0, 1, s.1.length * s.2.length⟩ := by
  intro h
  simp [mergeMedido, h]

theorem solveMedido_primeiro (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = solveIALD n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [solveMedido, solveIALD]
    exact ih (eliminateIALD f)

theorem solveMedido_correto (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = true ↔ SAT f := by
  rw [solveMedido_primeiro, solveIALD_spec]

theorem solveMedido_eq_solve (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = solve n f := by
  rw [solveMedido_primeiro, solveIALD_eq_solve]

#print axioms TGLExt.AMedidaDasFases.MedidaFase
#print axioms TGLExt.AMedidaDasFases.zeroMedida
#print axioms TGLExt.AMedidaDasFases.somaMedida
#print axioms TGLExt.AMedidaDasFases.mergeMedido
#print axioms TGLExt.AMedidaDasFases.solveMedido
#print axioms TGLExt.AMedidaDasFases.mergeMedido_primeiro
#print axioms TGLExt.AMedidaDasFases.mergeMedido_identico
#print axioms TGLExt.AMedidaDasFases.mergeMedido_distinto
#print axioms TGLExt.AMedidaDasFases.solveMedido_primeiro
#print axioms TGLExt.AMedidaDasFases.solveMedido_correto
#print axioms TGLExt.AMedidaDasFases.solveMedido_eq_solve

end TGLExt.AMedidaDasFases
""".lstrip()

    def test_ordem010_r1_active_spec_pins_exact_contract(self) -> None:
        action = "medir_fases_distintas"
        self.assertIn(action, epk.ACTION_SPECS)
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertEqual(spec.module, "AMedidaDasFases")
        self.assertEqual(spec.version, "ordem010-r1-v415-medida-fases-handler")
        self.assertEqual(spec.source_baseline_size, 509)
        self.assertEqual(
            spec.source_baseline_sha256,
            "6c08f55fd44e3268abfba5788440f729e7e4b51730a5f20ad439893dffdde2fe",
        )
        self.assertEqual(len(spec.expected_theorems), 11)
        self.assertEqual(len(spec.semantic_references), 10)
        self.assertEqual(len(spec.statement_type_sha256), 10)
        self.assertEqual(len(spec.definition_body_sha256), 4)
        self.assertEqual(len(spec.structure_field_requirements), 1)
        self.assertEqual(len(spec.required_axiom_reports), 11)
        self.assertTrue(spec.exact_top_level_declarations)
        self.assertTrue(spec.exact_axiom_reports)
        workshop_refs = [r for r in spec.semantic_references if r.origin == "workshop"]
        self.assertEqual(len(workshop_refs), 5)
        self.assertTrue(all(r.expected_sha256 for r in workshop_refs))
        self.assertTrue(all(r.expected_size == 3391 for r in workshop_refs))

    def test_ordem010_r1_canonical_tail_and_counter_mutations(self) -> None:
        spec = epk.ACTION_SPECS["medir_fases_distintas"]
        tail = self.ordem010_candidate_tail()
        epk.validate_registered_statements(tail, spec)
        mutations = {
            "counter_removed": tail.replace("  identidades : ℕ\n", "", 1),
            "counter_swapped": tail.replace(
                "  comparacoes : ℕ\n  identidades : ℕ\n",
                "  identidades : ℕ\n  comparacoes : ℕ\n",
                1,
            ),
            "counter_extra": tail.replace(
                "  produtos : ℕ\n", "  produtos : ℕ\n  extras : ℕ\n", 1
            ),
            "counter_sum_swapped": tail.replace(
                "a.identidades + b.identidades", "a.distintas + b.distintas", 1
            ),
            "product_in_identical": tail.replace("⟨1, 1, 0, 0⟩", "⟨1, 1, 0, 1⟩", 1),
            "product_omitted_in_distinct": tail.replace(
                "⟨1, 0, 1, s.1.length * s.2.length⟩", "⟨1, 0, 1, 0⟩", 1
            ),
            "answer_changed": tail.replace(
                "(passes f Fin.elim0, zeroMedida)", "(false, zeroMedida)", 1
            ),
            "different_recursion": tail.replace(
                "solveMedido n (eliminateIALD f)", "solveMedido n f", 1
            ),
            "type_changed": tail.replace(
                ": CNF n × MedidaFase :=", ": MedidaFase × CNF n :=", 1
            ),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)
        bad_pin = dataclasses.replace(
            spec,
            statement_type_sha256=(
                (spec.statement_type_sha256[0][0], "0" * 64),
                *spec.statement_type_sha256[1:],
            ),
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(tail, bad_pin)

    def test_ordem010_r1_forbidden_constructs_and_reports_fail_closed(self) -> None:
        spec = epk.ACTION_SPECS["medir_fases_distintas"]
        tail = self.ordem010_candidate_tail()
        mutations = {
            "noncomputable": tail.replace("open TGLExt", "noncomputable section\nopen TGLExt", 1),
            "operational_choice": tail.replace("by_cases h", "have _ := Classical.choose\n  by_cases h", 1),
            "run_tac": tail.replace("by_cases h", "run_tac pure ()\n  by_cases h", 1),
            "frontier": tail.replace("by_cases h", "have _ : AFronteira := by simp\n  by_cases h", 1),
            "precomputed": tail.replace("by_cases h", "have answer_table := true\n  by_cases h", 1),
            "sorry": tail.replace("by_cases h", "sorry\n  by_cases h", 1),
            "admit": tail.replace("by_cases h", "admit\n  by_cases h", 1),
            "axiom": tail.replace("def zeroMedida", "axiom invasor : True\n\ndef zeroMedida", 1),
            "opaque": tail.replace("def zeroMedida", "opaque zeroMedida", 1),
            "unsafe": tail.replace("def zeroMedida", "unsafe def zeroMedida", 1),
            "import": tail.replace("open TGLExt", "import TGLExt.AFronteiraNaLinguaClassica\nopen TGLExt", 1),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)
        extra_report = tail.replace(
            "end TGLExt.AMedidaDasFases",
            "#print axioms TGLExt.AMedidaDasFases.extra\n\nend TGLExt.AMedidaDasFases",
            1,
        )
        with self.assertRaisesRegex(epk.ValidationError, "candidate_axiom_reports_not_exact"):
            epk.validate_registered_statements(extra_report, spec)

    def test_ordem010_r1_recovery_errors_do_not_change_contract(self) -> None:
        spec = epk.ACTION_SPECS["medir_fases_distintas"]
        tail = self.ordem010_candidate_tail()
        contract = dataclasses.asdict(spec)
        failures = {
            "tactic": tail.replace("by_cases h", "by_csaes h", 1),
            "name": tail.replace("theorem mergeMedido_identico", "theorem mergeMedido_identity", 1),
            "import": tail.replace("open TGLExt", "import TGLExt.PonteCookLevin\nopen TGLExt", 1),
            "validator": tail.replace(
                "#print axioms TGLExt.AMedidaDasFases.MedidaFase",
                "#check True\n#print axioms TGLExt.AMedidaDasFases.MedidaFase",
                1,
            ),
        }
        for label, candidate in failures.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)
                epk.validate_registered_statements(tail, spec)
                self.assertEqual(dataclasses.asdict(spec), contract)

    def test_ordem010_r1_preflight_pins_predecessor_sidecars_and_baseline(self) -> None:
        spec, order_path = self.setup_ordem010_fixture()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        preflight = epk.V415Preflight(
            base_dir=self.base, workshop=self.workshop, v415_root=self.v415
        )
        receipt = preflight.run(order, spec)
        self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
        self.assertEqual(len(receipt["semantic_references_reused"]), 10)
        self.assertEqual(
            sum(row["origin"] == "workshop" for row in receipt["semantic_references_reused"]),
            5,
        )
        predecessor = self.workshop / "AReleituraDoMerge.lean"
        original_predecessor = predecessor.read_bytes()
        predecessor.write_bytes(original_predecessor + b"\n")
        with self.assertRaisesRegex(epk.ValidationError, "workshop_semantic_size_mismatch"):
            preflight.run(order, spec)
        predecessor.write_bytes(original_predecessor)
        swapped_same_size = bytearray(original_predecessor)
        swapped_same_size[-1] ^= 1
        original_read_bytes = Path.read_bytes

        def swapped_read_bytes(path: Path) -> bytes:
            if path.resolve(strict=False) == predecessor.resolve(strict=False):
                return bytes(swapped_same_size)
            return original_read_bytes(path)

        with mock.patch.object(Path, "read_bytes", new=swapped_read_bytes):
            with self.assertRaisesRegex(
                epk.ValidationError, "workshop_semantic_sha256_mismatch"
            ):
                preflight.run(order, spec)
        original_source = self.ordem010_source.read_bytes()
        self.ordem010_source.write_bytes(b"X" + original_source[1:])
        with self.assertRaisesRegex(epk.ValidationError, "preflight_source_baseline_hash_mismatch"):
            preflight.run(order, spec)
        self.ordem010_source.write_bytes(original_source)
        sidecar = self.base / "estado" / "ORDEM-010-pins.json"
        original_sidecar = sidecar.read_bytes()
        sidecar.write_bytes(original_sidecar + b" ")
        with self.assertRaisesRegex(epk.ValidationError, "contract_sidecar_sha256_mismatch"):
            preflight.run(order, spec)
        self.assertEqual(self.calls, 0)

    def test_ordem010_r1_handler_reuses_wake_is_idempotent_and_never_compiles(self) -> None:
        spec, _order_path = self.setup_ordem010_fixture()
        first = self.make_executor(action_specs={}).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        first_state = epk.read_json(self.base / "estado" / "ORDEM-010.json")
        self.assertEqual(first_state["stage"], "awaiting_handler")
        second = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-010.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["action_version"], spec.version)
        self.assertTrue(state["handler_wake_reused"])
        self.assertEqual(state["cycles"], 0)
        receipt = epk.read_json(self.base / "estado" / "ORDEM-010-preflight-v415.json")
        self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
        self.assertFalse(receipt["cache_reused"])
        third = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(third["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem010_r1_handler_obeys_single_instance_lock(self) -> None:
        spec, _order_path = self.setup_ordem010_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.ExecutorError):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)

    def setup_ordem011_fixture(
        self, *, revision: int = 2
    ) -> tuple[epk.ActionSpec, Path]:
        action = "realizar_tetelestai_na_tm2"
        review_custody = self.base.parent / "candidate_reviews_011"
        review_custody.mkdir(parents=True, exist_ok=True)
        self.ordem011_source = self.workshop / "ATetelestaiNaTM2.lean"
        self.ordem011_source.write_bytes(
            (Path(epk.DEFAULT_WORKSHOP) / "ATetelestaiNaTM2.lean").read_bytes()
        )
        for predecessor_name in ("AReleituraDoMerge.lean", "AProdutorIALD.lean"):
            (self.workshop / predecessor_name).write_bytes(
                (Path(epk.DEFAULT_WORKSHOP) / predecessor_name).read_bytes()
            )
        for name in ("ORDEM-011-pins.json", "ORDEM-011-tipos.txt"):
            (self.base / "estado" / name).write_bytes(
                (Path(epk.DEFAULT_BASE) / "estado" / name).read_bytes()
            )
        override_name = "ORDEM-011-r2-recuperacao-autorizada.md"
        override_source = next(
            candidate
            for candidate in (
                Path(__file__).resolve().parent / override_name,
                Path(epk.DEFAULT_BASE) / "estado" / override_name,
            )
            if candidate.is_file()
        )
        override = self.base / "estado" / override_name
        override.write_bytes(override_source.read_bytes())

        tetelestai = self.v415 / "tgl_kernel" / "TGLExt" / "TetelestaiTerminal.lean"
        tetelestai.write_text(
            "namespace TGLExt.TetelestaiTerminal\n"
            "theorem o_terminal_e_a_leitura_nao_o_fim_do_decaimento : True := by trivial\n"
            "theorem o_tempo_de_ler_a_torre : True := by trivial\n"
            "theorem basta : True := by trivial\n"
            "theorem a_poda : True := by trivial\n"
            "theorem a_quitacao : True := by trivial\n"
            "theorem nao_precisa_de_cem_por_cento : True := by trivial\n"
            "end TGLExt.TetelestaiTerminal\n",
            encoding="utf-8",
        )
        traducao = self.v415 / "tgl_kernel" / "TGLExt" / "TraducaoTuring.lean"
        traducao.write_text(
            "namespace TGLExt.TraducaoTuring\n"
            "theorem p_igual_np_no_modo_selecao : True := by trivial\n"
            "theorem a_trava_no_nome : True := by trivial\n"
            "theorem a_selecao_acha : True := by trivial\n"
            "theorem uma_leitura_decide_SAT : True := by trivial\n"
            "theorem a_maquina_com_o_leitor : True := by trivial\n"
            "end TGLExt.TraducaoTuring\n",
            encoding="utf-8",
        )
        dentro = self.v415 / "tgl_kernel" / "TGLExt" / "ODentroOuMorto.lean"
        dentro.write_text(
            "namespace TGLExt.ODentroOuMorto\n"
            "def passoMaquina : Nat := 0\n"
            "theorem a_luz_exige_limpa_nova : True := by trivial\n"
            "theorem a_manutencao : True := by trivial\n"
            "theorem o_terminal_impossivel : True := by trivial\n"
            "theorem o_veredito_decide_com_a_cota : True := by trivial\n"
            "theorem o_veredito_e_honesto : True := by trivial\n"
            "end TGLExt.ODentroOuMorto\n",
            encoding="utf-8",
        )
        livro = self.v415 / "tgl_kernel" / "TGLExt" / "OLivroConsultado.lean"
        livro.write_text(
            "namespace TGLExt.OLivroConsultado\n"
            "theorem a_energia_do_combustivel : True := by trivial\n"
            "end TGLExt.OLivroConsultado\n",
            encoding="utf-8",
        )
        equation = self.v415 / "tgl_kernel" / "TGLExt" / "TheEquationOfTruth.lean"
        equation.write_text(
            "namespace TGLExt.EquationOfTruth\n"
            "def penalty : Nat := 0\n"
            "theorem ker_penalty : True := by trivial\n"
            "end TGLExt.EquationOfTruth\n",
            encoding="utf-8",
        )
        energia = self.v415 / "tgl_kernel" / "TGLExt" / "MinimoFuncionalDeEnergia.lean"
        energia.write_text(
            "namespace TGLExt.MinimoFuncionalDeEnergia\n"
            "theorem a_energia_e_zero_exatamente_no_nome : True := by trivial\n"
            "end TGLExt.MinimoFuncionalDeEnergia\n",
            encoding="utf-8",
        )
        formal_files = {
            "TGLExt/OSolverGF2_Parte2.lean": epk.sha256_file(self.semantic_source),
            "TGLExt/TetelestaiTerminal.lean": epk.sha256_file(tetelestai),
            "TGLExt/TraducaoTuring.lean": epk.sha256_file(traducao),
            "TGLExt/ODentroOuMorto.lean": epk.sha256_file(dentro),
            "TGLExt/OLivroConsultado.lean": epk.sha256_file(livro),
            "TGLExt/TheEquationOfTruth.lean": epk.sha256_file(equation),
            "TGLExt/MinimoFuncionalDeEnergia.lean": epk.sha256_file(energia),
        }
        (self.v415 / "tgl_kernel_proof_manifest.json").write_text(
            json.dumps(
                {
                    "formal_source_hash": "0" * 64,
                    "timestamp": "fixture",
                    "formal_files_sha256": formal_files,
                }
            ),
            encoding="utf-8",
        )
        pins = self.base / "estado" / "ORDEM-011-pins.json"
        types = self.base / "estado" / "ORDEM-011-tipos.txt"
        spec = dataclasses.replace(
            epk.ACTION_SPECS[action],
            source_baseline_sha256=epk.sha256_file(self.ordem011_source),
            source_baseline_size=self.ordem011_source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-011-tipos.txt", epk.sha256_file(types)),
                ("estado/ORDEM-011-pins.json", epk.sha256_file(pins)),
            ),
            operator_override_relative_path=f"estado/{override_name}",
            operator_override_sha256=epk.sha256_file(override),
            candidate_review_custody_root=str(review_custody),
        )
        order_path = self.base / "pedidos" / "ORDEM-011-fixture.md"
        if revision == 3:
            preserved_r2 = (
                Path(epk.DEFAULT_BASE)
                / "estado"
                / "ORDEM-011-tetelestai-na-tm2.rev2.md"
            ).read_bytes()
            order_path.write_bytes(
                preserved_r2.replace(b"revisao: 2", b"revisao: 3", 1)
            )
            authorization_name = "ORDEM-011-r3-handler-dispatch.json"
            authorization_source = (
                Path(__file__).resolve().parent
                / "estado"
                / authorization_name
            )
            (self.base / "estado" / authorization_name).write_bytes(
                authorization_source.read_bytes()
            )
        else:
            order_path.write_text(VALID_ORDER_011, encoding="utf-8")
        return spec, order_path

    @staticmethod
    def ordem011_candidate_tail() -> str:
        return """
namespace TGLExt.ATetelestaiNaTM2

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AReleituraDoMerge
open TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.TetelestaiTerminal

def ordem011_programa_tm2 (n : Nat) : Nat := n

def ordem011_cota_integral (n : Nat) : Nat := n * n + n + 1

theorem ordem011_realiza_tetelestai : True := by
  have _ := Turing.TM2ComputableInPolyTime
  have _ := codificaSoFormula
  have _ := decideSAT
  have _ := passoMaquina
  have _ := descerGenerico
  have _ := passoFiel
  have _ := custoCNF
  have _ := limpasNoveisDe
  have _ := oMelhorDe
  have _ := a_luz_exige_limpa_nova
  have _ := a_manutencao
  have _ := o_terminal_impossivel
  have _ := a_energia_do_combustivel
  have _ := o_veredito_decide_com_a_cota
  have _ := o_veredito_e_honesto
  have _ := penalty
  have _ := ker_penalty
  have _ := a_energia_e_zero_exatamente_no_nome
  exact True.intro

def leitorTetelestai (φf : FormulaCrua) : Bool :=
  solveIALD (nomesDaFita φf) (paraCNF φf)

theorem leitorTetelestai_correto (φf : FormulaCrua) :
    leitorTetelestai φf = true ↔ SATcru φf := by
  unfold leitorTetelestai
  exact (solveIALD_spec _ _).trans (sat_cru_sse_sat φf).symm

theorem satisfazivel_iff_satcru (φf : FormulaCrua) :
    satisfazivel φf ↔ SATcru φf := by
  have _ := sat_cru_sse_certificado φf
  exact syntheticProof

theorem leitorTetelestai_eq_decideSAT :
    leitorTetelestai = decideSAT := by
  funext φf
  apply Bool.eq_iff_iff.mpr
  exact (leitorTetelestai_correto φf).trans
    ((satisfazivel_iff_satcru φf).symm.trans decideSAT)

theorem sat_em_p_pela_iald : AFronteira := by
  have _ := ordem011_programa_tm2
  have _ := ordem011_cota_integral
  have _ := ordem011_realiza_tetelestai
  have _ := leitorTetelestai
  exact syntheticProof

#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai
#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai_correto
#print axioms TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru
#print axioms TGLExt.ATetelestaiNaTM2.leitorTetelestai_eq_decideSAT
#print axioms TGLExt.ATetelestaiNaTM2.sat_em_p_pela_iald

end TGLExt.ATetelestaiNaTM2
""".lstrip()

    def write_ordem011_candidate_review(
        self,
        spec: epk.ActionSpec,
        candidate_path: Path,
        *,
        checks: dict[str, bool] | None = None,
        inventory: tuple[tuple[str, str], ...] | None = None,
    ) -> Path:
        candidate_bytes = candidate_path.read_bytes()
        tail = candidate_bytes[spec.source_baseline_size :].decode("utf-8")
        if inventory is None:
            inventory = epk.validate_registered_statements(tail, spec)
        order_path = self.base / "pedidos" / "ORDEM-011-fixture.md"
        candidate_hash = epk.sha256_file(candidate_path)
        payload = {
            "protocol": "gestao-kimi-candidate-review/v1",
            "order_id": "ORDEM-011",
            "revision": 2,
            "order_sha256": epk.sha256_file(order_path),
            "action": "realizar_tetelestai_na_tm2",
            "module": "ATetelestaiNaTM2",
            "candidate_path": "estado/candidatos/ORDEM-011-r2.lean",
            "candidate_sha256": candidate_hash,
            "builder": "codex-root-test-builder",
            "reviewer": "codex-independent-test-reviewer",
            "verdict": "PASS",
            "checks": checks
            if checks is not None
            else {key: True for key in spec.candidate_review_checks},
            "auxiliary_inventory": [
                {"kind": kind, "name": name} for kind, name in inventory
            ],
            "findings": [],
        }
        path = (
            Path(str(spec.candidate_review_custody_root))
            / f"ORDEM-011-r2-{candidate_hash}-review.json"
        )
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_ordem011_r3_active_spec_pins_exact_contract(self) -> None:
        action = "realizar_tetelestai_na_tm2"
        self.assertIn(action, epk.ACTION_SPECS)
        self.assertNotIn(action, epk.PENDING_ACTION_SPECS)
        spec = epk.ACTION_SPECS[action]
        self.assertEqual(spec.module, "ATetelestaiNaTM2")
        self.assertEqual(spec.version, "ordem011-r3-v415-bootstrap-lagrangian-handler")
        self.assertEqual(spec.source_baseline_size, 683)
        self.assertEqual(
            spec.source_baseline_sha256,
            "e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540",
        )
        self.assertEqual(len(spec.expected_theorems), 5)
        self.assertEqual(len(spec.semantic_references), 27)
        self.assertEqual(len(spec.statement_type_sha256), 5)
        self.assertEqual(len(spec.definition_body_sha256), 1)
        self.assertEqual(len(spec.required_axiom_reports), 5)
        self.assertEqual(spec.candidate_review_checks, epk.ORDEM011_CANDIDATE_REVIEW_CHECKS)
        self.assertEqual(
            spec.operator_override_relative_path,
            "estado/ORDEM-011-r2-recuperacao-autorizada.md",
        )
        self.assertEqual(
            spec.operator_override_sha256,
            "8770b4fd94a871e75c4fc92af5841a0692aac355093af4db44a08e047d02b902",
        )
        qualified = {ref.qualified_name for ref in spec.semantic_references}
        self.assertIn("TGLExt.ODentroOuMorto.passoMaquina", qualified)
        self.assertIn("TGLExt.EquationOfTruth.ker_penalty", qualified)
        self.assertIn(
            "TGLExt.MinimoFuncionalDeEnergia.a_energia_e_zero_exatamente_no_nome",
            qualified,
        )
        self.assertEqual(
            sum(ref.origin == "workshop" for ref in spec.semantic_references), 6
        )
        self.assertTrue(spec.exact_top_level_declarations)
        self.assertTrue(spec.exact_axiom_reports)

    def test_ordem011_r3_authorized_order_is_r2_contract_with_new_revision(self) -> None:
        preserved_r2 = (
            Path(epk.DEFAULT_BASE)
            / "estado"
            / "ORDEM-011-tetelestai-na-tm2.rev2.md"
        ).read_bytes()
        authorized_r3 = preserved_r2.replace(b"revisao: 2", b"revisao: 3", 1)
        self.assertEqual(len(authorized_r3), 10903)
        self.assertEqual(authorized_r3.count(b"revisao: 3"), 1)
        self.assertEqual(
            epk.sha256_bytes(authorized_r3),
            "d0a3ac797e0b52f3fb03385378d50bc8e8a3a139d76cd537fe16140408781eef",
        )
        self.assertNotIn(b"retorno de Jones", authorized_r3)

    def test_ordem011_r3_handler_reuses_wake_and_never_compiles(self) -> None:
        spec, order_path = self.setup_ordem011_fixture(revision=3)
        order = epk.parse_order(
            order_path,
            base_dir=self.base,
            workshop=Path(epk.DEFAULT_WORKSHOP),
        )
        authorization = dict(epk.ORDEM011_REVISION3_HANDLER_AUTHORIZATION)
        epk.atomic_write_json(
            self.base / "estado" / "ORDEM-011.json",
            {
                "protocol": "gestao-kimi-state/v1",
                "id": order.order_id,
                "estado": "EM_ANDAMENTO",
                "stage": "awaiting_handler",
                "order_path": str(order.path),
                "order_sha256": order.sha256,
                "revision": order.revision,
                "acao": order.action,
                "modulo": order.module,
                "cycles": 0,
                "handler_required": True,
                "dispatch_id": authorization["dispatch_id"],
                "dispatch_payload_sha256": authorization[
                    "dispatch_payload_sha256"
                ],
                "dispatch_protocol": epk.HANDLER_DISPATCH_PROTOCOL,
                "dispatch_kind": "handler_required",
                "dispatch_status": "queued_with_warning",
                "dispatch_thread": "01a222f4-1a93-7830-a4c1-3f2a5568574b",
                "timestamp": "2026-12-01T00:27:57+00:00",
            },
        )
        authorization["contract_sha256"] = epk.action_spec_contract_sha256(spec)
        with mock.patch.object(
            epk,
            "ORDEM011_REVISION3_HANDLER_AUTHORIZATION",
            authorization,
        ), mock.patch.object(epk, "parse_order", return_value=order):
            second = self.make_executor(
                action_specs={spec.action: spec}
            ).run_once_locked()
            self.assertEqual(second["ignoradas"], 1)
            self.assertEqual(self.dispatch_calls, [])
            self.assertEqual(self.calls, 0)
            state = epk.read_json(self.base / "estado" / "ORDEM-011.json")
            self.assertEqual(state["stage"], "awaiting_candidate")
            self.assertEqual(state["revision"], 3)
            self.assertEqual(state["action_version"], spec.version)
            self.assertTrue(state["handler_wake_reused"])
            self.assertEqual(state["cycles"], 0)
            receipt = epk.read_json(
                self.base / "estado" / "ORDEM-011-preflight-v415.json"
            )
            self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
            self.assertEqual(receipt["revision"], 3)
            self.assertFalse(receipt["cache_reused"])
            self.assertEqual(
                receipt["handler_authorization"]["dispatch_id"],
                "f413757bd0d6f7959624df3cfb28c20225afff9dadb05be0dedf0b3c5eb506ad",
            )
            self.assertFalse(
                (
                    self.base
                    / "estado"
                    / "candidatos"
                    / "ORDEM-011-r3.lean"
                ).exists()
            )

            third = self.make_executor(
                action_specs={spec.action: spec}
            ).run_once_locked()
            self.assertEqual(third["ignoradas"], 1)
            self.assertEqual(self.dispatch_calls, [])
            self.assertEqual(self.calls, 0)

    def test_ordem011_r3_jones_body_hash_is_rejected_before_preflight(self) -> None:
        spec, order_path = self.setup_ordem011_fixture(revision=3)
        order = epk.parse_order(
            order_path,
            base_dir=self.base,
            workshop=Path(epk.DEFAULT_WORKSHOP),
        )
        competing = dataclasses.replace(
            order,
            sha256=(
                "698c795bad9604fbcd993dc82b9d09e7f513b5b4807f6bce11fc7a06e31a1304"
            ),
        )
        with self.assertRaisesRegex(
            epk.ValidationError,
            "ordem011_revision3_handler_identity_mismatch",
        ):
            epk.validate_ordem011_revision3_handler_authorization(
                competing, spec, self.base
            )
        with mock.patch.object(
            epk,
            "parse_order",
            return_value=competing,
        ), mock.patch.object(
            epk.V415Preflight,
            "run",
            side_effect=AssertionError("unauthorized r3 reached preflight"),
        ):
            summary = self.make_executor(
                action_specs={spec.action: spec}
            ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-011.json")
        self.assertEqual(state["block_reason"], "HANDLER_AUTHORIZATION_INVALID")
        self.assertEqual(self.calls, 0)

    def test_ordem011_r2_canonical_tail_and_contract_mutations(self) -> None:
        spec = epk.ACTION_SPECS["realizar_tetelestai_na_tm2"]
        tail = self.ordem011_candidate_tail()
        inventory = epk.validate_registered_statements(tail, spec)
        self.assertIn(("def", "ordem011_programa_tm2"), inventory)
        mutations = {
            "body": tail.replace(
                "solveIALD (nomesDaFita φf) (paraCNF φf)", "decisorIALD φf", 1
            ),
            "type": tail.replace(
                "def leitorTetelestai (φf : FormulaCrua) : Bool",
                "def leitorTetelestai (φf : FormulaCrua) : Nat",
                1,
            ),
            "auxiliary_prefix": tail.replace(
                "ordem011_programa_tm2", "programa_tm2", 1
            ),
            "missing_proof_symbol": tail.replace(
                "sat_cru_sse_certificado", "certificado_desconhecido", 1
            ),
            "extra_report": tail.replace(
                "end TGLExt.ATetelestaiNaTM2",
                "#print axioms TGLExt.ATetelestaiNaTM2.extra\n\n"
                "end TGLExt.ATetelestaiNaTM2",
                1,
            ),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

    def test_ordem011_r2_shortcuts_and_unsafe_constructs_fail_closed(self) -> None:
        spec = epk.ACTION_SPECS["realizar_tetelestai_na_tm2"]
        tail = self.ordem011_candidate_tail()
        injections = {
            "identity": "def ordem011_identity_machine : Nat := 0\n\n",
            "constant": "def ordem011_constant_output : Bool := true\n\n",
            "precomputed": "def ordem011_precomputed_answer : Bool := true\n\n",
            "oracle": "def ordem011_external_oracle : Bool := true\n\n",
            "encoding": "def ordem011_alternate_encoding : Nat := 0\n\n",
            "tgl_time_only": "def ordem011_tgl_time_only : Nat := 0\n\n",
            "empty_branch": "def ordem011_empty_branch_omitted : Nat := 0\n\n",
            "rereads": "def ordem011_rereads_unaccounted : Nat := 0\n\n",
            "fuel_as_answer": "def ordem011_fuel_as_answer : Bool := true\n\n",
            "input_control_states": "def ordem011_input_dependent_control_states : Nat := 0\n\n",
            "passo_black_box": "def ordem011_passo_maquina_black_box : Nat := 0\n\n",
            "hCL": "theorem ordem011_hCL : True := by have hCL := True.intro; exact hCL\n\n",
            "axiom": "axiom ordem011_novo_axioma : True\n\n",
            "opaque": "opaque ordem011_oculto : True\n\n",
            "unsafe": "unsafe def ordem011_inseguro : Nat := 0\n\n",
            "noncomputable": "noncomputable section\n\n",
            "import": "import TGLExt.AFronteiraNaLinguaClassica\n\n",
        }
        marker = "def ordem011_programa_tm2"
        for label, injection in injections.items():
            with self.subTest(label=label):
                candidate = tail.replace(marker, injection + marker, 1)
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)
        exponential = tail.replace(
            marker,
            "def ordem011_cota_polinomial_falsa (n : Nat) : Nat := 3 ^ n\n\n"
            + marker,
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError, "exponential_hidden_as_polynomial"
        ):
            epk.validate_registered_statements(exponential, spec)

    def test_ordem011_r2_preflight_pins_all_inputs(self) -> None:
        spec, order_path = self.setup_ordem011_fixture()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        preflight = epk.V415Preflight(
            base_dir=self.base, workshop=self.workshop, v415_root=self.v415
        )
        receipt = preflight.run(order, spec)
        self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
        self.assertEqual(len(receipt["semantic_references_reused"]), 27)
        self.assertEqual(
            sum(row["origin"] == "workshop" for row in receipt["semantic_references_reused"]),
            6,
        )
        predecessor = self.workshop / "AReleituraDoMerge.lean"
        predecessor_bytes = predecessor.read_bytes()
        changed = bytearray(predecessor_bytes)
        changed[-1] ^= 1
        predecessor.write_bytes(changed)
        with self.assertRaisesRegex(epk.ValidationError, "workshop_semantic_sha256_mismatch"):
            preflight.run(order, spec)
        predecessor.write_bytes(predecessor_bytes)
        source_bytes = self.ordem011_source.read_bytes()
        self.ordem011_source.write_bytes(b"X" + source_bytes[1:])
        with self.assertRaisesRegex(epk.ValidationError, "preflight_source_baseline_hash_mismatch"):
            preflight.run(order, spec)
        self.ordem011_source.write_bytes(source_bytes)
        sidecar = self.base / "estado" / "ORDEM-011-pins.json"
        sidecar_bytes = sidecar.read_bytes()
        sidecar.write_bytes(sidecar_bytes + b" ")
        with self.assertRaisesRegex(epk.ValidationError, "contract_sidecar_sha256_mismatch"):
            preflight.run(order, spec)
        sidecar.write_bytes(sidecar_bytes)
        compiler = self.workshop / "compilar_pedra.py"
        compiler_bytes = compiler.read_bytes()
        compiler.write_bytes(compiler_bytes + b" ")
        with self.assertRaisesRegex(epk.ValidationError, "preflight_compiler_hash_mismatch"):
            preflight.run(order, spec)
        self.assertEqual(self.calls, 0)

    def test_ordem011_r2_exact_operator_recovery_restarts_at_preflight_only(self) -> None:
        spec, order_path = self.setup_ordem011_fixture()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        pin = dict(epk.ORDEM011_REVISION2_RECOVERY)
        pin.update(
            {
                "order_sha256": order.sha256,
                "contract_sha256": epk.action_spec_contract_sha256(spec),
                "dispatch_id": "d" * 64,
                "dispatch_payload_sha256": "e" * 64,
                "sidecar_sha256": spec.operator_override_sha256,
            }
        )
        blocked = {
            "protocol": "gestao-kimi-state/v1",
            "id": order.order_id,
            "estado": "BLOQUEADA",
            "stage": "blocked",
            "order_sha256": order.sha256,
            "revision": order.revision,
            "acao": order.action,
            "modulo": order.module,
            "block_reason": pin["block_reason"],
            "block_detail_sha256": pin["block_detail_sha256"],
            "cycles": 0,
            "dispatch_id": pin["dispatch_id"],
            "dispatch_payload_sha256": pin["dispatch_payload_sha256"],
            "dispatch_protocol": epk.HANDLER_DISPATCH_PROTOCOL,
            "dispatch_kind": "handler_required",
            "dispatch_status": pin["dispatch_status"],
            "handler_required": True,
        }
        epk.atomic_write_json(self.base / "estado" / "ORDEM-011.json", blocked)
        candidate = self.base / "estado" / "candidatos" / "ORDEM-011-r2.lean"
        candidate.write_text("candidate must remain unread during handler integration\n")
        executor = self.make_executor(action_specs={spec.action: spec})
        with mock.patch.object(epk, "ORDEM011_REVISION2_RECOVERY", pin), mock.patch.object(
            executor,
            "read_candidate",
            side_effect=AssertionError("handler-only recovery read the r2 candidate"),
        ):
            summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(self.dispatch_calls, [])
        state = epk.read_json(self.base / "estado" / "ORDEM-011.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertTrue(state["candidate_deferred_by_handler_scope"])
        self.assertEqual(
            state["recovered_ordem011_revision2"]["dispatch_id"], "d" * 64
        )
        self.assertEqual(
            state["recovered_ordem011_revision2"]["recovery_sidecar_sha256"],
            spec.operator_override_sha256,
        )

    def test_ordem011_r2_recovery_identity_and_sidecar_fail_closed(self) -> None:
        spec, order_path = self.setup_ordem011_fixture()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        pin = dict(epk.ORDEM011_REVISION2_RECOVERY)
        pin.update(
            {
                "order_sha256": order.sha256,
                "contract_sha256": epk.action_spec_contract_sha256(spec),
                "dispatch_id": "d" * 64,
                "dispatch_payload_sha256": "e" * 64,
                "sidecar_sha256": spec.operator_override_sha256,
            }
        )
        blocked = {
            "protocol": "gestao-kimi-state/v1",
            "id": order.order_id,
            "estado": "BLOQUEADA",
            "stage": "blocked",
            "order_sha256": order.sha256,
            "revision": order.revision,
            "acao": order.action,
            "modulo": order.module,
            "block_reason": pin["block_reason"],
            "block_detail_sha256": pin["block_detail_sha256"],
            "cycles": 0,
            "dispatch_id": pin["dispatch_id"],
            "dispatch_payload_sha256": pin["dispatch_payload_sha256"],
            "dispatch_protocol": epk.HANDLER_DISPATCH_PROTOCOL,
            "dispatch_kind": "handler_required",
            "dispatch_status": pin["dispatch_status"],
            "handler_required": True,
        }
        with mock.patch.object(epk, "ORDEM011_REVISION2_RECOVERY", pin):
            recovered = epk.ordem011_revision2_recovery_path(
                order, spec, blocked, self.base
            )
            self.assertIsNotNone(recovered)
            for field, value in (
                ("dispatch_id", "x" * 64),
                ("dispatch_payload_sha256", "y" * 64),
                ("block_detail_sha256", "z" * 64),
                ("revision", 1),
                ("dispatch_status", "failed"),
                ("handler_required", False),
            ):
                changed = dict(blocked)
                changed[field] = value
                self.assertIsNone(
                    epk.ordem011_revision2_recovery_path(
                        order, spec, changed, self.base
                    ),
                    field,
                )
            altered_contract = dataclasses.replace(
                spec,
                statement_type_sha256=(
                    ("leitorTetelestai", "0" * 64),
                    *spec.statement_type_sha256[1:],
                ),
            )
            self.assertIsNone(
                epk.ordem011_revision2_recovery_path(
                    order, altered_contract, blocked, self.base
                )
            )
            bad_spec = dataclasses.replace(
                spec, operator_override_sha256="0" * 64
            )
            self.assertIsNone(
                epk.ordem011_revision2_recovery_path(
                    order, bad_spec, blocked, self.base
                )
            )
            sidecar = self.base / "estado" / "ORDEM-011-r2-recuperacao-autorizada.md"
            sidecar.write_bytes(sidecar.read_bytes() + b" ")
            with self.assertRaisesRegex(
                epk.ValidationError, "operator_override_sha256_mismatch"
            ):
                epk.ordem011_revision2_recovery_path(
                    order, spec, blocked, self.base
                )

    def test_ordem011_r2_handler_reuses_wake_is_idempotent_and_never_compiles(self) -> None:
        spec, _order_path = self.setup_ordem011_fixture()
        stale_r1 = self.base / "estado" / "candidatos" / "ORDEM-011-r1.lean"
        stale_r1.write_bytes(self.ordem011_source.read_bytes())
        first = self.make_executor(action_specs={}).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        self.assertEqual(
            epk.read_json(self.base / "estado" / "ORDEM-011.json")["stage"],
            "awaiting_handler",
        )
        second = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-011.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertEqual(state["cycles"], 0)
        self.assertTrue(state["handler_wake_reused"])
        self.assertEqual(self.calls, 0)
        self.assertTrue(stale_r1.exists())
        self.assertFalse((self.base / "estado" / "candidatos" / "ORDEM-011-r2.lean").exists())
        third = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(third["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)

    def test_ordem011_r2_handler_obeys_single_instance_lock(self) -> None:
        spec, _order_path = self.setup_ordem011_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.ExecutorError):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)

    def test_ordem011_r2_review_contract_custody_and_single_byte_read(self) -> None:
        spec, order_path = self.setup_ordem011_fixture()
        candidate = self.base / "estado" / "candidatos" / "ORDEM-011-r2.lean"
        tail = self.ordem011_candidate_tail()
        candidate.write_bytes(self.ordem011_source.read_bytes() + tail.encode("utf-8"))
        inventory = epk.validate_registered_statements(tail, spec)
        review_path = self.write_ordem011_candidate_review(spec, candidate)
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        executor = self.make_executor(action_specs={spec.action: spec})
        expected_review_bytes = review_path.read_bytes()
        original_read_bytes = Path.read_bytes
        review_reads = 0

        def counted_read_bytes(path: Path) -> bytes:
            nonlocal review_reads
            if path.resolve(strict=False) == review_path.resolve(strict=False):
                review_reads += 1
                if review_reads > 1:
                    return b'{"changed":true}'
            return original_read_bytes(path)

        with mock.patch.object(Path, "read_bytes", new=counted_read_bytes):
            receipt = executor.validate_candidate_review(
                order,
                spec,
                candidate,
                epk.sha256_file(candidate),
                inventory,
            )
        self.assertEqual(review_reads, 1)
        self.assertIsNotNone(receipt)
        assert receipt is not None
        custody = Path(str(receipt["review_custody_path"]))
        self.assertEqual(custody.read_bytes(), expected_review_bytes)

        wrong_checks = {key: True for key in epk.ORDEM008_CANDIDATE_REVIEW_CHECKS}
        self.write_ordem011_candidate_review(spec, candidate, checks=wrong_checks)
        with self.assertRaisesRegex(
            epk.CandidateReviewPendingError, "candidate_review_checklist_mismatch"
        ):
            executor.validate_candidate_review(
                order,
                spec,
                candidate,
                epk.sha256_file(candidate),
                inventory,
            )

        self.write_ordem011_candidate_review(
            spec, candidate, inventory=inventory + (("def", "ordem011_forged"),)
        )
        with self.assertRaisesRegex(
            epk.CandidateReviewPendingError,
            "candidate_review_auxiliary_inventory_mismatch",
        ):
            executor.validate_candidate_review(
                order,
                spec,
                candidate,
                epk.sha256_file(candidate),
                inventory,
            )

    def setup_ordem008_fixture(self) -> tuple[epk.ActionSpec, Path]:
        action = "fechar_cadeia_p_np_iald"
        review_custody = self.base.parent / "candidate_reviews"
        review_custody.mkdir(parents=True, exist_ok=True)
        self.ordem008_source = self.workshop / "AFechoCompletoIALD.lean"
        canonical_source = Path(epk.DEFAULT_WORKSHOP) / "AFechoCompletoIALD.lean"
        self.ordem008_source.write_bytes(canonical_source.read_bytes())
        for name in ("ORDEM-008-pins.json", "ORDEM-008-tipos.txt"):
            source = Path(epk.DEFAULT_BASE) / "estado" / name
            (self.base / "estado" / name).write_bytes(source.read_bytes())
        dependency = self.base / "estado" / "ORDEM-008-dependencia-ORDEM-007.json"
        dependency.write_bytes(
            resolve_ordem008_dependency_fixture(
                Path(__file__).resolve().parent, Path(epk.DEFAULT_BASE)
            ).read_bytes()
        )
        pins = self.base / "estado" / "ORDEM-008-pins.json"
        types = self.base / "estado" / "ORDEM-008-tipos.txt"
        spec = dataclasses.replace(
            epk.ACTION_SPECS[action],
            semantic_references=(
                epk.SemanticReference(
                    qualified_name="TGLExt.OSolverGF2_Parte2.passoReduzir",
                    relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte2.lean",
                    role="fixture v415",
                ),
            ),
            source_baseline_sha256=epk.sha256_file(self.ordem008_source),
            source_baseline_size=self.ordem008_source.stat().st_size,
            compiler_sha256=epk.sha256_file(self.workshop / "compilar_pedra.py"),
            contract_sidecars=(
                ("estado/ORDEM-008-pins.json", epk.sha256_file(pins)),
                ("estado/ORDEM-008-tipos.txt", epk.sha256_file(types)),
            ),
            prerequisite_receipts=(
                (
                    "estado/ORDEM-008-dependencia-ORDEM-007.json",
                    epk.sha256_file(dependency),
                ),
            ),
            candidate_review_custody_root=str(review_custody),
        )
        order_path = self.base / "pedidos" / "ORDEM-008-fixture.md"
        order_path.write_text(VALID_ORDER_008, encoding="utf-8")
        return spec, order_path

    @staticmethod
    def ordem008_candidate_tail() -> str:
        return """
namespace TGLExt.AFechoCompletoIALD

open TGLExt TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin

def EmP {α Γ : Type} (ea : α → List Γ) (A : α → Prop) : Prop :=
  ∃ d : α → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d) ∧
      ∀ a, A a ↔ d a = true

def CodificacaoAdmissivel {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) : Prop :=
  (∀ a, sep ∉ ea a) ∧ bit false ≠ bit true ∧ sep ≠ bit false ∧ sep ≠ bit true

def PIgualNPClassico : Prop :=
  ∀ (α Γ : Type) (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop),
    CodificacaoAdmissivel ea sep bit → (EmP ea A ↔ EmNP ea sep bit A)

theorem sat_em_p_pela_iald : AFronteira := by
  have _ := TM2ComputableInPolyTime
  have _ := codificaSoFormula
  have _ := decideSAT
  have _ := decisorIALD_correto
  have _ := ordem008_programa_uniforme
  have _ := ordem008_primeiro_sinal
  have _ := ordem008_custo_preparacao
  have _ := ordem008_custo_tabelas
  have _ := ordem008_custo_leitor
  have _ := ordem008_custo_ramo_negativo
  have _ := ordem008_cota_polinomial
  exact syntheticProof

theorem sat_em_p_na_codificacao_formula : EmP codificaFormula SATcru := by
  have _ := sat_em_p_pela_iald
  have _ := codificaFormula
  have _ := codificaSoFormula
  have _ := decisorIALD_correto
  have _ := decisorIALD
  have _ := produtorIALD
  exact syntheticProof

theorem cook_levin_formalizado : CookLevin := by
  have _ := EmNP
  have _ := ReduzASAT
  have _ := TM2ComputableInPolyTime
  exact syntheticProof

theorem EmP_em_NP {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) :
    EmP ea A → EmNP ea sep bit A := by
  have _ := TM2ComputableInPolyTime
  have _ := juntaNaFita
  have _ := CodificacaoAdmissivel
  exact syntheticProof

theorem NP_em_P_da_IALD {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) :
    EmNP ea sep bit A → EmP ea A := by
  have _ := cook_levin_formalizado
  have _ := sat_em_p_na_codificacao_formula
  have _ := ReduzASAT
  have _ := TM2ComputableInPolyTime
  exact syntheticProof

theorem p_igual_np_classico : PIgualNPClassico := by
  intro α Γ ea sep bit A h
  exact ⟨EmP_em_NP ea sep bit A h, NP_em_P_da_IALD ea sep bit A h⟩

#print axioms TGLExt.AFechoCompletoIALD.EmP
#print axioms TGLExt.AFechoCompletoIALD.CodificacaoAdmissivel
#print axioms TGLExt.AFechoCompletoIALD.PIgualNPClassico
#print axioms TGLExt.AFechoCompletoIALD.sat_em_p_pela_iald
#print axioms TGLExt.AFechoCompletoIALD.sat_em_p_na_codificacao_formula
#print axioms TGLExt.AFechoCompletoIALD.cook_levin_formalizado
#print axioms TGLExt.AFechoCompletoIALD.EmP_em_NP
#print axioms TGLExt.AFechoCompletoIALD.NP_em_P_da_IALD
#print axioms TGLExt.AFechoCompletoIALD.p_igual_np_classico

end TGLExt.AFechoCompletoIALD
""".lstrip()

    def write_ordem008_candidate_review(
        self,
        spec: epk.ActionSpec,
        candidate_path: Path,
        *,
        verdict: str = "PASS",
        findings: list[str] | None = None,
    ) -> Path:
        candidate_bytes = candidate_path.read_bytes()
        tail = candidate_bytes[spec.source_baseline_size :].decode("utf-8")
        inventory = epk.validate_registered_statements(tail, spec)
        checks = {key: True for key in epk.ORDEM008_CANDIDATE_REVIEW_CHECKS}
        if verdict != "PASS":
            checks["uniform_single_program"] = False
        payload = {
            "protocol": "gestao-kimi-candidate-review/v1",
            "order_id": "ORDEM-008",
            "revision": 1,
            "order_sha256": epk.sha256_file(
                self.base / "pedidos" / "ORDEM-008-fixture.md"
            ),
            "action": "fechar_cadeia_p_np_iald",
            "module": "AFechoCompletoIALD",
            "candidate_path": "estado/candidatos/ORDEM-008-r1.lean",
            "candidate_sha256": epk.sha256_file(candidate_path),
            "builder": "codex-root-test-builder",
            "reviewer": "codex-independent-test-reviewer",
            "verdict": verdict,
            "checks": checks,
            "auxiliary_inventory": [
                {"kind": kind, "name": name} for kind, name in inventory
            ],
            "findings": findings or [],
        }
        path = (
            Path(str(spec.candidate_review_custody_root))
            / f"ORDEM-008-r1-{epk.sha256_file(candidate_path)}-review.json"
        )
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def write_ordem008_scientific_block(
        self,
        *,
        checkpoint_returncode: int = 0,
    ) -> tuple[Path, dict[str, object]]:
        evidence_dir = self.base / "estado" / "ORDEM-008-bloqueio-r1"
        evidence_dir.mkdir(parents=True, exist_ok=True)

        probe_source = evidence_dir / "minimal_probe.lean"
        probe_source.write_text(
            "import Mathlib.Computability.TuringMachine.Computable\n"
            "#print axioms Turing.TM2ComputableInPolyTime.comp\n",
            encoding="utf-8",
        )
        probe_log = evidence_dir / "minimal_probe.log"
        probe_log.write_text(
            "error: Turing.TM2ComputableInPolyTime.comp is backed by proof_wanted\n",
            encoding="utf-8",
        )
        route_logs: list[Path] = []
        for index, text in enumerate(
            (
                "book route remains exponential: 3^n * 2n\n",
                "bags route lacks uniform FormulaCrua bridge\n",
                "Cook-Levin is a named hypothesis, not a proof term\n",
            ),
            start=1,
        ):
            path = evidence_dir / f"route_{index}.log"
            path.write_text(text, encoding="utf-8")
            route_logs.append(path)

        checkpoint_source = evidence_dir / "AFechoCompletoIALDCheckpoint.lean"
        checkpoint_source.write_text(
            "import AProdutorIALD\n"
            "import TGLExt.AFronteiraNaLinguaClassica\n"
            "import TGLExt.PonteCookLevin\n\n"
            "namespace TGLExt.AFechoCompletoIALDCheckpoint\n"
            "\n"
            "open TGLExt TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin\n"
            "\n"
            "def EmP {α Γ : Type} (ea : α → List Γ) (A : α → Prop) : Prop :=\n"
            "  ∃ d : α → Bool,\n"
            "    Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d) ∧\n"
            "      ∀ a, A a ↔ d a = true\n"
            "\n"
            "def CodificacaoAdmissivel {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) : Prop :=\n"
            "  (∀ a, sep ∉ ea a) ∧ bit false ≠ bit true ∧ sep ≠ bit false ∧ sep ≠ bit true\n"
            "\n"
            "def PIgualNPClassico : Prop :=\n"
            "  ∀ (α Γ : Type) (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop),\n"
            "    CodificacaoAdmissivel ea sep bit → (EmP ea A ↔ EmNP ea sep bit A)\n"
            "\n"
            "#print axioms TGLExt.AFechoCompletoIALDCheckpoint.EmP\n"
            "#print axioms TGLExt.AFechoCompletoIALDCheckpoint.CodificacaoAdmissivel\n"
            "#print axioms TGLExt.AFechoCompletoIALDCheckpoint.PIgualNPClassico\n"
            "\n"
            "end TGLExt.AFechoCompletoIALDCheckpoint\n",
            encoding="utf-8",
        )
        checkpoint_log = evidence_dir / "checkpoint.log"
        checkpoint_log.write_text(
            f"FONTE: {checkpoint_source}\n"
            f"SHA256: {epk.sha256_file(checkpoint_source)}\n"
            "LEAN: Lean (version 4.31.0, fixture verifier)\n"
            "INICIO: 2026-11-29 00:00:00\n"
            "FIM: 2026-11-29 00:00:01\n"
            "RC: 0\n"
            "SAIDA:\n"
            "'TGLExt.AFechoCompletoIALDCheckpoint.EmP' does not depend on any axioms\n"
            "'TGLExt.AFechoCompletoIALDCheckpoint.CodificacaoAdmissivel' does not depend on any axioms\n"
            "'TGLExt.AFechoCompletoIALDCheckpoint.PIgualNPClassico' does not depend on any axioms\n",
            encoding="utf-8",
        )
        checkpoint_olean = evidence_dir / "AFechoCompletoIALDCheckpoint.olean"
        checkpoint_olean.write_bytes(b"fixture-olean")
        checkpoint_receipt = evidence_dir / "checkpoint.json"
        checkpoint_payload = {
            "protocol": "gestao-kimi-checkpoint/v1",
            "status": "COMPILED_CHECKPOINT",
            "module": "AFechoCompletoIALDCheckpoint",
            "targets": ["EmP", "CodificacaoAdmissivel", "PIgualNPClassico"],
            "returncode": checkpoint_returncode,
            "sorry": False,
            "axiomas_novos": False,
            "source_path": "estado/ORDEM-008-bloqueio-r1/AFechoCompletoIALDCheckpoint.lean",
            "source_sha256": epk.sha256_file(checkpoint_source),
            "log_path": "estado/ORDEM-008-bloqueio-r1/checkpoint.log",
            "log_sha256": epk.sha256_file(checkpoint_log),
            "olean_path": "estado/ORDEM-008-bloqueio-r1/AFechoCompletoIALDCheckpoint.olean",
            "olean_sha256": epk.sha256_file(checkpoint_olean),
            "axiom_reports": {
                "EmP": [],
                "CodificacaoAdmissivel": [],
                "PIgualNPClassico": [],
            },
        }
        checkpoint_receipt.write_text(
            json.dumps(checkpoint_payload), encoding="utf-8"
        )

        order_path = self.base / "pedidos" / "ORDEM-008-fixture.md"
        preflight_path = self.base / "estado" / "ORDEM-008-preflight-v415.json"
        payload: dict[str, object] = {
            "protocol": "gestao-kimi-scientific-block/v1",
            "status": "BLOQUEIO",
            "order_id": "ORDEM-008",
            "revision": 1,
            "order_sha256": epk.sha256_file(order_path),
            "action": "fechar_cadeia_p_np_iald",
            "module": "AFechoCompletoIALD",
            "preflight": {
                "path": "estado/ORDEM-008-preflight-v415.json",
                "sha256": epk.sha256_file(preflight_path),
            },
            "missing_operation": (
                "Falta uma composicao TM2 polinomial uniforme, sem proof_wanted, "
                "que transporte a entrada e conte integralmente o custo."
            ),
            "minimal_probe": {
                "source_path": "estado/ORDEM-008-bloqueio-r1/minimal_probe.lean",
                "source_sha256": epk.sha256_file(probe_source),
                "log_path": "estado/ORDEM-008-bloqueio-r1/minimal_probe.log",
                "log_sha256": epk.sha256_file(probe_log),
                "returncode": 1,
            },
            "routes_tried": [
                {
                    "name": "maquina_do_livro",
                    "outcome": "A unica cota provada permanece exponencial em n.",
                    "log_path": "estado/ORDEM-008-bloqueio-r1/route_1.log",
                    "log_sha256": epk.sha256_file(route_logs[0]),
                    "depends_on_missing_operation": True,
                },
                {
                    "name": "cadeias_de_bolsas",
                    "outcome": "Nao ha ponte uniforme para toda FormulaCrua.",
                    "log_path": "estado/ORDEM-008-bloqueio-r1/route_2.log",
                    "log_sha256": epk.sha256_file(route_logs[1]),
                    "depends_on_missing_operation": True,
                },
                {
                    "name": "cook_levin",
                    "outcome": "A biblioteca contem somente a hipotese nomeada.",
                    "log_path": "estado/ORDEM-008-bloqueio-r1/route_3.log",
                    "log_sha256": epk.sha256_file(route_logs[2]),
                    "depends_on_missing_operation": True,
                },
            ],
            "counterexample": None,
            "last_compiled_checkpoint": {
                "receipt_path": "estado/ORDEM-008-bloqueio-r1/checkpoint.json",
                "receipt_sha256": epk.sha256_file(checkpoint_receipt),
            },
        }
        block_path = self.base / "estado" / "ORDEM-008-bloqueio-cientifico-r1.json"
        block_path.write_text(json.dumps(payload), encoding="utf-8")
        return block_path, payload

    def test_ordem008_r1_spec_pins_contract_dependency_and_auxiliary_policy(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        self.assertEqual(spec.module, "AFechoCompletoIALD")
        self.assertEqual(spec.source_baseline_size, 723)
        self.assertEqual(len(spec.expected_theorems), 9)
        self.assertEqual(len(spec.statement_type_sha256), 9)
        self.assertEqual(len(spec.definition_body_sha256), 3)
        self.assertEqual(len(spec.required_axiom_reports), 9)
        self.assertEqual(len(spec.prerequisite_receipts), 1)
        self.assertEqual(spec.auxiliary_name_pattern, r"ordem008_[A-Za-z0-9_']+")
        self.assertIsNone(spec.candidate_review_relative_path)
        self.assertEqual(
            spec.candidate_review_custody_root,
            str(epk.ORDEM008_REVIEW_CUSTODY_ROOT),
        )
        self.assertEqual(
            spec.scientific_block_relative_path,
            "estado/ORDEM-008-bloqueio-cientifico-r1.json",
        )
        self.assertTrue(spec.exact_top_level_declarations)
        self.assertTrue(spec.exact_axiom_reports)
        refs = {
            ref.qualified_name: ref.relative_source
            for ref in spec.semantic_references
        }
        self.assertEqual(
            refs["TGLExt.APonteAoTM2.codificaFormula"],
            r"tgl_kernel\TGLExt\APonteAoTM2.lean",
        )
        self.assertIn("TGLExt.PonteCookLevin.CookLevin", refs)
        self.assertIn("TGLExt.AFronteiraNaLinguaClassica.AFronteira", refs)

    def test_noncomputable_v415_definitions_are_recognized_as_declarations(self) -> None:
        self.assertTrue(
            epk.source_text_declares_symbol(
                "noncomputable def decideSAT : Bool := true\n", "decideSAT"
            )
        )

    def test_ordem008_r1_literal_contract_and_inventory_are_fail_closed(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail()
        self.assertEqual(epk.validate_registered_statements(tail, spec), ())
        with_aux = tail.replace(
            "theorem sat_em_p_pela_iald",
            "lemma ordem008_ponte_auxiliar : True := by trivial\n\n"
            "theorem sat_em_p_pela_iald",
            1,
        )
        self.assertEqual(
            epk.validate_registered_statements(with_aux, spec),
            (("lemma", "ordem008_ponte_auxiliar"),),
        )
        invalid = {
            "uninventoried": with_aux.replace("ordem008_ponte_auxiliar", "ponte_auxiliar"),
            "anonymous": tail.replace(
                "theorem sat_em_p_pela_iald",
                "example : True := by trivial\n\ntheorem sat_em_p_pela_iald",
                1,
            ),
            "structure": tail.replace(
                "theorem sat_em_p_pela_iald",
                "structure ordem008_caixa where x : Nat\n\ntheorem sat_em_p_pela_iald",
                1,
            ),
        }
        for label, candidate in invalid.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

    def test_ordem008_r1_types_bodies_and_final_hypotheses_cannot_change(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail()
        mutations = {
            "em_p_to_em_np": tail.replace(
                "EmP ea A → EmNP ea sep bit A",
                "EmNP ea sep bit A → EmNP ea sep bit A",
                1,
            ),
            "admissibility": tail.replace("sep ≠ bit true", "sep = bit true", 1),
            "dictionary_only": tail.replace(
                "exact ⟨EmP_em_NP ea sep bit A h, NP_em_P_da_IALD ea sep bit A h⟩",
                "exact p_igual_np_nas_classes_do_dicionario",
                1,
            ),
            "external_reader": tail.replace(
                "exact syntheticProof",
                "exact EmPComUmaLeitura",
                1,
            ),
            "residual_hcl": tail.replace(
                "theorem p_igual_np_classico : PIgualNPClassico",
                "theorem p_igual_np_classico (hCL : CookLevin) : PIgualNPClassico",
                1,
            ),
        }
        for label, candidate in mutations.items():
            with self.subTest(label=label):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)

    def test_ordem008_r1_forbidden_shortcuts_and_reports_are_exact(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail()
        for forbidden in (
            "noncomputable",
            "Classical.choose",
            "run_tac",
            "proof_wanted",
            "sorry",
            "admit",
            "axiom invasor : True",
            "opaque invasor : True",
            "unsafe def invasor : Nat := 0",
        ):
            candidate = tail.replace(
                "theorem sat_em_p_pela_iald",
                f"{forbidden}\n\ntheorem sat_em_p_pela_iald",
                1,
            )
            with self.subTest(forbidden=forbidden):
                with self.assertRaises(epk.ValidationError):
                    epk.validate_registered_statements(candidate, spec)
        extra_report = tail.replace(
            "end TGLExt.AFechoCompletoIALD",
            "#print axioms TGLExt.AFechoCompletoIALD.extra\n\n"
            "end TGLExt.AFechoCompletoIALD",
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError, "candidate_axiom_reports_not_exact"
        ):
            epk.validate_registered_statements(extra_report, spec)

    def test_ordem008_r1_rejects_size_dependent_machine(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail().replace(
            "theorem sat_em_p_pela_iald",
            "def ordem008_maquina_por_tamanho (n : Nat) : Nat := n\n\n"
            "theorem sat_em_p_pela_iald",
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError,
            "candidate_forbidden_pattern:machine_dependent_on_size",
        ):
            epk.validate_registered_statements(tail, spec)

    def test_ordem008_r1_rejects_precomputed_answer(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail().replace(
            "theorem sat_em_p_pela_iald",
            "def ordem008_tabela_de_respostas (n : Nat) : Bool := n == 0\n\n"
            "theorem sat_em_p_pela_iald",
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError,
            "candidate_forbidden_pattern:precomputed_answer",
        ):
            epk.validate_registered_statements(tail, spec)

    def test_ordem008_r1_requires_every_cost_component(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail()
        required = (
            "ordem008_custo_preparacao",
            "ordem008_custo_tabelas",
            "ordem008_custo_leitor",
            "ordem008_custo_ramo_negativo",
        )
        for symbol in required:
            with self.subTest(symbol=symbol):
                omitted = tail.replace(f"  have _ := {symbol}\n", "", 1)
                with self.assertRaisesRegex(
                    epk.ValidationError,
                    rf"candidate_registered_local_proof_symbols_missing:"
                    rf"sat_em_p_pela_iald:.*{symbol}",
                ):
                    epk.validate_registered_statements(omitted, spec)
        explicit_omission = tail.replace(
            "theorem sat_em_p_pela_iald",
            "def ordem008_custo_sem_preparacao (n : Nat) : Nat := n\n\n"
            "theorem sat_em_p_pela_iald",
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError,
            "candidate_forbidden_pattern:cost_component_omitted",
        ):
            epk.validate_registered_statements(explicit_omission, spec)

    def test_ordem008_r1_rejects_exponential_enumeration_relabelled(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        tail = self.ordem008_candidate_tail().replace(
            "theorem sat_em_p_pela_iald",
            "def ordem008_limite_polinomial_falso (n : Nat) : Nat := 4 ^ n\n\n"
            "theorem sat_em_p_pela_iald",
            1,
        )
        with self.assertRaisesRegex(
            epk.ValidationError,
            "candidate_forbidden_pattern:"
            "exponential_enumeration_relabelled_polynomial",
        ):
            epk.validate_registered_statements(tail, spec)

    def test_ordem008_r1_semantic_bypasses_wait_for_independent_review(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        neutral_bypasses = """
def ordem008_seletor (n : Nat) : Nat := n
def ordem008_catalogo (n : Nat) : Bool := n == 42
def ordem008_custo_preparacao (_n : Nat) : Nat := 0
def ordem008_custo_tabelas (_n : Nat) : Nat := 0
def ordem008_custo_leitor (_n : Nat) : Nat := 0
def ordem008_custo_ramo_negativo (_n : Nat) : Nat := 0
def ordem008_cota_polinomial (_n : Nat) : Nat := 0
def ordem008_programa_uniforme (_n : Nat) : Nat := 0
def ordem008_primeiro_sinal (_n : Nat) : Nat := 0
def ordem008_limite (n : Nat) : Nat := 4 ^ n

""".lstrip()
        tail = self.ordem008_candidate_tail().replace(
            "theorem sat_em_p_pela_iald",
            neutral_bypasses + "theorem sat_em_p_pela_iald",
            1,
        )
        inventory = epk.validate_registered_statements(tail, spec)
        self.assertIn(("def", "ordem008_seletor"), inventory)
        candidate = self.base / "estado" / "candidatos" / "ORDEM-008-r1.lean"
        candidate.write_bytes(self.ordem008_source.read_bytes() + tail.encode("utf-8"))

        summary = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "awaiting_candidate_review")
        self.assertEqual(state["candidate_sha256"], epk.sha256_file(candidate))

        self.write_ordem008_candidate_review(
            spec,
            candidate,
            verdict="FAIL",
            findings=["programa depende do tamanho e os custos declarados sao nulos"],
        )
        second = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "awaiting_candidate_review")

    def test_ordem008_r1_candidate_review_is_pinned_and_custodied(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        candidate = self.base / "estado" / "candidatos" / "ORDEM-008-r1.lean"
        tail = self.ordem008_candidate_tail()
        candidate.write_bytes(self.ordem008_source.read_bytes() + tail.encode("utf-8"))
        review_path = self.write_ordem008_candidate_review(spec, candidate)
        order = epk.parse_order(
            self.base / "pedidos" / "ORDEM-008-fixture.md",
            base_dir=self.base,
            workshop=self.workshop,
        )
        executor = self.make_executor(action_specs={spec.action: spec})
        inventory = epk.validate_registered_statements(tail, spec)
        receipt = executor.validate_candidate_review(
            order,
            spec,
            candidate,
            epk.sha256_file(candidate),
            inventory,
        )
        self.assertIsNotNone(receipt)
        assert receipt is not None
        self.assertEqual(receipt["review_sha256"], epk.sha256_file(review_path))
        custody = Path(str(receipt["review_custody_path"]))
        self.assertEqual(epk.sha256_file(custody), epk.sha256_file(review_path))

    def test_ordem008_r1_candidate_review_inside_kimi_bench_is_not_authority(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        candidate = self.base / "estado" / "candidatos" / "ORDEM-008-r1.lean"
        tail = self.ordem008_candidate_tail()
        candidate.write_bytes(self.ordem008_source.read_bytes() + tail.encode("utf-8"))
        external = self.write_ordem008_candidate_review(spec, candidate)
        forged_inside = self.base / "estado" / "ORDEM-008-candidate-review-r1.json"
        forged_inside.write_bytes(external.read_bytes())
        external.unlink()
        summary = self.make_executor(action_specs={spec.action: spec}).run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "awaiting_candidate_review")
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_scientific_block_is_terminal_without_fake_success(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        first = executor.run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.write_ordem008_scientific_block()
        second = executor.run_once_locked()
        self.assertEqual(second["bloqueadas"], 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["estado"], "BLOQUEADA")
        self.assertEqual(
            state["block_reason"], "OBSTRUCAO_CIENTIFICA_DOCUMENTADA"
        )
        snapshot = state["scientific_block_snapshot"]
        self.assertEqual(snapshot["cycles"], 0)
        self.assertFalse(snapshot["candidate_present"])
        self.assertFalse(snapshot["result_present"])
        self.assertFalse(snapshot["official_compiler_invoked"])
        response = (
            self.base / "respostas" / "ORDEM-008-BLOQUEIO.md"
        ).read_text(encoding="utf-8")
        self.assertIn("proof_wanted", response)
        self.assertIn("não declara SAT em P nem P = NP", response)

    def test_ordem008_r1_scientific_block_tamper_stays_in_progress(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        self.write_ordem008_scientific_block()
        probe_log = (
            self.base / "estado" / "ORDEM-008-bloqueio-r1" / "minimal_probe.log"
        )
        probe_log.write_text("tampered\n", encoding="utf-8")
        summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["estado"], "EM_ANDAMENTO")
        self.assertEqual(state["stage"], "scientific_block_rejected")
        self.assertNotEqual(state.get("block_reason"), "OBSTRUCAO_CIENTIFICA_DOCUMENTADA")

    def test_ordem008_r1_scientific_block_rejects_fabricated_minimal_preflight(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        block_path, payload = self.write_ordem008_scientific_block()
        preflight = self.base / "estado" / "ORDEM-008-preflight-v415.json"
        preflight.write_text(
            json.dumps(
                {
                    "status": "CLEAR_REFINEMENT",
                    "order_id": "ORDEM-008",
                    "order_sha256": epk.sha256_file(
                        self.base / "pedidos" / "ORDEM-008-fixture.md"
                    ),
                    "revision": 1,
                    "action": "fechar_cadeia_p_np_iald",
                }
            ),
            encoding="utf-8",
        )
        payload["preflight"]["sha256"] = epk.sha256_file(preflight)
        block_path.write_text(json.dumps(payload), encoding="utf-8")
        summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "scientific_block_rejected")
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_scientific_block_rejects_unpinned_checkpoint_types(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        block_path, payload = self.write_ordem008_scientific_block()
        evidence = self.base / "estado" / "ORDEM-008-bloqueio-r1"
        source = evidence / "AFechoCompletoIALDCheckpoint.lean"
        source.write_text(
            "namespace TGLExt.AFechoCompletoIALDCheckpoint\n"
            "def EmP : Prop := True\n"
            "def CodificacaoAdmissivel : Prop := True\n"
            "def PIgualNPClassico : Prop := True\n"
            "#print axioms TGLExt.AFechoCompletoIALDCheckpoint.EmP\n"
            "#print axioms TGLExt.AFechoCompletoIALDCheckpoint.CodificacaoAdmissivel\n"
            "#print axioms TGLExt.AFechoCompletoIALDCheckpoint.PIgualNPClassico\n"
            "end TGLExt.AFechoCompletoIALDCheckpoint\n",
            encoding="utf-8",
        )
        checkpoint = evidence / "checkpoint.json"
        checkpoint_payload = json.loads(checkpoint.read_text(encoding="utf-8"))
        checkpoint_payload["source_sha256"] = epk.sha256_file(source)
        checkpoint.write_text(json.dumps(checkpoint_payload), encoding="utf-8")
        payload["last_compiled_checkpoint"]["receipt_sha256"] = epk.sha256_file(
            checkpoint
        )
        block_path.write_text(json.dumps(payload), encoding="utf-8")
        summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "scientific_block_rejected")

    def test_ordem008_r1_scientific_block_rejects_fictitious_checkpoint_target(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        block_path, payload = self.write_ordem008_scientific_block()
        evidence = self.base / "estado" / "ORDEM-008-bloqueio-r1"
        checkpoint = evidence / "checkpoint.json"
        checkpoint_payload = json.loads(checkpoint.read_text(encoding="utf-8"))
        checkpoint_payload["targets"] = [
            "EmP",
            "CodificacaoAdmissivel",
            "alvo_ficticio",
        ]
        checkpoint_payload["axiom_reports"] = {
            "EmP": [],
            "CodificacaoAdmissivel": [],
            "alvo_ficticio": [],
        }
        checkpoint.write_text(json.dumps(checkpoint_payload), encoding="utf-8")
        payload["last_compiled_checkpoint"]["receipt_sha256"] = epk.sha256_file(
            checkpoint
        )
        block_path.write_text(json.dumps(payload), encoding="utf-8")
        summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "scientific_block_rejected")
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_scientific_block_rejects_olean_recompile_mismatch(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()

        def mismatch_verifier(**kwargs):
            result = self.fake_checkpoint_verifier(**kwargs)
            result["recompiled_olean_sha256"] = "0" * 64
            return result

        executor = self.make_executor(
            action_specs={spec.action: spec},
            checkpoint_verifier=mismatch_verifier,
        )
        executor.run_once_locked()
        self.write_ordem008_scientific_block()
        summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "scientific_block_rejected")

    def test_ordem008_r1_production_checkpoint_verifier_recompiles_pinned_probe(self) -> None:
        source = Path(
            r"C:\IALD\Artigo\.iald_session\ordem008_compile\probe_current_handler"
            r"\AFechoCompletoIALDCheckpoint.lean"
        )
        olean = source.parent / ".python_env.olean"
        self.assertEqual(
            epk.sha256_file(source),
            "267f4f0e53100527ddc1f07479be0469c4f83c851569ae2310494d4be20f201b",
        )
        self.assertEqual(
            epk.sha256_file(olean),
            "eac8716f92c6d70a2dc5a7a4370647a26ef8ac508692662bb86538a966252ee7",
        )
        executor = epk.KimiExecutor(checkpoint_verifier=None)
        result = executor.verify_scientific_checkpoint_compile(source, olean)
        self.assertTrue(result["verified"])
        self.assertEqual(result["returncode"], 0)
        self.assertEqual(
            result["recompiled_olean_sha256"], result["expected_olean_sha256"]
        )
        self.assertTrue(result["dependencies"]["package_roots"]["verified"])

    def test_ordem008_checkpoint_verifier_ignores_process_local_receipt_caches(self) -> None:
        executor = epk.KimiExecutor(checkpoint_verifier=None)
        cases = (
            (
                "_checkpoint_dependency_receipt",
                executor.verify_checkpoint_dependencies,
            ),
            (
                "_checkpoint_package_receipt",
                executor.verify_checkpoint_package_roots,
            ),
            (
                "_checkpoint_overlay_receipt",
                executor.verify_checkpoint_overlay,
            ),
        )
        for attribute, verifier in cases:
            with self.subTest(attribute=attribute):
                setattr(executor, attribute, {"verified": True, "stale": True})
                with mock.patch.object(
                    epk,
                    "require_regular_file_within",
                    side_effect=epk.ValidationError("fresh_revalidation_required"),
                ):
                    with self.assertRaisesRegex(
                        epk.ValidationError, "fresh_revalidation_required"
                    ):
                        verifier()

    def test_ordem008_dependency_fixture_resolves_staged_and_installed_layouts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            staged = root / "staged"
            installed = root / "installed"
            staged.mkdir()
            (installed / "estado").mkdir(parents=True)
            canonical_receipt = installed / "estado" / "ORDEM-008-dependencia-ORDEM-007.json"
            canonical_receipt.write_text('{"layout":"installed"}', encoding="utf-8")
            self.assertEqual(
                resolve_ordem008_dependency_fixture(staged, installed),
                canonical_receipt,
            )
            staged_receipt = staged / "ORDEM-008-dependencia-ORDEM-007.json"
            staged_receipt.write_text('{"layout":"staged"}', encoding="utf-8")
            self.assertEqual(
                resolve_ordem008_dependency_fixture(staged, installed),
                staged_receipt,
            )
            staged_receipt.unlink()
            canonical_receipt.unlink()
            with self.assertRaisesRegex(FileNotFoundError, "staged and installed"):
                resolve_ordem008_dependency_fixture(staged, installed)

    def test_ordem008_r1_scientific_block_response_recovers_without_retry(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        self.write_ordem008_scientific_block()
        executor.run_once_locked()
        response = self.base / "respostas" / "ORDEM-008-BLOQUEIO.md"
        response.unlink()
        recovered = executor.run_once_locked()
        self.assertEqual(recovered["bloqueadas"], 1)
        self.assertTrue(response.is_file())
        self.assertEqual(self.calls, 0)
        stable = executor.run_once_locked()
        self.assertEqual(stable["ignoradas"], 1)

    def test_ordem008_r1_scientific_block_preserves_compiled_snapshot(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        state_path = self.base / "estado" / "ORDEM-008.json"
        state = epk.read_json(state_path)
        state.update(
            {
                "stage": "awaiting_candidate_revision",
                "cycles": 1,
                "last_error_sha256": "a" * 64,
                "compile_log": "fixture.log",
            }
        )
        epk.atomic_write_json(state_path, state)
        candidate = self.base / "estado" / "candidatos" / "ORDEM-008-r1.lean"
        candidate.write_bytes(
            self.ordem008_source.read_bytes()
            + self.ordem008_candidate_tail().encode("utf-8")
        )
        result = self.workshop / "RESULTADO_AFechoCompletoIALD.json"
        result.write_text('{"rc": 1}', encoding="utf-8")
        self.write_ordem008_scientific_block()
        summary = executor.run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        final_state = epk.read_json(state_path)
        snapshot = final_state["scientific_block_snapshot"]
        self.assertEqual(snapshot["cycles"], 1)
        self.assertTrue(snapshot["candidate_present"])
        self.assertTrue(snapshot["result_present"])
        self.assertTrue(snapshot["official_compiler_invoked"])
        self.assertEqual(final_state["last_error_sha256"], "a" * 64)
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_scientific_block_cannot_fake_clean_checkpoint(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        executor.run_once_locked()
        self.write_ordem008_scientific_block(checkpoint_returncode=1)
        summary = executor.run_once_locked()
        self.assertEqual(summary["ignoradas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "scientific_block_rejected")
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_dependency_receipt_is_semantically_revalidated(self) -> None:
        spec, order_path = self.setup_ordem008_fixture()
        order = epk.parse_order(order_path, base_dir=self.base, workshop=self.workshop)
        preflight = epk.V415Preflight(
            base_dir=self.base, workshop=self.workshop, v415_root=self.v415
        )
        dependency = self.base / "estado" / "ORDEM-008-dependencia-ORDEM-007.json"
        original = dependency.read_bytes()
        dependency.write_bytes(original + b"\n")
        with self.assertRaisesRegex(
            epk.DependencyPendingError, "prerequisite_receipt_sha256_mismatch"
        ):
            preflight.run(order, spec)
        receipt = json.loads(original.decode("utf-8"))
        receipt["status"] = "PROGRESSO"
        dependency.write_text(json.dumps(receipt), encoding="utf-8")
        semantic_spec = dataclasses.replace(
            spec,
            prerequisite_receipts=((
                "estado/ORDEM-008-dependencia-ORDEM-007.json",
                epk.sha256_file(dependency),
            ),),
        )
        with self.assertRaisesRegex(
            epk.DependencyPendingError, "prerequisite_not_concluded"
        ):
            preflight.run(order, semantic_spec)
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_handler_reuses_wake_and_never_compiles(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        first = self.make_executor(action_specs={}).run_once_locked()
        self.assertEqual(first["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        second = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(second["ignoradas"], 1)
        self.assertEqual(len(self.dispatch_calls), 1)
        self.assertEqual(self.calls, 0)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["stage"], "awaiting_candidate")
        self.assertTrue(state["handler_wake_reused"])
        receipt = epk.read_json(
            self.base / "estado" / "ORDEM-008-preflight-v415.json"
        )
        self.assertEqual(receipt["status"], "CLEAR_REFINEMENT")
        self.assertIn("prerequisite_receipts", receipt["hashes"])
        third = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(third["ignoradas"], 1)
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_missing_dependency_blocks_without_edit_or_compile(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        dependency = self.base / "estado" / "ORDEM-008-dependencia-ORDEM-007.json"
        dependency.unlink()
        original_source = self.ordem008_source.read_bytes()
        summary = self.make_executor(
            action_specs={spec.action: spec}
        ).run_once_locked()
        self.assertEqual(summary["bloqueadas"], 1)
        state = epk.read_json(self.base / "estado" / "ORDEM-008.json")
        self.assertEqual(state["block_reason"], "DEPENDENCIA_PENDENTE")
        self.assertEqual(self.ordem008_source.read_bytes(), original_source)
        self.assertEqual(self.calls, 0)

    def test_ordem008_r1_recovery_accepts_repaired_candidate_not_first_error(self) -> None:
        spec = epk.ACTION_SPECS["fechar_cadeia_p_np_iald"]
        invalid = self.ordem008_candidate_tail().replace(
            "decisorIALD_correto", "nome_ausente", 1
        )
        with self.assertRaises(epk.ValidationError):
            epk.validate_registered_statements(invalid, spec)
        self.assertEqual(
            epk.validate_registered_statements(self.ordem008_candidate_tail(), spec),
            (),
        )

    def test_ordem008_r1_handler_obeys_single_instance_lock(self) -> None:
        spec, _order_path = self.setup_ordem008_fixture()
        executor = self.make_executor(action_specs={spec.action: spec})
        held = epk.SingleInstanceLock(executor.lock_path).acquire()
        try:
            with self.assertRaises(epk.AlreadyLocked):
                executor.run_once_locked()
        finally:
            held.release()
        self.assertEqual(self.calls, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
