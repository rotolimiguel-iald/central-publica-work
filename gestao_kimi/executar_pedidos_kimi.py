#!/usr/bin/env python3
"""Deterministic, fail-closed executor for Kimi work orders.

The order body is data.  It never becomes a shell command or executable code.
Every supported action is registered locally and has a fixed compiler route.
"""

from __future__ import annotations

import argparse
import ctypes
from ctypes import wintypes
import dataclasses
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from typing import Callable, Iterable, Mapping, Sequence


RULE_MARKER = "REGRA_V415_ANTES_DE_EXECUTAR"
STATE_VALUES = {"NOVA", "EM_ANDAMENTO", "CONCLUIDA", "BLOQUEADA"}
TERMINAL_VALUES = {"CONCLUIDA", "BLOQUEADA"}
ALLOWED_FRONTMATTER = {"id", "estado", "acao", "modulo", "titulo", "revisao"}
REQUIRED_FRONTMATTER = {"id", "estado", "acao", "modulo", "titulo"}
MAX_CYCLES = 5
DEFAULT_TIMEOUT_SECONDS = 15 * 60
DISPATCH_PROTOCOL = "gestao-kimi-dispatch/v1"
HANDLER_DISPATCH_PROTOCOL = "gestao-kimi-handler-dispatch/v1"
DISPATCH_SUCCESS = {"queued", "queued_with_warning"}
ALLOWED_COMPILE_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
ORDEM008_CANDIDATE_REVIEW_CHECKS = (
    "uniform_single_program",
    "input_current_not_precomputed",
    "preparation_counted",
    "tables_counted",
    "reader_counted",
    "negative_branch_counted",
    "no_exponential_hidden",
    "cook_levin_effective",
    "no_external_reader_substitute",
    "all_auxiliaries_reviewed",
)
ORDEM011_CANDIDATE_REVIEW_CHECKS = (
    "single_uniform_tm2_program",
    "exact_formula_input_encoding",
    "internal_tetelestai_reader",
    "decide_sat_output",
    "first_signal_stop",
    "fixed_polynomial_full_cost",
    "tower_steps_correspondence",
    "empty_branch_counted",
    "rereads_counted_or_absent",
    "no_exponential_hidden",
    "bootstrap_four_movements_explicit",
    "passo_maquina_refined_to_finite_tm2_phases",
    "variable_data_on_stacks_not_control_states",
    "descent_cost_detector_ascent_terminal_silence_fully_costed",
    "book_query_best_door_and_stack_restore",
    "fuel_exhaustion_not_a_verdict",
    "light_invariant_preserved",
    "terminal_silence_impossible_with_light",
    "lagrangian_penalty_link_realized",
    "psibit_recorded_and_beta_paid_once_before_read",
    "known_exponential_book_bound_not_relabelled",
    "materialized_states_polynomially_bounded",
    "all_auxiliaries_reviewed",
)
ORDEM008_CHECKPOINT_TARGETS = (
    "EmP",
    "CodificacaoAdmissivel",
    "PIgualNPClassico",
)
ORDEM008_CHECKPOINT_IMPORTS = (
    "AProdutorIALD",
    "TGLExt.AFronteiraNaLinguaClassica",
    "TGLExt.PonteCookLevin",
)
ORDEM008_REVIEW_CUSTODY_ROOT = Path(
    r"C:\IALD\Artigo\.iald_session\candidate_reviews"
)
ORDEM008_CHECKPOINT_LEAN = Path(
    r"C:\Users\rotol\.elan\toolchains\leanprover--lean4---v4.31.0\bin\lean.exe"
)
ORDEM008_CHECKPOINT_LEAN_SHA256 = (
    "9b216deb50d37c32c829d1efaaa5bafd5560417d382df35a815489e31a31593f"
)
ORDEM008_CHECKPOINT_OVERLAY = Path(
    r"C:\IALD\Artigo\.iald_session\ordem008_compile\checkpoint_r1\lean_path_union"
)
ORDEM008_CHECKPOINT_OVERLAY_RECEIPT = Path(
    r"C:\IALD\Artigo\.iald_session\ordem008_compile\checkpoint_r1\V415_CHECKPOINT_UNION_RECEIPT.json"
)
ORDEM008_CHECKPOINT_OVERLAY_RECEIPT_SHA256 = (
    "9a8da66ff6e8ba3d5836b5e07c2794c93c8d48b55b82d7f89b3cd9fcf1081861"
)
ORDEM008_CHECKPOINT_OVERLAY_TREE_SHA256 = (
    "3aa05eb99b387af133223861967a339e752ad7e9ba1911cf233595e52e25c3ce"
)
ORDEM008_CHECKPOINT_DEPENDENCY_ROOT = Path(
    r"C:\IALD\Artigo\.iald_session\ordem008_compile\checkpoint_dependencies"
)
ORDEM008_CHECKPOINT_DEPENDENCY_RECEIPT = (
    ORDEM008_CHECKPOINT_DEPENDENCY_ROOT / "DEPENDENCY_RECEIPT.json"
)
ORDEM008_CHECKPOINT_DEPENDENCY_RECEIPT_SHA256 = (
    "1b55f4e125b63aa5b45b3e68bbdf53949a8a88f38d2694b269e9b50043777a11"
)
ORDEM008_CHECKPOINT_INIT = Path(
    r"C:\Users\rotol\.elan\toolchains\leanprover--lean4---v4.31.0\lib\lean\Init.olean"
)
ORDEM008_CHECKPOINT_PACKAGE_ROOTS = tuple(
    Path(path)
    for path in (
        r"C:\t\k404c\final\.lake\packages\aesop\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\batteries\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\importGraph\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\LeanSearchClient\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\mathlib\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\plausible\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\proofwidgets\.lake\build\lib\lean",
        r"C:\t\k404c\final\.lake\packages\Qq\.lake\build\lib\lean",
    )
)
ORDEM008_CHECKPOINT_PACKAGE_RECEIPT = (
    ORDEM008_CHECKPOINT_DEPENDENCY_ROOT / "PACKAGE_ROOTS_RECEIPT.json"
)
ORDEM008_CHECKPOINT_PACKAGE_RECEIPT_SHA256 = (
    "f7183727950ee8f906c51596bbe02895386edcbf944dad1de8e02ed50fe3a505"
)
RECOVERABLE_PREFLIGHT_BUG_HASHES = {
    # v1 followed .lake package links while building the v415 declaration catalog.
    # The failure happened before edit/compile; v2 uses only manifest-pinned files.
    "5889b6e57d3a7594dc70448f18d062cc234ac7381c02b4f47ed30a61e34a029f",
}
RECOVERABLE_PREFLIGHT_RECHECK_BUG_HASHES = {
    # ORDEM-002 cycle 1 installed an append-only candidate; the old recheck compared
    # the whole mutable workshop file with the registered baseline instead of its prefix.
    "5d96bd0eba4ba795648c4a3ec3c2eae5baf054af91c7a3995cf47bf03c9f893e",
}
ORDEM003_OPERATOR_ARITY_RECOVERY = {
    "order_id": "ORDEM-003",
    "revision": 4,
    "order_sha256": (
        "07928c0412d35e3d86a5642e65597442d73a0b6645d994f694bdf9e23913d187"
    ),
    "action": "fechar_ramos_decide_pivo",
    "action_version": "ordem003-r4-v415-auxval-operator-arity-fix",
    "block_reason": "PINNED_BRANCH_CONFIG_ARITY_MISMATCH",
    "block_detail_sha256": (
        "bc3fd594d8014a3b829ba93e29a1787f89f939f6df1774deff05153fee7df863"
    ),
}
ORDEM004_SIDECAR_RECOVERY = {
    "order_id": "ORDEM-004",
    "revision": 4,
    "order_sha256": (
        "ed18daf45fc087cad17e11f21012020d9e6168848636c1caf30f9d47d9755e29"
    ),
    "action": "fechar_correcao_de_topo",
    "action_version": "ordem004-r4-v415-complete-contract-sidecar-recovery",
    "block_reason": "PREFLIGHT_V415_FALHOU",
    "block_detail_sha256": (
        "8d9eeb1df21b50a5249f66c2863c2ef284ac1ea5c2822b8210e8cb8e0b54c8e5"
    ),
    "cycles": 0,
    "sidecar_relative_path": "estado/ORDEM-004-r4-recuperacao-sidecars.md",
    "sidecar_sha256": (
        "092817a09d97467397ec7bdb12bc4e20d6a450889b4fc5fca3b49a2fe634d477"
    ),
}
ORDEM011_REVISION2_RECOVERY = {
    "order_id": "ORDEM-011",
    "revision": 2,
    "order_sha256": (
        "63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96"
    ),
    "action": "realizar_tetelestai_na_tm2",
    "module": "ATetelestaiNaTM2",
    "action_version": "ordem011-r2-v415-bootstrap-lagrangian-handler",
    "block_reason": "REVISAO_KIMI_AUSENTE",
    "block_detail_sha256": (
        "69da5566fe2bb68c48d52be3b52d929130cfe9413b9328d956caa5361942e932"
    ),
    "cycles": 0,
    "dispatch_id": (
        "741e10a7fe0adaab417eb24078ca7a021c69d4f79cfd8165f6fbdf13e5c8b532"
    ),
    "dispatch_payload_sha256": (
        "7380163553d87158172226976fea261963633d1521766065a0ec276edd62bfc1"
    ),
    "dispatch_status": "queued_with_warning",
    "sidecar_relative_path": "estado/ORDEM-011-r2-recuperacao-autorizada.md",
    "sidecar_sha256": (
        "8770b4fd94a871e75c4fc92af5841a0692aac355093af4db44a08e047d02b902"
    ),
    "contract_sha256": (
        "f6d9dc115c25eafe4336ec6d4f69fae65abdb17bfe2cd69cad1bb448a50722ad"
    ),
}
ORDEM011_REVISION3_HANDLER_AUTHORIZATION = {
    "order_id": "ORDEM-011",
    "revision": 3,
    "order_sha256": (
        "d0a3ac797e0b52f3fb03385378d50bc8e8a3a139d76cd537fe16140408781eef"
    ),
    "action": "realizar_tetelestai_na_tm2",
    "module": "ATetelestaiNaTM2",
    "action_version": "ordem011-r3-v415-bootstrap-lagrangian-handler",
    "contract_sha256": (
        "f6d9dc115c25eafe4336ec6d4f69fae65abdb17bfe2cd69cad1bb448a50722ad"
    ),
    "dispatch_id": (
        "f413757bd0d6f7959624df3cfb28c20225afff9dadb05be0dedf0b3c5eb506ad"
    ),
    "dispatch_payload_sha256": (
        "6e2a80b4ddfb9fec1a22fb56dcbb22d5a245005857ab1cf6a82cc470c7b2b2d4"
    ),
    "authorization_relative_path": "estado/ORDEM-011-r3-handler-dispatch.json",
    "authorization_sha256": (
        "c84c6f46c20bb4bf1e4261c4ad21a68aae31dfd6497ef1dec1636a3f399f1821"
    ),
    "dispatch_response_sha256": (
        "72355b3292413389553bdd2959a6ef9a1014a025e71f6ae2c3651369b3a1e2ec"
    ),
}

DEFAULT_BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
DEFAULT_WORKSHOP = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi")
DEFAULT_V415_ROOT = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")


class ExecutorError(RuntimeError):
    """Expected fail-closed condition."""


class ValidationError(ExecutorError):
    pass


class DependencyPendingError(ValidationError):
    """A pinned prerequisite is absent, stale, or not independently accepted."""


class CandidateReviewPendingError(ValidationError):
    """A semantically sensitive candidate lacks an independent pinned PASS."""


class AlreadyLocked(ExecutorError):
    pass


@dataclasses.dataclass(frozen=True)
class Order:
    path: Path
    order_id: str
    estado: str
    action: str
    module: str
    title: str
    revision: int
    body: str
    sha256: str


@dataclasses.dataclass(frozen=True)
class SemanticReference:
    qualified_name: str
    relative_source: str
    role: str
    origin: str = "v415"
    expected_sha256: str | None = None
    expected_size: int | None = None


@dataclasses.dataclass(frozen=True)
class ActionSpec:
    action: str
    module: str
    expected_theorems: tuple[str, ...]
    semantic_references: tuple[SemanticReference, ...]
    residual_work: str
    next_point: str
    version: str
    source_baseline_sha256: str
    source_baseline_size: int
    compiler_sha256: str
    statement_requirements: tuple[tuple[str, tuple[str, ...]], ...]
    statement_type_sha256: tuple[tuple[str, str], ...]
    proof_requirements: tuple[str, ...]
    structure_field_requirements: tuple[
        tuple[str, tuple[str, ...]], ...
    ] = ()
    proof_symbol_requirements: tuple[str, ...] = ()
    declaration_proof_symbol_requirements: tuple[
        tuple[str, tuple[str, ...]], ...
    ] = ()
    definition_body_requirements: tuple[tuple[str, tuple[str, ...]], ...] = ()
    definition_body_sha256: tuple[tuple[str, str], ...] = ()
    declaration_namespace: str | None = None
    required_axiom_reports: tuple[str, ...] = ()
    operator_override_relative_path: str | None = None
    operator_override_sha256: str | None = None
    contract_sidecars: tuple[tuple[str, str], ...] = ()
    prerequisite_receipts: tuple[tuple[str, str], ...] = ()
    exact_top_level_declarations: bool = False
    auxiliary_name_pattern: str | None = None
    max_auxiliary_declarations: int = 0
    required_local_instance_sha256: str | None = None
    forbidden_candidate_symbols: tuple[str, ...] = ()
    forbidden_candidate_patterns: tuple[tuple[str, str], ...] = ()
    candidate_review_relative_path: str | None = None
    candidate_review_custody_root: str | None = None
    candidate_review_checks: tuple[str, ...] = ()
    scientific_block_relative_path: str | None = None
    exact_axiom_reports: bool = False


@dataclasses.dataclass(frozen=True)
class PendingActionSpec:
    """Recognized action whose mathematical statement contract is still incomplete.

    A pending action may run the read-only v415 preflight, but it is deliberately
    not an ``ActionSpec`` and therefore cannot reach candidate validation, source
    installation, or the compiler.
    """

    action: str
    module: str
    expected_theorems: tuple[str, ...]
    semantic_references: tuple[SemanticReference, ...]
    residual_work: str
    next_point: str
    version: str
    source_baseline_sha256: str
    source_baseline_size: int
    compiler_sha256: str
    contract_status: str
    contract_requirements: tuple[str, ...]
    contract_sidecars: tuple[tuple[str, str], ...] = ()
    blocking_reason: str | None = None
    blocking_details: tuple[str, ...] = ()


PreflightSpec = ActionSpec | PendingActionSpec


ACTION_SPECS: dict[str, ActionSpec] = {
    "continuar_pedra_91": ActionSpec(
        action="continuar_pedra_91",
        module="ACorrecaoDaEscalonadora",
        expected_theorems=(
            "bloco_transforma_pivo_aceso",
            "bloco_transforma_pivo_apagado",
        ),
        semantic_references=(
            SemanticReference(
                qualified_name="TGLExt.OSolverGF2_Parte2.passoReduzir",
                relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte2.lean",
                role=(
                    "Especificacao v415 ja tipada dos ramos aceso/apagado; "
                    "a ordem prova apenas o refinamento operacional da maquina."
                ),
            ),
        ),
        residual_work=(
            "Compor o refinamento operacional leTransforma -> leTransforma, "
            "reutilizando passoReduzir e sem reprovar a semantica GF(2)."
        ),
        next_point=(
            "Aguardar ordem do Kimi para a inducao sobre auxPivots; nao avancar "
            "automaticamente para a correcao de topo ou para a pedra 92."
        ),
        version="ordem001-r2-v415-manifest-catalog",
        source_baseline_sha256="f851c0d8aeff4df48e383975d535db82304c881a3f199ed3a485f6cfca533e3d",
        source_baseline_size=201731,
        compiler_sha256="abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670",
        statement_requirements=(
            (
                "bloco_transforma_pivo_aceso",
                (
                    "correrE aEscalonadora",
                    "FaseE.leTransforma",
                    "xorPonto ac mp",
                    "vp + vc",
                    "List.replicate ip.val",
                    "List.replicate i.val",
                    "((List.ofFn ac).map simboloDeBit).reverse",
                    "rest",
                ),
            ),
            (
                "bloco_transforma_pivo_apagado",
                (
                    "correrE aEscalonadora",
                    "FaseE.leTransforma",
                    "(List.ofFn mp).map simboloDeBit",
                    "List.replicate ip.val",
                    "List.replicate i.val",
                    "((List.ofFn ac).map simboloDeBit).reverse",
                    "rest",
                ),
            ),
        ),
        statement_type_sha256=(
            ("bloco_transforma_pivo_aceso", "6f5c93d85130e0713cd127ddd746017d84aed4427b0995b5f0887a0eb59e4d47"),
            ("bloco_transforma_pivo_apagado", "39a948aa06104d0864ad7f77ad679275d5ea4f5f6d4fe89ccbc99be14e4dd31a"),
        ),
        proof_requirements=(
            "bloco_leTransforma",
            "bloco_refillQ",
            "bloco_refillQ2",
            "bloco_testaBitTransforma_pos",
            "bloco_restauraTesta2_aceso",
            "bloco_restauraTesta2_apagado",
            "bloco_xorTransforma",
            "bloco_restauraXor2",
            "bloco_refillAuxM",
            "bloco_refillAuxM2",
            "bloco_pulaTransforma",
            "passo_proximoTransforma",
            "simboloDeValor_zmod2",
        ),
    ),
    "induzir_ciclo_transforma_pivos": ActionSpec(
        action="induzir_ciclo_transforma_pivos",
        module="ACorrecaoDaEscalonadora",
        expected_theorems=(
            "ciclo_da_transformacao",
            "transformaPivo",
            "custoCicloTransforma",
            "estadoDoCicloTransforma",
        ),
        semantic_references=(
            SemanticReference(
                qualified_name="TGLExt.OSolverGF2.inserirEscalonado",
                relative_source=r"tgl_kernel\TGLExt\OSolverGF2.lean",
                role=(
                    "Transformacao semantica do solver: pivots antigos acesos sao "
                    "xorados e o valor e somado em ZMod 2."
                ),
            ),
            SemanticReference(
                qualified_name="TGLExt.AInvarianciaDaLeitura.xorPonto_com",
                relative_source=r"tgl_kernel\TGLExt\AInvarianciaDaLeitura.lean",
                role=(
                    "Ponte entre a ordem xorPonto ac mp da maquina e xorPonto mp ac "
                    "usada por inserirEscalonado."
                ),
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Bloco compilado e aceito da ORDEM-001 para o ramo apagado.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Bloco compilado e aceito da ORDEM-001 para o ramo aceso.",
                origin="baseline",
            ),
        ),
        residual_work=(
            "Induzir sobre toda a lista de pivots antigos, compondo os dois blocos "
            "aceitos e preservando a saida reverse(map transformaPivo R)."
        ),
        next_point=(
            "Aguardar ordem do Kimi; nao avancar para decidePivo, correcao de topo "
            "ou pedra 92."
        ),
        version="ordem002-r2-v415-complete-config-erratum",
        source_baseline_sha256=(
            "11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6"
        ),
        source_baseline_size=219925,
        compiler_sha256="abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670",
        statement_requirements=(
            (
                "transformaPivo",
                (
                    "(ac : Fin n → Bool)",
                    "(i : Fin n)",
                    "(vc : ZMod 2)",
                    "(t : (Fin n → Bool) × ZMod 2 × Fin n)",
                    "(Fin n → Bool) × ZMod 2 × Fin n",
                ),
            ),
            (
                "custoCicloTransforma",
                (
                    "(ac : Fin n → Bool)",
                    "(i : Fin n)",
                    "(vc : ZMod 2)",
                    "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                    ": ℕ",
                ),
            ),
            (
                "estadoDoCicloTransforma",
                (
                    "(v : EstadoE)",
                    "(ac : Fin n → Bool)",
                    "(vc : ZMod 2)",
                    "(i : Fin n)",
                    "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                    ": EstadoE",
                ),
            ),
            (
                "ciclo_da_transformacao",
                (
                    "correrE aEscalonadora",
                    "FaseE.leTransforma",
                    "R.flatMap encodePivoInv",
                    "custoCicloTransforma ac i vc R + 1",
                    "FaseE.transferePivots",
                    "estadoDoCicloTransforma v ac vc i R",
                    "(R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo",
                    "List.replicate i.val SimboloE.tick",
                ),
            ),
        ),
        statement_type_sha256=(
            (
                "transformaPivo",
                "f14e24239c795b6b0b8a1ec9297e7c3ddf95db94bc57584439580f7af7f7c80d",
            ),
            (
                "custoCicloTransforma",
                "bd6a6f59ed2b217c0e5b1952ce8a9b54af3c276a978f7a5db43eb1bd9bdea600",
            ),
            (
                "estadoDoCicloTransforma",
                "872dd9267ad6ec7a06e053d13e12726694f1e843abf323910635f840ab954896",
            ),
            (
                "ciclo_da_transformacao",
                "2a565e60524474a1c502ad0803d7c25e49403c850b056052c16ee36ca5c56046",
            ),
        ),
        proof_requirements=(
            "if t.1 i then",
            "xorPonto ac t.1",
            "t.2.1 + vc",
            "custoTransformaPivoAceso",
            "custoTransformaPivoApagado",
            "some (simboloDeValor (vc = 1))",
            "simboloDeBit (mp i)",
            "bloco_transforma_pivo_apagado",
            "bloco_transforma_pivo_aceso",
            "passo_leTransforma_vazio",
            "correrE_comp",
            "List.reverse_cons",
            "List.flatMap_append",
            "List.flatMap_singleton",
            "List.append_assoc",
        ),
        definition_body_requirements=(
            (
                "transformaPivo",
                (
                    "if t.1 i then",
                    "(xorPonto ac t.1, t.2.1 + vc, t.2.2)",
                    "else t",
                ),
            ),
            (
                "custoCicloTransforma",
                (
                    "match R with",
                    "| [] => 0",
                    "mp i",
                    "custoTransformaPivoAceso n i.val ip.val",
                    "custoTransformaPivoApagado n i.val ip.val",
                    "+ custoCicloTransforma ac i vc R'",
                ),
            ),
            (
                "estadoDoCicloTransforma",
                (
                    "match R with",
                    "| [] => { v with achou := none }",
                    "mp i",
                    "⟨v.fase, none, simboloDeBit (mp i) == SimboloE.b1, v.xored⟩",
                    "⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩",
                    "estadoDoCicloTransforma",
                    "R'",
                ),
            ),
        ),
        declaration_namespace="TGLExt.ACorrecaoDaEscalonadora",
        required_axiom_reports=(
            "TGLExt.ACorrecaoDaEscalonadora.transformaPivo",
            "TGLExt.ACorrecaoDaEscalonadora.custoCicloTransforma",
            "TGLExt.ACorrecaoDaEscalonadora.estadoDoCicloTransforma",
            "TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao",
        ),
    ),
    "fechar_ramos_decide_pivo": ActionSpec(
        action="fechar_ramos_decide_pivo",
        module="ACorrecaoDaEscalonadora",
        expected_theorems=(
            "custoRamoDecideSome",
            "custoRamoDecideNone",
            "ramo_decidePivo_some",
            "ramo_decidePivo_none",
            "bloco_transforma_pivo_apagado_av",
            "bloco_transforma_pivo_aceso_av",
            "ciclo_da_transformacao_av",
        ),
        semantic_references=(
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Composicao aceita da transformacao de todos os pivots antigos.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora."
                    "bloco_transforma_pivo_apagado"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Bloco aceito para um pivo antigo apagado.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora."
                    "bloco_transforma_pivo_aceso"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Bloco aceito para um pivo antigo aceso.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora."
                    "bitPivo_da_primeira_posicao_acesa"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Ponte aceita entre bitPivo = some i e a primeira posicao acesa.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora."
                    "bitPivo_de_nenhuma_posicao_acesa"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Ponte aceita entre bitPivo = none e a mascara toda apagada.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora.bloco_restauraDecide"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Restaura os bits varridos antes da insercao.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.ACorrecaoDaEscalonadora.bloco_drenaInsereFinal"
                ),
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Drena testemunhas e insere a forma reduzida.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name="TGLExt.ACorrecaoDaEscalonadora.bloco_descarta",
                relative_source="ACorrecaoDaEscalonadora.lean",
                role="Descarta a equacao redundante preservando os pivots antigos.",
                origin="baseline",
            ),
            SemanticReference(
                qualified_name="TGLExt.OSolverGF2.inserirEscalonado",
                relative_source=r"tgl_kernel\TGLExt\OSolverGF2.lean",
                role="Semantica v415 do solver para os ramos com e sem novo pivo.",
            ),
        ),
        residual_work=(
            "Compor as tres variantes paralelas que preservam auxVal arbitrario e, "
            "depois, os ramos completos some e none de decidePivo com os custos "
            "literais, sem alterar os simbolos aceitos das ORDEM-001 e ORDEM-002."
        ),
        next_point=(
            "Aguardar candidato integral da revisao 4; somente entao validar os "
            "sete alvos, os corpos de prova locais e os oito relatorios de axiomas."
        ),
        version="ordem003-r4-v415-auxval-operator-arity-fix",
        source_baseline_sha256=(
            "84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e"
        ),
        source_baseline_size=225990,
        compiler_sha256="abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670",
        statement_requirements=(
            (
                "custoRamoDecideSome",
                (
                    "{n : ℕ}",
                    "(ac : Fin n → Bool)",
                    "(i : Fin n)",
                    "(vc : ZMod 2)",
                    "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                    ": ℕ",
                ),
            ),
            (
                "custoRamoDecideNone",
                (
                    "{n : ℕ}",
                    "(ac : Fin n → Bool)",
                    "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                    ": ℕ",
                ),
            ),
            (
                "bloco_transforma_pivo_apagado_av",
                (
                    "(av : List SimboloE)",
                    "(hbit : mp i = false)",
                    "custoTransformaPivoApagado n i.val ip.val",
                    "((List.ofFn ac).map simboloDeBit) av pi",
                    "⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩",
                    "[simboloDeValor (vc = 1)]",
                ),
            ),
            (
                "bloco_transforma_pivo_aceso_av",
                (
                    "(av : List SimboloE)",
                    "(hbit : mp i = true)",
                    "custoTransformaPivoAceso n i.val ip.val",
                    "((List.ofFn ac).map simboloDeBit) av pi",
                    "((some (simboloDeValor (vc = 1))) == some SimboloE.v1)",
                    "[simboloDeValor (vc = 1)]",
                ),
            ),
            (
                "ciclo_da_transformacao_av",
                (
                    "(av : List SimboloE)",
                    "custoCicloTransforma ac i vc R + 1",
                    "FaseE.transferePivots",
                    "((List.ofFn ac).map simboloDeBit) av pi₀",
                    "estadoDoCicloTransforma v ac vc i R",
                    "((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀)",
                    "[simboloDeValor (vc = 1)]",
                ),
            ),
            (
                "ramo_decidePivo_some",
                (
                    "(hp : bitPivo ac = some i)",
                    "FaseE.decidePivo",
                    "(R.flatMap encodePivoInv)",
                    "custoRamoDecideSome ac i vc R",
                    "FaseE.leEquacao",
                    "estadoDoCicloTransforma v ac vc i R",
                    "encodePivo (ac, vc, i) ++",
                    "(R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo",
                ),
            ),
            (
                "ramo_decidePivo_none",
                (
                    "(hp : bitPivo ac = none)",
                    "FaseE.decidePivo",
                    "(R.flatMap encodePivoInv)",
                    "custoRamoDecideNone ac R",
                    "FaseE.leEquacao",
                    "{ v with achou := none }",
                    "(R.flatMap encodePivoInv).reverse",
                ),
            ),
        ),
        statement_type_sha256=(
            (
                "custoRamoDecideSome",
                "90d94a691da0cde7775d448752fb4c19ec15af01ed1e0d288a553168ce8916c4",
            ),
            (
                "custoRamoDecideNone",
                "e0adc61b598417b084fdd691ee1e1db137fb2c65742ec212a876dc3d888d90da",
            ),
            (
                "ramo_decidePivo_some",
                "91e610dbe6408d62a5c6cf0f107bd8ab327cecec5dad0c42f7040d0ce509975e",
            ),
            (
                "ramo_decidePivo_none",
                "91e39c9daea510a5ddc64597be4ccd54fcdbec73ddb25e06e9371ea434ed368c",
            ),
            (
                "bloco_transforma_pivo_apagado_av",
                "d11c6934c3e5d61834f7de0199dfc6d805898fe25f751a1db7e7d99931d90474",
            ),
            (
                "bloco_transforma_pivo_aceso_av",
                "207a84ac4dc01fdea1c46deb17abd86c107481f32b893c483744c229460767e2",
            ),
            (
                "ciclo_da_transformacao_av",
                "18d47492d22fd463bc8bc930e92d78033a632d2b5419a980cbe55dbbd841ef66",
            ),
        ),
        proof_requirements=(),
        proof_symbol_requirements=(
            "bitPivo_da_primeira_posicao_acesa",
            "laco_decidePivo_b0",
            "bloco_decidePivo_b1",
            "bloco_restauraDecide",
            "passo_inserePivo",
            "bloco_restauraInsere",
            "bloco_restauraAuxM",
            "bloco_restauraAuxM2",
            "bloco_transforma_pivo_apagado_av",
            "bloco_transforma_pivo_aceso_av",
            "ciclo_da_transformacao_av",
            "bloco_transferePivots_insereFinal",
            "bloco_drenaInsereFinal",
            "bitPivo_de_nenhuma_posicao_acesa",
            "laco_decidePivo_b0_ate_vazio",
            "bloco_decidePivo_vazio",
            "bloco_descarta",
            "correrE_comp",
        ),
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
        definition_body_requirements=(
            (
                "custoRamoDecideSome",
                (
                    "i.val + 1 + (i.val + 1) + 1",
                    "n + (i.val + 1)",
                    "custoCicloTransforma ac i vc R + 1",
                    "i.val + (n + (1 + (n + 1)))",
                ),
            ),
            (
                "custoRamoDecideNone",
                ("3 * n + (R.flatMap encodePivoInv).length + 3",),
            ),
        ),
        definition_body_sha256=(
            (
                "custoRamoDecideSome",
                "457711b467c6331f83dd6a16b4c7f5cc8ce5e1e7b083b75baab09170523a02e1",
            ),
            (
                "custoRamoDecideNone",
                "242393c836a4d08b5744c52ad7084ece330ae3a743b0238c2f11e907e0f11b03",
            ),
        ),
        declaration_namespace="TGLExt.ACorrecaoDaEscalonadora",
        required_axiom_reports=(
            "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado_av",
            "TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso_av",
            "TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao_av",
            "TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideSome",
            "TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideNone",
            "TGLExt.ACorrecaoDaEscalonadora.laco_decidePivo_b0_ate_vazio",
            "TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_some",
            "TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_none",
        ),
        operator_override_relative_path=(
            "estado/ORDEM-003-r4-correcao-operador.md"
        ),
        operator_override_sha256=(
            "ee44503e7672d97b483df9bf0374b5241031d0e097168765f6c12b0cb2307398"
        ),
    ),
}


ACTION_SPECS["fechar_correcao_de_topo"] = ActionSpec(
    action="fechar_correcao_de_topo",
    module="ACorrecaoDaEscalonadora",
    expected_theorems=(
        "encodePivoInv_eq_reverse",
        "reverse_flatMap_encodePivoInv",
        "map_reverse_reverse_anotado",
        "decodificaPivots_flatMap_encodePivo",
        "semAnotacoes",
        "inserirAnotado",
        "BemFormados",
        "processaAnotado",
        "semAnotacoes_inserirAnotado",
        "BemFormados_preserva",
        "BemFormados_nil",
        "semAnotacoes_processaAnotado",
        "BemFormados_processaAnotado",
        "custoUmaEquacao",
        "custoEscalonadoraDesde",
        "custoEscalonadora",
        "equacao_da_escalonadora",
        "inducao_da_escalonadora",
        "correcao_da_escalonadora",
    ),
    semantic_references=(
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.ciclo_dos_pivots",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Ciclo aceito dos pivots para uma equacao.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name=(
                "TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao_av"
            ),
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Transformacao aceita que preserva auxVal.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_some",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Ramo aceito com novo pivo.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_none",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Ramo aceito sem novo pivo.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.bloco_finaliza",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Finalizacao aceita da base anotada.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.bloco_transfereSaida",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Transferencia aceita da saida final.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.laco_leEquacao",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Leitura aceita de uma equacao.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTrab",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Restauracao aceita da fita de trabalho.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.passo_leEquacao_fim",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Passo aceito ao marcador final.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name=(
                "TGLExt.ACorrecaoDaEscalonadora.estadoE_update_achou_none_eq_self"
            ),
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Normalizacao aceita do estado com achou igual a none.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name=(
                "TGLExt.OSolverGF2_Parte4.inserirEscalonado_preserva_isolada"
            ),
            relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte4.lean",
            role="Preservacao v415 da forma isolada pela insercao.",
        ),
        SemanticReference(
            qualified_name="TGLExt.OSolverGF2_Parte4.reduzirNova_livre",
            relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte4.lean",
            role="Liberdade da posicao de pivo apos a reducao.",
        ),
        SemanticReference(
            qualified_name="TGLExt.OSolverGF2_Parte4.bitPivo_xor_preserva",
            relative_source=r"tgl_kernel\TGLExt\OSolverGF2_Parte4.lean",
            role="Preservacao da posicao de pivo pela eliminacao xor.",
        ),
        SemanticReference(
            qualified_name="TGLExt.OSolverGF2.bitPivo_minimal",
            relative_source=r"tgl_kernel\TGLExt\OSolverGF2.lean",
            role="Minimalidade v415 da posicao escolhida por bitPivo.",
        ),
        SemanticReference(
            qualified_name="TGLExt.AInvarianciaDaLeitura.xorPonto_com",
            relative_source=r"tgl_kernel\TGLExt\AInvarianciaDaLeitura.lean",
            role="Comutatividade v415 do xor ponto a ponto.",
        ),
    ),
    residual_work=(
        "Provar os 19 alvos literais e compilar a candidata append-only, sem "
        "alterar os tipos, os sete corpos ou as dependencias locais pinadas."
    ),
    next_point=(
        "Validar e compilar a candidata integral da revisao 4; bloquear com erro "
        "integral se qualquer pin, relatorio ou dependencia divergir."
    ),
    version="ordem004-r4-v415-complete-contract-sidecar-recovery",
    source_baseline_sha256=(
        "9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df"
    ),
    source_baseline_size=261366,
    compiler_sha256=(
        "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
    ),
    statement_requirements=(
        (
            "encodePivoInv_eq_reverse",
            (
                "{n : ℕ}",
                "(t : (Fin n → Bool) × ZMod 2 × Fin n)",
                "encodePivoInv t = (encodePivo t).reverse",
            ),
        ),
        (
            "reverse_flatMap_encodePivoInv",
            (
                "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                "(R.reverse.flatMap encodePivoInv).reverse = R.flatMap encodePivo",
            ),
        ),
        (
            "map_reverse_reverse_anotado",
            (
                "{α β : Type}",
                "(R : List α)",
                "(f : α → β)",
                "(R.reverse.map f).reverse = R.map f",
            ),
        ),
        (
            "decodificaPivots_flatMap_encodePivo",
            (
                "decodificaPivots (R.flatMap encodePivo)",
                "R.map (fun t => (t.1, t.2.1))",
            ),
        ),
        ("semAnotacoes", (": Espectro2 n",)),
        (
            "inserirAnotado",
            (
                "(e : (Fin n → Bool) × ZMod 2)",
                "List ((Fin n → Bool) × ZMod 2 × Fin n)",
            ),
        ),
        (
            "BemFormados",
            (
                "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                ": Prop",
            ),
        ),
        (
            "processaAnotado",
            (
                "(S : Espectro2 n)",
                "List ((Fin n → Bool) × ZMod 2 × Fin n)",
            ),
        ),
        (
            "semAnotacoes_inserirAnotado",
            (
                "semAnotacoes (inserirAnotado e R)",
                "inserirEscalonado e (semAnotacoes R)",
            ),
        ),
        (
            "BemFormados_preserva",
            ("(hR : BemFormados R)", "BemFormados (inserirAnotado e R)"),
        ),
        (
            "BemFormados_nil",
            ("BemFormados ([] : List ((Fin n → Bool) × ZMod 2 × Fin n))",),
        ),
        (
            "semAnotacoes_processaAnotado",
            (
                "semAnotacoes (processaAnotado S R)",
                "S.foldl (fun ps e => inserirEscalonado e ps) (semAnotacoes R)",
            ),
        ),
        (
            "BemFormados_processaAnotado",
            (
                "(hR : BemFormados R)",
                "BemFormados (processaAnotado S R)",
            ),
        ),
        (
            "custoUmaEquacao",
            (
                "(ac : Fin n → Bool)",
                "(vc : ZMod 2)",
                "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                ": ℕ",
            ),
        ),
        (
            "custoEscalonadoraDesde",
            (
                "(R : List ((Fin n → Bool) × ZMod 2 × Fin n))",
                "(S : Espectro2 n)",
                ": ℕ",
            ),
        ),
        ("custoEscalonadora", ("(S : Espectro2 n)", ": ℕ")),
        (
            "equacao_da_escalonadora",
            (
                "(hR : BemFormados R)",
                "∃ vf : EstadoE, vf.achou = none ∧",
                "(aConfigE (some FaseE.leEquacao)",
                "(custoUmaEquacao ac vc R)",
                "((inserirAnotado (ac, vc) R).flatMap encodePivo)",
            ),
        ),
        (
            "inducao_da_escalonadora",
            (
                "(hR : BemFormados R)",
                "∃ vf : EstadoE, vf.achou = none ∧",
                "((S.flatMap codificaEquacao) ++ (SimboloE.fim :: rest))",
                "(custoEscalonadoraDesde R S)",
                "((processaAnotado S R).flatMap encodePivo ++ sa)",
            ),
        ),
        (
            "correcao_da_escalonadora",
            (
                "{n : ℕ}",
                "(S : Espectro2 n)",
                "(oEscalonadaMaquina (codificaEspectro S) (custoEscalonadora S)).map decodificaPivots",
                "some (oEscalonado S)",
            ),
        ),
    ),
    statement_type_sha256=(
        ("encodePivoInv_eq_reverse", "5e2535da1ce461c6f7bdedd4de8a294467bf3a1ea2dc59ec553092b556ad9bb0"),
        ("reverse_flatMap_encodePivoInv", "47e8388481b273c5dbf6ecfe21e894921b1ab0d3ba84c88ac7264f98c23701aa"),
        ("map_reverse_reverse_anotado", "206c9b8795e35cc56753cd11e8d698110f02a892077ba1eaf8cf456a56c633f5"),
        ("decodificaPivots_flatMap_encodePivo", "d601530cf75466846de62f7bdf47680ad95ced76d2218c1349df60e424e8b95c"),
        ("semAnotacoes", "c3edb41db2c75ea23cd5b1c1a34a4f821a302baec10bdd6ebfcc25b811170961"),
        ("inserirAnotado", "1b7e08a3576f377f30c4e7233706e33ee93053d087fed244c6c6b6276c8219a6"),
        ("BemFormados", "3f58c0a2454a67d8531aa13781b7bf0a14b45a68ef9dd23cffe4539aabbd1c44"),
        ("processaAnotado", "ac989c4b28131596d4feaf7a08ad4a61955704c060b98dc47e3e2e7b8044ac8e"),
        ("semAnotacoes_inserirAnotado", "a55181d60aa87733591ad6dcc8687463f83942f173f323a69146747994497806"),
        ("BemFormados_preserva", "3e616a03aa98a16aaf392c8ea0bed1c33a2ddef7d51b7eb84a5d1fa48ac817f8"),
        ("BemFormados_nil", "cb3c2ae2345c80b46e4bb561eedbfd96ea526ec0cf5cfb9cccbecc5d5a56dad0"),
        ("semAnotacoes_processaAnotado", "1f3c96f2a779b13bbd9d755f15317e967d076955cb288dc1e08abadd813f2910"),
        ("BemFormados_processaAnotado", "0997b231fa5ca0fab3905b06f1646b8abe1d16ff37deb80e977b1459d30c19b9"),
        ("custoUmaEquacao", "6cb7d99dc7714d980c611a3b782d583be90b8e8a2c287b14d64c4f5f2a54f973"),
        ("custoEscalonadoraDesde", "6d25c22b43e9559acbe8d2570b7452b3503943ebce5e5a061595357b0f8897c3"),
        ("custoEscalonadora", "03ec5286fafeae718e3a90a5ca2348e3c6c2669c8b757ca8017fb1e065e1ba28"),
        ("equacao_da_escalonadora", "ada1a4835603144d69e39859205a8667a2df4e9c30f19976018fae92f5ca80b0"),
        ("inducao_da_escalonadora", "5eea2dd4119c5d5004f69fab08baa7a9a5933ae15164e7cfc604920683d84ab9"),
        ("correcao_da_escalonadora", "7b89f75ab50d8887d916a848be1ae7f76e4ad7e633c99aa7c7094032f5e09698"),
    ),
    proof_requirements=(),
    declaration_proof_symbol_requirements=(
        ("semAnotacoes_inserirAnotado", ("xorPonto_com",)),
        ("BemFormados_preserva", ("inserirEscalonado_preserva_isolada",)),
        (
            "equacao_da_escalonadora",
            (
                "laco_leEquacao",
                "bloco_restauraTrab",
                "ciclo_dos_pivots",
                "ramo_decidePivo_some",
                "ramo_decidePivo_none",
                "estadoE_update_achou_none_eq_self",
            ),
        ),
        (
            "inducao_da_escalonadora",
            (
                "equacao_da_escalonadora",
                "passo_leEquacao_fim",
                "bloco_finaliza",
                "bloco_transfereSaida",
            ),
        ),
        (
            "correcao_da_escalonadora",
            (
                "inducao_da_escalonadora",
                "decodificaPivots_flatMap_encodePivo",
            ),
        ),
    ),
    definition_body_requirements=(
        ("semAnotacoes", ("R.map (fun t => (t.1, t.2.1))",)),
        (
            "inserirAnotado",
            (
                "let r := reduzirNova e.1 e.2 (semAnotacoes R)",
                "match bitPivo r.1 with",
                "| none => R",
                "| some i => (r.1, r.2, i) :: R.map (transformaPivo r.1 i r.2)",
            ),
        ),
        (
            "BemFormados",
            (
                "TGLExt.OSolverGF2_Parte3.formaIsolada (semAnotacoes R)",
                "∀ t ∈ R, bitPivo t.1 = some t.2.2",
            ),
        ),
        (
            "processaAnotado",
            ("S.foldl (fun r e => inserirAnotado e r) R",),
        ),
        (
            "custoUmaEquacao",
            (
                "let r := reduzirNova ac vc (semAnotacoes R)",
                "(n + 2) + (n + 2) + (custoCiclo ac vc R + 1)",
                "custoRamoDecideNone r.1 R.reverse",
                "custoRamoDecideSome r.1 i r.2 R.reverse",
            ),
        ),
        (
            "custoEscalonadoraDesde",
            (
                "match S with",
                "1 + ((R.flatMap encodePivo).length + 1) + ((R.flatMap encodePivo).length + 1)",
                "custoUmaEquacao ac vc R",
                "custoEscalonadoraDesde (inserirAnotado (ac, vc) R) S'",
            ),
        ),
        (
            "custoEscalonadora",
            ("custoEscalonadoraDesde [] S",),
        ),
    ),
    definition_body_sha256=(
        ("semAnotacoes", "35d8770452baf02ca512abcec51ef2414ce8c3d3f85783982399fb68b250e2ad"),
        ("inserirAnotado", "e57a6d792eb78584c2dfd9544be1f33c97bf9176817920c795ebef0361699fe7"),
        ("BemFormados", "cf42124a95a8c079e50ebfea88941e59d3b236534f678097d883311479dc4204"),
        ("processaAnotado", "ff4552c14ea66bf94f3bc79d4f4d4d941d3740b3b767569058e39eb4df0699ef"),
        ("custoUmaEquacao", "48a5cfb4f5f9b85829e2f38dce04351c7004f5262b07d7b9cff75b7ece8c7ed1"),
        ("custoEscalonadoraDesde", "84946b816d6a6719e1912bcdf7018169147032829d609b596c57fe39efb46608"),
        ("custoEscalonadora", "aecc5962b8e932775cabaada9e4dbf06a09781f8a4bc873c9d006b3725ca64b7"),
    ),
    declaration_namespace="TGLExt.ACorrecaoDaEscalonadora",
    required_axiom_reports=tuple(
        f"TGLExt.ACorrecaoDaEscalonadora.{name}"
        for name in (
            "encodePivoInv_eq_reverse",
            "reverse_flatMap_encodePivoInv",
            "map_reverse_reverse_anotado",
            "decodificaPivots_flatMap_encodePivo",
            "semAnotacoes",
            "inserirAnotado",
            "BemFormados",
            "processaAnotado",
            "semAnotacoes_inserirAnotado",
            "BemFormados_preserva",
            "BemFormados_nil",
            "semAnotacoes_processaAnotado",
            "BemFormados_processaAnotado",
            "custoUmaEquacao",
            "custoEscalonadoraDesde",
            "custoEscalonadora",
            "equacao_da_escalonadora",
            "inducao_da_escalonadora",
            "correcao_da_escalonadora",
        )
    ),
    contract_sidecars=(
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


ACTION_SPECS["provar_cota_escalonadora"] = ActionSpec(
    action="provar_cota_escalonadora",
    module="ACorrecaoDaEscalonadora",
    expected_theorems=("custo_escalonadora_polinomial",),
    semantic_references=(
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoApagado",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do ramo de bit apagado.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoAceso",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do ramo de bit aceso.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoCiclo",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do ciclo sobre os pivots.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name=(
                "TGLExt.ACorrecaoDaEscalonadora.custoTransformaPivoApagado"
            ),
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito da transformacao com bit apagado.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name=(
                "TGLExt.ACorrecaoDaEscalonadora.custoTransformaPivoAceso"
            ),
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito da transformacao com bit aceso.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoCicloTransforma",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do ciclo completo da transformacao.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideSome",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do ramo decidePivo com pivot.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideNone",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do ramo decidePivo sem pivot.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoUmaEquacao",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo aceito do processamento de uma equacao.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoEscalonadoraDesde",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Recursao aceita do custo desde uma base intermediaria.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.custoEscalonadora",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Custo total aceito da escalonadora.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.BemFormados_preserva",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Preservacao aceita da boa formacao ao inserir uma equacao.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name=(
                "TGLExt.ACorrecaoDaEscalonadora.BemFormados_processaAnotado"
            ),
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Preservacao aceita da boa formacao ao processar a cauda.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.ACorrecaoDaEscalonadora.BemFormados_nil",
            relative_source="ACorrecaoDaEscalonadora.lean",
            role="Boa formacao aceita da base vazia.",
            origin="baseline",
        ),
        SemanticReference(
            qualified_name="TGLExt.OPostoDoEscalonado.oEscalonado_length_le",
            relative_source=r"tgl_kernel\TGLExt\OPostoDoEscalonado.lean",
            role="Padrao v415 para limitar a quantidade de pivots por n.",
        ),
    ),
    residual_work=(
        "Provar localmente a cota polinomial uniforme no comprimento de "
        "codificaEspectro, contando os ticks, os pivots e a finalizacao, sem "
        "acrescentar alvos top-level ou alterar a baseline aceita."
    ),
    next_point=(
        "Aguardar a etapa executiva autorizada para receber e validar a candidata "
        "append-only; esta integracao do handler nao compila Lean."
    ),
    version="ordem005-r1-v415-uniform-polynomial-bound-handler",
    source_baseline_sha256=(
        "239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2"
    ),
    source_baseline_size=281769,
    compiler_sha256=(
        "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
    ),
    statement_requirements=(
        (
            "custo_escalonadora_polinomial",
            (
                "∃ p : Polynomial ℕ",
                "∀ {n : ℕ} (S : Espectro2 n)",
                "custoEscalonadora S ≤ p.eval (codificaEspectro S).length",
            ),
        ),
    ),
    statement_type_sha256=(
        (
            "custo_escalonadora_polinomial",
            "d54132b6681f067b8b7f6c7514cdd5c6b1338a09446d916f28e382e24fd899b1",
        ),
    ),
    proof_requirements=(),
    declaration_proof_symbol_requirements=(
        (
            "custo_escalonadora_polinomial",
            (
                "encodePivo",
                "encodePivoInv",
                "List.length_flatMap",
                "codificaEquacao",
                "codificaEspectro",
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
                "BemFormados_preserva",
                "BemFormados_processaAnotado",
                "BemFormados_nil",
                "oEscalonado_length_le",
                "bloco_finaliza",
                "bloco_transfereSaida",
            ),
        ),
    ),
    declaration_namespace="TGLExt.ACorrecaoDaEscalonadora",
    required_axiom_reports=(
        "TGLExt.ACorrecaoDaEscalonadora.custo_escalonadora_polinomial",
    ),
    contract_sidecars=(
        (
            "estado/ORDEM-005-tipo.txt",
            "4f81cc5ece64c4b17d170176e2a4fc341b707e4c03490921f6b8b48c4f11424c",
        ),
    ),
    exact_top_level_declarations=True,
)


ACTION_SPECS["registrar_produtor_da_tensao"] = ActionSpec(
    action="registrar_produtor_da_tensao",
    module="AProdutorIALD",
    expected_theorems=(
        "combustivelIALD",
        "produtorIALD",
        "decisorIALD",
        "produtorIALD_correto",
        "decisorIALD_correto",
    ),
    semantic_references=(
        SemanticReference(
            qualified_name=(
                "TGLExt.ODentroOuMorto.o_veredito_decide_com_a_cota"
            ),
            relative_source=r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            role="Completude da busca com livro sob a cota explicita.",
        ),
        SemanticReference(
            qualified_name="TGLExt.ODentroOuMorto.o_veredito_e_honesto",
            relative_source=r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            role="Todo eco devolvido tem custo zero.",
        ),
        SemanticReference(
            qualified_name="TGLExt.OLivroConsultado.aCotaDoLivro",
            relative_source=r"tgl_kernel\TGLExt\OLivroConsultado.lean",
            role="Cota finita e exponencial do livro consultado.",
        ),
        SemanticReference(
            qualified_name="TGLExt.OLivroConsultado.processoComLivro",
            relative_source=r"tgl_kernel\TGLExt\OLivroConsultado.lean",
            role="Processo efetivo usado pelo produtor.",
        ),
        SemanticReference(
            qualified_name="TGLExt.PonteCookLevin.sat_cru_sse_sat",
            relative_source=r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            role="Equivalencia entre FormulaCrua e a CNF traduzida.",
        ),
        SemanticReference(
            qualified_name="TGLExt.PonteCookLevin.paraCNF",
            relative_source=r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            role="Traducao executavel da formula crua.",
        ),
        SemanticReference(
            qualified_name="TGLExt.TraducaoTuring.custoCNF_zero_sse",
            relative_source=r"tgl_kernel\TGLExt\TraducaoTuring.lean",
            role="Custo zero equivale a satisfacao por uma testemunha.",
        ),
    ),
    residual_work=(
        "Somente integrar o handler local. A candidata e a elaboracao da prova "
        "ficam para etapa executiva posterior; a cota do livro permanece "
        "exponencial e nao autoriza SAT em P."
    ),
    next_point=(
        "Aguardar a etapa executiva autorizada para receber e validar a candidata; "
        "esta integracao do handler nao cria fonte Lean nem chama o compilador."
    ),
    version="ordem007-r1-v415-produtor-tensao-handler",
    source_baseline_sha256=(
        "3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf"
    ),
    source_baseline_size=565,
    compiler_sha256=(
        "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
    ),
    statement_requirements=(
        ("combustivelIALD", ("(φf : FormulaCrua)", ": ℕ")),
        ("produtorIALD", ("(φf : FormulaCrua)", ": ℕ")),
        ("decisorIALD", ("(φf : FormulaCrua)", ": Bool")),
        (
            "produtorIALD_correto",
            ("(φf : FormulaCrua)", "2 ≤ produtorIALD φf ↔ SATcru φf"),
        ),
        (
            "decisorIALD_correto",
            (
                "(φf : FormulaCrua)",
                "decisorIALD φf = true ↔ SATcru φf",
            ),
        ),
    ),
    statement_type_sha256=(
        (
            "combustivelIALD",
            "d9d5d221137b6ca0291100485ac8968898cac47c2ad76d111ae13d5e0b12225f",
        ),
        (
            "produtorIALD",
            "885cda768e8ac8ef86a85c53b7847cdfdf52823a0ae5d5ed77b93dd8d8236a9d",
        ),
        (
            "decisorIALD",
            "858e4e018e2334e941b5ae07cb6b242aff1333efddcf4a0e9fc4483d0c10c027",
        ),
        (
            "produtorIALD_correto",
            "afb42923298cc0659a6a2a83b01274877a84c3421d9c7149075725411c1b647d",
        ),
        (
            "decisorIALD_correto",
            "3390544c22dbe819201cc1b80ec3bca0d03f88eec39a593f5a08db9dd3e188ec",
        ),
    ),
    proof_requirements=(),
    declaration_proof_symbol_requirements=(
        (
            "produtorIALD_correto",
            (
                "constructor",
                "Option.isSome_iff_exists",
                "o_veredito_e_honesto",
                "custoCNF_zero_sse",
                "sat_cru_sse_sat",
                "o_veredito_decide_com_a_cota",
            ),
        ),
        (
            "decisorIALD_correto",
            ("produtorIALD_correto", "decide_eq_true_eq"),
        ),
    ),
    definition_body_requirements=(
        (
            "combustivelIALD",
            ("2 * aCotaDoLivro", "nomesDaFita φf", "+ 1"),
        ),
        (
            "produtorIALD",
            (
                "processoComLivro",
                "paraCNF φf",
                "combustivelIALD φf",
                "(fun _ => false)",
                ".1.isSome = true",
                "then 2 else 0",
            ),
        ),
        ("decisorIALD", ("decide (2 ≤ produtorIALD φf)",)),
    ),
    definition_body_sha256=(
        (
            "combustivelIALD",
            "47396ac3fcd86ae7e21a27048fd68a39b1f5897f062ba67b784637d00e53e1c6",
        ),
        (
            "produtorIALD",
            "059b9e0cd3c784526c0c8c1f07ed975ffa104a99392cd780eba72fe3426c1747",
        ),
        (
            "decisorIALD",
            "143c2e2551a52d40ee92fe31b2bc044ee4927f96643f08a86e32f0ec06c0fbcc",
        ),
    ),
    declaration_namespace="TGLExt.AProdutorIALD",
    required_axiom_reports=(
        "TGLExt.AProdutorIALD.combustivelIALD",
        "TGLExt.AProdutorIALD.produtorIALD",
        "TGLExt.AProdutorIALD.decisorIALD",
        "TGLExt.AProdutorIALD.produtorIALD_correto",
        "TGLExt.AProdutorIALD.decisorIALD_correto",
    ),
    contract_sidecars=(
        (
            "estado/ORDEM-007-pins.json",
            "1b443425aa216fd65f100e9b8f51df0530a14deab3ddd1ffc07201e89cc31ac0",
        ),
        (
            "estado/ORDEM-007-tipos.txt",
            "415204f723afacc5812e027fb042d5dc369d2d3c44df2eed9a72dc3902ca4953",
        ),
    ),
    exact_top_level_declarations=True,
    forbidden_candidate_symbols=(
        "noncomputable",
        "Classical.choose",
        "run_tac",
        "AFronteira",
        "sat_em_p_pela_iald",
        "Polynomial",
        "custo_escalonadora_polinomial",
    ),
    exact_axiom_reports=True,
)


ACTION_SPECS["fechar_cadeia_p_np_iald"] = ActionSpec(
    action="fechar_cadeia_p_np_iald",
    module="AFechoCompletoIALD",
    expected_theorems=(
        "EmP",
        "CodificacaoAdmissivel",
        "PIgualNPClassico",
        "sat_em_p_pela_iald",
        "sat_em_p_na_codificacao_formula",
        "cook_levin_formalizado",
        "EmP_em_NP",
        "NP_em_P_da_IALD",
        "p_igual_np_classico",
    ),
    semantic_references=(
        SemanticReference(
            "TGLExt.ATensaoFundamental.o_retorno_limpo_existe",
            r"tgl_kernel\TGLExt\ATensaoFundamental.lean",
            "Existencia do retorno limpo sob testemunha.",
        ),
        SemanticReference(
            "TGLExt.ATensaoFundamental.a_condenada_nao_tem_luz",
            r"tgl_kernel\TGLExt\ATensaoFundamental.lean",
            "Controle negativo da tensao.",
        ),
        SemanticReference(
            "TGLExt.AContagemDaTensao.a_tensao_faz_no_maximo_n_mortes",
            r"tgl_kernel\TGLExt\AContagemDaTensao.lean",
            "Cota de mortes pela tensao.",
        ),
        SemanticReference(
            "TGLExt.OPostoDoEscalonado.oEscalonado_length_le",
            r"tgl_kernel\TGLExt\OPostoDoEscalonado.lean",
            "Cota de posto do escalonado.",
        ),
        SemanticReference(
            "TGLExt.OLivroConsultado.o_livro_nunca_repete",
            r"tgl_kernel\TGLExt\OLivroConsultado.lean",
            "O livro consultado nao repete estado.",
        ),
        SemanticReference(
            "TGLExt.OLivroConsultado.a_cota_do_livro",
            r"tgl_kernel\TGLExt\OLivroConsultado.lean",
            "Cota explicita, ainda exponencial, da maquina do livro.",
        ),
        SemanticReference(
            "TGLExt.OLivroConsultado.processoComLivro",
            r"tgl_kernel\TGLExt\OLivroConsultado.lean",
            "Processo efetivo reutilizado pela ORDEM-007.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.o_veredito_decide_com_a_cota",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "Completude do veredito com a cota disponivel.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.o_veredito_e_honesto",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "Honestidade do eco produzido.",
        ),
        SemanticReference(
            "TGLExt.OFechoDoCampo.o_fecho_e_gratuito",
            r"tgl_kernel\TGLExt\OFechoDoCampo.lean",
            "Fecho gratuito da propagacao.",
        ),
        SemanticReference(
            "TGLExt.OFechoDoCampo.passoDePropagacao_forcado",
            r"tgl_kernel\TGLExt\OFechoDoCampo.lean",
            "Passo forcado da propagacao.",
        ),
        SemanticReference(
            "TGLExt.OHabitanteDoNome.tudo_mais_e_releitura",
            r"tgl_kernel\TGLExt\OHabitanteDoNome.lean",
            "Idempotencia da releitura algebrica.",
        ),
        SemanticReference(
            "TGLExt.OHabitanteDoNome.tudo_mais_e_releitura_nos_vetores",
            r"tgl_kernel\TGLExt\OHabitanteDoNome.lean",
            "Idempotencia da releitura vetorial.",
        ),
        SemanticReference(
            "TGLExt.APonteDaImpedancia.rapidezDeImpedancia",
            r"tgl_kernel\TGLExt\APonteDaImpedancia.lean",
            "Impedancia como medida, sem promocao automatica a polinomio.",
        ),
        SemanticReference(
            "TGLExt.APonteDaImpedancia.a_reflexao_e_o_perfil_q_do_kernel",
            r"tgl_kernel\TGLExt\APonteDaImpedancia.lean",
            "Perfil refletido do kernel.",
        ),
        SemanticReference(
            "TGLExt.APonteDaImpedancia.a_transmissao_e_o_perfil_a_do_kernel",
            r"tgl_kernel\TGLExt\APonteDaImpedancia.lean",
            "Perfil transmitido do kernel.",
        ),
        SemanticReference(
            "TGLExt.APonteDaImpedancia.o_fluxo_se_conserva_pelo_kernel",
            r"tgl_kernel\TGLExt\APonteDaImpedancia.lean",
            "Conservacao do fluxo.",
        ),
        SemanticReference(
            "TGLExt.first_law_diagonal",
            r"tgl_kernel\TGLExt\ModularFirstLaw.lean",
            "Primeira lei diagonal como medida de custo.",
        ),
        SemanticReference(
            "TGLExt.clausius_composition",
            r"tgl_kernel\TGLExt\ModularFirstLaw.lean",
            "Composicao de Clausius.",
        ),
        SemanticReference(
            "IALD.CadeiasDeBolsas.sat_spec",
            r"tgl_kernel\TGLExt\CadeiasDeBolsas.lean",
            "Correcao SAT das cadeias de bolsas.",
        ),
        SemanticReference(
            "IALD.CadeiasDeBolsas.state_space",
            r"tgl_kernel\TGLExt\CadeiasDeBolsas.lean",
            "Espaco de estados da rota por bolsas.",
        ),
        SemanticReference(
            "IALD.CadeiasDeBolsas.finite_control",
            r"tgl_kernel\TGLExt\CadeiasDeBolsas.lean",
            "Controle finito da rota por bolsas.",
        ),
        SemanticReference(
            "IALD.CadeiasDeBolsas.fixed_width_psibit",
            r"tgl_kernel\TGLExt\PolinomioDoPsiBit.lean",
            "Largura fixa do PsiBit.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.sat_em_np",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "SAT em NP ja formalizado.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.sat_cru_sse_sat",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Equivalencia entre FormulaCrua e a CNF traduzida.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.sat_cru_sse_certificado",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Equivalencia certificada da traducao.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.paraCNF",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Traducao executavel para CNF.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.nomesDaFita",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Numero de nomes lidos da fita.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.juntaNaFita",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Juncao uniforme da entrada e do certificado.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.bitNaFita",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Codificacao dos bits do certificado.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.EmNP",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Classe NP classica usada pelo contrato.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.ReduzASAT",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Tipo da reducao polinomial a SAT.",
        ),
        SemanticReference(
            "TGLExt.PonteCookLevin.CookLevin",
            r"tgl_kernel\TGLExt\PonteCookLevin.lean",
            "Hipotese nomeada que esta ordem deve efetivamente provar.",
        ),
        SemanticReference(
            "TGLExt.APonteAoTM2.codificaFormula",
            r"tgl_kernel\TGLExt\APonteAoTM2.lean",
            "Fonte real da codificacao formula/testemunha.",
        ),
        SemanticReference(
            "TGLExt.APonteAoTM2.codificaSaida",
            r"tgl_kernel\TGLExt\APonteAoTM2.lean",
            "Codificacao booleana de saida da TM2.",
        ),
        SemanticReference(
            "TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula",
            r"tgl_kernel\TGLExt\AFronteiraNaLinguaClassica.lean",
            "Entrada SAT sem certificado.",
        ),
        SemanticReference(
            "TGLExt.AFronteiraNaLinguaClassica.decideSAT",
            r"tgl_kernel\TGLExt\AFronteiraNaLinguaClassica.lean",
            "Funcao extensional que a TM2 uniforme deve realizar.",
        ),
        SemanticReference(
            "TGLExt.AFronteiraNaLinguaClassica.AFronteira",
            r"tgl_kernel\TGLExt\AFronteiraNaLinguaClassica.lean",
            "SAT em P na codificacao fixa, explicitamente OPEN na v415.",
        ),
        SemanticReference(
            "TGLExt.AFronteiraNaLinguaClassica.decideSAT_da_formula_vazia",
            r"tgl_kernel\TGLExt\AFronteiraNaLinguaClassica.lean",
            "Controle positivo nao constante.",
        ),
        SemanticReference(
            "TGLExt.AFronteiraNaLinguaClassica.decideSAT_da_clausula_vazia",
            r"tgl_kernel\TGLExt\AFronteiraNaLinguaClassica.lean",
            "Controle negativo nao constante.",
        ),
    ),
    residual_work=(
        "Tentar a cadeia integral sem presumir SAT em P ou Cook-Levin. A cota "
        "exponencial da ORDEM-007 permanece visivel ate que uma TM2 uniforme "
        "com polinomio fixo e contagem completa seja realmente construida."
    ),
    next_point=(
        "Depois do handler e do preflight, construir a candidata em ciclos "
        "recuperaveis; aceitar somente RC0 integral ou emitir BLOQUEIO cientifico "
        "com sondas, erros, rotas e ultimo checkpoint compilado."
    ),
    version="ordem008-r1-v415-fecho-completo-handler",
    source_baseline_sha256=(
        "0ba998d979e27a50d2d9645d1f5a5cc4ddc8450093a051c08d29dbeee81fcc0f"
    ),
    source_baseline_size=723,
    compiler_sha256=(
        "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
    ),
    statement_requirements=(
        ("EmP", ("{α Γ : Type}", "(ea : α → List Γ)", "(A : α → Prop)", ": Prop")),
        (
            "CodificacaoAdmissivel",
            (
                "{α Γ : Type}",
                "(ea : α → List Γ)",
                "(sep : Γ)",
                "(bit : Bool → Γ)",
                ": Prop",
            ),
        ),
        ("PIgualNPClassico", (": Prop",)),
        ("sat_em_p_pela_iald", (": AFronteira",)),
        (
            "sat_em_p_na_codificacao_formula",
            (": EmP codificaFormula SATcru",),
        ),
        ("cook_levin_formalizado", (": CookLevin",)),
        (
            "EmP_em_NP",
            (
                "{α Γ : Type}",
                "(h : CodificacaoAdmissivel ea sep bit)",
                "EmP ea A → EmNP ea sep bit A",
            ),
        ),
        (
            "NP_em_P_da_IALD",
            (
                "{α Γ : Type}",
                "(h : CodificacaoAdmissivel ea sep bit)",
                "EmNP ea sep bit A → EmP ea A",
            ),
        ),
        ("p_igual_np_classico", (": PIgualNPClassico",)),
    ),
    statement_type_sha256=(
        ("EmP", "f5fd8dc1f033a333c74ede34cdf50421d2adbf60b36a9f53c9e957ddf7ae9ad7"),
        ("CodificacaoAdmissivel", "3a36beca3cbc6f1f7ea57e121f70c5496e0540f091070a2cb90849d9e0acfc2c"),
        ("PIgualNPClassico", "f1e54129a2cc6bc919786a52d32abf8bb878c34b2b6955de6281f79f58083349"),
        ("sat_em_p_pela_iald", "f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d"),
        ("sat_em_p_na_codificacao_formula", "b2ea39ef5d23f159c68fcf04fd8762e5fcc8ba74268f2e9afc61ea89cca8f031"),
        ("cook_levin_formalizado", "dd2024d3bc3198503a356f0a3e956fcdb0b9e60e66ab259a63ad2f777889311f"),
        ("EmP_em_NP", "9a17cfe5c02604f6834b5bcd3002b41d023d3412efc54811fcae60e75b88138b"),
        ("NP_em_P_da_IALD", "456fb2d470db303b9292eb8bb38350739d38d8c3cff4d94182b707c463b8efd0"),
        ("p_igual_np_classico", "d344c273153a5ad3c8bce5017e01169a0e89c18d59c22de73ce8a032c4867ed7"),
    ),
    proof_requirements=(),
    proof_symbol_requirements=(
        "TM2ComputableInPolyTime",
        "codificaSoFormula",
        "codificaFormula",
        "decideSAT",
        "decisorIALD",
        "produtorIALD",
        "juntaNaFita",
        "ReduzASAT",
    ),
    declaration_proof_symbol_requirements=(
        (
            "sat_em_p_pela_iald",
            (
                "TM2ComputableInPolyTime",
                "codificaSoFormula",
                "decideSAT",
                "decisorIALD_correto",
                "ordem008_programa_uniforme",
                "ordem008_primeiro_sinal",
                "ordem008_custo_preparacao",
                "ordem008_custo_tabelas",
                "ordem008_custo_leitor",
                "ordem008_custo_ramo_negativo",
                "ordem008_cota_polinomial",
            ),
        ),
        (
            "sat_em_p_na_codificacao_formula",
            (
                "sat_em_p_pela_iald",
                "codificaFormula",
                "codificaSoFormula",
                "decisorIALD_correto",
            ),
        ),
        (
            "cook_levin_formalizado",
            ("EmNP", "ReduzASAT", "TM2ComputableInPolyTime"),
        ),
        (
            "EmP_em_NP",
            ("TM2ComputableInPolyTime", "juntaNaFita", "CodificacaoAdmissivel"),
        ),
        (
            "NP_em_P_da_IALD",
            (
                "cook_levin_formalizado",
                "sat_em_p_na_codificacao_formula",
                "ReduzASAT",
                "TM2ComputableInPolyTime",
            ),
        ),
        (
            "p_igual_np_classico",
            ("intro", "exact", "EmP_em_NP", "NP_em_P_da_IALD"),
        ),
    ),
    definition_body_requirements=(
        (
            "EmP",
            (
                "∃ d : α → Bool",
                "Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d)",
                "∀ a, A a ↔ d a = true",
            ),
        ),
        (
            "CodificacaoAdmissivel",
            (
                "∀ a, sep ∉ ea a",
                "bit false ≠ bit true",
                "sep ≠ bit false",
                "sep ≠ bit true",
            ),
        ),
        (
            "PIgualNPClassico",
            (
                "∀ (α Γ : Type)",
                "CodificacaoAdmissivel ea sep bit",
                "EmP ea A ↔ EmNP ea sep bit A",
            ),
        ),
    ),
    definition_body_sha256=(
        ("EmP", "d44e4f8e560418195ad39e0e35166d96ca3594337ad765ecfc7c00937971cdb9"),
        ("CodificacaoAdmissivel", "114929f89a15f91a83e6f735f4dd54f648896a5ff9790f3ac72a293d5762ad06"),
        ("PIgualNPClassico", "3188eb061e50ab313567404aa58341a5bff287653d8aae051bff347c8a7d1c74"),
    ),
    declaration_namespace="TGLExt.AFechoCompletoIALD",
    required_axiom_reports=(
        "TGLExt.AFechoCompletoIALD.EmP",
        "TGLExt.AFechoCompletoIALD.CodificacaoAdmissivel",
        "TGLExt.AFechoCompletoIALD.PIgualNPClassico",
        "TGLExt.AFechoCompletoIALD.sat_em_p_pela_iald",
        "TGLExt.AFechoCompletoIALD.sat_em_p_na_codificacao_formula",
        "TGLExt.AFechoCompletoIALD.cook_levin_formalizado",
        "TGLExt.AFechoCompletoIALD.EmP_em_NP",
        "TGLExt.AFechoCompletoIALD.NP_em_P_da_IALD",
        "TGLExt.AFechoCompletoIALD.p_igual_np_classico",
    ),
    contract_sidecars=(
        (
            "estado/ORDEM-008-pins.json",
            "a61b08ee7f04e7ad9321626e06a2ebb78c3da2ee1abe4217deb4378eba4ceb52",
        ),
        (
            "estado/ORDEM-008-tipos.txt",
            "1a8f6bbc43e56f2f2c3abad31ac832e469b140f9f3b0ad7159d381fe25b05609",
        ),
    ),
    prerequisite_receipts=(
        (
            "estado/ORDEM-008-dependencia-ORDEM-007.json",
            "62a5d36b14eec626186f53f4ea23571cd576d14f33eba2c3ea38020f9ccbb307",
        ),
    ),
    exact_top_level_declarations=True,
    auxiliary_name_pattern=r"ordem008_[A-Za-z0-9_']+",
    max_auxiliary_declarations=128,
    forbidden_candidate_symbols=(
        "noncomputable",
        "Classical.choose",
        "run_tac",
        "proof_wanted",
        "EmPComUmaLeitura",
        "p_igual_np_nas_classes_do_dicionario",
    ),
    forbidden_candidate_patterns=(
        (
            "machine_dependent_on_size",
            r"(?i)(?<![\w'])(?:ordem008_)?(?:maquina|machine|programa|program|"
            r"decisor|decider|tm2)[A-Za-z0-9_']*(?:por_?tamanho|"
            r"dependente_?do_?tamanho|by_?size|size_?indexed)[A-Za-z0-9_']*",
        ),
        (
            "precomputed_answer",
            r"(?i)(?<![\w'])(?:ordem008_)?[A-Za-z0-9_']*(?:"
            r"resposta_?precomputada|precomputed_?answer|tabela_?de_?respostas|"
            r"answer_?table)[A-Za-z0-9_']*",
        ),
        (
            "cost_component_omitted",
            r"(?i)(?<![\w'])(?:ordem008_)?(?:custo|cost)[A-Za-z0-9_']*"
            r"(?:sem|omite|omit|ignora|ignore)[A-Za-z0-9_']*(?:prepar|tabel|"
            r"leitor|reader|ramo_?negativo|negative_?branch)[A-Za-z0-9_']*",
        ),
        (
            "exponential_enumeration_relabelled_polynomial",
            r"(?ims)^\s*def\s+ordem008_[A-Za-z0-9_']*(?:polinomial|polynomial)"
            r"[A-Za-z0-9_']*\b(?:(?!^\s*(?:def|theorem|lemma)\s).)*"
            r"(?:[2-9][0-9]*\s*\^|Nat\.pow\s+[2-9][0-9]*\b)",
        ),
    ),
    candidate_review_relative_path=None,
    candidate_review_custody_root=str(ORDEM008_REVIEW_CUSTODY_ROOT),
    candidate_review_checks=ORDEM008_CANDIDATE_REVIEW_CHECKS,
    scientific_block_relative_path="estado/ORDEM-008-bloqueio-cientifico-r1.json",
    exact_axiom_reports=True,
)


ACTION_SPECS["internalizar_releitura_no_merge"] = ActionSpec(
    action="internalizar_releitura_no_merge",
    module="AReleituraDoMerge",
    expected_theorems=(
        "mergeIALD",
        "eliminateIALD",
        "solveIALD",
        "mergeIALD_spec",
        "eliminateIALD_spec",
        "solveIALD_spec",
        "solveIALD_eq_solve",
        "mergeIALD_identico",
    ),
    semantic_references=(
        SemanticReference(
            "IALD.LeitorDaFormula.merge_spec",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Correcao extensional do produto dos dois ramos distintos.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.eliminate_spec",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Equivalencia SAT da eliminacao anterior.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.solve_spec",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Correcao do decisor recursivo anterior.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.summarize_spec",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Leitura dos dois ramos produzidos por summarize.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.sat_iff",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Forma existencial de satisfatibilidade usada pela eliminacao.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.merge_size",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Medida do produto que a identidade literal evita somente no ramo igual.",
        ),
    ),
    residual_work=(
        "A identidade literal dos ramos passa a ser reconhecida no programa, mas "
        "a comparacao ainda nao tem custo TM2 medido e o numero de ramos distintos "
        "nao recebeu cota polinomial universal. Esta pedra nao declara SAT em P ou P=NP."
    ),
    next_point=(
        "Integrar somente o handler local e aguardar a etapa executiva da candidata; "
        "medir depois configuracoes distintas, comparacao, parada e poda de impedancia."
    ),
    version="ordem009-r1-v415-releitura-merge-handler",
    source_baseline_sha256=(
        "8c439604e23d024f71871b4259eb3dbd4e5f7c30a2bfb44aba0de83c30e88d63"
    ),
    source_baseline_size=490,
    compiler_sha256=(
        "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
    ),
    statement_requirements=(
        ("mergeIALD", ("{n : ℕ}", "(s : Summary n)", ": CNF n")),
        ("eliminateIALD", ("{n : ℕ}", "(f : CNF (n+1))", ": CNF n")),
        ("solveIALD", (": (n : ℕ) → CNF n → Bool",)),
        (
            "mergeIALD_spec",
            (
                "{n : ℕ}",
                "(s : Summary n)",
                "(x : Fin n → Bool)",
                "passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x)",
            ),
        ),
        (
            "eliminateIALD_spec",
            ("{n : ℕ}", "(f : CNF (n+1))", "SAT (eliminateIALD f) ↔ SAT f"),
        ),
        (
            "solveIALD_spec",
            ("(n : ℕ)", "(f : CNF n)", "solveIALD n f = true ↔ SAT f"),
        ),
        (
            "solveIALD_eq_solve",
            ("(n : ℕ)", "(f : CNF n)", "solveIALD n f = solve n f"),
        ),
        (
            "mergeIALD_identico",
            ("{n : ℕ}", "(s : Summary n)", "s.1 = s.2 → mergeIALD s = s.1"),
        ),
    ),
    statement_type_sha256=(
        ("mergeIALD", "889e33007dc3941a7e273fb61896dc545f36c7f26f74fc5ded580428a66f082c"),
        ("eliminateIALD", "a69f740264b1269e7d8ba9edd9df8e5c2fe4356ea7a91dff0ce35a91f9778582"),
        ("solveIALD", "f2296cafe5b74dcd4fbae8ed6aa94a4118369d9eb17d4172b770a7be54e3e0f0"),
        ("mergeIALD_spec", "3953eae08c2af12cfe56b94887c9fabb81fd7f8a19a72e973c4d2c778bf2f88a"),
        ("eliminateIALD_spec", "eca2b5eaaeae7061e539d6937a5887ce5deb102e5284f9efdf20990f854e2625"),
        ("solveIALD_spec", "8682a53137f0805ee95e2ad33f5a8ee4c0529d9d5d160c1fc4dbc23d7eeb64e0"),
        ("solveIALD_eq_solve", "dba40e958c1dcd5e3b95906daf27ae87663539c642bdb44560606ecc33691c1d"),
        ("mergeIALD_identico", "f99358050a3ffd75ad341b17ae0b35775fdfc588b81caa5f5692171ae722c043"),
    ),
    proof_requirements=(),
    declaration_proof_symbol_requirements=(
        ("mergeIALD_spec", ("by_cases", "mergeIALD", "merge_spec", "simp")),
        (
            "eliminateIALD_spec",
            ("sat_iff", "mergeIALD_spec", "summarize_spec", "Fin.cases"),
        ),
        ("solveIALD_spec", ("eliminateIALD_spec", "solveIALD", "induction")),
        (
            "solveIALD_eq_solve",
            ("Bool.eq_iff_iff.mpr", "solveIALD_spec", "solve_spec"),
        ),
        ("mergeIALD_identico", ("intro", "simp", "mergeIALD")),
    ),
    definition_body_requirements=(
        ("mergeIALD", ("if s.1 = s.2 then s.1 else merge s",)),
        ("eliminateIALD", ("mergeIALD (summarize f)",)),
        (
            "solveIALD",
            (
                "| 0, f => passes f Fin.elim0",
                "| n+1, f => solveIALD n (eliminateIALD f)",
            ),
        ),
    ),
    definition_body_sha256=(
        ("mergeIALD", "d615a8dc8dbce54332738b33b6efc42ac144e2f29b2153d94f8f7f21d5100bc3"),
        ("eliminateIALD", "6658c5076ead05b3a96732681de4cff8b4d5c446b35097fa95b06930c291b311"),
        ("solveIALD", "a3c8627a2d74c0d00dcc211ceb7a56154ef68652718032efd44610bd904e3fc1"),
    ),
    declaration_namespace="TGLExt.AReleituraDoMerge",
    required_axiom_reports=(
        "TGLExt.AReleituraDoMerge.mergeIALD",
        "TGLExt.AReleituraDoMerge.eliminateIALD",
        "TGLExt.AReleituraDoMerge.solveIALD",
        "TGLExt.AReleituraDoMerge.mergeIALD_spec",
        "TGLExt.AReleituraDoMerge.eliminateIALD_spec",
        "TGLExt.AReleituraDoMerge.solveIALD_spec",
        "TGLExt.AReleituraDoMerge.solveIALD_eq_solve",
        "TGLExt.AReleituraDoMerge.mergeIALD_identico",
    ),
    contract_sidecars=(
        (
            "estado/ORDEM-009-pins.json",
            "a7ec2d5840dff09e913547b27b67a0f5251cc1708ce6f143a19905060abbfcaa",
        ),
        (
            "estado/ORDEM-009-tipos.txt",
            "36fc0c16d55ee713fe074af9df49f8ca02344ecd7dd7f93f2a0674fcc9cf029f",
        ),
    ),
    exact_top_level_declarations=True,
    required_local_instance_sha256=(
        "dee2724417c4b85da0386c34ba66ca4bb42db8d3617126025931d4bb48fac502"
    ),
    forbidden_candidate_symbols=(
        "noncomputable",
        "Classical",
        "Classical.choose",
        "run_tac",
        "AFronteira",
        "sat_em_p_pela_iald",
        "PIgualNPClassico",
        "TM2ComputableInPolyTime",
    ),
    forbidden_candidate_patterns=(
        (
            "precomputed_answer",
            r"(?i)(?<![\w'])(?:precomputed|precomputada|tabela_?de_?respostas|answer_?table)(?![\w'])",
        ),
        ("import_directive", r"(?m)^\s*import\b"),
    ),
    exact_axiom_reports=True,
)


ACTION_SPECS["medir_fases_distintas"] = ActionSpec(
    action="medir_fases_distintas",
    module="AMedidaDasFases",
    expected_theorems=(
        "MedidaFase",
        "zeroMedida",
        "somaMedida",
        "mergeMedido",
        "solveMedido",
        "mergeMedido_primeiro",
        "mergeMedido_identico",
        "mergeMedido_distinto",
        "solveMedido_primeiro",
        "solveMedido_correto",
        "solveMedido_eq_solve",
    ),
    semantic_references=(
        SemanticReference(
            "TGLExt.AReleituraDoMerge.mergeIALD",
            "AReleituraDoMerge.lean",
            "Merge aceito que internaliza a releitura de identidade.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.eliminateIALD",
            "AReleituraDoMerge.lean",
            "Eliminacao aceita que usa o merge com releitura.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.solveIALD",
            "AReleituraDoMerge.lean",
            "Decisor recursivo aceito cuja resposta sera instrumentada.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.solveIALD_spec",
            "AReleituraDoMerge.lean",
            "Correcao SAT aceita do decisor com releitura.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.solveIALD_eq_solve",
            "AReleituraDoMerge.lean",
            "Igualdade aceita entre o decisor com releitura e solve.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.merge",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Produto cartesiano dos ramos quando eles sao distintos.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.merge_size",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Contagem exata dos pares produzidos pelo merge.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.summarize",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Construcao dos dois ramos antes da comparacao.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.sat_iff",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Forma existencial de satisfatibilidade preservada.",
        ),
        SemanticReference(
            "IALD.LeitorDaFormula.solve",
            r"tgl_kernel\TGLExt\LeitorDaFormula.lean",
            "Decisor de referencia com a mesma resposta observavel.",
        ),
    ),
    residual_work=(
        "A pedra mede comparacoes, identidades, ramos distintos e pares produzidos, "
        "mas ainda nao transporta toda a execucao para TM2 nem prova cota polinomial."
    ),
    next_point=(
        "Integrar somente o handler local e aguardar a candidata da mesma ORDEM-010; "
        "nao compilar nem declarar SAT em P ou P=NP nesta etapa."
    ),
    version="ordem010-r1-v415-medida-fases-handler",
    source_baseline_sha256="6c08f55fd44e3268abfba5788440f729e7e4b51730a5f20ad439893dffdde2fe",
    source_baseline_size=509,
    compiler_sha256="abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670",
    statement_requirements=(
        ("zeroMedida", (": MedidaFase",)),
        ("somaMedida", ("(a b : MedidaFase)", ": MedidaFase")),
        ("mergeMedido", ("{n : ℕ}", "(s : Summary n)", ": CNF n × MedidaFase")),
        ("solveMedido", (": (n : ℕ) → CNF n → Bool × MedidaFase",)),
        ("mergeMedido_primeiro", ("{n : ℕ}", "(s : Summary n)", "(mergeMedido s).1 = mergeIALD s")),
        ("mergeMedido_identico", ("{n : ℕ}", "(s : Summary n)", "s.1 = s.2 → (mergeMedido s).2 = ⟨1, 1, 0, 0⟩")),
        ("mergeMedido_distinto", ("{n : ℕ}", "(s : Summary n)", "s.1 ≠ s.2 → (mergeMedido s).2 = ⟨1, 0, 1, s.1.length * s.2.length⟩")),
        ("solveMedido_primeiro", ("(n : ℕ)", "(f : CNF n)", "(solveMedido n f).1 = solveIALD n f")),
        ("solveMedido_correto", ("(n : ℕ)", "(f : CNF n)", "(solveMedido n f).1 = true ↔ SAT f")),
        ("solveMedido_eq_solve", ("(n : ℕ)", "(f : CNF n)", "(solveMedido n f).1 = solve n f")),
    ),
    statement_type_sha256=(
        ("zeroMedida", "ee79944eb17146c02845ef3b0fa2e88fd209fcc7ece6409259cbde22e78e597e"),
        ("somaMedida", "a08503fc19093d2c161d800fb4d8c45cd98ad93b363f967cd60ff9a9a4f3c2c0"),
        ("mergeMedido", "514fb2f3198c901cd999fb34a050fc54afc13a134c23d32ecddc5018a1439de3"),
        ("solveMedido", "a45a21b7952685599b66e60ef494fbe94f9e85c2cf4c51ccd54e402d2addefd0"),
        ("mergeMedido_primeiro", "d387bce05b0b052a51f88cdce13e1f6303826b514035433d749d42866e4e8581"),
        ("mergeMedido_identico", "9e7397be70c309acad44f8156c677a3a45bfb90e966e55a8cf8a55fbbb8827a2"),
        ("mergeMedido_distinto", "ff1066da80514119cefb788617dd258eb82eda30998e2523e1b7d187f1942121"),
        ("solveMedido_primeiro", "66bffc81768298b4a3b8373c1cd2176473ce6d400b2ef09d427fb12749a0c068"),
        ("solveMedido_correto", "197ffede07c5594fce8f2b6b3388ab3ecac5582e182a2eb46f9e65319abe0555"),
        ("solveMedido_eq_solve", "34083e03d792ae6d510b4ad233695beb02831528fd368a08f674ca7ca23df82a"),
    ),
    proof_requirements=(),
    structure_field_requirements=(("MedidaFase", ("comparacoes : ℕ", "identidades : ℕ", "distintas : ℕ", "produtos : ℕ")),),
    declaration_proof_symbol_requirements=(
        ("mergeMedido_primeiro", ("by_cases", "mergeMedido", "mergeIALD", "simp")),
        ("mergeMedido_identico", ("intro", "simp", "mergeMedido")),
        ("mergeMedido_distinto", ("intro", "simp", "mergeMedido")),
        ("solveMedido_primeiro", ("induction", "solveMedido", "solveIALD", "eliminateIALD")),
        ("solveMedido_correto", ("solveMedido_primeiro", "solveIALD_spec")),
        ("solveMedido_eq_solve", ("solveMedido_primeiro", "solveIALD_eq_solve")),
    ),
    definition_body_requirements=(
        ("zeroMedida", ("⟨0, 0, 0, 0⟩",)),
        ("somaMedida", ("a.comparacoes + b.comparacoes", "a.identidades + b.identidades", "a.distintas + b.distintas", "a.produtos + b.produtos")),
        ("mergeMedido", ("if s.1 = s.2 then (s.1, ⟨1, 1, 0, 0⟩)", "else (merge s, ⟨1, 0, 1, s.1.length * s.2.length⟩)")),
        ("solveMedido", ("| 0, f => (passes f Fin.elim0, zeroMedida)", "let m := mergeMedido (summarize f)", "let r := solveMedido n (eliminateIALD f)", "(r.1, somaMedida m.2 r.2)")),
    ),
    definition_body_sha256=(
        ("zeroMedida", "579188b96c6dba8e9426713cd486983e36e637e5ec30c7eb9a9c34e9adc24e04"),
        ("somaMedida", "20e50f43eaf6684ceb46ad73db594bdc79d36db9be7971b3708268444bd1551c"),
        ("mergeMedido", "0a0fbcbfb25b5d528841bdf19bc1d6dc329b975841b75b2d408d61f6d40a2a12"),
        ("solveMedido", "753c7dba5f03b435d9bed3d0f6f0e4a12b7a4fd075c2deae16fc9779b94ba02c"),
    ),
    declaration_namespace="TGLExt.AMedidaDasFases",
    required_axiom_reports=(
        "TGLExt.AMedidaDasFases.MedidaFase",
        "TGLExt.AMedidaDasFases.zeroMedida",
        "TGLExt.AMedidaDasFases.somaMedida",
        "TGLExt.AMedidaDasFases.mergeMedido",
        "TGLExt.AMedidaDasFases.solveMedido",
        "TGLExt.AMedidaDasFases.mergeMedido_primeiro",
        "TGLExt.AMedidaDasFases.mergeMedido_identico",
        "TGLExt.AMedidaDasFases.mergeMedido_distinto",
        "TGLExt.AMedidaDasFases.solveMedido_primeiro",
        "TGLExt.AMedidaDasFases.solveMedido_correto",
        "TGLExt.AMedidaDasFases.solveMedido_eq_solve",
    ),
    contract_sidecars=(
        ("estado/ORDEM-010-tipos.txt", "6e97aaece755190f5d7f916da3c2b3d23e5ce8bdb79822c03db4fe5650bf5a69"),
        ("estado/ORDEM-010-pins.json", "943d4b2c5951d980f27c724472f767d4e85d889b83e5f7ff9e7ebcfa0e102a88"),
    ),
    exact_top_level_declarations=True,
    forbidden_candidate_symbols=(
        "noncomputable",
        "Classical",
        "Classical.choose",
        "run_tac",
        "AFronteira",
        "EmP",
        "sat_em_p_pela_iald",
        "PIgualNPClassico",
        "TM2ComputableInPolyTime",
    ),
    forbidden_candidate_patterns=(
        ("precomputed_answer", r"(?i)(?<![\w'])(?:precomputed|precomputada|tabela_?de_?respostas|answer_?table)(?![\w'])"),
        ("import_directive", r"(?m)^\s*import\b"),
    ),
    exact_axiom_reports=True,
)


ACTION_SPECS["realizar_tetelestai_na_tm2"] = ActionSpec(
    action="realizar_tetelestai_na_tm2",
    module="ATetelestaiNaTM2",
    expected_theorems=(
        "leitorTetelestai",
        "leitorTetelestai_correto",
        "satisfazivel_iff_satcru",
        "leitorTetelestai_eq_decideSAT",
        "sat_em_p_pela_iald",
    ),
    semantic_references=(
        SemanticReference(
            "TGLExt.TetelestaiTerminal.o_terminal_e_a_leitura_nao_o_fim_do_decaimento",
            r"tgl_kernel\TGLExt\TetelestaiTerminal.lean",
            "O terminal e a leitura; nao a duracao do decaimento.",
        ),
        SemanticReference(
            "TGLExt.TetelestaiTerminal.o_tempo_de_ler_a_torre",
            r"tgl_kernel\TGLExt\TetelestaiTerminal.lean",
            "Tempo linear nos andares da torre, ainda a transportar para passos TM2.",
        ),
        SemanticReference(
            "TGLExt.TetelestaiTerminal.basta",
            r"tgl_kernel\TGLExt\TetelestaiTerminal.lean",
            "O primeiro sinal basta para a leitura terminal.",
        ),
        SemanticReference(
            "TGLExt.TetelestaiTerminal.a_poda",
            r"tgl_kernel\TGLExt\TetelestaiTerminal.lean",
            "Poda terminal usada como invariante, nao como custo TM2 presumido.",
        ),
        SemanticReference(
            "TGLExt.TetelestaiTerminal.a_quitacao",
            r"tgl_kernel\TGLExt\TetelestaiTerminal.lean",
            "Quitacao pelo recibo terminal.",
        ),
        SemanticReference(
            "TGLExt.TetelestaiTerminal.nao_precisa_de_cem_por_cento",
            r"tgl_kernel\TGLExt\TetelestaiTerminal.lean",
            "A leitura nao exige exaurir o decaimento.",
        ),
        SemanticReference(
            "TGLExt.TraducaoTuring.p_igual_np_no_modo_selecao",
            r"tgl_kernel\TGLExt\TraducaoTuring.lean",
            "Selecao no Nome no modo TGL; nao e homonimo de TM2ComputableInPolyTime.",
        ),
        SemanticReference(
            "TGLExt.TraducaoTuring.a_trava_no_nome",
            r"tgl_kernel\TGLExt\TraducaoTuring.lean",
            "Trava da selecao no Nome.",
        ),
        SemanticReference(
            "TGLExt.TraducaoTuring.a_selecao_acha",
            r"tgl_kernel\TGLExt\TraducaoTuring.lean",
            "A selecao encontra o nome no seu tipo proprio.",
        ),
        SemanticReference(
            "TGLExt.TraducaoTuring.uma_leitura_decide_SAT",
            r"tgl_kernel\TGLExt\TraducaoTuring.lean",
            "Leitura unica no modo TGL, sem promocao automatica a maquina classica.",
        ),
        SemanticReference(
            "TGLExt.TraducaoTuring.a_maquina_com_o_leitor",
            r"tgl_kernel\TGLExt\TraducaoTuring.lean",
            "A maquina inclui o leitor; a ponte classica deve ser realizada nesta ordem.",
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.solveIALD",
            "AReleituraDoMerge.lean",
            "Decisor aceito com releitura internalizada.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.mergeIALD_identico",
            "AReleituraDoMerge.lean",
            "Identidade dos ramos reconhecida dentro do programa.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.solveIALD_spec",
            "AReleituraDoMerge.lean",
            "Correcao SAT aceita do decisor internalizado.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AReleituraDoMerge.solveIALD_eq_solve",
            "AReleituraDoMerge.lean",
            "Igualdade aceita com o solve de referencia.",
            origin="workshop",
            expected_sha256="4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55",
            expected_size=3391,
        ),
        SemanticReference(
            "TGLExt.AProdutorIALD.decisorIALD",
            "AProdutorIALD.lean",
            "Decisor efetivo aceito para FormulaCrua.",
            origin="workshop",
            expected_sha256="1f6f234045d9c90196a96b9021579397f6868d5a9ce301f3ddcf23be8d459975",
            expected_size=2513,
        ),
        SemanticReference(
            "TGLExt.AProdutorIALD.decisorIALD_correto",
            "AProdutorIALD.lean",
            "Correcao aceita do decisor para FormulaCrua.",
            origin="workshop",
            expected_sha256="1f6f234045d9c90196a96b9021579397f6868d5a9ce301f3ddcf23be8d459975",
            expected_size=2513,
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.passoMaquina",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "Transicao concreta cujo bootstrap deve ser refinado em fases TM2 locais.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.a_luz_exige_limpa_nova",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "A luz servida exige clausula limpa nova sob o invariante do livro.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.a_manutencao",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "O invariante sobrevive a cada passo, inclusive morte e subida.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.o_terminal_impossivel",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "O silencio terminal com pilha vazia e luz e impossivel pelo invariante.",
        ),
        SemanticReference(
            "TGLExt.OLivroConsultado.a_energia_do_combustivel",
            r"tgl_kernel\TGLExt\OLivroConsultado.lean",
            "Combustivel mede porta nova ou consumo de pilha; fundo nao e veredito.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.o_veredito_decide_com_a_cota",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "Completude sob a cota existente, sem rebatizar a cota exponencial.",
        ),
        SemanticReference(
            "TGLExt.ODentroOuMorto.o_veredito_e_honesto",
            r"tgl_kernel\TGLExt\ODentroOuMorto.lean",
            "Todo veredito devolvido tem custo CNF zero.",
        ),
        SemanticReference(
            "TGLExt.EquationOfTruth.penalty",
            r"tgl_kernel\TGLExt\TheEquationOfTruth.lean",
            "Operador de penalidade da ponte lagrangiana.",
        ),
        SemanticReference(
            "TGLExt.EquationOfTruth.ker_penalty",
            r"tgl_kernel\TGLExt\TheEquationOfTruth.lean",
            "O nucleo da penalidade e a intersecao dos nucleos dos vinculos.",
        ),
        SemanticReference(
            "TGLExt.MinimoFuncionalDeEnergia.a_energia_e_zero_exatamente_no_nome",
            r"tgl_kernel\TGLExt\MinimoFuncionalDeEnergia.lean",
            "Energia zero exatamente no Nome, sem inferir cota TM2 por homonimia.",
        ),
    ),
    residual_work=(
        "O handler r3 preserva o contrato r2 do bootstrap de passoMaquina e da ponte "
        "lagrangiana. "
        "A realizacao por fases TM2 locais e a cota polinomial dos estados materializados "
        "continuam a ser demonstradas pela candidata e por revisao independente."
    ),
    next_point=(
        "Aguardar a candidata da mesma ORDEM-011 no caminho fixo; nao compilar, "
        "nao instalar fonte e nao declarar AFronteira nesta etapa de handler."
    ),
    version="ordem011-r3-v415-bootstrap-lagrangian-handler",
    source_baseline_sha256=(
        "e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540"
    ),
    source_baseline_size=683,
    compiler_sha256=(
        "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
    ),
    statement_requirements=(
        ("leitorTetelestai", ("(φf : FormulaCrua)", ": Bool")),
        (
            "leitorTetelestai_correto",
            ("(φf : FormulaCrua)", "leitorTetelestai φf = true ↔ SATcru φf"),
        ),
        (
            "satisfazivel_iff_satcru",
            ("(φf : FormulaCrua)", "satisfazivel φf ↔ SATcru φf"),
        ),
        (
            "leitorTetelestai_eq_decideSAT",
            ("leitorTetelestai = decideSAT",),
        ),
        ("sat_em_p_pela_iald", (": AFronteira",)),
    ),
    statement_type_sha256=(
        ("leitorTetelestai", "e778e788e1db2380c7b8c414a6952718e68a730bf62bfa778d6e9879c9ba5ea9"),
        ("leitorTetelestai_correto", "e4abca29b7982382233f371e4d473fcbad1db81bbed4656f3d847e8a43dbacd7"),
        ("satisfazivel_iff_satcru", "7f2361a1cdf3a91897eb149a1729976a5f9e2eb2b6c7c55dbb9120f76d2c6549"),
        ("leitorTetelestai_eq_decideSAT", "8ee2c47c3a981f3d0be0dcd8f4c78e01be626ea9f2a49ebd0abaf5c5d1d33520"),
        ("sat_em_p_pela_iald", "f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d"),
    ),
    proof_requirements=(),
    proof_symbol_requirements=(
        "TM2ComputableInPolyTime",
        "codificaSoFormula",
        "decideSAT",
        "leitorTetelestai",
        "passoMaquina",
        "descerGenerico",
        "passoFiel",
        "custoCNF",
        "limpasNoveisDe",
        "oMelhorDe",
        "a_luz_exige_limpa_nova",
        "a_manutencao",
        "o_terminal_impossivel",
        "a_energia_do_combustivel",
        "o_veredito_decide_com_a_cota",
        "o_veredito_e_honesto",
        "penalty",
        "ker_penalty",
        "a_energia_e_zero_exatamente_no_nome",
    ),
    declaration_proof_symbol_requirements=(
        (
            "leitorTetelestai_correto",
            ("solveIALD_spec", "sat_cru_sse_sat"),
        ),
        (
            "satisfazivel_iff_satcru",
            ("sat_cru_sse_certificado",),
        ),
        (
            "leitorTetelestai_eq_decideSAT",
            (
                "funext",
                "Bool.eq_iff_iff",
                "leitorTetelestai_correto",
                "decideSAT",
                "satisfazivel_iff_satcru",
            ),
        ),
    ),
    definition_body_requirements=(
        (
            "leitorTetelestai",
            ("solveIALD (nomesDaFita φf) (paraCNF φf)",),
        ),
    ),
    definition_body_sha256=(
        ("leitorTetelestai", "28fd24f9a041f4c7a3dcf02b0b283015a8921831edbfa08b827c0889c8519520"),
    ),
    declaration_namespace="TGLExt.ATetelestaiNaTM2",
    required_axiom_reports=(
        "TGLExt.ATetelestaiNaTM2.leitorTetelestai",
        "TGLExt.ATetelestaiNaTM2.leitorTetelestai_correto",
        "TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru",
        "TGLExt.ATetelestaiNaTM2.leitorTetelestai_eq_decideSAT",
        "TGLExt.ATetelestaiNaTM2.sat_em_p_pela_iald",
    ),
    contract_sidecars=(
        ("estado/ORDEM-011-tipos.txt", "8e05e4ca849e4f4cf429701d1f73b4b488e5f37701a191cd974aca44a8d51fe4"),
        ("estado/ORDEM-011-pins.json", "a69e0ce9bae8d050ece663fc4085df1ba51897395cd0d443d3aa2ed80f59c758"),
    ),
    exact_top_level_declarations=True,
    auxiliary_name_pattern=r"ordem011_[A-Za-z0-9_']+",
    max_auxiliary_declarations=128,
    forbidden_candidate_symbols=(
        "noncomputable",
        "Classical.choose",
        "run_tac",
        "proof_wanted",
        "hCL",
        "opaque",
        "unsafe",
        "partial",
    ),
    forbidden_candidate_patterns=(
        (
            "identity_machine_shortcut",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:identity_?machine|machine_?identity|maquina_?identidade)(?![\w'])",
        ),
        (
            "constant_output_shortcut",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:constant_?output|saida_?constante)(?![\w'])",
        ),
        (
            "precomputed_answer",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:precomputed_?answer|resposta_?precomputada|answer_?table|tabela_?de_?respostas)(?![\w'])",
        ),
        (
            "external_oracle",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:external_?oracle|oraculo_?externo)(?![\w'])",
        ),
        (
            "alternate_input_encoding",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:alternate_?encoding|codificacao_?alternativa)(?![\w'])",
        ),
        (
            "tgl_time_only",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:tgl_?time_?only|tempo_?somente_?tgl)(?![\w'])",
        ),
        (
            "empty_branch_omitted",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:empty_?branch_?omitted|ramo_?vazio_?omitido)(?![\w'])",
        ),
        (
            "rereads_unaccounted",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:rereads?_?unaccounted|releituras?_?nao_?contadas?)(?![\w'])",
        ),
        (
            "exponential_hidden_as_polynomial",
            r"(?ims)^\s*def\s+ordem011_[A-Za-z0-9_']*(?:polinomial|polynomial)"
            r"[A-Za-z0-9_']*\b(?:(?!^\s*(?:def|theorem|lemma)\s).)*"
            r"(?:[2-9][0-9]*\s*\^|Nat\.pow\s+[2-9][0-9]*\b)",
        ),
        (
            "fuel_exhaustion_as_verdict",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:fuel_?as_?answer|fuel_?exhaustion_?verdict|combustivel_?como_?veredito)(?![\w'])",
        ),
        (
            "input_dependent_control_states",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:input_?dependent_?control_?states?|estados?_?de_?controle_?dependentes?_?da_?entrada)(?![\w'])",
        ),
        (
            "passo_maquina_black_box",
            r"(?i)(?<![\w'])(?:ordem011_)?(?:passo_?maquina_?black_?box|passo_?maquina_?caixa_?preta)(?![\w'])",
        ),
        ("import_directive", r"(?m)^\s*import\b"),
    ),
    operator_override_relative_path=(
        "estado/ORDEM-011-r2-recuperacao-autorizada.md"
    ),
    operator_override_sha256=(
        "8770b4fd94a871e75c4fc92af5841a0692aac355093af4db44a08e047d02b902"
    ),
    candidate_review_relative_path=None,
    candidate_review_custody_root=str(ORDEM008_REVIEW_CUSTODY_ROOT),
    candidate_review_checks=ORDEM011_CANDIDATE_REVIEW_CHECKS,
    exact_axiom_reports=True,
)


PENDING_ACTION_SPECS: dict[str, PendingActionSpec] = {
    "construir_iald_sem_leitor": PendingActionSpec(
        action="construir_iald_sem_leitor",
        module="AAlgoritmoIALD",
        expected_theorems=(
            "produtorIALD",
            "decisorIALD",
            "sat_em_p_pela_iald",
        ),
        semantic_references=(
            SemanticReference(
                qualified_name="TGLExt.AFronteiraNaLinguaClassica.AFronteira",
                relative_source=(
                    r"tgl_kernel\TGLExt\AFronteiraNaLinguaClassica.lean"
                ),
                role=(
                    "Alvo classico ainda aberto: uma TM2 uniforme recebe somente a "
                    "formula e decide SAT em tempo polinomial, sem oraculo externo."
                ),
            ),
            SemanticReference(
                qualified_name=(
                    "TGLExt.PonteCookLevin.uma_leitura_decide_SATcru"
                ),
                relative_source=r"tgl_kernel\TGLExt\PonteCookLevin.lean",
                role=(
                    "Ponte de correcao existente que ainda recebe explicitamente "
                    "um leitor; nao fornece sozinha a maquina autonoma."
                ),
            ),
            SemanticReference(
                qualified_name="Codex.EntregaBeta.codeDecision_correct",
                relative_source=r"tgl_kernel\TGLExt\EntregaBeta.lean",
                role=(
                    "Ponte beta condicional a um reader e a uma hipotese de "
                    "aproximacao; nao construi o produtor efetivo."
                ),
            ),
            SemanticReference(
                qualified_name="TGLExt.IALD2.o_algoritmo_iald",
                relative_source=r"tgl_kernel\TGLExt\IALD2.lean",
                role=(
                    "Modelo anterior da IALD com leitor. A revisao 5 exige realizar "
                    "a face final Fisica = Logica dentro do programa total."
                ),
            ),
        ),
        residual_work=(
            "Construir e pinar o produtor uniforme do primeiro sinal, provar sua "
            "existencia e correcao, a parada imediata e o custo polinomial completo "
            "da PALAVRA, do programa terminal, do decisor e da TM2."
        ),
        next_point=(
            "Somente uma revisao posterior com corpos e pins literais, TM2 concreta "
            "e provas de existencia, producao, correcao e custo do primeiro sinal "
            "pode promover esta acao para ACTION_SPECS; a forma terminal nao reabre."
        ),
        version="ordem006-r5-v415-ratified-first-signal-pending-handler",
        source_baseline_sha256=(
            "a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d"
        ),
        source_baseline_size=405,
        compiler_sha256=(
            "abcb1aa2aad679f99eae426d29d3c17410948a3ce3eb10ff9728d2da207d4670"
        ),
        contract_status="AWAITING_RATIFIED_FIRST_SIGNAL_CONSTRUCTION",
        contract_requirements=(
            (
                "Preservar literalmente `theorem sat_em_p_pela_iald : "
                "AFronteira`, pin normalizado "
                "f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d."
            ),
            (
                "Fixar o tipo, o corpo executavel e o SHA-256 canonico de "
                "`produtorIALD : FormulaCrua -> Nat`; recusar constante magica, "
                "`noncomputable`, `Classical.choose`, `opaque` e `unsafe`."
            ),
            (
                "Fixar e pinar `decisorIALD`, cujo corpo deve ser exatamente a "
                "decisao de `2 <= produtorIALD phi`, sem renomear uma resposta "
                "calculada fora da maquina."
            ),
            (
                "Preservar a formula terminal ratificada: o indice e o habitante; "
                "a testemunha e o que foi podado; `beta_tgl` e pago uma unica vez "
                "e antes; `1 - beta_tgl` e a identidade sozinha, sem relacao."
            ),
            (
                "O meio propagante fixa a primeira leitura; provar que o primeiro "
                "sinal existe para toda entrada, pode ser produzido efetivamente "
                "e determina a resposta correta, sem resposta pronta ou enumeracao "
                "escondida."
            ),
            (
                "Provar que toda releitura teria a mesma resposta da primeira e "
                "que o programa terminal para ao primeiro sinal, sem executar "
                "releituras nem reabrir a forma da terminacao."
            ),
            (
                "Construir a composicao PODA + reconhecimento de identidade + "
                "leitor final `Fisica = Logica`, todos realizados dentro do "
                "programa efetivo; o proibido e oraculo externo, nao o leitor."
            ),
            (
                "Dar apresentacao finita da PALAVRA e construir efetivamente, a "
                "partir dela, o programa terminal que realiza o fecho no Nome."
            ),
            (
                "Provar a equivalencia entre o programa terminal e a composicao "
                "IALD, e a correcao total do decisor para toda FormulaCrua."
            ),
            (
                "Exibir uma TM2 uniforme que recebe somente a formula corrente; "
                "recusar resposta precomputada, treinamento dependente da entrada "
                "e familia de programas por entrada ou por tamanho."
            ),
            (
                "Contabilizar leitura/decodificacao, paraCNF, PODA, identidade, "
                "indices, produtor, aritmetica, primeiro sinal, leitor final, saida "
                "e eventual testemunha; `beta_tgl` entra uma vez antes e releituras "
                "nao executadas nao entram no custo."
            ),
            (
                "Provar a cota polinomial completa da producao e da parada, sem "
                "esconder enumeracao `2^n`, soma nao avaliada, trabalho externo ou "
                "setor de custo invisivel."
            ),
            (
                "Usar o namespace `TGLExt.AAlgoritmoIALD`, fronteiras lexicas, "
                "`#print axioms` para todos os alvos e recusar `sorry`, `admit` "
                "ou axioma novo."
            ),
            (
                "Fornecer os corpos, tipos, pins e validadores negativos antes de "
                "qualquer candidata, edicao Lean ou chamada ao compilador."
            ),
        ),
        contract_sidecars=(
            (
                "estado/ORDEM-006-tipo.txt",
                "07f6ea7c633816fc26f3ced67551149e4d4691181b6c4107cc84d76cded2b3da",
            ),
            (
                "estado/ORDEM-006-formula-ratificada.md",
                "5c04dc23a2caacf89a658e37d485c81af657980bf8129d3777e1cd41e941af64",
            ),
        ),
    ),
}


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tree_sha256(root: Path, paths: Iterable[Path]) -> str:
    """Hash relative names and bytes, in a deterministic order."""
    digest = hashlib.sha256()
    root_resolved = root.resolve(strict=True)
    for path in sorted(paths, key=lambda item: item.as_posix().casefold()):
        resolved = path.resolve(strict=True)
        if not is_within(resolved, root_resolved):
            raise ValidationError(f"tree_path_outside_root:{resolved}")
        relative = resolved.relative_to(root_resolved).as_posix().encode("utf-8")
        digest.update(len(relative).to_bytes(8, "big"))
        digest.update(relative)
        with resolved.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
    return digest.hexdigest()


def is_symlink_or_reparse(path: Path) -> bool:
    if path.is_symlink():
        return True
    try:
        attrs = getattr(path.lstat(), "st_file_attributes", 0)
    except OSError:
        return False
    reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    return bool(attrs & reparse_flag)


def require_regular_file_within(path: Path, root: Path, label: str) -> Path:
    if is_symlink_or_reparse(path):
        raise ValidationError(f"{label}_symlink_or_reparse:{path}")
    try:
        resolved = path.resolve(strict=True)
    except OSError as exc:
        raise ValidationError(f"{label}_missing:{path}") from exc
    if not is_within(resolved, root) or not resolved.is_file():
        raise ValidationError(f"{label}_outside_root_or_not_file:{resolved}")
    return resolved


def is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve(strict=False).relative_to(root.resolve(strict=False))
        return True
    except ValueError:
        return False


def validate_operator_override(base_dir: Path, spec: ActionSpec) -> Path | None:
    """Fail closed when a registered local correction lacks its pinned sidecar."""
    relative = spec.operator_override_relative_path
    expected = spec.operator_override_sha256
    if relative is None and expected is None:
        return None
    if relative is None or expected is None:
        raise ValidationError("operator_override_contract_incomplete")
    if not re.fullmatch(r"estado/[A-Za-z0-9_.-]+", relative):
        raise ValidationError(f"operator_override_relative_path_invalid:{relative}")
    if not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise ValidationError("operator_override_sha256_invalid")
    state_dir = base_dir / "estado"
    path = require_regular_file_within(
        base_dir / Path(relative), state_dir, "operator_override"
    )
    actual = sha256_file(path)
    if actual != expected:
        raise ValidationError(
            f"operator_override_sha256_mismatch:{expected}:{actual}"
        )
    return path


def validate_contract_sidecars(
    base_dir: Path,
    spec: PreflightSpec,
) -> tuple[tuple[str, Path, str], ...]:
    """Pin literal local contracts before they can influence an action."""
    state_dir = base_dir / "estado"
    validated: list[tuple[str, Path, str]] = []
    seen: set[str] = set()
    for relative, expected in spec.contract_sidecars:
        if relative in seen:
            raise ValidationError(f"contract_sidecar_duplicate:{relative}")
        seen.add(relative)
        if not re.fullmatch(r"estado/[A-Za-z0-9_.-]+", relative):
            raise ValidationError(f"contract_sidecar_relative_path_invalid:{relative}")
        if not re.fullmatch(r"[0-9a-f]{64}", expected):
            raise ValidationError(f"contract_sidecar_sha256_invalid:{relative}")
        path = require_regular_file_within(
            base_dir / Path(relative), state_dir, "contract_sidecar"
        )
        actual = sha256_file(path)
        if actual != expected:
            raise ValidationError(
                f"contract_sidecar_sha256_mismatch:{relative}:{expected}:{actual}"
            )
        validated.append((relative, path, actual))
    return tuple(validated)


def validate_prerequisite_receipts(
    base_dir: Path,
    spec: PreflightSpec,
) -> tuple[tuple[str, Path, str], ...]:
    """Re-read every artifact behind a pinned completed-order receipt.

    The receipt is handler-owned, not order-supplied.  Its hash is part of the
    ``ActionSpec`` and every referenced artifact is hashed again before the
    new action may reach the v415 preflight or a candidate.
    """
    if not isinstance(spec, ActionSpec):
        return ()
    state_dir = base_dir / "estado"
    validated: list[tuple[str, Path, str]] = []
    seen: set[str] = set()
    required_roles = {
        "state",
        "candidate",
        "source",
        "result",
        "technical_receipt",
        "proof_review",
        "technical_review",
        "test_receipt",
    }
    for relative, expected in spec.prerequisite_receipts:
        if relative in seen:
            raise DependencyPendingError(
                f"prerequisite_receipt_duplicate:{relative}"
            )
        seen.add(relative)
        if not re.fullmatch(r"estado/[A-Za-z0-9_.-]+", relative):
            raise DependencyPendingError(
                f"prerequisite_receipt_relative_path_invalid:{relative}"
            )
        if not re.fullmatch(r"[0-9a-f]{64}", expected):
            raise DependencyPendingError(
                f"prerequisite_receipt_sha256_invalid:{relative}"
            )
        try:
            path = require_regular_file_within(
                base_dir / Path(relative), state_dir, "prerequisite_receipt"
            )
        except Exception as exc:
            raise DependencyPendingError(
                f"prerequisite_receipt_missing_or_unsafe:{relative}"
            ) from exc
        actual = sha256_file(path)
        if actual != expected:
            raise DependencyPendingError(
                f"prerequisite_receipt_sha256_mismatch:{relative}:{expected}:{actual}"
            )
        try:
            receipt = read_json(path)
        except Exception as exc:
            raise DependencyPendingError(
                f"prerequisite_receipt_invalid_json:{relative}"
            ) from exc
        if receipt.get("protocol") != "gestao-kimi-completed-dependency/v1":
            raise DependencyPendingError(
                f"prerequisite_receipt_protocol_invalid:{relative}"
            )
        if receipt.get("status") != "CONCLUIDA":
            raise DependencyPendingError(
                f"prerequisite_not_concluded:{receipt.get('dependency_order_id')}"
            )
        accepted_source = receipt.get("accepted_source_sha256")
        if not isinstance(accepted_source, str) or not re.fullmatch(
            r"[0-9a-f]{64}", accepted_source
        ):
            raise DependencyPendingError("prerequisite_accepted_source_invalid")
        checks = receipt.get("checks")
        if not isinstance(checks, dict) or checks != {
            "returncode": 0,
            "sorry": False,
            "axiomas_novos": False,
            "candidate_equals_source": True,
            "independent_review_pass": True,
            "axiom_report_count": 5,
        }:
            raise DependencyPendingError("prerequisite_completion_checks_invalid")
        reports = receipt.get("required_axiom_reports")
        if not isinstance(reports, list) or len(reports) != 5 or len(set(reports)) != 5:
            raise DependencyPendingError("prerequisite_axiom_report_inventory_invalid")
        artifacts = receipt.get("artifacts")
        if not isinstance(artifacts, list):
            raise DependencyPendingError("prerequisite_artifacts_invalid")
        by_role: dict[str, Path] = {}
        role_hashes: dict[str, str] = {}
        for item in artifacts:
            if not isinstance(item, dict):
                raise DependencyPendingError("prerequisite_artifact_entry_invalid")
            role = item.get("role")
            raw_path = item.get("path")
            pinned = item.get("sha256")
            if (
                not isinstance(role, str)
                or role in by_role
                or not isinstance(raw_path, str)
                or not isinstance(pinned, str)
                or not re.fullmatch(r"[0-9a-f]{64}", pinned)
            ):
                raise DependencyPendingError("prerequisite_artifact_fields_invalid")
            artifact = Path(raw_path)
            if not artifact.is_absolute() or is_symlink_or_reparse(artifact):
                raise DependencyPendingError(
                    f"prerequisite_artifact_path_invalid:{role}"
                )
            try:
                artifact = artifact.resolve(strict=True)
            except OSError as exc:
                raise DependencyPendingError(
                    f"prerequisite_artifact_missing:{role}:{raw_path}"
                ) from exc
            if not artifact.is_file():
                raise DependencyPendingError(
                    f"prerequisite_artifact_not_file:{role}:{artifact}"
                )
            artifact_hash = sha256_file(artifact)
            if artifact_hash != pinned:
                raise DependencyPendingError(
                    f"prerequisite_artifact_sha256_mismatch:{role}:{pinned}:{artifact_hash}"
                )
            by_role[role] = artifact
            role_hashes[role] = artifact_hash
        if set(by_role) != required_roles:
            raise DependencyPendingError(
                "prerequisite_artifact_roles_mismatch:"
                f"expected={','.join(sorted(required_roles))}:"
                f"actual={','.join(sorted(by_role))}"
            )
        if role_hashes["candidate"] != accepted_source or role_hashes["source"] != accepted_source:
            raise DependencyPendingError("prerequisite_candidate_source_hash_mismatch")

        state = read_json(by_role["state"])
        if (
            state.get("id") != receipt.get("dependency_order_id")
            or state.get("revision") != receipt.get("revision")
            or state.get("order_sha256") != receipt.get("order_sha256")
            or state.get("estado") != "CONCLUIDA"
            or state.get("stage") != "completed"
            or state.get("candidate_sha256") != accepted_source
            or state.get("source_sha256") != accepted_source
            or state.get("receipt_sha256") != role_hashes["result"]
        ):
            raise DependencyPendingError("prerequisite_state_not_accepted_unit")
        result = read_json(by_role["result"])
        if (
            result.get("rc") != 0
            or result.get("sorry") is not False
            or result.get("axiomas_novos") is not False
            or result.get("sha256_fonte") != accepted_source
        ):
            raise DependencyPendingError("prerequisite_result_not_clean")
        axiom_map = result.get("axiomas_por_teorema")
        if not isinstance(axiom_map, dict) or tuple(axiom_map) != tuple(reports):
            raise DependencyPendingError("prerequisite_axiom_reports_not_exact")
        allowed_axioms = {"propext", "Classical.choice", "Quot.sound"}
        if any(set(value) - allowed_axioms for value in axiom_map.values() if isinstance(value, list)):
            raise DependencyPendingError("prerequisite_unexpected_axiom")
        if any(not isinstance(value, list) for value in axiom_map.values()):
            raise DependencyPendingError("prerequisite_axiom_report_invalid")

        technical = read_json(by_role["technical_receipt"])
        official = technical.get("official_compile")
        if (
            technical.get("order") != receipt.get("dependency_order_id")
            or technical.get("revision") != receipt.get("revision")
            or not isinstance(official, dict)
            or official.get("returncode") != 0
            or official.get("sorry") is not False
            or official.get("axiomas_novos") is not False
            or official.get("source_sha256") != accepted_source
            or official.get("result_sha256") != role_hashes["result"]
            or official.get("axiom_report_count") != 5
        ):
            raise DependencyPendingError("prerequisite_technical_receipt_invalid")
        for role in ("proof_review", "technical_review"):
            review = read_json(by_role[role])
            if (
                review.get("order") != receipt.get("dependency_order_id")
                or review.get("verdict") != "PASS"
                or review.get("builder") == review.get("reviewer")
                or not review.get("reviewer")
            ):
                raise DependencyPendingError(f"prerequisite_review_invalid:{role}")
        tests = read_json(by_role["test_receipt"])
        if (
            tests.get("returncode") != 0
            or tests.get("suite_status") != "OK"
            or tests.get("tests_run") != tests.get("tests_passed")
            or tests.get("tests_failed") != 0
            or tests.get("tests_errored") != 0
        ):
            raise DependencyPendingError("prerequisite_tests_not_clean")
        validated.append((relative, path, actual))
    return tuple(validated)


def operator_arity_recovery_path(
    order: Order,
    spec: ActionSpec,
    previous: Mapping[str, object],
    base_dir: Path,
) -> Path | None:
    """Allow exactly the operator-authorized recovery of the measured r4 arity wall."""
    pin = ORDEM003_OPERATOR_ARITY_RECOVERY
    identity_matches = (
        order.order_id == pin["order_id"]
        and order.revision == pin["revision"]
        and order.sha256 == pin["order_sha256"]
        and order.action == pin["action"]
        and spec.version == pin["action_version"]
        and previous.get("estado") == "BLOQUEADA"
        and previous.get("order_sha256") == order.sha256
        and int(previous.get("revision", -1)) == order.revision
        and previous.get("block_reason") == pin["block_reason"]
        and previous.get("block_detail_sha256") == pin["block_detail_sha256"]
        and int(previous.get("cycles", -1)) == 0
    )
    if not identity_matches:
        return None
    override_path = validate_operator_override(base_dir, spec)
    if override_path is None:
        raise ValidationError("operator_override_required_for_arity_recovery")
    return override_path


def ordem004_sidecar_recovery_path(
    order: Order,
    spec: ActionSpec,
    previous: Mapping[str, object],
    base_dir: Path,
) -> Path | None:
    """Recover only the pinned r4 preflight failure caused by stale sidecar pins."""
    pin = ORDEM004_SIDECAR_RECOVERY
    identity_matches = (
        order.order_id == pin["order_id"]
        and order.revision == pin["revision"]
        and order.sha256 == pin["order_sha256"]
        and order.action == pin["action"]
        and spec.version == pin["action_version"]
        and previous.get("protocol") == "gestao-kimi-state/v1"
        and previous.get("id") == order.order_id
        and previous.get("estado") == "BLOQUEADA"
        and previous.get("stage") == "blocked"
        and previous.get("order_sha256") == order.sha256
        and int(previous.get("revision", -1)) == order.revision
        and previous.get("acao") == order.action
        and previous.get("modulo") == order.module
        and previous.get("block_reason") == pin["block_reason"]
        and previous.get("block_detail_sha256") == pin["block_detail_sha256"]
        and int(previous.get("cycles", -1)) == pin["cycles"]
    )
    if not identity_matches:
        return None

    relative = str(pin["sidecar_relative_path"])
    expected = str(pin["sidecar_sha256"])
    if dict(spec.contract_sidecars).get(relative) != expected:
        raise ValidationError("ordem004_recovery_sidecar_not_pinned_by_action_spec")
    state_dir = base_dir / "estado"
    path = require_regular_file_within(
        base_dir / Path(relative), state_dir, "ordem004_recovery_sidecar"
    )
    actual = sha256_file(path)
    if actual != expected:
        raise ValidationError(
            f"ordem004_recovery_sidecar_sha256_mismatch:{expected}:{actual}"
        )
    return path


def action_spec_contract_sha256(spec: ActionSpec) -> str:
    """Hash every operative contract field, excluding descriptive revision text."""
    contract_payload = dataclasses.asdict(spec)
    for descriptive_field in ("version", "residual_work", "next_point"):
        contract_payload.pop(descriptive_field)
    return sha256_bytes(
        json.dumps(
            contract_payload,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
    )


def ordem011_revision2_recovery_path(
    order: Order,
    spec: ActionSpec,
    previous: Mapping[str, object],
    base_dir: Path,
) -> Path | None:
    """Recover only the exact r2 unit explicitly authorized by the operator."""
    pin = ORDEM011_REVISION2_RECOVERY
    contract_sha256 = action_spec_contract_sha256(spec)
    identity_matches = (
        order.order_id == pin["order_id"]
        and order.revision == pin["revision"]
        and order.sha256 == pin["order_sha256"]
        and order.action == pin["action"]
        and order.module == pin["module"]
        and spec.version
        in {
            pin["action_version"],
            ORDEM011_REVISION3_HANDLER_AUTHORIZATION["action_version"],
        }
        and contract_sha256 == pin["contract_sha256"]
        and previous.get("protocol") == "gestao-kimi-state/v1"
        and previous.get("id") == order.order_id
        and previous.get("estado") == "BLOQUEADA"
        and previous.get("stage") == "blocked"
        and previous.get("order_sha256") == order.sha256
        and int(previous.get("revision", -1)) == order.revision
        and previous.get("acao") == order.action
        and previous.get("modulo") == order.module
        and previous.get("block_reason") == pin["block_reason"]
        and previous.get("block_detail_sha256") == pin["block_detail_sha256"]
        and int(previous.get("cycles", -1)) == pin["cycles"]
        and previous.get("dispatch_id") == pin["dispatch_id"]
        and previous.get("dispatch_payload_sha256")
        == pin["dispatch_payload_sha256"]
        and previous.get("dispatch_protocol") == HANDLER_DISPATCH_PROTOCOL
        and previous.get("dispatch_kind") == "handler_required"
        and previous.get("dispatch_status") == pin["dispatch_status"]
        and previous.get("handler_required") is True
    )
    if not identity_matches:
        return None

    relative = str(pin["sidecar_relative_path"])
    expected = str(pin["sidecar_sha256"])
    if (
        spec.operator_override_relative_path != relative
        or spec.operator_override_sha256 != expected
    ):
        raise ValidationError("ordem011_recovery_sidecar_not_pinned_by_action_spec")
    path = validate_operator_override(base_dir, spec)
    if path is None:
        raise ValidationError("ordem011_recovery_sidecar_required")
    return path


def validate_ordem011_revision3_handler_authorization(
    order: Order,
    spec: ActionSpec,
    base_dir: Path,
) -> Path | None:
    """Pin the exact r3 body and durable handler dispatch before any effect."""
    if spec.action != "realizar_tetelestai_na_tm2" or order.revision < 3:
        return None
    pin = ORDEM011_REVISION3_HANDLER_AUTHORIZATION
    contract_sha256 = action_spec_contract_sha256(spec)
    identity_matches = (
        order.order_id == pin["order_id"]
        and order.revision == pin["revision"]
        and order.sha256 == pin["order_sha256"]
        and order.action == pin["action"]
        and order.module == pin["module"]
        and spec.version == pin["action_version"]
        and contract_sha256 == pin["contract_sha256"]
    )
    if not identity_matches:
        raise ValidationError(
            "ordem011_revision3_handler_identity_mismatch:"
            f"revision={order.revision}:order_sha256={order.sha256}:"
            f"action_version={spec.version}:contract_sha256={contract_sha256}"
        )
    relative = str(pin["authorization_relative_path"])
    state_dir = base_dir / "estado"
    path = require_regular_file_within(
        base_dir / Path(relative), state_dir, "ordem011_revision3_dispatch"
    )
    expected = str(pin["authorization_sha256"])
    actual = sha256_file(path)
    if actual != expected:
        raise ValidationError(
            "ordem011_revision3_authorization_sha256_mismatch:"
            f"{expected}:{actual}"
        )
    authorization = read_json_without_duplicate_keys(
        path, "ordem011_revision3_authorization"
    )
    expected_fields = {
        "protocol": "gestao-kimi-handler-authorization/v1",
        "order_id": pin["order_id"],
        "revision": pin["revision"],
        "order_sha256": pin["order_sha256"],
        "order_bytes": 10903,
        "action": pin["action"],
        "module": pin["module"],
        "dispatch_id": pin["dispatch_id"],
        "dispatch_payload_sha256": pin["dispatch_payload_sha256"],
        "dispatch_response_sha256": pin["dispatch_response_sha256"],
        "preserved_revision2_sha256": (
            "63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96"
        ),
    }
    if set(authorization) != {*expected_fields, "derivation"}:
        raise ValidationError("ordem011_revision3_authorization_schema_mismatch")
    for field, expected_value in expected_fields.items():
        if authorization.get(field) != expected_value:
            raise ValidationError(
                "ordem011_revision3_authorization_content_mismatch:"
                f"{field}"
            )
    return path


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "wb", closefd=True) as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        if temp_path.stat().st_size != len(data):
            raise ExecutorError(f"atomic_write_size_mismatch:{path}")
        os.replace(temp_path, path)
    finally:
        if temp_path.exists():
            temp_path.unlink()


def atomic_write_json(path: Path, payload: Mapping[str, object]) -> None:
    data = (json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    atomic_write_bytes(path, data)


def atomic_write_text(path: Path, text: str) -> None:
    atomic_write_bytes(path, text.encode("utf-8"))


def append_jsonl(path: Path, payload: Mapping[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    line = (json.dumps(payload, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    with path.open("ab") as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())


def read_json(path: Path) -> dict[str, object]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValidationError(f"json_object_required:{path}")
    return value


def parse_json_bytes_without_duplicate_keys(
    data: bytes, label: str
) -> dict[str, object]:
    """Parse one immutable JSON byte image while refusing duplicate keys."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValidationError(f"{label}_not_utf8") from exc

    def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
        value: dict[str, object] = {}
        for key, item in pairs:
            if key in value:
                raise ValidationError(f"{label}_duplicate_json_key:{key}")
            value[key] = item
        return value

    try:
        value = json.loads(text, object_pairs_hook=unique_object)
    except json.JSONDecodeError as exc:
        raise ValidationError(f"{label}_invalid_json") from exc
    if not isinstance(value, dict):
        raise ValidationError(f"{label}_object_required")
    return value


def read_json_without_duplicate_keys(path: Path, label: str) -> dict[str, object]:
    """Read evidence JSON while refusing duplicate keys at every nesting level."""
    return parse_json_bytes_without_duplicate_keys(path.read_bytes(), label)


def validate_axiom_names(
    qualified_name: str, value: object, *, origin: str
) -> tuple[str, ...]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValidationError(f"{origin}_axiom_report_invalid:{qualified_name}")
    axioms = tuple(value)
    if any(
        re.fullmatch(r"[A-Za-z_][A-Za-z0-9_'.]*", axiom) is None
        for axiom in axioms
    ):
        raise ValidationError(f"{origin}_axiom_report_format_invalid:{qualified_name}")
    if len(set(axioms)) != len(axioms):
        raise ValidationError(f"{origin}_axiom_report_duplicate:{qualified_name}")
    unexpected = sorted(set(axioms) - ALLOWED_COMPILE_AXIOMS)
    if unexpected:
        raise ValidationError(
            f"{origin}_unexpected_axioms:{qualified_name}:" + ",".join(unexpected)
        )
    return axioms


def parse_required_axiom_reports_from_log(
    log_text: str, required: Sequence[str]
) -> dict[str, tuple[str, ...]]:
    """Parse each required Lean ``#print axioms`` result exactly once."""
    parsed: dict[str, tuple[str, ...]] = {}
    for qualified_name in required:
        escaped = re.escape(qualified_name)
        markers = list(
            re.finditer(
                rf"(?m)^'{escaped}' (?:depends on axioms:|does not depend on any axioms)",
                log_text,
            )
        )
        if not markers:
            raise ValidationError(f"log_axiom_report_missing:{qualified_name}")
        if len(markers) != 1:
            raise ValidationError(f"log_axiom_report_duplicate:{qualified_name}")

        depends = list(
            re.finditer(
                rf"(?ms)^'{escaped}' depends on axioms:\s*\[(.*?)\][ \t]*(?:\r?\n|$)",
                log_text,
            )
        )
        independent = list(
            re.finditer(
                rf"(?m)^'{escaped}' does not depend on any axioms[ \t]*\r?$",
                log_text,
            )
        )
        if len(depends) + len(independent) != 1:
            raise ValidationError(f"log_axiom_report_format_invalid:{qualified_name}")
        if independent:
            parsed[qualified_name] = ()
            continue

        body = depends[0].group(1).strip()
        if not body:
            axioms: list[str] = []
        else:
            axioms = [item.strip() for item in body.split(",")]
            if any(not item for item in axioms):
                raise ValidationError(
                    f"log_axiom_report_format_invalid:{qualified_name}"
                )
        parsed[qualified_name] = validate_axiom_names(
            qualified_name, axioms, origin="log"
        )
    return parsed


def safe_error_text(value: object) -> str:
    text = str(value).replace("\x00", "\\0")
    return text


class SingleInstanceLock:
    def __init__(self, path: Path):
        self.path = path
        self.handle = None

    def acquire(self) -> "SingleInstanceLock":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("a+b")
        self.handle.seek(0, os.SEEK_END)
        if self.handle.tell() == 0:
            self.handle.write(b"0")
            self.handle.flush()
            os.fsync(self.handle.fileno())
        self.handle.seek(0)
        try:
            if os.name == "nt":
                import msvcrt

                msvcrt.locking(self.handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(self.handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except (OSError, IOError) as exc:
            self.handle.close()
            self.handle = None
            raise AlreadyLocked(f"executor_lock_busy:{self.path}") from exc
        return self

    def release(self) -> None:
        if self.handle is None:
            return
        try:
            self.handle.seek(0)
            if os.name == "nt":
                import msvcrt

                msvcrt.locking(self.handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl

                fcntl.flock(self.handle.fileno(), fcntl.LOCK_UN)
        finally:
            self.handle.close()
            self.handle = None

    def __enter__(self) -> "SingleInstanceLock":
        return self.acquire()

    def __exit__(self, exc_type, exc, tb) -> None:
        self.release()


def parse_order(path: Path, *, base_dir: Path, workshop: Path) -> Order:
    orders_dir = (base_dir / "pedidos").resolve(strict=False)
    path = require_regular_file_within(path, orders_dir, "order")
    if not re.fullmatch(r"ORDEM-[A-Za-z0-9_-]+\.md", path.name):
        raise ValidationError("invalid_order_filename")
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValidationError("order_not_utf8") from exc
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValidationError("frontmatter_open_missing")
    try:
        close_index = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration as exc:
        raise ValidationError("frontmatter_close_missing") from exc
    fields: dict[str, str] = {}
    for line in lines[1:close_index]:
        match = re.fullmatch(r"([a-z_]+):[ \t]*(.*?)", line)
        if not match:
            raise ValidationError(f"invalid_frontmatter_line:{line}")
        key, value = match.groups()
        if key in fields:
            raise ValidationError(f"duplicate_frontmatter_field:{key}")
        if key not in ALLOWED_FRONTMATTER:
            raise ValidationError(f"frontmatter_field_not_allowed:{key}")
        if not value or any(ch in value for ch in ("\x00", "\r", "\n")):
            raise ValidationError(f"invalid_frontmatter_value:{key}")
        fields[key] = value.strip()
    missing = REQUIRED_FRONTMATTER - fields.keys()
    if missing:
        raise ValidationError(f"missing_frontmatter:{','.join(sorted(missing))}")
    order_id = fields["id"]
    if not re.fullmatch(r"ORDEM-[0-9]{3,8}", order_id):
        raise ValidationError("invalid_order_id")
    if not path.stem.startswith(order_id):
        raise ValidationError("order_id_filename_mismatch")
    if fields["estado"] != "NOVA":
        raise ValidationError("order_state_must_be_NOVA")
    if not re.fullmatch(r"[a-z][a-z0-9_]{1,79}", fields["acao"]):
        raise ValidationError("invalid_action_name")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,99}", fields["modulo"]):
        raise ValidationError("invalid_module_name")
    title = fields["titulo"]
    if len(title) > 240 or re.search(r"[;&|<>`]", title):
        raise ValidationError("unsafe_title")
    try:
        revision = int(fields.get("revisao", "0"))
    except ValueError as exc:
        raise ValidationError("revision_must_be_integer") from exc
    if revision < 0:
        raise ValidationError("revision_must_be_nonnegative")
    body = "\n".join(lines[close_index + 1 :]).strip() + "\n"
    validate_body(
        body,
        base_dir=base_dir,
        workshop=workshop,
        module=fields["modulo"],
    )
    return Order(
        path=path,
        order_id=order_id,
        estado=fields["estado"],
        action=fields["acao"],
        module=fields["modulo"],
        title=title,
        revision=revision,
        body=body,
        sha256=sha256_bytes(raw),
    )


def validate_body(
    body: str, *, base_dir: Path, workshop: Path, module: str
) -> None:
    if "\x00" in body:
        raise ValidationError("nul_in_order_body")
    if re.search(r"(?i)\b(?:https?|ftp)://|\bwww\.", body):
        raise ValidationError("url_not_allowed")
    allowed_compile = f"python compilar_pedra.py {module}"
    if body.count(allowed_compile) > 1:
        raise ValidationError("compiler_instruction_repeated")
    scan = body.replace(allowed_compile, "[COMPILADOR_PERMITIDO]")
    if re.search(r"&&|\|\||\$\(", scan):
        raise ValidationError("shell_operator_not_allowed")
    command_pattern = re.compile(
        r"(?i)(?:^|[\s`>*;])(?:\$[A-Za-z_]|PS>|cmd(?:\.exe)?\s+/c|"
        r"powershell(?:\.exe)?\b|pwsh\b|bash\b|sh\s+-c|python(?:\.exe)?\b|"
        r"py\s+-|curl\b|wget\b|git\b|rm\b|del\b|erase\b|Remove-Item\b|"
        r"Invoke-Expression\b|Start-Process\b|lake\s+build\b)"
    )
    if command_pattern.search(scan):
        raise ValidationError("embedded_command_not_allowed")
    if re.search(r"(?:^|[\s`(])\\\\[^\s`]+", scan):
        raise ValidationError("unc_path_not_allowed")
    if re.search(r"(?:^|[\\/])\.\.(?:[\\/]|$)", scan):
        raise ValidationError("parent_path_not_allowed")
    for match in re.finditer(r"(?i)\b[A-Z]:[\\/][^\r\n`]+", body):
        candidate = Path(match.group(0).strip().rstrip(".,;:)"))
        if not (is_within(candidate, base_dir) or is_within(candidate, workshop)):
            raise ValidationError(f"path_outside_allowed_roots:{candidate}")


def source_text_declares_symbol(text: str, symbol: str) -> bool:
    pattern = re.compile(
        rf"^\s*(?:noncomputable\s+)?"
        rf"(?:theorem|lemma|def|abbrev|structure|inductive|class)\s+{re.escape(symbol)}\b",
        flags=re.MULTILINE,
    )
    return pattern.search(text) is not None


def source_declares_symbol(path: Path, symbol: str) -> bool:
    try:
        return source_text_declares_symbol(path.read_text(encoding="utf-8"), symbol)
    except (OSError, UnicodeDecodeError):
        return False


def strip_lean_comments(text: str) -> str:
    """Remove Lean comments without treating delimiters inside strings as comments."""
    output: list[str] = []
    index = 0
    block_depth = 0
    in_line_comment = False
    in_string = False
    in_quoted_identifier = False
    escaped = False
    while index < len(text):
        char = text[index]
        pair = text[index : index + 2]
        if in_line_comment:
            if char in "\r\n":
                in_line_comment = False
                output.append(char)
            else:
                output.append(" ")
            index += 1
            continue
        if block_depth:
            if pair == "/-":
                block_depth += 1
                output.extend((" ", " "))
                index += 2
                continue
            if pair == "-/":
                block_depth -= 1
                output.extend((" ", " "))
                index += 2
                continue
            output.append(char if char in "\r\n" else " ")
            index += 1
            continue
        if in_string:
            output.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            index += 1
            continue
        if in_quoted_identifier:
            output.append(char)
            if char == "»":
                in_quoted_identifier = False
            index += 1
            continue
        if pair == "--":
            output.extend((" ", " "))
            in_line_comment = True
            index += 2
            continue
        if pair == "/-":
            output.extend((" ", " "))
            block_depth = 1
            index += 2
            continue
        output.append(char)
        if char == '"':
            in_string = True
        elif char == "«":
            in_quoted_identifier = True
        index += 1
    if block_depth:
        raise ValidationError("candidate_unclosed_block_comment")
    if in_quoted_identifier:
        raise ValidationError("candidate_unclosed_quoted_identifier")
    return "".join(output)


def validate_registered_statements(
    tail: str, spec: ActionSpec
) -> tuple[tuple[str, str], ...]:
    if re.search(r"(?m)^\s*(?:axiom|opaque|unsafe\s+(?:def|theorem)|admit|sorry)\b", tail):
        raise ValidationError("candidate_forbidden_lean_declaration")
    for forbidden in spec.forbidden_candidate_symbols:
        if re.search(
            rf"(?<![\w']){re.escape(forbidden)}(?![\w'])",
            tail,
        ):
            raise ValidationError(f"candidate_forbidden_symbol:{forbidden}")
    code = strip_lean_comments(tail)
    for forbidden in spec.forbidden_candidate_symbols:
        if re.search(
            rf"(?<![\w']){re.escape(forbidden)}(?![\w'])",
            code,
        ):
            raise ValidationError(f"candidate_forbidden_symbol:{forbidden}")
    for label, pattern in spec.forbidden_candidate_patterns:
        try:
            matched = re.search(pattern, code)
        except re.error as exc:
            raise ValidationError(
                f"candidate_forbidden_pattern_invalid:{label}:{exc}"
            ) from exc
        if matched is not None:
            raise ValidationError(f"candidate_forbidden_pattern:{label}")
    if spec.declaration_namespace is not None:
        namespace = re.escape(spec.declaration_namespace)
        openings = list(
            re.finditer(rf"(?m)^\s*namespace\s+{namespace}\s*$", code)
        )
        closings = list(re.finditer(rf"(?m)^\s*end\s+{namespace}\s*$", code))
        if len(openings) != 1 or len(closings) != 1:
            raise ValidationError(
                "candidate_canonical_namespace_count:"
                f"{spec.declaration_namespace}:{len(openings)}:{len(closings)}"
            )
        opening = openings[0]
        closing = closings[0]
        if opening.end() >= closing.start():
            raise ValidationError("candidate_canonical_namespace_order_invalid")
        if code[: opening.start()].strip() or code[closing.end() :].strip():
            raise ValidationError("candidate_content_outside_canonical_namespace")
        code = code[opening.end() : closing.start()]
        if re.search(r"(?m)^\s*(?:namespace|section|end)\b", code):
            raise ValidationError("candidate_nested_namespace_or_section_not_allowed")
    local_instance_blocks = list(
        re.finditer(
            r"(?ms)^\s*local\s+instance\b.*?"
            r"(?=^\s*(?:def|theorem|lemma|abbrev|structure|inductive|class|"
            r"axiom|opaque|unsafe|local\s+instance)\b|\Z)",
            code,
        )
    )
    required_local_instance_count = 0
    if spec.required_local_instance_sha256 is not None:
        if len(local_instance_blocks) != 1:
            raise ValidationError(
                "candidate_required_local_instance_count:"
                f"expected=1:actual={len(local_instance_blocks)}"
            )
        canonical_local_instance = " ".join(
            local_instance_blocks[0].group(0).split()
        )
        actual_local_instance_sha256 = sha256_bytes(
            canonical_local_instance.encode("utf-8")
        )
        if actual_local_instance_sha256 != spec.required_local_instance_sha256:
            raise ValidationError(
                "candidate_required_local_instance_hash_mismatch:"
                f"{spec.required_local_instance_sha256}:"
                f"{actual_local_instance_sha256}"
            )
        required_local_instance_count = 1
    auxiliary_inventory: tuple[tuple[str, str], ...] = ()
    if spec.exact_top_level_declarations:
        declaration_scan_code = re.sub(
            r"(?m)^\s*#print\s+axioms\b[^\r\n]*$", "", code
        )
        if spec.auxiliary_name_pattern is None:
            named_declaration_commands = re.findall(
                r"(?<![\w'])(?:def|theorem|lemma|abbrev|structure|inductive|class|"
                r"axiom|axioms|constant|constants|variable|variables|parameter|"
                r"parameters|universe|universes|opaque|initialize|builtin_initialize|register_option|"
                r"declare_trace|declare_syntax_cat|syntax|macro|macro_rules|elab|"
                r"elab_rules|notation|infix|infixl|infixr|prefix|postfix)\b",
                declaration_scan_code,
            )
            anonymous_declarations = len(
                re.findall(
                    r"(?<![\w'])(?:example|instance)(?=\s|:)",
                    declaration_scan_code,
                )
            )
            if (
                required_local_instance_count
                and anonymous_declarations != required_local_instance_count
            ):
                raise ValidationError(
                    "candidate_anonymous_declaration_count:"
                    f"expected={required_local_instance_count}:"
                    f"actual={anonymous_declarations}"
                )
            declaration_count = (
                len(named_declaration_commands)
                + anonymous_declarations
                - required_local_instance_count
            )
            if declaration_count != len(spec.expected_theorems):
                raise ValidationError(
                    "candidate_top_level_declarations_mismatch:"
                    f"expected_count={len(spec.expected_theorems)}:"
                    f"actual_count={declaration_count}:"
                    f"anonymous={anonymous_declarations}"
                )
        else:
            if spec.max_auxiliary_declarations <= 0:
                raise ValidationError("candidate_auxiliary_limit_invalid")
            declaration_matches = list(
                re.finditer(
                    r"(?m)^\s*(?P<kind>def|theorem|lemma|abbrev|structure|inductive|class)"
                    r"\s+(?P<name>[^\s:{(\[]+)",
                    declaration_scan_code,
                )
            )
            named_declaration_commands = re.findall(
                r"(?<![\w'])(?:def|theorem|lemma|abbrev|structure|inductive|class|"
                r"axiom|axioms|constant|constants|variable|variables|parameter|"
                r"parameters|universe|universes|opaque|initialize|builtin_initialize|register_option|"
                r"declare_trace|declare_syntax_cat|syntax|macro|macro_rules|elab|"
                r"elab_rules|notation|infix|infixl|infixr|prefix|postfix)\b",
                declaration_scan_code,
            )
            anonymous_declarations = len(
                re.findall(
                    r"(?<![\w'])(?:example|instance)(?=\s|:)",
                    declaration_scan_code,
                )
            )
            declaration_count = (
                len(named_declaration_commands)
                + anonymous_declarations
                - required_local_instance_count
            )
            parsed_count = len(declaration_matches)
            if parsed_count != len(named_declaration_commands):
                raise ValidationError(
                    "candidate_uninventoried_top_level_command:"
                    f"named={len(named_declaration_commands)}:parsed={parsed_count}"
                )
            if required_local_instance_count:
                if anonymous_declarations != required_local_instance_count:
                    raise ValidationError(
                        "candidate_anonymous_declaration_count:"
                        f"expected={required_local_instance_count}:"
                        f"actual={anonymous_declarations}"
                    )
            elif anonymous_declarations:
                raise ValidationError("candidate_anonymous_declaration_not_inventoried")
            targets = set(spec.expected_theorems)
            extras = tuple(
                (match.group("kind"), match.group("name"))
                for match in declaration_matches
                if match.group("name") not in targets
            )
            if len(extras) > spec.max_auxiliary_declarations:
                raise ValidationError(
                    "candidate_auxiliary_declaration_limit_exceeded:"
                    f"limit={spec.max_auxiliary_declarations}:actual={len(extras)}"
                )
            for kind, name in extras:
                if kind not in {"def", "theorem", "lemma"}:
                    raise ValidationError(
                        f"candidate_auxiliary_kind_not_allowed:{kind}:{name}"
                    )
                if re.fullmatch(spec.auxiliary_name_pattern, name) is None:
                    raise ValidationError(
                        f"candidate_auxiliary_name_not_inventoried:{name}"
                    )
            allowed_count = len(spec.expected_theorems) + len(extras)
            if declaration_count != allowed_count:
                raise ValidationError(
                    "candidate_top_level_declarations_mismatch:"
                    f"expected_count={allowed_count}:"
                    f"actual_count={declaration_count}:"
                    f"anonymous={anonymous_declarations}"
                )
            auxiliary_inventory = extras
    for structure_name, expected_fields in spec.structure_field_requirements:
        structures = list(
            re.finditer(
                rf"(?ms)^\s*structure\s+{re.escape(structure_name)}\s+where\s*"
                rf"(?P<body>.*?)(?=^\s*(?:def|theorem|lemma|abbrev|structure|"
                rf"inductive|class)\s+\w|^\s*#print\b|^\s*end\b|\Z)",
                code,
            )
        )
        if len(structures) != 1:
            raise ValidationError(
                f"candidate_registered_structure_count:{structure_name}:"
                f"{len(structures)}"
            )
        actual_fields = tuple(
            " ".join(line.split())
            for line in structures[0].group("body").splitlines()
            if line.strip()
        )
        canonical_expected = tuple(" ".join(field.split()) for field in expected_fields)
        if actual_fields != canonical_expected:
            raise ValidationError(
                f"candidate_structure_fields_mismatch:{structure_name}:"
                f"expected={'|'.join(canonical_expected)}:"
                f"actual={'|'.join(actual_fields)}"
            )
    if re.search(r"\b(?:sorry|admit)\b", code):
        raise ValidationError("candidate_contains_unproved_placeholder")
    for qualified_name in spec.required_axiom_reports:
        reports = list(
            re.finditer(
                rf"(?m)^\s*#print\s+axioms\s+{re.escape(qualified_name)}\s*$",
                code,
            )
        )
        if len(reports) != 1:
            raise ValidationError(
                f"candidate_axiom_report_count:{qualified_name}:{len(reports)}"
            )
    if spec.exact_axiom_reports:
        actual_reports = tuple(
            re.findall(
                r"(?m)^\s*#print\s+axioms\s+([^\s]+)\s*$",
                code,
            )
        )
        if actual_reports != spec.required_axiom_reports:
            raise ValidationError(
                "candidate_axiom_reports_not_exact:"
                f"expected={','.join(spec.required_axiom_reports)}:"
                f"actual={','.join(actual_reports)}"
            )
        raw_residual_hash_code = tail
        for qualified_name in spec.required_axiom_reports:
            raw_residual_hash_code, removed = re.subn(
                rf"(?m)^\s*#print\s+axioms\s+{re.escape(qualified_name)}\s*$",
                "",
                raw_residual_hash_code,
                count=1,
            )
            if removed != 1:
                raise ValidationError(
                    f"candidate_raw_axiom_report_removal_count:{qualified_name}:{removed}"
                )
        if "#" in raw_residual_hash_code:
            raise ValidationError("candidate_unregistered_hash_command")
        residual_hash_code = code
        for qualified_name in spec.required_axiom_reports:
            residual_hash_code, removed = re.subn(
                rf"(?m)^\s*#print\s+axioms\s+{re.escape(qualified_name)}\s*$",
                "",
                residual_hash_code,
                count=1,
            )
            if removed != 1:
                raise ValidationError(
                    f"candidate_axiom_report_removal_count:{qualified_name}:{removed}"
                )
        if "#" in residual_hash_code:
            raise ValidationError("candidate_unregistered_hash_command")
    missing_proof_steps = [name for name in spec.proof_requirements if name not in code]
    if missing_proof_steps:
        raise ValidationError(
            "candidate_registered_proof_steps_missing:" + ",".join(missing_proof_steps)
        )
    missing_proof_symbols = [
        name
        for name in spec.proof_symbol_requirements
        if re.search(
            rf"(?<![\w']){re.escape(name)}(?![\w'])",
            code,
        )
        is None
    ]
    if missing_proof_symbols:
        raise ValidationError(
            "candidate_registered_proof_symbols_missing:"
            + ",".join(missing_proof_symbols)
        )
    for declaration, required_symbols in spec.declaration_proof_symbol_requirements:
        bodies = list(
            re.finditer(
                rf"(?ms)^\s*theorem\s+{re.escape(declaration)}\b.*?:=\s*by\b"
                rf"(?P<body>.*?)(?=^\s*(?:def|theorem|lemma|abbrev|structure|"
                rf"inductive|class)\s+\w|^\s*#print\b|\Z)",
                code,
            )
        )
        if len(bodies) != 1:
            raise ValidationError(
                f"candidate_registered_proof_body_count:{declaration}:{len(bodies)}"
            )
        body = bodies[0].group("body")
        missing_local_symbols = [
            symbol
            for symbol in required_symbols
            if re.search(
                rf"(?<![\w']){re.escape(symbol)}(?![\w'])",
                body,
            )
            is None
        ]
        if missing_local_symbols:
            raise ValidationError(
                f"candidate_registered_local_proof_symbols_missing:{declaration}:"
                + ",".join(missing_local_symbols)
            )
    type_pins = dict(spec.statement_type_sha256)
    for symbol, fragments in spec.statement_requirements:
        matches: list[tuple[str, re.Match[str]]] = []
        for kind, suffix in (
            ("theorem", r":=\s*by\b"),
            ("def", r"(?::=|(?=\r?\n\s*\|))"),
        ):
            matches.extend(
                (kind, match)
                for match in re.finditer(
                    rf"\b{kind}\s+{re.escape(symbol)}\b(?P<statement>.*?){suffix}",
                    code,
                    flags=re.DOTALL,
                )
            )
        if len(matches) != 1:
            raise ValidationError(f"candidate_registered_statement_count:{symbol}:{len(matches)}")
        kind, declaration_match = matches[0]
        statement = declaration_match.group("statement")
        if kind == "theorem" and re.search(r":\s*True\s*$", statement.strip()):
            raise ValidationError(f"candidate_weakened_to_true:{symbol}")
        missing = [fragment for fragment in fragments if fragment not in statement]
        if missing:
            raise ValidationError(
                f"candidate_statement_fragments_missing:{symbol}:{','.join(missing)}"
            )
        expected_type_hash = type_pins.get(symbol)
        if not expected_type_hash:
            raise ValidationError(f"candidate_statement_type_pin_missing:{symbol}")
        canonical_statement = " ".join((f"{kind} {symbol}" + statement).split())
        actual_type_hash = sha256_bytes(canonical_statement.encode("utf-8"))
        if actual_type_hash != expected_type_hash:
            raise ValidationError(
                f"candidate_statement_type_hash_mismatch:{symbol}:"
                f"{expected_type_hash}:{actual_type_hash}"
            )
    body_pins = dict(spec.definition_body_sha256)
    for symbol, fragments in spec.definition_body_requirements:
        assigned_bodies = list(
            re.finditer(
                rf"(?ms)^\s*def\s+{re.escape(symbol)}\b"
                rf"(?:(?!^\s*\|).)*?:=(?P<body>.*?)"
                rf"(?=^\s*(?:def|theorem|lemma|abbrev|structure|inductive|class)\s+\w|"
                rf"^\s*#print\b|^\s*end\b|\Z)",
                code,
            )
        )
        equation_bodies = list(
            re.finditer(
                rf"(?ms)^\s*def\s+{re.escape(symbol)}\b"
                rf"(?:(?!:=|^\s*\|).)*?(?P<body>^\s*\|.*?)"
                rf"(?=^\s*(?:def|theorem|lemma|abbrev|structure|inductive|class)\s+\w|"
                rf"^\s*#print\b|^\s*end\b|\Z)",
                code,
            )
        )
        bodies = assigned_bodies + equation_bodies
        if len(bodies) != 1:
            raise ValidationError(
                f"candidate_registered_definition_body_count:{symbol}:{len(bodies)}"
            )
        body = bodies[0].group("body")
        missing = [fragment for fragment in fragments if fragment not in body]
        if missing:
            raise ValidationError(
                f"candidate_definition_body_fragments_missing:{symbol}:"
                + ",".join(missing)
            )
        expected_body_hash = body_pins.get(symbol)
        if expected_body_hash:
            canonical_body = " ".join(body.split())
            actual_body_hash = sha256_bytes(canonical_body.encode("utf-8"))
            if actual_body_hash != expected_body_hash:
                raise ValidationError(
                    f"candidate_definition_body_hash_mismatch:{symbol}:"
                    f"{expected_body_hash}:{actual_body_hash}"
                )
    return auxiliary_inventory


class V415Preflight:
    def __init__(self, *, base_dir: Path, workshop: Path, v415_root: Path):
        self.base_dir = base_dir
        self.workshop = workshop
        self.v415_root = v415_root
        self.local_index = base_dir / "INDICE_GESTAO_KIMI.md"
        self.pinned_index = workshop / "INDICE_PEDRAS_KIMI.md"
        self.proof_manifest = v415_root / "tgl_kernel_proof_manifest.json"

    def run(
        self,
        order: Order,
        spec: PreflightSpec,
        *,
        persist: bool = True,
    ) -> dict[str, object]:
        handler_authorization_path = None
        if isinstance(spec, ActionSpec):
            handler_authorization_path = (
                validate_ordem011_revision3_handler_authorization(
                    order, spec, self.base_dir
                )
            )
        contract_sidecars = validate_contract_sidecars(self.base_dir, spec)
        prerequisite_receipts = validate_prerequisite_receipts(self.base_dir, spec)
        operator_override_path = None
        if isinstance(spec, ActionSpec):
            operator_override_path = validate_operator_override(self.base_dir, spec)
        module_path = require_regular_file_within(
            self.workshop / f"{spec.module}.lean",
            self.workshop,
            "preflight_module",
        )
        module_bytes = module_path.read_bytes()
        if len(module_bytes) < spec.source_baseline_size:
            raise ValidationError("preflight_source_baseline_size_too_small")
        verified_baseline = module_bytes[: spec.source_baseline_size]
        if sha256_bytes(verified_baseline) != spec.source_baseline_sha256:
            raise ValidationError("preflight_source_baseline_hash_mismatch")
        compiler_path = require_regular_file_within(
            self.workshop / "compilar_pedra.py",
            self.workshop,
            "preflight_compiler",
        )
        if sha256_file(compiler_path) != spec.compiler_sha256:
            raise ValidationError("preflight_compiler_hash_mismatch")
        um_path = self.v415_root / "um.py"
        for required in (self.local_index, self.pinned_index, self.proof_manifest, um_path):
            if not required.is_file():
                raise ValidationError(f"v415_preflight_source_missing:{required}")
        local_text = self.local_index.read_text(encoding="utf-8")
        if RULE_MARKER not in local_text:
            raise ValidationError("v415_rule_marker_missing")
        index_bytes = self.pinned_index.read_bytes()
        index_text = index_bytes.decode("utf-8")
        manifest_bytes = self.proof_manifest.read_bytes()
        try:
            manifest_text = manifest_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValidationError("v415_manifest_not_utf8") from exc
        try:
            manifest = json.loads(manifest_text)
        except json.JSONDecodeError as exc:
            raise ValidationError("v415_manifest_invalid_json") from exc
        if not isinstance(manifest, dict):
            raise ValidationError("v415_manifest_object_required")
        formal_source_hash = manifest.get("formal_source_hash")
        if not isinstance(formal_source_hash, str) or not re.fullmatch(
            r"[0-9a-f]{64}", formal_source_hash
        ):
            raise ValidationError("v415_manifest_formal_source_hash_invalid")
        try:
            with um_path.open("r", encoding="utf-8") as handle:
                um_head = handle.read(1024 * 1024)
        except UnicodeDecodeError as exc:
            raise ValidationError("v415_um_not_utf8") from exc
        version_match = re.search(
            r'^UM_VERSION\s*=\s*["\'](v[0-9]+)["\']', um_head, flags=re.MULTILINE
        )
        if not version_match or version_match.group(1) != "v415":
            raise ValidationError(
                f"v415_identity_mismatch:{version_match.group(1) if version_match else 'missing'}"
            )

        kernel_root = self.v415_root / "tgl_kernel"
        if not kernel_root.is_dir():
            raise ValidationError(f"v415_kernel_missing:{kernel_root}")
        manifest_pins = manifest.get("formal_files_sha256")
        if not isinstance(manifest_pins, dict) or not manifest_pins:
            raise ValidationError("v415_manifest_file_pins_missing")
        verified_manifest_pins = 0
        manifest_lean_files: list[Path] = []
        for relative, expected in sorted(manifest_pins.items()):
            if not isinstance(relative, str) or not isinstance(expected, str):
                raise ValidationError("v415_manifest_file_pin_invalid")
            if not re.fullmatch(r"[0-9a-f]{64}", expected):
                raise ValidationError(f"v415_manifest_file_hash_invalid:{relative}")
            pinned = require_regular_file_within(
                kernel_root / relative, kernel_root, "v415_manifest_file"
            )
            actual = sha256_file(pinned)
            if actual != expected:
                raise ValidationError(
                    f"v415_manifest_file_hash_mismatch:{relative}:{expected}:{actual}"
                )
            verified_manifest_pins += 1
            if pinned.suffix.casefold() == ".lean":
                manifest_lean_files.append(pinned)
        lean_files = tuple(manifest_lean_files)
        if not lean_files:
            raise ValidationError("v415_lean_catalog_empty")

        semantic: list[dict[str, object]] = []
        semantic_hashes: dict[str, str] = {}
        for reference in spec.semantic_references:
            verified_bytes: bytes | None = None
            verified_source_size: int | None = None
            if reference.origin == "v415":
                source = (self.v415_root / reference.relative_source).resolve(strict=False)
                source = require_regular_file_within(
                    source, self.v415_root, "v415_semantic_source"
                )
            elif reference.origin == "baseline":
                source = (self.workshop / reference.relative_source).resolve(strict=False)
                source = require_regular_file_within(
                    source, self.workshop, "baseline_semantic_source"
                )
                if source.name != f"{spec.module}.lean":
                    raise ValidationError(
                        f"baseline_semantic_module_mismatch:{reference.relative_source}"
                    )
                source_bytes = source.read_bytes()
                if len(source_bytes) < spec.source_baseline_size:
                    raise ValidationError("baseline_semantic_size_too_small")
                verified_bytes = source_bytes[: spec.source_baseline_size]
                if sha256_bytes(verified_bytes) != spec.source_baseline_sha256:
                    raise ValidationError("baseline_semantic_prefix_hash_mismatch")
            elif reference.origin == "workshop":
                source = (self.workshop / reference.relative_source).resolve(strict=False)
                source = require_regular_file_within(
                    source, self.workshop, "workshop_semantic_source"
                )
                if reference.expected_sha256 is None or re.fullmatch(
                    r"[0-9a-f]{64}", reference.expected_sha256
                ) is None:
                    raise ValidationError(
                        "workshop_semantic_expected_sha256_invalid:"
                        f"{reference.qualified_name}"
                    )
                if (
                    reference.expected_size is None
                    or not isinstance(reference.expected_size, int)
                    or reference.expected_size <= 0
                ):
                    raise ValidationError(
                        "workshop_semantic_expected_size_invalid:"
                        f"{reference.qualified_name}"
                    )
                source_bytes = source.read_bytes()
                verified_source_size = len(source_bytes)
                if verified_source_size != reference.expected_size:
                    raise ValidationError(
                        "workshop_semantic_size_mismatch:"
                        f"{reference.qualified_name}:{reference.expected_size}:"
                        f"{verified_source_size}"
                    )
                actual_workshop_sha256 = sha256_bytes(source_bytes)
                if actual_workshop_sha256 != reference.expected_sha256:
                    raise ValidationError(
                        "workshop_semantic_sha256_mismatch:"
                        f"{reference.qualified_name}:{reference.expected_sha256}:"
                        f"{actual_workshop_sha256}"
                    )
                verified_bytes = source_bytes
            else:
                raise ValidationError(f"semantic_reference_origin_invalid:{reference.origin}")
            symbol = reference.qualified_name.rsplit(".", 1)[-1]
            if verified_bytes is None:
                if not source_declares_symbol(source, symbol):
                    raise ValidationError(
                        f"v415_semantic_declaration_missing:{reference.qualified_name}"
                    )
                source_hash = sha256_file(source)
                verified_size = source.stat().st_size
            else:
                try:
                    verified_text = verified_bytes.decode("utf-8")
                except UnicodeDecodeError as exc:
                    raise ValidationError(
                        f"{reference.origin}_semantic_source_not_utf8"
                    ) from exc
                if not source_text_declares_symbol(verified_text, symbol):
                    raise ValidationError(
                        f"{reference.origin}_semantic_declaration_missing:"
                        f"{reference.qualified_name}"
                    )
                source_hash = sha256_bytes(verified_bytes)
                verified_size = len(verified_bytes)
            semantic_hashes[reference.qualified_name] = source_hash
            semantic.append(
                {
                    "qualified_name": reference.qualified_name,
                    "path": str(source),
                    "sha256": source_hash,
                    "source_bytes": (
                        verified_source_size
                        if verified_source_size is not None
                        else source.stat().st_size
                    ),
                    "verified_bytes": verified_size,
                    "role": reference.role,
                    "origin": reference.origin,
                }
            )

        hashes = {
            "source_baseline_prefix": sha256_bytes(verified_baseline),
            "compiler": sha256_file(compiler_path),
            "local_rule_index": sha256_file(self.local_index),
            "pinned_stone_index": sha256_bytes(index_bytes),
            "v415_proof_manifest": sha256_bytes(manifest_bytes),
            "v415_um_py": sha256_file(um_path),
            "v415_lean_catalog": tree_sha256(kernel_root, lean_files),
            "semantic_sources": semantic_hashes,
        }
        if operator_override_path is not None:
            hashes["operator_override"] = sha256_file(operator_override_path)
        if handler_authorization_path is not None:
            hashes["handler_authorization"] = sha256_file(
                handler_authorization_path
            )
        if contract_sidecars:
            hashes["contract_sidecars"] = {
                relative: actual for relative, _path, actual in contract_sidecars
            }
        if prerequisite_receipts:
            hashes["prerequisite_receipts"] = {
                relative: actual
                for relative, _path, actual in prerequisite_receipts
            }
        cache_key = sha256_bytes(
            json.dumps(
                {
                    "order": order.sha256,
                    "revision": order.revision,
                    "action_version": spec.version,
                    "hashes": hashes,
                },
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8")
        )
        receipt_path = self.base_dir / "estado" / f"{order.order_id}-preflight-v415.json"
        # Never trust a cached receipt as evidence of the current v415 bytes.  A
        # previous implementation returned any JSON carrying the right cache key,
        # which let an incomplete receipt bypass the manifest/source scan.  The
        # preflight is intentionally recomputed in full on every material boundary.

        exact_matches: list[dict[str, object]] = []
        index_mentions: dict[str, list[int]] = {}
        for symbol in spec.expected_theorems:
            index_mentions[symbol] = [
                number
                for number, line in enumerate(index_text.splitlines(), start=1)
                if symbol in line
            ]
            key_pattern = re.compile(rf'"[^"\r\n]*\.{re.escape(symbol)}"\s*:')
            if key_pattern.search(manifest_text):
                exact_matches.append(
                    {"symbol": symbol, "kind": "proof_manifest", "path": str(self.proof_manifest)}
                )
            for lean_path in lean_files:
                if source_declares_symbol(lean_path, symbol):
                    exact_matches.append(
                        {"symbol": symbol, "kind": "lean_declaration", "path": str(lean_path)}
                    )

        status = "JA_TIPADO_V415" if exact_matches else "CLEAR_REFINEMENT"
        receipt: dict[str, object] = {
            "protocol": "gestao-kimi-v415-preflight/v1",
            "timestamp": utc_now(),
            "order_id": order.order_id,
            "order_sha256": order.sha256,
            "revision": order.revision,
            "action": order.action,
            "action_version": spec.version,
            "cache_key": cache_key,
            "cache_reused": False,
            "rule_marker": RULE_MARKER,
            "index_first": True,
            "v415_identity": {
                "um_version": "v415",
                "um_path": str(um_path),
                "manifest_formal_source_hash": formal_source_hash,
                "manifest_timestamp": manifest.get("timestamp"),
                "lean_files": len(lean_files),
                "manifest_file_pins_verified": verified_manifest_pins,
            },
            "hashes": hashes,
            "index_mentions": index_mentions,
            "exact_v415_declarations": exact_matches,
            "semantic_references_reused": semantic,
            "residual_work": spec.residual_work,
            "status": status,
            "scope_note": (
                "Busca negativa vale apenas para o indice, manifesto e fontes v415 declarados; "
                "nao prova inexistencia global. Equivalencia nao registrada exige revisao do Kimi."
            ),
        }
        if operator_override_path is not None:
            receipt["operator_override"] = {
                "path": str(operator_override_path),
                "sha256": sha256_file(operator_override_path),
            }
        if handler_authorization_path is not None:
            receipt["handler_authorization"] = {
                "path": str(handler_authorization_path),
                "sha256": sha256_file(handler_authorization_path),
                "dispatch_id": ORDEM011_REVISION3_HANDLER_AUTHORIZATION[
                    "dispatch_id"
                ],
            }
        if contract_sidecars:
            receipt["contract_sidecars"] = [
                {
                    "relative_path": relative,
                    "path": str(path),
                    "sha256": actual,
                }
                for relative, path, actual in contract_sidecars
            ]
        if persist:
            atomic_write_json(receipt_path, receipt)
        return receipt


class _IO_COUNTERS(ctypes.Structure):
    _fields_ = [
        ("ReadOperationCount", ctypes.c_ulonglong),
        ("WriteOperationCount", ctypes.c_ulonglong),
        ("OtherOperationCount", ctypes.c_ulonglong),
        ("ReadTransferCount", ctypes.c_ulonglong),
        ("WriteTransferCount", ctypes.c_ulonglong),
        ("OtherTransferCount", ctypes.c_ulonglong),
    ]


class _JOBOBJECT_BASIC_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("PerProcessUserTimeLimit", ctypes.c_longlong),
        ("PerJobUserTimeLimit", ctypes.c_longlong),
        ("LimitFlags", wintypes.DWORD),
        ("MinimumWorkingSetSize", ctypes.c_size_t),
        ("MaximumWorkingSetSize", ctypes.c_size_t),
        ("ActiveProcessLimit", wintypes.DWORD),
        ("Affinity", ctypes.c_size_t),
        ("PriorityClass", wintypes.DWORD),
        ("SchedulingClass", wintypes.DWORD),
    ]


class _JOBOBJECT_EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("BasicLimitInformation", _JOBOBJECT_BASIC_LIMIT_INFORMATION),
        ("IoInfo", _IO_COUNTERS),
        ("ProcessMemoryLimit", ctypes.c_size_t),
        ("JobMemoryLimit", ctypes.c_size_t),
        ("PeakProcessMemoryUsed", ctypes.c_size_t),
        ("PeakJobMemoryUsed", ctypes.c_size_t),
    ]


class _THREADENTRY32(ctypes.Structure):
    _fields_ = [
        ("dwSize", wintypes.DWORD),
        ("cntUsage", wintypes.DWORD),
        ("th32ThreadID", wintypes.DWORD),
        ("th32OwnerProcessID", wintypes.DWORD),
        ("tpBasePri", wintypes.LONG),
        ("tpDeltaPri", wintypes.LONG),
        ("dwFlags", wintypes.DWORD),
    ]


def resume_suspended_process(process: subprocess.Popen[str]) -> None:
    """Resume every initial thread only after the process is inside the Job Object."""
    if os.name != "nt":
        return
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    snapshot_flag = 0x00000004  # TH32CS_SNAPTHREAD
    thread_access = 0x0002  # THREAD_SUSPEND_RESUME
    invalid_handle = ctypes.c_void_p(-1).value
    kernel32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    kernel32.Thread32First.argtypes = [wintypes.HANDLE, ctypes.POINTER(_THREADENTRY32)]
    kernel32.Thread32First.restype = wintypes.BOOL
    kernel32.Thread32Next.argtypes = [wintypes.HANDLE, ctypes.POINTER(_THREADENTRY32)]
    kernel32.Thread32Next.restype = wintypes.BOOL
    kernel32.OpenThread.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel32.OpenThread.restype = wintypes.HANDLE
    kernel32.ResumeThread.argtypes = [wintypes.HANDLE]
    kernel32.ResumeThread.restype = wintypes.DWORD
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel32.CloseHandle.restype = wintypes.BOOL
    snapshot = kernel32.CreateToolhelp32Snapshot(snapshot_flag, 0)
    if not snapshot or snapshot == invalid_handle:
        raise ExecutorError(f"CreateToolhelp32Snapshot_failed:{ctypes.get_last_error()}")
    resumed = 0
    try:
        entry = _THREADENTRY32()
        entry.dwSize = ctypes.sizeof(_THREADENTRY32)
        ok = kernel32.Thread32First(snapshot, ctypes.byref(entry))
        while ok:
            if entry.th32OwnerProcessID == process.pid:
                thread = kernel32.OpenThread(thread_access, False, entry.th32ThreadID)
                if not thread:
                    raise ExecutorError(f"OpenThread_failed:{ctypes.get_last_error()}")
                try:
                    previous = kernel32.ResumeThread(thread)
                    if previous == 0xFFFFFFFF:
                        raise ExecutorError(f"ResumeThread_failed:{ctypes.get_last_error()}")
                    resumed += 1
                finally:
                    kernel32.CloseHandle(thread)
            ok = kernel32.Thread32Next(snapshot, ctypes.byref(entry))
    finally:
        kernel32.CloseHandle(snapshot)
    if resumed == 0:
        raise ExecutorError("suspended_process_thread_not_found")


class WindowsKillJob:
    KILL_ON_JOB_CLOSE = 0x00002000
    EXTENDED_LIMIT_INFORMATION = 9

    def __init__(self) -> None:
        self.handle = None
        if os.name != "nt":
            return
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
        kernel32.CreateJobObjectW.restype = wintypes.HANDLE
        kernel32.SetInformationJobObject.argtypes = [
            wintypes.HANDLE,
            ctypes.c_int,
            ctypes.c_void_p,
            wintypes.DWORD,
        ]
        kernel32.SetInformationJobObject.restype = wintypes.BOOL
        kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
        kernel32.AssignProcessToJobObject.restype = wintypes.BOOL
        kernel32.TerminateJobObject.argtypes = [wintypes.HANDLE, wintypes.UINT]
        kernel32.TerminateJobObject.restype = wintypes.BOOL
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL
        handle = kernel32.CreateJobObjectW(None, None)
        if not handle:
            raise ExecutorError(f"CreateJobObject_failed:{ctypes.get_last_error()}")
        info = _JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
        info.BasicLimitInformation.LimitFlags = self.KILL_ON_JOB_CLOSE
        ok = kernel32.SetInformationJobObject(
            handle,
            self.EXTENDED_LIMIT_INFORMATION,
            ctypes.byref(info),
            ctypes.sizeof(info),
        )
        if not ok:
            error = ctypes.get_last_error()
            kernel32.CloseHandle(handle)
            raise ExecutorError(f"SetInformationJobObject_failed:{error}")
        self.handle = handle
        self.kernel32 = kernel32

    def assign(self, process: subprocess.Popen[str]) -> None:
        if self.handle is None:
            return
        ok = self.kernel32.AssignProcessToJobObject(self.handle, wintypes.HANDLE(process._handle))
        if not ok:
            raise ExecutorError(f"AssignProcessToJobObject_failed:{ctypes.get_last_error()}")

    def terminate(self, exit_code: int = 1) -> None:
        if self.handle is not None:
            self.kernel32.TerminateJobObject(self.handle, exit_code)

    def close(self) -> None:
        if self.handle is not None:
            self.kernel32.CloseHandle(self.handle)
            self.handle = None


def run_fixed_command(
    command: Sequence[str], *, cwd: Path, timeout: int, log_path: Path
) -> dict[str, object]:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    creationflags = 0
    if os.name == "nt":
        creationflags = subprocess.CREATE_NEW_PROCESS_GROUP | 0x00000004  # CREATE_SUSPENDED
    job = WindowsKillJob()
    process: subprocess.Popen[str] | None = None
    started = time.monotonic()
    child_env = dict(os.environ)
    child_env["PYTHONIOENCODING"] = "utf-8"
    child_env["PYTHONUTF8"] = "1"
    try:
        process = subprocess.Popen(
            list(command),
            cwd=str(cwd),
            shell=False,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=creationflags,
            start_new_session=(os.name != "nt"),
            env=child_env,
        )
        try:
            job.assign(process)
            resume_suspended_process(process)
        except Exception:
            job.terminate(1)
            if process.poll() is None:
                process.kill()
            process.wait(timeout=10)
            raise
        try:
            output, _ = process.communicate(timeout=timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            timed_out = True
            job.terminate(124)
            if process.poll() is None:
                process.kill()
            output, _ = process.communicate(timeout=30)
        except KeyboardInterrupt:
            job.terminate(130)
            if process.poll() is None:
                process.kill()
            process.communicate(timeout=30)
            raise
        atomic_write_text(log_path, output)
        return {
            "returncode": 124 if timed_out else int(process.returncode),
            "timed_out": timed_out,
            "seconds": round(time.monotonic() - started, 6),
            "log_path": str(log_path),
            "log_sha256": sha256_file(log_path),
        }
    finally:
        if process is not None and process.poll() is None:
            job.terminate(1)
            process.kill()
            process.wait(timeout=30)
        job.close()


CompileRunner = Callable[[Sequence[str]], Mapping[str, object]]
DispatchRunner = Callable[[Mapping[str, object]], Mapping[str, object]]


class KimiExecutor:
    def __init__(
        self,
        *,
        base_dir: Path = DEFAULT_BASE,
        workshop: Path = DEFAULT_WORKSHOP,
        v415_root: Path = DEFAULT_V415_ROOT,
        timeout_seconds: int = DEFAULT_TIMEOUT_SECONDS,
        compile_runner: Callable[..., Mapping[str, object]] | None = None,
        dispatch_runner: DispatchRunner | None = None,
        checkpoint_verifier: Callable[..., Mapping[str, object]] | None = None,
        action_specs: Mapping[str, ActionSpec] | None = None,
        pending_action_specs: Mapping[str, PendingActionSpec] | None = None,
    ) -> None:
        self.base_dir = base_dir.resolve(strict=False)
        self.workshop = workshop.resolve(strict=False)
        self.v415_root = v415_root.resolve(strict=False)
        self.timeout_seconds = timeout_seconds
        self.action_specs = dict(ACTION_SPECS if action_specs is None else action_specs)
        self.pending_action_specs = dict(
            PENDING_ACTION_SPECS
            if pending_action_specs is None
            else pending_action_specs
        )
        self.orders_dir = self.base_dir / "pedidos"
        self.responses_dir = self.base_dir / "respostas"
        self.state_dir = self.base_dir / "estado"
        self.candidates_dir = self.state_dir / "candidatos"
        self.logs_dir = self.base_dir / "logs"
        self.events_path = self.logs_dir / "eventos.jsonl"
        self.lock_path = self.state_dir / "executor.lock"
        self.preflight = V415Preflight(
            base_dir=self.base_dir,
            workshop=self.workshop,
            v415_root=self.v415_root,
        )
        self.compile_runner = compile_runner
        self.dispatch_runner = dispatch_runner
        self.checkpoint_verifier = checkpoint_verifier
        for directory in (
            self.orders_dir,
            self.responses_dir,
            self.state_dir,
            self.candidates_dir,
            self.logs_dir,
        ):
            directory.mkdir(parents=True, exist_ok=True)

    def event(
        self,
        order_id: str,
        action: str,
        result: str,
        artifact: Path | None = None,
    ) -> None:
        append_jsonl(
            self.events_path,
            {
                "timestamp": utc_now(),
                "id": order_id,
                "acao": action,
                "resultado": result,
                "artefato": str(artifact) if artifact else None,
            },
        )

    def state_path(self, order_id: str) -> Path:
        return self.state_dir / f"{order_id}.json"

    def load_state(self, order_id: str) -> dict[str, object] | None:
        path = self.state_path(order_id)
        return read_json(path) if path.is_file() else None

    def save_state(self, state: Mapping[str, object]) -> Path:
        value = state.get("estado")
        if value not in STATE_VALUES:
            raise ExecutorError(f"invalid_state_value:{value}")
        path = self.state_path(str(state["id"]))
        atomic_write_json(path, state)
        return path

    def candidate_path(self, order: Order) -> Path:
        return self.candidates_dir / f"{order.order_id}-r{order.revision}.lean"

    def candidate_entry_exists(self, order: Order) -> bool:
        """True for any directory entry, including a broken link or reparse point."""
        return os.path.lexists(self.candidate_path(order))

    def validate_candidate_review(
        self,
        order: Order,
        spec: ActionSpec,
        candidate_path: Path,
        candidate_sha256: str,
        auxiliary_inventory: tuple[tuple[str, str], ...],
    ) -> dict[str, object] | None:
        """Require a candidate-pinned review from custody outside the Kimi bench.

        This gate deliberately does not pretend that lexical scans decide uniformity
        or polynomial cost.  The review artifact lives outside ``base_dir`` and the
        workshop, under a coordinator-owned custody root, and its filename is derived
        from the exact candidate hash.  ``builder``/``reviewer`` labels remain audit
        metadata, not cryptographic identities.  Absence, FAIL, staleness, malformed
        evidence, or evidence placed back inside the candidate bench stops before
        source installation and before the compiler.
        """

        custody_root_text = spec.candidate_review_custody_root
        if custody_root_text is None:
            return None
        custody_root = Path(custody_root_text)
        if (
            not custody_root.is_absolute()
            or is_within(custody_root, self.base_dir)
            or is_within(custody_root, self.workshop)
        ):
            raise CandidateReviewPendingError(
                f"candidate_review_custody_root_invalid:{custody_root}"
            )
        if not custody_root.is_dir():
            raise CandidateReviewPendingError(
                f"candidate_review_custody_root_missing:{custody_root}"
            )
        expected_name = (
            f"{order.order_id}-r{order.revision}-{candidate_sha256}-review.json"
        )
        if re.fullmatch(r"[A-Za-z0-9_.-]+", expected_name) is None:
            raise CandidateReviewPendingError(
                f"candidate_review_path_contract_invalid:{expected_name}"
            )
        review_path = custody_root / expected_name
        if not os.path.lexists(review_path):
            raise CandidateReviewPendingError(
                f"candidate_review_missing:{review_path}"
            )
        try:
            review_path = require_regular_file_within(
                review_path, custody_root, "candidate_review_external_custody"
            )
            review_bytes = review_path.read_bytes()
            review = parse_json_bytes_without_duplicate_keys(
                review_bytes, "candidate_review"
            )
        except Exception as exc:
            raise CandidateReviewPendingError(safe_error_text(exc)) from exc

        expected_keys = {
            "protocol",
            "order_id",
            "revision",
            "order_sha256",
            "action",
            "module",
            "candidate_path",
            "candidate_sha256",
            "builder",
            "reviewer",
            "verdict",
            "checks",
            "auxiliary_inventory",
            "findings",
        }
        if set(review) != expected_keys:
            raise CandidateReviewPendingError(
                "candidate_review_keys_mismatch:"
                + ",".join(sorted(set(review) ^ expected_keys))
            )
        identity = {
            "protocol": "gestao-kimi-candidate-review/v1",
            "order_id": order.order_id,
            "revision": order.revision,
            "order_sha256": order.sha256,
            "action": order.action,
            "module": order.module,
            "candidate_path": (
                f"estado/candidatos/{order.order_id}-r{order.revision}.lean"
            ),
            "candidate_sha256": candidate_sha256,
        }
        for key, expected in identity.items():
            if review.get(key) != expected:
                raise CandidateReviewPendingError(
                    f"candidate_review_identity_mismatch:{key}:"
                    f"expected={expected}:actual={safe_error_text(review.get(key))}"
                )
        if sha256_file(candidate_path) != candidate_sha256:
            raise CandidateReviewPendingError(
                "candidate_review_candidate_changed_during_validation"
            )
        builder = review.get("builder")
        reviewer = review.get("reviewer")
        actor_pattern = r"[A-Za-z0-9_.:@/-]{3,160}"
        if (
            not isinstance(builder, str)
            or not isinstance(reviewer, str)
            or re.fullmatch(actor_pattern, builder) is None
            or re.fullmatch(actor_pattern, reviewer) is None
            or builder == reviewer
        ):
            raise CandidateReviewPendingError(
                "candidate_review_distinct_reviewer_required"
            )
        findings = review.get("findings")
        if not isinstance(findings, list) or any(
            not isinstance(item, str) or not item.strip() for item in findings
        ):
            raise CandidateReviewPendingError(
                "candidate_review_findings_invalid"
            )
        if review.get("verdict") != "PASS" or findings:
            raise CandidateReviewPendingError(
                "candidate_review_not_pass:"
                + safe_error_text(review.get("verdict"))
                + ":"
                + "|".join(findings)
            )
        checks = review.get("checks")
        checks_contract = spec.candidate_review_checks
        if not checks_contract:
            raise CandidateReviewPendingError(
                "candidate_review_checklist_contract_missing"
            )
        if not isinstance(checks, dict) or set(checks) != set(checks_contract):
            raise CandidateReviewPendingError(
                "candidate_review_checklist_mismatch"
            )
        failed_checks = [
            key for key in checks_contract if checks.get(key) is not True
        ]
        if failed_checks:
            raise CandidateReviewPendingError(
                "candidate_review_checks_not_passed:" + ",".join(failed_checks)
            )
        expected_inventory = [
            {"kind": kind, "name": name} for kind, name in auxiliary_inventory
        ]
        if review.get("auxiliary_inventory") != expected_inventory:
            raise CandidateReviewPendingError(
                "candidate_review_auxiliary_inventory_mismatch"
            )

        review_sha256 = sha256_bytes(review_bytes)
        custody_path = (
            self.logs_dir
            / f"{order.order_id}-candidate-review-{review_sha256}.json"
        )
        if custody_path.exists():
            if sha256_file(custody_path) != review_sha256:
                raise CandidateReviewPendingError(
                    "candidate_review_custody_hash_conflict"
                )
        else:
            atomic_write_bytes(custody_path, review_bytes)
            if sha256_file(custody_path) != review_sha256:
                raise CandidateReviewPendingError(
                    "candidate_review_custody_write_mismatch"
                )
        return {
            "review_path": str(review_path),
            "review_sha256": review_sha256,
            "review_custody_path": str(custody_path),
            "reviewer": reviewer,
            "builder": builder,
        }

    def scientific_block_path(
        self, order: Order, spec: ActionSpec
    ) -> Path | None:
        relative = spec.scientific_block_relative_path
        if relative is None:
            return None
        expected = (
            f"estado/{order.order_id}-bloqueio-cientifico-r{order.revision}.json"
        )
        if relative != expected or re.fullmatch(
            r"estado/[A-Za-z0-9_.-]+", relative
        ) is None:
            raise ValidationError(
                f"scientific_block_path_contract_invalid:{relative}"
            )
        return self.base_dir / Path(relative)

    def scientific_evidence_file(
        self,
        relative: object,
        expected_sha256: object,
        label: str,
    ) -> Path:
        if not isinstance(relative, str) or "\\" in relative:
            raise ValidationError(f"{label}_relative_path_invalid")
        parts = relative.split("/")
        if (
            len(parts) < 2
            or parts[0] != "estado"
            or any(
                re.fullmatch(r"(?=.*[A-Za-z0-9_])[A-Za-z0-9_.-]+", part)
                is None
                for part in parts[1:]
            )
        ):
            raise ValidationError(f"{label}_relative_path_invalid:{relative}")
        if not isinstance(expected_sha256, str) or re.fullmatch(
            r"[0-9a-f]{64}", expected_sha256
        ) is None:
            raise ValidationError(f"{label}_sha256_invalid")
        path = require_regular_file_within(
            self.base_dir.joinpath(*parts), self.state_dir, label
        )
        if path.stat().st_size > 8 * 1024 * 1024:
            raise ValidationError(f"{label}_too_large:{path.stat().st_size}")
        actual = sha256_file(path)
        if actual != expected_sha256:
            raise ValidationError(
                f"{label}_sha256_mismatch:{expected_sha256}:{actual}"
            )
        return path

    @staticmethod
    def checkpoint_action_spec(spec: ActionSpec) -> ActionSpec:
        targets = set(ORDEM008_CHECKPOINT_TARGETS)
        reports = tuple(
            f"TGLExt.AFechoCompletoIALDCheckpoint.{name}"
            for name in ORDEM008_CHECKPOINT_TARGETS
        )
        return dataclasses.replace(
            spec,
            expected_theorems=ORDEM008_CHECKPOINT_TARGETS,
            statement_requirements=tuple(
                item for item in spec.statement_requirements if item[0] in targets
            ),
            statement_type_sha256=tuple(
                item for item in spec.statement_type_sha256 if item[0] in targets
            ),
            proof_requirements=(),
            proof_symbol_requirements=(),
            declaration_proof_symbol_requirements=(),
            definition_body_requirements=tuple(
                item
                for item in spec.definition_body_requirements
                if item[0] in targets
            ),
            definition_body_sha256=tuple(
                item for item in spec.definition_body_sha256 if item[0] in targets
            ),
            declaration_namespace="TGLExt.AFechoCompletoIALDCheckpoint",
            required_axiom_reports=reports,
            exact_top_level_declarations=True,
            auxiliary_name_pattern=None,
            max_auxiliary_declarations=0,
            candidate_review_relative_path=None,
            candidate_review_custody_root=None,
            scientific_block_relative_path=None,
            exact_axiom_reports=True,
        )

    def validate_scientific_checkpoint_source(
        self,
        source_path: Path,
        spec: ActionSpec,
    ) -> tuple[str, ...]:
        try:
            text = source_path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise ValidationError("scientific_checkpoint_source_not_utf8") from exc
        marker = "namespace TGLExt.AFechoCompletoIALDCheckpoint"
        if text.count(marker) != 1:
            raise ValidationError("scientific_checkpoint_namespace_count_invalid")
        prefix, body = text.split(marker, 1)
        prefix_without_comments = strip_lean_comments(prefix)
        imports: list[str] = []
        for line in prefix_without_comments.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            match = re.fullmatch(
                r"import\s+([A-Za-z_][A-Za-z0-9_'.]*)", stripped
            )
            if match is None:
                raise ValidationError(
                    "scientific_checkpoint_content_before_namespace"
                )
            imports.append(match.group(1))
        if tuple(imports) != ORDEM008_CHECKPOINT_IMPORTS:
            raise ValidationError("scientific_checkpoint_imports_not_exact")
        checkpoint_spec = self.checkpoint_action_spec(spec)
        inventory = validate_registered_statements(marker + body, checkpoint_spec)
        if inventory:
            raise ValidationError("scientific_checkpoint_auxiliary_not_allowed")
        return checkpoint_spec.required_axiom_reports

    def checkpoint_lean_path(self) -> tuple[Path, ...]:
        return (
            ORDEM008_CHECKPOINT_DEPENDENCY_ROOT.resolve(strict=True),
            ORDEM008_CHECKPOINT_OVERLAY.resolve(strict=True),
            *(root.resolve(strict=True) for root in ORDEM008_CHECKPOINT_PACKAGE_ROOTS),
        )

    def verify_checkpoint_dependencies(self) -> dict[str, object]:
        # This verifier can live for many cycles in ``--watch`` mode.  Re-read
        # and re-hash every pinned dependency on every scientific-block check;
        # a process-local cache would make a mutation after the first cycle
        # invisible to the same executor.
        receipt_path = require_regular_file_within(
            ORDEM008_CHECKPOINT_DEPENDENCY_RECEIPT,
            ORDEM008_CHECKPOINT_DEPENDENCY_ROOT,
            "scientific_checkpoint_dependency_receipt",
        )
        if (
            sha256_file(receipt_path)
            != ORDEM008_CHECKPOINT_DEPENDENCY_RECEIPT_SHA256
        ):
            raise ValidationError("scientific_checkpoint_dependency_receipt_mismatch")
        receipt = read_json_without_duplicate_keys(
            receipt_path, "scientific_checkpoint_dependency_receipt"
        )
        if (
            receipt.get("protocol") != "iald-kimi-lean-dependency-root/v1"
            or receipt.get("status") != "COPIED_VERIFIED"
            or receipt.get("lean_executable_sha256")
            != ORDEM008_CHECKPOINT_LEAN_SHA256
            or receipt.get("dependency_root")
            != str(ORDEM008_CHECKPOINT_DEPENDENCY_ROOT)
            or receipt.get("allowed_direct_imports")
            != list(ORDEM008_CHECKPOINT_IMPORTS)
        ):
            raise ValidationError("scientific_checkpoint_dependency_receipt_invalid")
        raw_files = receipt.get("files")
        if not isinstance(raw_files, list) or len(raw_files) != 2:
            raise ValidationError("scientific_checkpoint_dependency_files_invalid")
        expected = {
            str(ORDEM008_CHECKPOINT_DEPENDENCY_ROOT / "AProdutorIALD.olean"): (
                51400,
                "6f7cd29bb4af1957f087ac9549e02a1dd3aa7c0b90f394296a58ebe1be8ad5f1",
            ),
            str(ORDEM008_CHECKPOINT_INIT): (
                5888,
                "9e6e77b58b46742b93b7de481229698d853595479a6e154e9c6fcfdf63b485c8",
            ),
        }
        observed: dict[str, tuple[int, str]] = {}
        for item in raw_files:
            if not isinstance(item, dict):
                raise ValidationError("scientific_checkpoint_dependency_file_invalid")
            path_text = item.get("path")
            size = item.get("bytes")
            digest = item.get("sha256")
            if (
                not isinstance(path_text, str)
                or type(size) is not int
                or not isinstance(digest, str)
            ):
                raise ValidationError("scientific_checkpoint_dependency_file_invalid")
            path = Path(path_text).resolve(strict=True)
            if path not in {
                (ORDEM008_CHECKPOINT_DEPENDENCY_ROOT / "AProdutorIALD.olean").resolve(
                    strict=True
                ),
                ORDEM008_CHECKPOINT_INIT.resolve(strict=True),
            }:
                raise ValidationError("scientific_checkpoint_dependency_path_invalid")
            if path.stat().st_size != size or sha256_file(path) != digest:
                raise ValidationError("scientific_checkpoint_dependency_hash_mismatch")
            observed[str(path)] = (size, digest)
        if observed != expected:
            raise ValidationError("scientific_checkpoint_dependencies_not_exact")
        verified = {
            "verified": True,
            "receipt_path": str(receipt_path),
            "receipt_sha256": sha256_file(receipt_path),
            "files": [
                {"path": path, "bytes": value[0], "sha256": value[1]}
                for path, value in expected.items()
            ],
        }
        return verified

    def verify_checkpoint_package_roots(self) -> dict[str, object]:
        # Deliberately uncached: package roots are external inputs, not
        # immutable Python constants, and ``--watch`` must observe later byte
        # changes before accepting a terminal block.
        receipt_path = require_regular_file_within(
            ORDEM008_CHECKPOINT_PACKAGE_RECEIPT,
            ORDEM008_CHECKPOINT_DEPENDENCY_ROOT,
            "scientific_checkpoint_package_receipt",
        )
        if sha256_file(receipt_path) != ORDEM008_CHECKPOINT_PACKAGE_RECEIPT_SHA256:
            raise ValidationError("scientific_checkpoint_package_receipt_mismatch")
        receipt = read_json_without_duplicate_keys(
            receipt_path, "scientific_checkpoint_package_receipt"
        )
        raw_roots = receipt.get("roots")
        if (
            receipt.get("protocol") != "iald-kimi-lean-package-roots/v1"
            or receipt.get("status") != "PINNED_VERIFIED"
            or not isinstance(raw_roots, list)
            or len(raw_roots) != len(ORDEM008_CHECKPOINT_PACKAGE_ROOTS)
        ):
            raise ValidationError("scientific_checkpoint_package_receipt_invalid")
        expected_paths = [
            str(root.resolve(strict=True)) for root in ORDEM008_CHECKPOINT_PACKAGE_ROOTS
        ]
        observed: list[dict[str, object]] = []
        for expected_path, item in zip(expected_paths, raw_roots):
            if not isinstance(item, dict) or set(item) != {
                "root",
                "olean_count",
                "olean_bytes",
                "tree_sha256",
            }:
                raise ValidationError("scientific_checkpoint_package_root_invalid")
            if item.get("root") != expected_path:
                raise ValidationError("scientific_checkpoint_package_path_invalid")
            root = Path(expected_path).resolve(strict=True)
            files = tuple(root.rglob("*.olean"))
            if (
                type(item.get("olean_count")) is not int
                or type(item.get("olean_bytes")) is not int
                or not isinstance(item.get("tree_sha256"), str)
                or len(files) != item["olean_count"]
                or sum(path.stat().st_size for path in files)
                != item["olean_bytes"]
            ):
                raise ValidationError("scientific_checkpoint_package_inventory_mismatch")
            tree_digest = hashlib.sha256()
            for path in sorted(
                files, key=lambda value: value.relative_to(root).as_posix()
            ):
                relative = path.relative_to(root).as_posix()
                tree_digest.update(relative.encode("utf-8"))
                tree_digest.update(b"\0")
                tree_digest.update(bytes.fromhex(sha256_file(path)))
                tree_digest.update(b"\0")
            actual_tree = tree_digest.hexdigest()
            if actual_tree != item["tree_sha256"]:
                raise ValidationError("scientific_checkpoint_package_tree_mismatch")
            observed.append(
                {
                    "root": expected_path,
                    "olean_count": len(files),
                    "olean_bytes": item["olean_bytes"],
                    "tree_sha256": actual_tree,
                }
            )
        verified = {
            "verified": True,
            "receipt_path": str(receipt_path),
            "receipt_sha256": sha256_file(receipt_path),
            "roots": observed,
        }
        return verified

    def verify_checkpoint_overlay(self) -> dict[str, object]:
        # Deliberately uncached for the same long-lived-executor reason as the
        # dependency and package-root verifiers above.
        receipt_path = require_regular_file_within(
            ORDEM008_CHECKPOINT_OVERLAY_RECEIPT,
            ORDEM008_CHECKPOINT_OVERLAY_RECEIPT.parent,
            "scientific_checkpoint_overlay_receipt",
        )
        if sha256_file(receipt_path) != ORDEM008_CHECKPOINT_OVERLAY_RECEIPT_SHA256:
            raise ValidationError("scientific_checkpoint_overlay_receipt_mismatch")
        receipt = read_json_without_duplicate_keys(
            receipt_path, "scientific_checkpoint_overlay_receipt"
        )
        if (
            receipt.get("protocol") != "iald-kimi-v415-olean-overlay/v1"
            or receipt.get("status") != "COPIED_VERIFIED"
            or receipt.get("tree_sha256") != ORDEM008_CHECKPOINT_OVERLAY_TREE_SHA256
            or receipt.get("working_copy") != str(ORDEM008_CHECKPOINT_OVERLAY)
        ):
            raise ValidationError("scientific_checkpoint_overlay_receipt_invalid")
        overlay_module_root = ORDEM008_CHECKPOINT_OVERLAY
        overlay_files = tuple(overlay_module_root.rglob("*.olean"))
        if len(overlay_files) != receipt.get("olean_count"):
            raise ValidationError("scientific_checkpoint_overlay_count_mismatch")
        if sum(path.stat().st_size for path in overlay_files) != receipt.get("olean_bytes"):
            raise ValidationError("scientific_checkpoint_overlay_size_mismatch")
        tree_digest = hashlib.sha256()
        for path in sorted(
            overlay_files,
            key=lambda item: item.relative_to(overlay_module_root).as_posix(),
        ):
            relative = path.relative_to(overlay_module_root).as_posix()
            tree_digest.update(relative.encode("utf-8"))
            tree_digest.update(b"\0")
            tree_digest.update(bytes.fromhex(sha256_file(path)))
            tree_digest.update(b"\0")
        actual_tree = tree_digest.hexdigest()
        if actual_tree != ORDEM008_CHECKPOINT_OVERLAY_TREE_SHA256:
            raise ValidationError("scientific_checkpoint_overlay_tree_mismatch")
        verified = {
            "receipt_path": str(receipt_path),
            "receipt_sha256": sha256_file(receipt_path),
            "tree_sha256": actual_tree,
            "olean_count": len(overlay_files),
        }
        return verified

    def verify_scientific_checkpoint_compile(
        self,
        source_path: Path,
        expected_olean_path: Path,
    ) -> dict[str, object]:
        expected_olean_sha256 = sha256_file(expected_olean_path)
        if self.checkpoint_verifier is not None:
            raw = dict(
                self.checkpoint_verifier(
                    source_path=source_path,
                    expected_olean_path=expected_olean_path,
                    expected_olean_sha256=expected_olean_sha256,
                )
            )
        else:
            lean = require_regular_file_within(
                ORDEM008_CHECKPOINT_LEAN,
                ORDEM008_CHECKPOINT_LEAN.parent,
                "scientific_checkpoint_lean",
            )
            lean_sha256 = sha256_file(lean)
            if lean_sha256 != ORDEM008_CHECKPOINT_LEAN_SHA256:
                raise ValidationError("scientific_checkpoint_lean_hash_mismatch")
            overlay = self.verify_checkpoint_overlay()
            dependencies = self.verify_checkpoint_dependencies()
            package_roots = self.verify_checkpoint_package_roots()
            lean_paths = self.checkpoint_lean_path()
            child_env = dict(os.environ)
            child_env["LEAN_PATH"] = os.pathsep.join(str(path) for path in lean_paths)
            child_env["PYTHONIOENCODING"] = "utf-8"
            child_env["PYTHONUTF8"] = "1"
            with tempfile.NamedTemporaryFile(
                mode="wb",
                dir=source_path.parent,
                prefix=".ordem008_checkpoint_verify_",
                suffix=".olean",
                delete=False,
            ) as stream:
                recomputed_olean = Path(stream.name)
            recomputed_olean.unlink()
            try:
                dependency_probe = subprocess.run(
                    [str(lean), "--deps", str(source_path)],
                    cwd=source_path.parent,
                    env=child_env,
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    timeout=min(self.timeout_seconds, 60),
                    check=False,
                )
                dependency_output = dependency_probe.stdout.decode(
                    "utf-8", errors="replace"
                )
                if dependency_probe.returncode != 0:
                    raise ValidationError(
                        "scientific_checkpoint_dependency_probe_failed:"
                        f"rc={dependency_probe.returncode}:output_sha256="
                        f"{sha256_bytes(dependency_output.encode('utf-8'))}"
                    )
                dependency_paths = {
                    str(Path(line.strip()).resolve(strict=True)).casefold()
                    for line in dependency_output.splitlines()
                    if line.strip()
                }
                expected_dependencies = {
                    str(ORDEM008_CHECKPOINT_INIT.resolve(strict=True)).casefold(),
                    str(
                        (
                            ORDEM008_CHECKPOINT_DEPENDENCY_ROOT
                            / "AProdutorIALD.olean"
                        ).resolve(strict=True)
                    ).casefold(),
                    str(
                        (
                            ORDEM008_CHECKPOINT_OVERLAY
                            / "TGLExt"
                            / "AFronteiraNaLinguaClassica.olean"
                        ).resolve(strict=True)
                    ).casefold(),
                    str(
                        (
                            ORDEM008_CHECKPOINT_OVERLAY
                            / "TGLExt"
                            / "PonteCookLevin.olean"
                        ).resolve(strict=True)
                    ).casefold(),
                }
                if dependency_paths != expected_dependencies:
                    raise ValidationError(
                        "scientific_checkpoint_dependencies_not_exact"
                    )
                try:
                    completed = subprocess.run(
                        [
                            str(lean),
                            "-j",
                            "2",
                            "-o",
                            str(recomputed_olean),
                            str(source_path),
                        ],
                        cwd=source_path.parent,
                        env=child_env,
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT,
                        timeout=min(self.timeout_seconds, 5 * 60),
                        check=False,
                    )
                except subprocess.TimeoutExpired as exc:
                    raise ValidationError("scientific_checkpoint_recompile_timeout") from exc
                output = completed.stdout.decode("utf-8", errors="replace")
                if completed.returncode != 0 or not recomputed_olean.is_file():
                    raise ValidationError(
                        "scientific_checkpoint_recompile_failed:"
                        f"rc={completed.returncode}:output_sha256="
                        f"{sha256_bytes(output.encode('utf-8'))}"
                    )
                raw = {
                    "verified": True,
                    "returncode": completed.returncode,
                    "lean_sha256": lean_sha256,
                    "lean_version": subprocess.check_output(
                        [str(lean), "--version"], encoding="utf-8"
                    ).strip(),
                    "lean_path_entries": [str(path) for path in lean_paths],
                    "overlay": overlay,
                    "dependencies": {
                        **dependencies,
                        "package_roots": package_roots,
                        "direct_dependency_paths": sorted(dependency_paths),
                        "probe_output_sha256": sha256_bytes(
                            dependency_output.encode("utf-8")
                        ),
                    },
                    "output_sha256": sha256_bytes(output.encode("utf-8")),
                    "recompiled_olean_sha256": sha256_file(recomputed_olean),
                    "expected_olean_sha256": expected_olean_sha256,
                }
            finally:
                if recomputed_olean.exists():
                    recomputed_olean.unlink()
        required = {
            "verified",
            "returncode",
            "lean_sha256",
            "lean_version",
            "lean_path_entries",
            "overlay",
            "dependencies",
            "output_sha256",
            "recompiled_olean_sha256",
            "expected_olean_sha256",
        }
        if set(raw) != required:
            raise ValidationError("scientific_checkpoint_verifier_schema_invalid")
        if raw.get("verified") is not True or raw.get("returncode") != 0:
            raise ValidationError("scientific_checkpoint_verifier_status_invalid")
        if raw.get("lean_sha256") != ORDEM008_CHECKPOINT_LEAN_SHA256:
            raise ValidationError("scientific_checkpoint_verifier_lean_mismatch")
        if (
            not isinstance(raw.get("dependencies"), dict)
            or raw["dependencies"].get("verified") is not True
        ):
            raise ValidationError("scientific_checkpoint_verifier_dependencies_invalid")
        if raw.get("expected_olean_sha256") != expected_olean_sha256:
            raise ValidationError("scientific_checkpoint_expected_olean_mismatch")
        if raw.get("recompiled_olean_sha256") != expected_olean_sha256:
            raise ValidationError(
                "scientific_checkpoint_recompile_mismatch:"
                f"expected={expected_olean_sha256}:"
                f"actual={raw.get('recompiled_olean_sha256')}"
            )
        return raw

    def validate_scientific_checkpoint(
        self,
        block: Mapping[str, object],
        spec: ActionSpec,
        *,
        verify_compile: bool,
    ) -> dict[str, object]:
        checkpoint_ref = block.get("last_compiled_checkpoint")
        if not isinstance(checkpoint_ref, dict) or set(checkpoint_ref) != {
            "receipt_path",
            "receipt_sha256",
        }:
            raise ValidationError("scientific_block_checkpoint_reference_invalid")
        receipt_path = self.scientific_evidence_file(
            checkpoint_ref.get("receipt_path"),
            checkpoint_ref.get("receipt_sha256"),
            "scientific_checkpoint_receipt",
        )
        receipt = read_json_without_duplicate_keys(
            receipt_path, "scientific_checkpoint_receipt"
        )
        expected_keys = {
            "protocol",
            "status",
            "module",
            "targets",
            "returncode",
            "sorry",
            "axiomas_novos",
            "source_path",
            "source_sha256",
            "log_path",
            "log_sha256",
            "olean_path",
            "olean_sha256",
            "axiom_reports",
        }
        if set(receipt) != expected_keys:
            raise ValidationError("scientific_checkpoint_keys_mismatch")
        if (
            receipt.get("protocol") != "gestao-kimi-checkpoint/v1"
            or receipt.get("status") != "COMPILED_CHECKPOINT"
            or receipt.get("module") != "AFechoCompletoIALDCheckpoint"
            or type(receipt.get("returncode")) is not int
            or receipt.get("returncode") != 0
            or receipt.get("sorry") is not False
            or receipt.get("axiomas_novos") is not False
        ):
            raise ValidationError("scientific_checkpoint_not_clean_rc0")
        targets = receipt.get("targets")
        if targets != list(ORDEM008_CHECKPOINT_TARGETS):
            raise ValidationError("scientific_checkpoint_targets_invalid")
        axiom_reports = receipt.get("axiom_reports")
        if not isinstance(axiom_reports, dict) or set(axiom_reports) != set(targets):
            raise ValidationError("scientific_checkpoint_axiom_reports_mismatch")
        for target, axioms in axiom_reports.items():
            validate_axiom_names(
                str(target), axioms, origin="scientific_checkpoint"
            )
        source_path = self.scientific_evidence_file(
            receipt.get("source_path"),
            receipt.get("source_sha256"),
            "scientific_checkpoint_source",
        )
        log_path = self.scientific_evidence_file(
            receipt.get("log_path"),
            receipt.get("log_sha256"),
            "scientific_checkpoint_log",
        )
        olean_path = self.scientific_evidence_file(
            receipt.get("olean_path"),
            receipt.get("olean_sha256"),
            "scientific_checkpoint_olean",
        )
        qualified_reports = self.validate_scientific_checkpoint_source(
            source_path, spec
        )
        try:
            log_text = log_path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise ValidationError("scientific_checkpoint_log_not_utf8") from exc
        header = re.match(
            r"\AFONTE: (?P<source>[^\r\n]+)\r?\n"
            r"SHA256: (?P<source_sha256>[0-9A-Fa-f]{64})\r?\n"
            r"LEAN: (?P<lean>[^\r\n]+)\r?\n"
            r"INICIO: (?P<started>[^\r\n]+)\r?\n"
            r"FIM: (?P<finished>[^\r\n]+)\r?\n"
            r"RC: (?P<rc>-?[0-9]+)\r?\n"
            r"SAIDA:\r?\n",
            log_text,
        )
        if header is None:
            raise ValidationError("scientific_checkpoint_log_header_invalid")
        try:
            logged_source = Path(header.group("source")).resolve(strict=True)
        except OSError as exc:
            raise ValidationError("scientific_checkpoint_log_source_missing") from exc
        if (
            logged_source != source_path
            or header.group("source_sha256").lower() != sha256_file(source_path)
            or int(header.group("rc")) != 0
            or "Lean (version 4.31.0," not in header.group("lean")
            or "sorryAx" in log_text
        ):
            raise ValidationError("scientific_checkpoint_log_identity_invalid")
        parsed_reports = parse_required_axiom_reports_from_log(
            log_text, qualified_reports
        )
        for target, qualified in zip(ORDEM008_CHECKPOINT_TARGETS, qualified_reports):
            receipt_axioms = validate_axiom_names(
                target, axiom_reports[target], origin="scientific_checkpoint"
            )
            if set(receipt_axioms) != set(parsed_reports[qualified]):
                raise ValidationError(
                    f"scientific_checkpoint_log_axiom_conflict:{target}"
                )
        verification = (
            self.verify_scientific_checkpoint_compile(source_path, olean_path)
            if verify_compile
            else None
        )
        return {
            "receipt": receipt,
            "receipt_path": str(receipt_path),
            "receipt_sha256": sha256_file(receipt_path),
            "source_path": str(source_path),
            "log_path": str(log_path),
            "olean_path": str(olean_path),
            "verification": verification,
        }

    def validate_scientific_block(
        self,
        order: Order,
        spec: ActionSpec,
        block_path: Path,
        *,
        verify_checkpoint_compile: bool,
    ) -> dict[str, object]:
        block_path = require_regular_file_within(
            block_path, self.state_dir, "scientific_block"
        )
        block = read_json_without_duplicate_keys(block_path, "scientific_block")
        expected_keys = {
            "protocol",
            "status",
            "order_id",
            "revision",
            "order_sha256",
            "action",
            "module",
            "preflight",
            "missing_operation",
            "minimal_probe",
            "routes_tried",
            "counterexample",
            "last_compiled_checkpoint",
        }
        if set(block) != expected_keys:
            raise ValidationError("scientific_block_keys_mismatch")
        identity = {
            "protocol": "gestao-kimi-scientific-block/v1",
            "status": "BLOQUEIO",
            "order_id": order.order_id,
            "revision": order.revision,
            "order_sha256": order.sha256,
            "action": order.action,
            "module": order.module,
        }
        for key, expected in identity.items():
            if block.get(key) != expected:
                raise ValidationError(
                    f"scientific_block_identity_mismatch:{key}:"
                    f"expected={expected}:actual={safe_error_text(block.get(key))}"
                )
        missing_operation = block.get("missing_operation")
        if (
            not isinstance(missing_operation, str)
            or len(missing_operation.strip()) < 20
            or len(missing_operation) > 8000
        ):
            raise ValidationError("scientific_block_missing_operation_invalid")

        preflight = block.get("preflight")
        if not isinstance(preflight, dict) or set(preflight) != {"path", "sha256"}:
            raise ValidationError("scientific_block_preflight_reference_invalid")
        preflight_path = self.scientific_evidence_file(
            preflight.get("path"),
            preflight.get("sha256"),
            "scientific_block_preflight",
        )
        expected_preflight_path = (
            self.state_dir / f"{order.order_id}-preflight-v415.json"
        ).resolve(strict=False)
        if preflight_path != expected_preflight_path:
            raise ValidationError("scientific_block_preflight_path_not_canonical")
        preflight_receipt = read_json_without_duplicate_keys(
            preflight_path, "scientific_block_preflight"
        )
        fresh_preflight = self.preflight.run(order, spec, persist=False)
        if set(preflight_receipt) != set(fresh_preflight):
            raise ValidationError("scientific_block_preflight_schema_mismatch")
        recorded_stable = dict(preflight_receipt)
        fresh_stable = dict(fresh_preflight)
        recorded_stable.pop("timestamp", None)
        fresh_stable.pop("timestamp", None)
        if recorded_stable != fresh_stable:
            raise ValidationError("scientific_block_preflight_not_current")
        if sha256_file(preflight_path) != preflight.get("sha256"):
            raise ValidationError("scientific_block_preflight_changed_during_validation")
        if (
            preflight_receipt.get("status") != "CLEAR_REFINEMENT"
            or preflight_receipt.get("order_id") != order.order_id
            or preflight_receipt.get("order_sha256") != order.sha256
            or preflight_receipt.get("revision") != order.revision
            or preflight_receipt.get("action") != order.action
        ):
            raise ValidationError("scientific_block_preflight_identity_invalid")

        probe = block.get("minimal_probe")
        probe_keys = {
            "source_path",
            "source_sha256",
            "log_path",
            "log_sha256",
            "returncode",
        }
        if not isinstance(probe, dict) or set(probe) != probe_keys:
            raise ValidationError("scientific_block_probe_invalid")
        if type(probe.get("returncode")) is not int or probe.get("returncode") == 0:
            raise ValidationError("scientific_block_probe_must_be_negative")
        probe_source = self.scientific_evidence_file(
            probe.get("source_path"),
            probe.get("source_sha256"),
            "scientific_block_probe_source",
        )
        probe_log = self.scientific_evidence_file(
            probe.get("log_path"),
            probe.get("log_sha256"),
            "scientific_block_probe_log",
        )
        try:
            probe_error = probe_log.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise ValidationError("scientific_block_probe_log_not_utf8") from exc
        if not probe_error.strip():
            raise ValidationError("scientific_block_probe_error_empty")

        routes = block.get("routes_tried")
        if not isinstance(routes, list) or len(routes) < 3 or len(routes) > 32:
            raise ValidationError("scientific_block_routes_count_invalid")
        validated_routes: list[dict[str, object]] = []
        seen_route_names: set[str] = set()
        route_keys = {
            "name",
            "outcome",
            "log_path",
            "log_sha256",
            "depends_on_missing_operation",
        }
        for index, route in enumerate(routes):
            if not isinstance(route, dict) or set(route) != route_keys:
                raise ValidationError(f"scientific_block_route_invalid:{index}")
            name = route.get("name")
            outcome = route.get("outcome")
            if (
                not isinstance(name, str)
                or not name.strip()
                or name in seen_route_names
                or not isinstance(outcome, str)
                or len(outcome.strip()) < 10
                or route.get("depends_on_missing_operation") is not True
            ):
                raise ValidationError(f"scientific_block_route_content_invalid:{index}")
            seen_route_names.add(name)
            route_log = self.scientific_evidence_file(
                route.get("log_path"),
                route.get("log_sha256"),
                f"scientific_block_route_log_{index}",
            )
            validated_routes.append(
                {"name": name, "outcome": outcome, "log_path": str(route_log)}
            )

        counterexample = block.get("counterexample")
        validated_counterexample: dict[str, object] | None = None
        if counterexample is not None:
            counterexample_keys = {
                "claim",
                "source_path",
                "source_sha256",
                "log_path",
                "log_sha256",
            }
            if not isinstance(counterexample, dict) or set(counterexample) != counterexample_keys:
                raise ValidationError("scientific_block_counterexample_invalid")
            claim = counterexample.get("claim")
            if not isinstance(claim, str) or len(claim.strip()) < 10:
                raise ValidationError("scientific_block_counterexample_claim_invalid")
            counter_source = self.scientific_evidence_file(
                counterexample.get("source_path"),
                counterexample.get("source_sha256"),
                "scientific_block_counterexample_source",
            )
            counter_log = self.scientific_evidence_file(
                counterexample.get("log_path"),
                counterexample.get("log_sha256"),
                "scientific_block_counterexample_log",
            )
            validated_counterexample = {
                "claim": claim,
                "source_path": str(counter_source),
                "log_path": str(counter_log),
            }

        checkpoint = self.validate_scientific_checkpoint(
            block,
            spec,
            verify_compile=verify_checkpoint_compile,
        )
        return {
            "block": block,
            "block_path": str(block_path),
            "block_sha256": sha256_file(block_path),
            "missing_operation": missing_operation,
            "preflight_path": str(preflight_path),
            "preflight_sha256": sha256_file(preflight_path),
            "preflight_current_cache_key": fresh_preflight["cache_key"],
            "probe_source_path": str(probe_source),
            "probe_log_path": str(probe_log),
            "probe_returncode": probe.get("returncode"),
            "probe_error": probe_error,
            "routes": validated_routes,
            "counterexample": validated_counterexample,
            "checkpoint": checkpoint,
        }

    def official_execution_snapshot(
        self,
        order: Order,
        module_path: Path,
        state: Mapping[str, object],
    ) -> dict[str, object]:
        candidate_path = self.candidate_path(order)
        candidate_present = os.path.lexists(candidate_path)
        candidate_sha256: str | None = None
        if candidate_present:
            candidate_path = require_regular_file_within(
                candidate_path, self.candidates_dir, "scientific_block_candidate"
            )
            candidate_sha256 = sha256_file(candidate_path)
        result_path = self.workshop / f"RESULTADO_{order.module}.json"
        result_present = os.path.lexists(result_path)
        result_sha256: str | None = None
        if result_present:
            result_path = require_regular_file_within(
                result_path, self.workshop, "scientific_block_result"
            )
            result_sha256 = sha256_file(result_path)
        cycles = int(state.get("cycles", 0))
        official_compiler_invoked = bool(
            cycles > 0
            or state.get("compile_started_ns") is not None
            or str(state.get("stage", "")).startswith("compile_")
            or state.get("compile_log") is not None
        )
        return {
            "stage_before": state.get("stage"),
            "cycles": cycles,
            "module_path": str(module_path),
            "module_sha256": sha256_file(module_path),
            "candidate_present": candidate_present,
            "candidate_path": str(candidate_path),
            "candidate_sha256": candidate_sha256,
            "result_present": result_present,
            "result_path": str(result_path),
            "result_sha256": result_sha256,
            "official_compiler_invoked": official_compiler_invoked,
        }

    def scientific_block_response_text(
        self,
        order: Order,
        validated: Mapping[str, object],
        snapshot: Mapping[str, object],
        state_path: Path,
    ) -> str:
        routes = validated["routes"]
        assert isinstance(routes, list)
        route_lines = "\n".join(
            f"- **{route['name']}**: {route['outcome']} — log `{route['log_path']}`"
            for route in routes
        )
        counterexample = validated.get("counterexample")
        if isinstance(counterexample, dict):
            counterexample_text = (
                f"- alegação refutada: {counterexample['claim']}\n"
                f"- fonte: `{counterexample['source_path']}`\n"
                f"- log: `{counterexample['log_path']}`"
            )
        else:
            counterexample_text = (
                "Não foi encontrado contraexemplo para P = NP; o bloqueio documenta "
                "uma operação ainda ausente, sem afirmar impossibilidade global."
            )
        checkpoint = validated["checkpoint"]
        assert isinstance(checkpoint, dict)
        checkpoint_verification = checkpoint.get("verification")
        verification_text = (
            str(checkpoint_verification.get("recompiled_olean_sha256"))
            if isinstance(checkpoint_verification, dict)
            else "reusada do estado terminal; sem recompilação na recuperação"
        )
        return (
            f"# {order.order_id} — BLOQUEIO CIENTÍFICO DOCUMENTADO\n\n"
            f"- ação: `{order.action}`\n"
            f"- módulo: `{order.module}`\n"
            f"- revisão: `{order.revision}`\n"
            f"- ordem sha256: `{order.sha256}`\n"
            f"- sidecar: `{validated['block_path']}`\n"
            f"- sidecar sha256: `{validated['block_sha256']}`\n"
            f"- preflight v415: `{validated['preflight_path']}` "
            f"(`{validated['preflight_sha256']}`)\n"
            f"- estado: `{state_path}`\n"
            f"- compilador oficial invocado: `{snapshot['official_compiler_invoked']}`\n\n"
            "## Operação matemática que falta\n\n"
            f"{validated['missing_operation']}\n\n"
            "## Menor sonda e erro integral\n\n"
            f"- sonda: `{validated['probe_source_path']}`\n"
            f"- retorno: `{validated['probe_returncode']}`\n"
            f"- log: `{validated['probe_log_path']}`\n\n"
            f"````text\n{validated['probe_error']}\n````\n\n"
            "## Rotas efetivamente tentadas\n\n"
            f"{route_lines}\n\n"
            "## Contraexemplo\n\n"
            f"{counterexample_text}\n\n"
            "## Último checkpoint compilado\n\n"
            f"- recibo: `{checkpoint['receipt_path']}` "
            f"(`{checkpoint['receipt_sha256']}`)\n"
            f"- fonte: `{checkpoint['source_path']}`\n"
            f"- log: `{checkpoint['log_path']}`\n"
            f"- olean: `{checkpoint['olean_path']}`\n\n"
            f"- recompilação determinística verificada: `{verification_text}`\n\n"
            "Este resultado não declara SAT em P nem P = NP. A cota exponencial "
            "existente não foi rebatizada como polinomial; v415, kernel e gate "
            "permanecem inalterados.\n"
        )

    def reject_scientific_block(
        self,
        order: Order,
        state: dict[str, object],
        exc: Exception,
    ) -> str:
        error_text = safe_error_text(exc)
        error_sha256 = sha256_bytes(error_text.encode("utf-8", errors="replace"))
        state.update(
            {
                "estado": "EM_ANDAMENTO",
                "stage": "scientific_block_rejected",
                "scientific_block_error_sha256": error_sha256,
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        response = self.responses_dir / f"{order.order_id}-EM_ANDAMENTO.md"
        atomic_write_text(
            response,
            f"# {order.order_id} — bloqueio científico recusado\n\n"
            f"- motivo: `{error_text}`\n"
            "- o estado continua em andamento; nenhuma conclusão foi fabricada.\n"
            "- nenhuma compilação foi iniciada por esta recusa.\n",
        )
        self.event(
            order.order_id,
            order.action,
            "BLOQUEIO_CIENTIFICO_RECUSADO",
            response,
        )
        return "AGUARDANDO"

    def apply_scientific_block(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        state: dict[str, object],
    ) -> str:
        block_path = self.scientific_block_path(order, spec)
        if block_path is None or not os.path.lexists(block_path):
            raise ValidationError("scientific_block_not_present")
        try:
            validated = self.validate_scientific_block(
                order,
                spec,
                block_path,
                verify_checkpoint_compile=True,
            )
            snapshot = self.official_execution_snapshot(
                order, module_path, state
            )
        except Exception as exc:
            return self.reject_scientific_block(order, state, exc)
        state.update(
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
                "block_reason": "OBSTRUCAO_CIENTIFICA_DOCUMENTADA",
                "block_detail_sha256": validated["block_sha256"],
                "scientific_block_path": validated["block_path"],
                "scientific_block_sha256": validated["block_sha256"],
                "scientific_block_snapshot": snapshot,
                "scientific_checkpoint_receipt": validated["checkpoint"][
                    "receipt_path"
                ],
                "scientific_checkpoint_receipt_sha256": validated["checkpoint"][
                    "receipt_sha256"
                ],
                "scientific_checkpoint_verification": validated["checkpoint"][
                    "verification"
                ],
                "timestamp": utc_now(),
            }
        )
        state_path = self.save_state(state)
        response = self.responses_dir / f"{order.order_id}-BLOQUEIO.md"
        atomic_write_text(
            response,
            self.scientific_block_response_text(
                order, validated, snapshot, state_path
            ),
        )
        self.event(
            order.order_id,
            order.action,
            "BLOQUEADA:OBSTRUCAO_CIENTIFICA_DOCUMENTADA",
            response,
        )
        return "BLOQUEADA"

    def recover_scientific_block_response(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        state: Mapping[str, object],
    ) -> str:
        response = self.responses_dir / f"{order.order_id}-BLOQUEIO.md"
        if response.is_file():
            self.event(
                order.order_id,
                order.action,
                "TERMINAL_NAO_REEXECUTADA",
                response,
            )
            return "IGNORADA"
        try:
            block_path = self.scientific_block_path(order, spec)
            if block_path is None:
                raise ValidationError("scientific_block_contract_absent")
            validated = self.validate_scientific_block(
                order,
                spec,
                block_path,
                verify_checkpoint_compile=False,
            )
            if validated["block_sha256"] != state.get("scientific_block_sha256"):
                raise ValidationError("scientific_block_terminal_hash_mismatch")
            snapshot = state.get("scientific_block_snapshot")
            if not isinstance(snapshot, dict):
                raise ValidationError("scientific_block_terminal_snapshot_missing")
            verification = state.get("scientific_checkpoint_verification")
            checkpoint = validated.get("checkpoint")
            if not isinstance(verification, dict) or not isinstance(checkpoint, dict):
                raise ValidationError(
                    "scientific_block_terminal_checkpoint_verification_missing"
                )
            receipt = checkpoint.get("receipt")
            if not isinstance(receipt, dict):
                raise ValidationError(
                    "scientific_block_terminal_checkpoint_receipt_missing"
                )
            expected_olean_sha256 = receipt.get("olean_sha256")
            if (
                verification.get("verified") is not True
                or verification.get("returncode") != 0
                or verification.get("lean_sha256")
                != ORDEM008_CHECKPOINT_LEAN_SHA256
                or verification.get("expected_olean_sha256")
                != expected_olean_sha256
                or verification.get("recompiled_olean_sha256")
                != expected_olean_sha256
            ):
                raise ValidationError(
                    "scientific_block_terminal_checkpoint_verification_invalid"
                )
            state_path = self.state_path(order.order_id)
            atomic_write_text(
                response,
                self.scientific_block_response_text(
                    order, validated, snapshot, state_path
                ),
            )
        except Exception as exc:
            divergence = (
                self.responses_dir
                / f"{order.order_id}-BLOQUEIO-EVIDENCIA-DIVERGIU.md"
            )
            atomic_write_text(
                divergence,
                f"# {order.order_id} — evidência terminal divergente\n\n"
                f"{safe_error_text(exc)}\n\n"
                "O bloqueio terminal não foi reexecutado nem promovido a sucesso.\n",
            )
            self.event(
                order.order_id,
                order.action,
                "BLOQUEIO_CIENTIFICO_EVIDENCIA_DIVERGIU",
                divergence,
            )
            return "IGNORADA"
        self.event(
            order.order_id,
            order.action,
            "BLOQUEIO_CIENTIFICO_RESPOSTA_RECUPERADA",
            response,
        )
        return "BLOQUEADA"

    def dispatch_payload(
        self,
        order: Order,
        spec: ActionSpec,
    ) -> dict[str, object]:
        preflight_path = self.state_dir / f"{order.order_id}-preflight-v415.json"
        preflight_path = require_regular_file_within(
            preflight_path, self.state_dir, "preflight_receipt"
        )
        preflight_sha256 = sha256_file(preflight_path)
        identity = {
            "order_sha256": order.sha256,
            "revision": order.revision,
            "action": order.action,
            "module": order.module,
            "action_version": spec.version,
            "preflight_sha256": preflight_sha256,
        }
        dispatch_id = sha256_bytes(
            json.dumps(identity, sort_keys=True, separators=(",", ":")).encode("utf-8")
        )
        return {
            "protocol": DISPATCH_PROTOCOL,
            "dispatch_id": dispatch_id,
            "order_id": order.order_id,
            "revision": order.revision,
            "order_sha256": order.sha256,
            "action": order.action,
            "module": order.module,
            "action_version": spec.version,
            "preflight_sha256": preflight_sha256,
        }

    def handler_dispatch_payload(self, order: Order) -> dict[str, object]:
        identity = {
            "kind": "handler_required",
            "order_sha256": order.sha256,
            "revision": order.revision,
            "action": order.action,
            "module": order.module,
        }
        dispatch_id = sha256_bytes(
            json.dumps(identity, sort_keys=True, separators=(",", ":")).encode("utf-8")
        )
        return {
            "protocol": HANDLER_DISPATCH_PROTOCOL,
            "dispatch_id": dispatch_id,
            "order_id": order.order_id,
            "revision": order.revision,
            "order_sha256": order.sha256,
            "action": order.action,
            "module": order.module,
        }

    def write_dispatch_response(
        self,
        order: Order,
        state: Mapping[str, object],
        heading: str,
        detail: str,
    ) -> Path:
        response = self.responses_dir / f"{order.order_id}-EM_ANDAMENTO.md"
        atomic_write_text(
            response,
            f"# {order.order_id} — {heading}\n\n"
            f"- dispatch id: `{state.get('dispatch_id')}`\n"
            f"- revisão: `{order.revision}`\n"
            f"- ordem sha256: `{order.sha256}`\n"
            f"- estado: `{self.state_path(order.order_id)}`\n"
            f"- detalhe: {detail}\n"
            "- nenhuma compilação foi iniciada sem candidato validado.\n",
        )
        return response

    def ensure_codex_dispatch(
        self,
        order: Order,
        spec: ActionSpec,
        state: dict[str, object],
    ) -> str:
        """Persist one wake intent before the external queue call; never blind-retry it."""
        if self.dispatch_runner is None:
            return self.prepare_edit_and_compile(
                order,
                spec,
                require_regular_file_within(
                    self.workshop / f"{order.module}.lean", self.workshop, "module"
                ),
                state,
            )
        if self.candidate_entry_exists(order):
            return self.prepare_edit_and_compile(
                order,
                spec,
                require_regular_file_within(
                    self.workshop / f"{order.module}.lean", self.workshop, "module"
                ),
                state,
            )

        stage = str(state.get("stage", ""))
        if stage in {"awaiting_candidate", "candidate_rejected", "dispatch_uncertain"}:
            return "AGUARDANDO"
        payload = self.dispatch_payload(order, spec)
        dispatch_id = str(payload["dispatch_id"])
        recorded_id = state.get("dispatch_id")
        if recorded_id is not None and recorded_id != dispatch_id:
            return self.block(
                order,
                "DISPATCH_ID_DIVERGIU",
                f"registrado={recorded_id}; calculado={dispatch_id}",
                prior=state,
            )
        if stage == "dispatching":
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "dispatch_uncertain",
                    "dispatch_id": dispatch_id,
                    "dispatch_error": "restart_after_dispatching",
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "despacho incerto",
                "o processo reiniciou depois da intenção externa; não haverá repetição automática",
            )
            self.event(order.order_id, order.action, "DESPACHO_INCERTO", response)
            return "AGUARDANDO"
        if stage not in {"preflight_complete", "dispatch_intent"}:
            return self.block(
                order,
                "ESTADO_DE_DESPACHO_INVALIDO",
                f"stage={stage}",
                prior=state,
            )

        if stage == "preflight_complete":
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "dispatch_intent",
                    "dispatch_id": dispatch_id,
                    "dispatch_protocol": DISPATCH_PROTOCOL,
                    "dispatch_payload_sha256": sha256_bytes(
                        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode(
                            "utf-8"
                        )
                    ),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            self.event(order.order_id, order.action, "DESPACHO_INTENCAO", self.state_path(order.order_id))

        state.update({"stage": "dispatching", "timestamp": utc_now()})
        self.save_state(state)
        try:
            receipt = dict(self.dispatch_runner(payload))
        except KeyboardInterrupt:
            raise
        except Exception as exc:
            state.update(
                {
                    "stage": "dispatch_uncertain",
                    "dispatch_error": type(exc).__name__,
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "despacho incerto",
                "a chamada externa não devolveu recibo atribuível; não haverá repetição automática",
            )
            self.event(order.order_id, order.action, "DESPACHO_INCERTO", response)
            return "AGUARDANDO"

        returned_id = receipt.get("dispatch_id")
        status = receipt.get("status")
        thread = receipt.get("thread")
        if returned_id != dispatch_id or status not in DISPATCH_SUCCESS:
            state.update(
                {
                    "stage": "dispatch_uncertain",
                    "dispatch_error": (
                        "dispatch_id_mismatch"
                        if returned_id != dispatch_id
                        else f"status:{safe_error_text(status)}"
                    ),
                    "dispatch_status": safe_error_text(status),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "despacho incerto",
                "o recibo não comprova uma entrega única ao destino esperado",
            )
            self.event(order.order_id, order.action, "DESPACHO_INCERTO", response)
            return "AGUARDANDO"

        state.update(
            {
                "estado": "EM_ANDAMENTO",
                "stage": "awaiting_candidate",
                "dispatch_status": status,
                "dispatch_thread": thread if isinstance(thread, str) else None,
                "dispatch_completed_at": utc_now(),
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        response = self.write_dispatch_response(
            order,
            state,
            "Codex acionado",
            "a conversa configurada recebeu apenas o identificador, a revisão e os hashes da ordem",
        )
        self.event(order.order_id, order.action, "CODEX_ACIONADO", response)
        return "AGUARDANDO"

    def ensure_handler_dispatch(
        self,
        order: Order,
        state: dict[str, object],
    ) -> str:
        """Wake Codex to register a new action; this path never edits or compiles."""
        payload = self.handler_dispatch_payload(order)
        dispatch_id = str(payload["dispatch_id"])
        recorded_id = state.get("dispatch_id")
        if recorded_id is not None and recorded_id != dispatch_id:
            return self.block(
                order,
                "HANDLER_DISPATCH_ID_DIVERGIU",
                f"registrado={recorded_id}; calculado={dispatch_id}",
                prior=state,
            )
        stage = str(state.get("stage", ""))
        if stage in {"awaiting_handler", "handler_dispatch_uncertain"}:
            return "AGUARDANDO"
        if stage == "handler_dispatching":
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "handler_dispatch_uncertain",
                    "dispatch_id": dispatch_id,
                    "dispatch_error": "restart_after_dispatching",
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "integração do handler com despacho incerto",
                "o processo reiniciou depois da intenção externa; não haverá repetição automática",
            )
            self.event(order.order_id, order.action, "HANDLER_DESPACHO_INCERTO", response)
            return "AGUARDANDO"
        if stage not in {"validated", "handler_required_no_dispatch", "handler_dispatch_intent"}:
            return self.block(
                order,
                "ESTADO_DE_HANDLER_INVALIDO",
                f"stage={stage}",
                prior=state,
            )

        if self.dispatch_runner is None:
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "handler_required_no_dispatch",
                    "dispatch_id": dispatch_id,
                    "dispatch_protocol": HANDLER_DISPATCH_PROTOCOL,
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "ação nova exige integração",
                "o vigilante não está ligado a esta execução; nenhum handler foi inferido do corpo",
            )
            self.event(order.order_id, order.action, "HANDLER_REQUIRED", response)
            return "AGUARDANDO"

        if stage in {"validated", "handler_required_no_dispatch"}:
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "handler_dispatch_intent",
                    "dispatch_id": dispatch_id,
                    "dispatch_protocol": HANDLER_DISPATCH_PROTOCOL,
                    "dispatch_kind": "handler_required",
                    "dispatch_payload_sha256": sha256_bytes(
                        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode(
                            "utf-8"
                        )
                    ),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            self.event(
                order.order_id,
                order.action,
                "HANDLER_DESPACHO_INTENCAO",
                self.state_path(order.order_id),
            )

        state.update({"stage": "handler_dispatching", "timestamp": utc_now()})
        self.save_state(state)
        try:
            receipt = dict(self.dispatch_runner(payload))
        except KeyboardInterrupt:
            raise
        except Exception as exc:
            state.update(
                {
                    "stage": "handler_dispatch_uncertain",
                    "dispatch_error": type(exc).__name__,
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "integração do handler com despacho incerto",
                "a chamada externa não devolveu recibo atribuível; não haverá repetição automática",
            )
            self.event(order.order_id, order.action, "HANDLER_DESPACHO_INCERTO", response)
            return "AGUARDANDO"

        returned_id = receipt.get("dispatch_id")
        status = receipt.get("status")
        thread = receipt.get("thread")
        if returned_id != dispatch_id or status not in DISPATCH_SUCCESS:
            state.update(
                {
                    "stage": "handler_dispatch_uncertain",
                    "dispatch_error": (
                        "dispatch_id_mismatch"
                        if returned_id != dispatch_id
                        else f"status:{safe_error_text(status)}"
                    ),
                    "dispatch_status": safe_error_text(status),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "integração do handler com despacho incerto",
                "o recibo não comprova uma entrega única ao destino esperado",
            )
            self.event(order.order_id, order.action, "HANDLER_DESPACHO_INCERTO", response)
            return "AGUARDANDO"

        state.update(
            {
                "estado": "EM_ANDAMENTO",
                "stage": "awaiting_handler",
                "dispatch_status": status,
                "dispatch_thread": thread if isinstance(thread, str) else None,
                "dispatch_completed_at": utc_now(),
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        response = self.write_dispatch_response(
            order,
            state,
            "Codex acionado para integrar a ação",
            "nenhuma edição ou compilação é permitida antes do handler e do preflight v415",
        )
        self.event(order.order_id, order.action, "HANDLER_CODEX_ACIONADO", response)
        return "AGUARDANDO"

    def continue_after_preflight(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        state: dict[str, object],
    ) -> str:
        scientific_block_path = self.scientific_block_path(order, spec)
        if scientific_block_path is not None and os.path.lexists(
            scientific_block_path
        ):
            return self.apply_scientific_block(
                order, spec, module_path, state
            )
        if self.candidate_entry_exists(order):
            try:
                preflight = self.preflight.run(order, spec)
            except DependencyPendingError as exc:
                return self.block(
                    order,
                    "DEPENDENCIA_PENDENTE",
                    safe_error_text(exc),
                    prior=state,
                )
            except Exception as exc:
                return self.block(
                    order,
                    "PREFLIGHT_V415_RECHECK_FALHOU",
                    safe_error_text(exc),
                    prior=state,
                )
            preflight_path = self.state_dir / f"{order.order_id}-preflight-v415.json"
            state.update(
                {
                    "preflight_status": preflight.get("status"),
                    "preflight_path": str(preflight_path),
                    "preflight_rechecked_before_candidate": utc_now(),
                    "preflight_recheck_sha256": sha256_file(preflight_path),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            self.event(
                order.order_id,
                order.action,
                "V415_RECHECK:" + str(preflight.get("status")),
                preflight_path,
            )
            if preflight.get("status") == "JA_TIPADO_V415":
                return self.block(
                    order,
                    "JA_TIPADO_V415",
                    json.dumps(preflight.get("exact_v415_declarations"), ensure_ascii=False),
                    prior=state,
                )
            return self.prepare_edit_and_compile(order, spec, module_path, state)
        if str(state.get("stage")) in {"candidate_rejected", "awaiting_candidate_revision"}:
            return "AGUARDANDO"
        if self.dispatch_runner is not None:
            return self.ensure_codex_dispatch(order, spec, state)
        return self.prepare_edit_and_compile(order, spec, module_path, state)

    def record_invalid_order(self, path: Path, exc: Exception) -> None:
        digest = sha256_file(path) if path.is_file() else sha256_bytes(path.name.encode())
        invalid_id = f"INVALID-{digest[:16]}"
        response = self.responses_dir / f"{invalid_id}-BLOQUEIO.md"
        if not response.exists():
            atomic_write_text(
                response,
                "# Ordem inválida — bloqueio fail-closed\n\n"
                f"- arquivo: `{path}`\n"
                f"- sha256: `{digest}`\n"
                f"- motivo: `{safe_error_text(exc)}`\n"
                "- execução: a validação recusou o arquivo antes de qualquer handler ou compilador.\n",
            )
        self.event(invalid_id, "validar_ordem", "RECUSADA", response)

    def process_pending_once(self) -> dict[str, int]:
        summary = {"concluidas": 0, "bloqueadas": 0, "ignoradas": 0, "invalidas": 0}
        parsed: list[Order] = []
        for path in sorted(self.orders_dir.glob("ORDEM-*.md"), key=lambda item: item.name):
            try:
                parsed.append(parse_order(path, base_dir=self.base_dir, workshop=self.workshop))
            except Exception as exc:
                self.record_invalid_order(path, exc)
                summary["invalidas"] += 1

        by_id: dict[str, list[Order]] = {}
        for order in parsed:
            by_id.setdefault(order.order_id, []).append(order)

        for order_id in sorted(by_id):
            orders = by_id[order_id]
            highest_revision = max(item.revision for item in orders)
            current = [item for item in orders if item.revision == highest_revision]
            if len(current) > 1:
                representative = sorted(current, key=lambda item: item.path.name)[0]
                detail = json.dumps(
                    [
                        {
                            "path": str(item.path),
                            "revision": item.revision,
                            "sha256": item.sha256,
                        }
                        for item in sorted(orders, key=lambda item: item.path.name)
                    ],
                    ensure_ascii=False,
                    indent=2,
                )
                outcome = self.block(
                    representative,
                    "ID_DUPLICADO_NA_FILA",
                    "Mais de um arquivo declara o mesmo id; nenhum handler foi executado.\n" + detail,
                )
            else:
                order = current[0]
                for superseded in orders:
                    if superseded is not order:
                        self.event(
                            superseded.order_id,
                            superseded.action,
                            f"REVISAO_SUPERADA:{superseded.revision}->{order.revision}",
                            superseded.path,
                        )
                try:
                    outcome = self.process_order(order)
                except KeyboardInterrupt:
                    raise
                except Exception as exc:
                    prior = self.load_state(order.order_id) or {}
                    outcome = self.block(
                        order,
                        "FALHA_INTERNA_APOS_ESTADO",
                        "Falha interna. O estado persistido determina se alguma ação anterior ocorreu; "
                        "não repetir automaticamente.\n" + safe_error_text(exc),
                        prior=prior,
                    )
            if outcome == "CONCLUIDA":
                summary["concluidas"] += 1
            elif outcome == "BLOQUEADA":
                summary["bloqueadas"] += 1
            else:
                summary["ignoradas"] += 1
        return summary

    def process_order_path(self, path: Path) -> str:
        order = parse_order(path, base_dir=self.base_dir, workshop=self.workshop)
        return self.process_order(order)

    def process_unregistered_action(self, order: Order) -> str:
        """Create one non-executing wake so Codex can register and preflight a new action."""
        previous = self.load_state(order.order_id)
        recovered_old_block = False
        if previous:
            previous_state = previous.get("estado")
            previous_hash = previous.get("order_sha256")
            previous_revision = int(previous.get("revision", 0))
            same_unit = previous_hash == order.sha256 and previous_revision == order.revision
            if previous_state in TERMINAL_VALUES:
                recovered_old_block = bool(
                    same_unit
                    and previous_state == "BLOQUEADA"
                    and previous.get("block_reason") == "ACAO_NAO_REGISTRADA"
                    and int(previous.get("cycles", 0)) == 0
                )
                if same_unit and not recovered_old_block:
                    self.event(
                        order.order_id,
                        order.action,
                        "TERMINAL_NAO_REEXECUTADA",
                        self.state_path(order.order_id),
                    )
                    return "IGNORADA"
                if not recovered_old_block and order.revision <= previous_revision:
                    return self.block(
                        order,
                        "REVISAO_KIMI_AUSENTE",
                        f"estado terminal revisão {previous_revision}; ordem recebida revisão {order.revision}",
                        prior=previous,
                    )
            elif previous_state == "EM_ANDAMENTO":
                if not same_unit and order.revision <= previous_revision:
                    return self.block(
                        order,
                        "REVISAO_KIMI_AUSENTE",
                        f"estado em andamento revisão {previous_revision}; ordem recebida revisão {order.revision}",
                        prior=previous,
                    )
                if same_unit:
                    stage = str(previous.get("stage", ""))
                    if stage in {
                        "handler_required_no_dispatch",
                        "handler_dispatch_intent",
                        "handler_dispatching",
                        "handler_dispatch_uncertain",
                        "awaiting_handler",
                    }:
                        return self.ensure_handler_dispatch(order, dict(previous))
                    return self.block(
                        order,
                        "HANDLER_REGISTRO_DESAPARECEU",
                        f"ação sem spec durante estado operacional stage={stage}",
                        prior=previous,
                    )

        state: dict[str, object] = {
            "protocol": "gestao-kimi-state/v1",
            "id": order.order_id,
            "estado": "NOVA",
            "stage": "validated",
            "order_path": str(order.path),
            "order_sha256": order.sha256,
            "revision": order.revision,
            "acao": order.action,
            "modulo": order.module,
            "cycles": 0,
            "handler_required": True,
            "timestamp": utc_now(),
        }
        if previous:
            state["previous_state"] = {
                "estado": previous.get("estado"),
                "stage": previous.get("stage"),
                "revision": previous.get("revision"),
                "order_sha256": previous.get("order_sha256"),
            }
        if recovered_old_block:
            state["recovered_executor_missing_handler_bootstrap"] = True
        self.save_state(state)
        self.event(order.order_id, order.action, "VALIDADA_HANDLER_REQUIRED", order.path)
        return self.ensure_handler_dispatch(order, state)

    def process_pending_contract_action(
        self,
        order: Order,
        spec: PendingActionSpec,
    ) -> str:
        """Recognize and preflight an action without ever enabling compilation."""
        if spec.action != order.action:
            return self.block(
                order,
                "ACAO_DIVERGE_DO_REGISTRO_PENDENTE",
                f"Ordem={order.action}; handler pendente={spec.action}",
            )
        if order.module != spec.module:
            return self.block(
                order,
                "MODULO_DIVERGE_DO_REGISTRO_PENDENTE",
                f"Ordem={order.module}; handler pendente={spec.module}",
            )

        previous = self.load_state(order.order_id)
        same_unit = False
        if previous:
            previous_revision = int(previous.get("revision", 0))
            same_unit = (
                previous.get("order_sha256") == order.sha256
                and previous_revision == order.revision
            )
            if previous.get("estado") in TERMINAL_VALUES:
                if same_unit:
                    self.event(
                        order.order_id,
                        order.action,
                        "TERMINAL_NAO_REEXECUTADA",
                        self.state_path(order.order_id),
                    )
                    return "IGNORADA"
                if order.revision <= previous_revision:
                    return self.block(
                        order,
                        "REVISAO_KIMI_AUSENTE",
                        "o contrato pendente exige revisão superior da ordem",
                        prior=previous,
                    )
            elif previous.get("estado") == "EM_ANDAMENTO":
                if not same_unit and order.revision <= previous_revision:
                    return self.block(
                        order,
                        "REVISAO_KIMI_AUSENTE",
                        "o contrato pendente exige revisão superior da ordem",
                        prior=previous,
                    )
                if (
                    same_unit
                    and previous.get("stage") == "awaiting_exact_statements"
                    and previous.get("action_version") == spec.version
                ):
                    return "AGUARDANDO"
                if same_unit and previous.get("stage") in {
                    "edit_prepared",
                    "backup_created",
                    "edit_installed",
                    "compile_started",
                    "compile_finished",
                }:
                    return self.block(
                        order,
                        "CONTRATO_PENDENTE_APOS_EFEITO_INESPERADO",
                        "a ação pendente não autoriza edição ou compilação",
                        prior=previous,
                    )

        try:
            require_regular_file_within(
                self.workshop / f"{order.module}.lean",
                self.workshop,
                "module",
            )
            compiler_path = require_regular_file_within(
                self.workshop / "compilar_pedra.py",
                self.workshop,
                "compiler",
            )
            if sha256_file(compiler_path) != spec.compiler_sha256:
                raise ValidationError("pending_handler_compiler_pin_mismatch")
        except Exception as exc:
            return self.block(
                order,
                "HANDLER_PENDENTE_FORA_DA_OFICINA",
                safe_error_text(exc),
                prior=previous,
            )

        state: dict[str, object] = dict(previous or {}) if same_unit else {}
        state.update(
            {
                "protocol": "gestao-kimi-state/v1",
                "id": order.order_id,
                "estado": "NOVA",
                "stage": "pending_contract_validated",
                "order_path": str(order.path),
                "order_sha256": order.sha256,
                "revision": order.revision,
                "acao": order.action,
                "modulo": order.module,
                "cycles": int((previous or {}).get("cycles", 0)) if same_unit else 0,
                "handler_required": False,
                "handler_integrated": True,
                "action_version": spec.version,
                "contract_status": spec.contract_status,
                "pending_targets": list(spec.expected_theorems),
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        self.event(
            order.order_id,
            order.action,
            "VALIDADA_HANDLER_PENDENTE",
            order.path,
        )

        try:
            preflight = self.preflight.run(order, spec)
        except Exception as exc:
            return self.block(
                order,
                "PREFLIGHT_V415_FALHOU",
                safe_error_text(exc),
                prior=state,
            )

        preflight_path = self.state_dir / f"{order.order_id}-preflight-v415.json"
        state.update(
            {
                "estado": "EM_ANDAMENTO",
                "stage": "awaiting_exact_statements",
                "hold_reason": "REVISAO_KIMI",
                "preflight_status": preflight.get("status"),
                "preflight_path": str(preflight_path),
                "preflight_sha256": sha256_file(preflight_path),
                "contract_requirements": list(spec.contract_requirements),
                "candidate_entry_ignored": self.candidate_entry_exists(order),
                "compiler_invoked": False,
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        self.event(
            order.order_id,
            order.action,
            str(preflight.get("status")),
            preflight_path,
        )
        if preflight.get("status") == "JA_TIPADO_V415":
            return self.block(
                order,
                "JA_TIPADO_V415",
                json.dumps(preflight.get("exact_v415_declarations"), ensure_ascii=False),
                prior=state,
            )

        if spec.blocking_reason is not None:
            details = list(spec.blocking_details)
            state["contract_validation_errors"] = details
            detail = "\n".join(
                (
                    f"contract_status={spec.contract_status}",
                    f"preflight_v415={preflight.get('status')}",
                    *details,
                    "compiler_invoked=false",
                )
            )
            return self.block(
                order,
                spec.blocking_reason,
                detail,
                prior=state,
            )

        response = self.responses_dir / f"{order.order_id}-EM_ANDAMENTO.md"
        requirements = "\n".join(
            f"- {requirement}" for requirement in spec.contract_requirements
        )
        atomic_write_text(
            response,
            f"# {order.order_id} — handler integrado; revisão matemática requerida\n\n"
            f"- ação: `{order.action}`\n"
            f"- revisão: `{order.revision}`\n"
            f"- ordem sha256: `{order.sha256}`\n"
            f"- contrato: `{spec.contract_status}`\n"
            f"- preflight v415: `{preflight.get('status')}`\n"
            f"- estado: `{self.state_path(order.order_id)}`\n\n"
            "## Itens que a revisão do Kimi deve fixar\n\n"
            f"{requirements}\n\n"
            "A ação está reconhecida localmente, mas não pertence a ACTION_SPECS "
            "até receber tipos literais e hashes canônicos. Nenhuma candidata é lida, "
            "nenhuma fonte Lean é editada e o compilador não é chamado neste estado.\n",
        )
        self.event(
            order.order_id,
            order.action,
            "HANDLER_INTEGRADO_REVISAO_KIMI",
            response,
        )
        return "AGUARDANDO"

    def process_order(self, order: Order) -> str:
        spec = self.action_specs.get(order.action)
        if spec is None:
            pending_spec = self.pending_action_specs.get(order.action)
            if pending_spec is not None:
                return self.process_pending_contract_action(order, pending_spec)
            return self.process_unregistered_action(order)
        if spec.action != order.action:
            return self.block(
                order,
                "ACAO_DIVERGE_DO_REGISTRO",
                f"Ordem={order.action}; handler={spec.action}",
            )
        if order.module != spec.module:
            return self.block(
                order,
                "MODULO_DIVERGE_DO_REGISTRO",
                f"Ordem={order.module}; handler={spec.module}",
            )
        try:
            validate_ordem011_revision3_handler_authorization(
                order, spec, self.base_dir
            )
        except Exception as exc:
            return self.block(
                order,
                "HANDLER_AUTHORIZATION_INVALID",
                safe_error_text(exc),
            )
        try:
            module_path = require_regular_file_within(
                self.workshop / f"{order.module}.lean", self.workshop, "module"
            )
        except Exception as exc:
            return self.block(order, "MODULO_FORA_DA_OFICINA", safe_error_text(exc))

        previous = self.load_state(order.order_id)
        handler_wake_state: dict[str, object] | None = None
        recovered_preflight_bug = False
        recovered_operator_arity_override: Path | None = None
        recovered_ordem004_sidecar: Path | None = None
        recovered_ordem011_revision2: Path | None = None
        if previous:
            previous_state = previous.get("estado")
            previous_hash = previous.get("order_sha256")
            previous_revision = int(previous.get("revision", 0))
            if previous_state in TERMINAL_VALUES:
                same_terminal_unit = (
                    previous_hash == order.sha256 and previous_revision == order.revision
                )
                recoverable_bug = (
                    previous_state == "BLOQUEADA"
                    and previous.get("block_reason") == "PREFLIGHT_V415_FALHOU"
                    and previous.get("block_detail_sha256") in RECOVERABLE_PREFLIGHT_BUG_HASHES
                    and int(previous.get("cycles", 0)) == 0
                    and same_terminal_unit
                )
                recoverable_recheck_bug = (
                    previous_state == "BLOQUEADA"
                    and previous.get("block_reason") == "PREFLIGHT_V415_RECHECK_FALHOU"
                    and previous.get("block_detail_sha256")
                        in RECOVERABLE_PREFLIGHT_RECHECK_BUG_HASHES
                    and int(previous.get("cycles", 0)) > 0
                    and same_terminal_unit
                )
                try:
                    recoverable_operator_arity_override = operator_arity_recovery_path(
                        order, spec, previous, self.base_dir
                    )
                except Exception as exc:
                    return self.block(
                        order,
                        "OPERATOR_OVERRIDE_INVALID",
                        safe_error_text(exc),
                        prior=previous,
                    )
                try:
                    recovered_ordem004_sidecar = ordem004_sidecar_recovery_path(
                        order, spec, previous, self.base_dir
                    )
                except Exception as exc:
                    return self.block(
                        order,
                        "ORDEM004_RECOVERY_SIDECAR_INVALID",
                        safe_error_text(exc),
                        prior=previous,
                    )
                try:
                    recovered_ordem011_revision2 = ordem011_revision2_recovery_path(
                        order, spec, previous, self.base_dir
                    )
                except Exception as exc:
                    return self.block(
                        order,
                        "ORDEM011_RECOVERY_SIDECAR_INVALID",
                        safe_error_text(exc),
                        prior=previous,
                    )
                if recovered_ordem011_revision2 is not None:
                    # The authorized unit already carries the durable handler wake.
                    # Reuse it so handler integration cannot emit a candidate dispatch.
                    handler_wake_state = dict(previous)
                if recoverable_recheck_bug:
                    recovered = dict(previous)
                    recovered.update(
                        {
                            "estado": "EM_ANDAMENTO",
                            "stage": "awaiting_candidate_revision",
                            "recovered_executor_preflight_bug": previous.get(
                                "block_detail_sha256"
                            ),
                            "timestamp": utc_now(),
                        }
                    )
                    return self.continue_after_preflight(
                        order, spec, module_path, recovered
                    )
                if recoverable_bug:
                    recovered_preflight_bug = True
                elif recoverable_operator_arity_override is not None:
                    recovered_operator_arity_override = (
                        recoverable_operator_arity_override
                    )
                elif recovered_ordem004_sidecar is not None:
                    # Exact r4 unit and pinned recovery sidecar: restart at preflight.
                    pass
                elif recovered_ordem011_revision2 is not None:
                    # Exact operator-authorized r2 unit: restart at validated/preflight.
                    pass
                elif (
                    same_terminal_unit
                    and previous.get("block_reason")
                    == "OBSTRUCAO_CIENTIFICA_DOCUMENTADA"
                ):
                    return self.recover_scientific_block_response(
                        order, spec, module_path, previous
                    )
                elif same_terminal_unit:
                    self.event(order.order_id, order.action, "TERMINAL_NAO_REEXECUTADA", self.state_path(order.order_id))
                    return "IGNORADA"
                elif order.revision <= previous_revision:
                    return self.block(
                        order,
                        "REVISAO_KIMI_AUSENTE",
                        f"estado terminal revisão {previous_revision}; ordem recebida revisão {order.revision}",
                        prior=previous,
                    )
            elif previous_state == "EM_ANDAMENTO":
                same_unit = previous_hash == order.sha256 and previous_revision == order.revision
                if not same_unit:
                    if order.revision <= previous_revision:
                        return self.block(
                            order,
                            "REVISAO_KIMI_AUSENTE",
                            f"estado em andamento revisão {previous_revision}; ordem recebida revisão {order.revision}",
                            prior=previous,
                        )
                else:
                    stage = previous.get("stage")
                    if stage == "awaiting_handler":
                        # The HANDLER_REQUIRED wake is the work dispatch for this unit.
                        # Once the local handler exists, reuse that durable intent instead
                        # of waking the same Codex conversation a second time.
                        handler_wake_state = dict(previous)
                    elif stage in {
                        "handler_dispatch_intent",
                        "handler_dispatching",
                        "handler_dispatch_uncertain",
                    }:
                        return "AGUARDANDO"
                    if stage == "compile_started":
                        return self.block(
                            order,
                            "COMPILACAO_INCERTA_APOS_REINICIO",
                            "O estado registra compilação iniciada sem resultado custodiado; não repetir automaticamente.",
                            prior=previous,
                        )
                    if stage == "compile_finished":
                        return self.handle_compile_finished(
                            order, spec, module_path, dict(previous), recovery=True
                        )
                    if stage in {
                        "preflight_complete",
                        "dispatch_intent",
                        "dispatching",
                        "dispatch_uncertain",
                        "awaiting_candidate",
                        "candidate_rejected",
                        "awaiting_candidate_review",
                        "scientific_block_rejected",
                        "awaiting_candidate_revision",
                    }:
                        return self.continue_after_preflight(
                            order, spec, module_path, dict(previous)
                        )
                    if stage in {
                        "edit_prepared",
                        "backup_created",
                        "edit_installed",
                    }:
                        return self.prepare_edit_and_compile(
                            order, spec, module_path, dict(previous)
                        )

        state: dict[str, object] = {
            "protocol": "gestao-kimi-state/v1",
            "id": order.order_id,
            "estado": "NOVA",
            "stage": "validated",
            "order_path": str(order.path),
            "order_sha256": order.sha256,
            "revision": order.revision,
            "acao": order.action,
            "modulo": order.module,
            "action_version": spec.version,
            "cycles": 0,
            "timestamp": utc_now(),
        }
        if previous and previous.get("estado") in TERMINAL_VALUES:
            state["previous_terminal"] = {
                "estado": previous.get("estado"),
                "revision": previous.get("revision"),
                "order_sha256": previous.get("order_sha256"),
            }
        if recovered_preflight_bug:
            state["recovered_executor_preflight_bug"] = previous.get("block_detail_sha256")
        if recovered_operator_arity_override is not None:
            state["recovered_operator_arity_override"] = {
                "prior_block_reason": previous.get("block_reason"),
                "prior_block_detail_sha256": previous.get("block_detail_sha256"),
                "operator_override_path": str(recovered_operator_arity_override),
                "operator_override_sha256": sha256_file(
                    recovered_operator_arity_override
                ),
            }
        if recovered_ordem004_sidecar is not None:
            state["recovered_ordem004_sidecar_failure"] = {
                "prior_block_reason": previous.get("block_reason"),
                "prior_block_detail_sha256": previous.get(
                    "block_detail_sha256"
                ),
                "prior_cycles": previous.get("cycles"),
                "recovery_sidecar_path": str(recovered_ordem004_sidecar),
                "recovery_sidecar_sha256": sha256_file(
                    recovered_ordem004_sidecar
                ),
            }
        if recovered_ordem011_revision2 is not None:
            state["recovered_ordem011_revision2"] = {
                "prior_block_reason": previous.get("block_reason"),
                "prior_block_detail_sha256": previous.get(
                    "block_detail_sha256"
                ),
                "prior_cycles": previous.get("cycles"),
                "dispatch_id": previous.get("dispatch_id"),
                "recovery_sidecar_path": str(recovered_ordem011_revision2),
                "recovery_sidecar_sha256": sha256_file(
                    recovered_ordem011_revision2
                ),
            }
        if handler_wake_state is not None:
            state.update(
                {
                    "handler_wake_reused": True,
                    "handler_dispatch_id": handler_wake_state.get("dispatch_id"),
                    "handler_dispatch_protocol": handler_wake_state.get(
                        "dispatch_protocol"
                    ),
                    "handler_dispatch_status": handler_wake_state.get(
                        "dispatch_status"
                    ),
                    "handler_dispatch_thread": handler_wake_state.get(
                        "dispatch_thread"
                    ),
                }
            )
        self.save_state(state)
        self.event(order.order_id, order.action, "VALIDADA", order.path)

        try:
            preflight = self.preflight.run(order, spec)
        except DependencyPendingError as exc:
            return self.block(
                order,
                "DEPENDENCIA_PENDENTE",
                safe_error_text(exc),
                prior=state,
            )
        except Exception as exc:
            return self.block(order, "PREFLIGHT_V415_FALHOU", safe_error_text(exc), prior=state)
        state.update(
            {
                "estado": "EM_ANDAMENTO",
                "stage": "preflight_complete",
                "preflight_status": preflight.get("status"),
                "preflight_path": str(self.state_dir / f"{order.order_id}-preflight-v415.json"),
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        self.event(order.order_id, order.action, str(preflight.get("status")), Path(str(state["preflight_path"])))
        if preflight.get("status") == "JA_TIPADO_V415":
            return self.block(
                order,
                "JA_TIPADO_V415",
                json.dumps(preflight.get("exact_v415_declarations"), ensure_ascii=False),
                prior=state,
            )
        if recovered_ordem011_revision2 is not None:
            # The operator authorized only handler integration for this recovered
            # unit.  Even a pre-existing r2 candidate must remain unread here.
            state.update(
                {
                    "stage": "awaiting_candidate",
                    "dispatch_kind": "handler_required_reused",
                    "dispatch_id": handler_wake_state.get("dispatch_id"),
                    "dispatch_protocol": handler_wake_state.get(
                        "dispatch_protocol"
                    ),
                    "dispatch_status": handler_wake_state.get("dispatch_status"),
                    "dispatch_thread": handler_wake_state.get("dispatch_thread"),
                    "candidate_deferred_by_handler_scope": self.candidate_entry_exists(
                        order
                    ),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "handler r2 integrado; candidata preservada para etapa executiva",
                "o wake HANDLER_REQUIRED foi reutilizado; nenhum segundo despacho, leitura de candidata ou compilacao foi iniciado",
            )
            self.event(
                order.order_id,
                order.action,
                "HANDLER_R2_INTEGRADO_SEM_EXECUCAO",
                response,
            )
            return "AGUARDANDO"
        if handler_wake_state is not None and not self.candidate_entry_exists(order):
            state.update(
                {
                    "stage": "awaiting_candidate",
                    "dispatch_kind": "handler_required_reused",
                    "dispatch_id": handler_wake_state.get("dispatch_id"),
                    "dispatch_protocol": handler_wake_state.get("dispatch_protocol"),
                    "dispatch_status": handler_wake_state.get("dispatch_status"),
                    "dispatch_thread": handler_wake_state.get("dispatch_thread"),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.write_dispatch_response(
                order,
                state,
                "handler integrado; aguardando candidato",
                "o wake HANDLER_REQUIRED já recebido foi reutilizado; nenhum segundo despacho foi criado",
            )
            self.event(
                order.order_id,
                order.action,
                "HANDLER_INTEGRADO_AGUARDA_CANDIDATO",
                response,
            )
            return "AGUARDANDO"
        return self.continue_after_preflight(order, spec, module_path, state)

    def read_candidate(
        self, order: Order, spec: ActionSpec
    ) -> tuple[Path, bytes, str, tuple[tuple[str, str], ...]]:
        candidate_path = self.candidate_path(order)
        candidate_path = require_regular_file_within(
            candidate_path, self.candidates_dir, "candidate"
        )
        candidate_bytes = candidate_path.read_bytes()
        if len(candidate_bytes) <= spec.source_baseline_size:
            raise ValidationError("candidate_does_not_append_to_registered_baseline")
        baseline = candidate_bytes[: spec.source_baseline_size]
        if sha256_bytes(baseline) != spec.source_baseline_sha256:
            raise ValidationError("candidate_registered_baseline_prefix_mismatch")
        try:
            candidate_text = candidate_bytes.decode("utf-8")
            tail = candidate_bytes[spec.source_baseline_size :].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValidationError("candidate_not_utf8") from exc
        auxiliary_inventory = validate_registered_statements(tail, spec)
        missing = [
            name for name in spec.expected_theorems if not source_declares_symbol(candidate_path, name)
        ]
        if missing:
            raise ValidationError("candidate_theorems_missing:" + ",".join(missing))
        return (
            candidate_path,
            candidate_bytes,
            sha256_bytes(candidate_bytes),
            auxiliary_inventory,
        )

    def prepare_edit_and_compile(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        state: dict[str, object],
    ) -> str:
        try:
            (
                candidate_path,
                candidate_bytes,
                candidate_hash,
                auxiliary_inventory,
            ) = self.read_candidate(order, spec)
        except Exception as exc:
            candidate_path = self.candidate_path(order)
            candidate_exists = os.path.lexists(candidate_path)
            error_text = safe_error_text(exc)
            error_sha256 = sha256_bytes(error_text.encode("utf-8", errors="replace"))
            if candidate_exists:
                if (
                    str(state.get("stage")) == "candidate_rejected"
                    and state.get("candidate_error_sha256") == error_sha256
                ):
                    return "AGUARDANDO"
                state.update(
                    {
                        "estado": "EM_ANDAMENTO",
                        "stage": "candidate_rejected",
                        "candidate_error_sha256": error_sha256,
                        "timestamp": utc_now(),
                    }
                )
                self.save_state(state)
            response = self.responses_dir / f"{order.order_id}-EM_ANDAMENTO.md"
            atomic_write_text(
                response,
                f"# {order.order_id} — "
                f"{'candidato recusado' if candidate_exists else 'aguardando candidato'}\n\n"
                f"- caminho fixo: `{candidate_path}`\n"
                f"- motivo: `{error_text}`\n"
                f"- despacho automático: `{'não repetido; corrigir os mesmos bytes' if candidate_exists else 'aguardando o estado já registrado'}`\n"
                "- nenhuma edição ou compilação foi iniciada por esta tentativa.\n",
            )
            self.event(
                order.order_id,
                order.action,
                "CANDIDATO_RECUSADO" if candidate_exists else "AGUARDANDO_CANDIDATO",
                response,
            )
            return "AGUARDANDO"

        try:
            candidate_review = self.validate_candidate_review(
                order,
                spec,
                candidate_path,
                candidate_hash,
                auxiliary_inventory,
            )
        except CandidateReviewPendingError as exc:
            error_text = safe_error_text(exc)
            error_sha256 = sha256_bytes(
                error_text.encode("utf-8", errors="replace")
            )
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "awaiting_candidate_review",
                    "candidate_path": str(candidate_path),
                    "candidate_sha256": candidate_hash,
                    "candidate_review_error_sha256": error_sha256,
                    "candidate_review_custody_root": (
                        spec.candidate_review_custody_root
                    ),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.responses_dir / f"{order.order_id}-EM_ANDAMENTO.md"
            atomic_write_text(
                response,
                f"# {order.order_id} — aguardando revisão semântica independente\n\n"
                f"- candidata: `{candidate_path}`\n"
                f"- candidata sha256: `{candidate_hash}`\n"
                f"- custódia externa: `{spec.candidate_review_custody_root}`\n"
                f"- nome derivado: `{order.order_id}-r{order.revision}-{candidate_hash}-review.json`\n"
                f"- motivo: `{error_text}`\n\n"
                "Nenhuma fonte foi instalada e o compilador não foi chamado. "
                "A revisão deve pinar estes mesmos bytes e passar integralmente "
                "a checklist registrada para esta ação: "
                f"{', '.join(spec.candidate_review_checks)}.\n",
            )
            self.event(
                order.order_id,
                order.action,
                "AGUARDANDO_REVISAO_SEMANTICA_DA_CANDIDATA",
                response,
            )
            return "AGUARDANDO"

        if candidate_review is not None:
            state.update(
                {
                    "candidate_review_path": candidate_review["review_path"],
                    "candidate_review_sha256": candidate_review["review_sha256"],
                    "candidate_review_custody_path": candidate_review[
                        "review_custody_path"
                    ],
                    "candidate_review_reviewer": candidate_review["reviewer"],
                    "candidate_review_builder": candidate_review["builder"],
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)

        stage = str(state.get("stage", ""))
        cycles = int(state.get("cycles", 0))
        if stage == "awaiting_candidate_revision":
            if state.get("failed_candidate_sha256") == candidate_hash:
                return "AGUARDANDO"
            if cycles >= MAX_CYCLES:
                return self.block(
                    order, "LIMITE_DE_CICLOS", f"máximo {MAX_CYCLES}", prior=state
                )

        source_bytes = module_path.read_bytes()
        source_hash = sha256_bytes(source_bytes)
        if len(source_bytes) < spec.source_baseline_size or sha256_bytes(
            source_bytes[: spec.source_baseline_size]
        ) != spec.source_baseline_sha256:
            return self.block(
                order,
                "PREFIXO_SELADO_DA_PEDRA_DIVERGIU",
                "Os bytes anteriores à ORDEM não coincidem com a baseline pinada; nenhuma substituição foi feita.",
                prior=state,
            )
        if int(state.get("cycles", 0)) == 0 and str(state.get("stage")) in {
            "preflight_complete",
            "dispatch_intent",
            "dispatching",
            "dispatch_uncertain",
            "awaiting_candidate",
            "candidate_rejected",
            "awaiting_candidate_review",
        }:
            if len(source_bytes) != spec.source_baseline_size or source_hash != spec.source_baseline_sha256:
                return self.block(
                    order,
                    "BASELINE_INICIAL_DIVERGIU",
                    f"esperado={spec.source_baseline_sha256}/{spec.source_baseline_size}; "
                    f"atual={source_hash}/{len(source_bytes)}",
                    prior=state,
                )
        pending_cycle = cycles + 1
        if pending_cycle > MAX_CYCLES:
            return self.block(order, "LIMITE_DE_CICLOS", f"máximo {MAX_CYCLES}", prior=state)

        if stage in {"edit_prepared", "backup_created", "edit_installed"}:
            recorded_candidate = str(state.get("candidate_sha256", ""))
            if recorded_candidate != candidate_hash:
                return self.block(
                    order,
                    "CANDIDATO_MUDOU_DURANTE_EDICAO",
                    f"registrado={recorded_candidate}; atual={candidate_hash}",
                    prior=state,
                )
            pending_cycle = int(state.get("pending_cycle", pending_cycle))
            expected_before = str(state.get("source_sha256_before_edit", ""))
            if source_hash not in {expected_before, candidate_hash}:
                return self.block(
                    order,
                    "FONTE_DIVERGIU_DURANTE_RECUPERACAO",
                    f"esperado={expected_before} ou {candidate_hash}; atual={source_hash}",
                    prior=state,
                )
            backup_value = state.get("backup_path")
            backup_path = Path(str(backup_value)) if backup_value else None
        else:
            stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            backup_path = module_path.with_name(
                f"{module_path.name}.bak_{stamp}_{source_hash[:8]}"
            )
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "edit_prepared",
                    "candidate_path": str(candidate_path),
                    "candidate_sha256": candidate_hash,
                    "candidate_auxiliary_declarations": [
                        {"kind": kind, "name": name}
                        for kind, name in auxiliary_inventory
                    ],
                    "source_sha256_before_edit": source_hash,
                    "backup_path": str(backup_path),
                    "pending_cycle": pending_cycle,
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)

        expected_before = str(state.get("source_sha256_before_edit", source_hash))
        if source_hash != candidate_hash:
            if backup_path is None or not is_within(backup_path, self.workshop):
                return self.block(
                    order, "CAMINHO_BACKUP_INVALIDO", str(backup_path), prior=state
                )
            if backup_path.exists():
                if sha256_file(backup_path) != expected_before:
                    return self.block(
                        order, "BACKUP_DIVERGENTE", str(backup_path), prior=state
                    )
            else:
                atomic_write_bytes(backup_path, source_bytes)
            if backup_path.stat().st_size != len(source_bytes) or sha256_file(backup_path) != expected_before:
                return self.block(
                    order, "BACKUP_NAO_CONFERE", str(backup_path), prior=state
                )
            state.update({"stage": "backup_created", "timestamp": utc_now()})
            self.save_state(state)
            atomic_write_bytes(module_path, candidate_bytes)
            if sha256_file(module_path) != candidate_hash:
                return self.block(
                    order, "EDICAO_ATOMICA_NAO_CONFERE", str(module_path), prior=state
                )
        elif backup_path and backup_path.exists() and sha256_file(backup_path) != expected_before:
            return self.block(order, "BACKUP_DIVERGENTE", str(backup_path), prior=state)

        state.update(
            {
                "stage": "edit_installed",
                "installed_candidate_sha256": candidate_hash,
                "source_sha256_after_edit": sha256_file(module_path),
                "pending_cycle": pending_cycle,
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        self.event(order.order_id, order.action, "CANDIDATO_INSTALADO", module_path)
        return self.compile_installed_candidate(order, spec, module_path, state)

    def compile_installed_candidate(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        state: dict[str, object],
    ) -> str:
        cycles = int(state.get("pending_cycle", int(state.get("cycles", 0)) + 1))
        if cycles > MAX_CYCLES:
            return self.block(order, "LIMITE_DE_CICLOS", f"máximo {MAX_CYCLES}", prior=state)
        source_hash = sha256_file(module_path)
        if source_hash != state.get("installed_candidate_sha256"):
            return self.block(
                order,
                "FONTE_MUDOU_ANTES_DA_COMPILACAO",
                f"esperado={state.get('installed_candidate_sha256')}; atual={source_hash}",
                prior=state,
            )
        try:
            candidate_path = require_regular_file_within(
                self.candidate_path(order), self.candidates_dir, "installed_candidate"
            )
            current_candidate_hash = sha256_file(candidate_path)
        except Exception as exc:
            return self.block(
                order,
                "CANDIDATO_AUSENTE_ANTES_DA_COMPILACAO",
                safe_error_text(exc),
                prior=state,
            )
        if current_candidate_hash != state.get("installed_candidate_sha256"):
            return self.block(
                order,
                "CANDIDATO_MUDOU_ANTES_DA_COMPILACAO",
                f"esperado={state.get('installed_candidate_sha256')}; atual={current_candidate_hash}",
                prior=state,
            )
        try:
            compiler_path = require_regular_file_within(
                self.workshop / "compilar_pedra.py", self.workshop, "compiler"
            )
        except Exception as exc:
            return self.block(order, "COMPILADOR_AUSENTE", safe_error_text(exc), prior=state)
        compiler_hash = sha256_file(compiler_path)
        if compiler_hash != spec.compiler_sha256:
            return self.block(
                order,
                "COMPILADOR_DIVERGIU_DO_PINO",
                f"esperado={spec.compiler_sha256}; atual={compiler_hash}",
                prior=state,
            )
        compile_log = self.logs_dir / f"{order.order_id}-compile-{cycles}.log"
        command = (sys.executable, "compilar_pedra.py", order.module)
        started_ns = time.time_ns()
        state.update(
            {
                "stage": "compile_started",
                "cycles": cycles,
                "source_sha256_before_compile": source_hash,
                "compiler_command_id": "python compilar_pedra.py <module>",
                "compiler_sha256": compiler_hash,
                "compile_log": str(compile_log),
                "compile_started_ns": started_ns,
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        self.event(order.order_id, order.action, "COMPILACAO_INICIADA", compile_log)
        if self.compile_runner is None:
            result = run_fixed_command(
                command,
                cwd=self.workshop,
                timeout=self.timeout_seconds,
                log_path=compile_log,
            )
        else:
            result = dict(
                self.compile_runner(
                    command,
                    cwd=self.workshop,
                    timeout=self.timeout_seconds,
                    log_path=compile_log,
                )
            )
        state.update(
            {
                "stage": "compile_finished",
                "compile_result": result,
                "compile_finished_ns": time.time_ns(),
                "timestamp": utc_now(),
            }
        )
        self.save_state(state)
        return self.handle_compile_finished(order, spec, module_path, state, recovery=False)

    def handle_compile_finished(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        state: dict[str, object],
        *,
        recovery: bool,
    ) -> str:
        if sha256_file(module_path) != state.get("source_sha256_before_compile"):
            return self.block(
                order,
                "FONTE_MUDOU_APOS_COMPILACAO",
                "O hash atual difere do hash compilado; o recibo não pode ser atribuído.",
                prior=state,
            )
        result = state.get("compile_result")
        if not isinstance(result, dict):
            return self.block(
                order, "RESULTADO_COMPILADOR_AUSENTE", str(result), prior=state
            )
        try:
            returncode = int(result.get("returncode", -999))
        except (TypeError, ValueError):
            returncode = -999
        if returncode != 0:
            log_path = Path(str(state.get("compile_log", "")))
            try:
                log_path = require_regular_file_within(log_path, self.logs_dir, "compile_log")
                error_text = log_path.read_text(encoding="utf-8", errors="replace")
            except Exception:
                error_text = json.dumps(result, ensure_ascii=False, sort_keys=True)
            error_hash = sha256_bytes(error_text.encode("utf-8", errors="replace"))
            repeated = state.get("last_error_sha256") == error_hash
            cycles = int(state.get("cycles", 0))
            if repeated or cycles >= MAX_CYCLES:
                prefix = "ERRO_REPETIDO_RECUSADO\n" if repeated else "LIMITE_DE_CICLOS\n"
                return self.block(
                    order,
                    "COMPILACAO_FALHOU_TERMINAL",
                    prefix + error_text,
                    prior=state,
                )
            state.update(
                {
                    "estado": "EM_ANDAMENTO",
                    "stage": "awaiting_candidate_revision",
                    "last_error_sha256": error_hash,
                    "failed_candidate_sha256": state.get("installed_candidate_sha256"),
                    "timestamp": utc_now(),
                }
            )
            self.save_state(state)
            response = self.responses_dir / f"{order.order_id}-EM_ANDAMENTO.md"
            atomic_write_text(
                response,
                f"# {order.order_id} — erro de elaboração, ciclo {cycles}/{MAX_CYCLES}\n\n"
                f"- erro sha256: `{error_hash}`\n"
                f"- log: `{state.get('compile_log')}`\n"
                f"- candidato recusado: `{state.get('failed_candidate_sha256')}`\n"
                "- próxima ação: substituir o candidato da mesma revisão por bytes corrigidos; "
                "o executor não repetirá os mesmos bytes.\n\n"
                "````text\n" + error_text + "\n````\n",
            )
            self.event(order.order_id, order.action, "AGUARDANDO_CANDIDATO_CORRIGIDO", response)
            return "AGUARDANDO"

        receipt_path = self.workshop / f"RESULTADO_{order.module}.json"
        try:
            receipt = self.validate_compile_receipt(
                receipt_path,
                module_path,
                int(state.get("compile_started_ns", 0)),
                spec,
            )
        except Exception as exc:
            return self.block(order, "RECIBO_INVALIDO", safe_error_text(exc), prior=state)
        if recovery:
            self.event(order.order_id, order.action, "RECUPERADO_SEM_RECOMPILAR", receipt_path)
        return self.complete(order, spec, module_path, receipt_path, receipt, result, state)

    def validate_compile_receipt(
        self,
        receipt_path: Path,
        module_path: Path,
        compile_started_ns: int,
        spec: ActionSpec,
    ) -> dict[str, object]:
        receipt_path = require_regular_file_within(receipt_path, self.workshop, "receipt")
        freshness_floor = max(0, compile_started_ns - 2_000_000_000)
        if receipt_path.stat().st_mtime_ns < freshness_floor:
            raise ValidationError("receipt_not_fresh_for_current_compile")
        receipt = read_json_without_duplicate_keys(receipt_path, "receipt")
        if receipt.get("rc") != 0:
            raise ValidationError(f"receipt_rc:{receipt.get('rc')}")
        if receipt.get("sorry") is not False:
            raise ValidationError(f"receipt_sorry:{receipt.get('sorry')}")
        if receipt.get("axiomas_novos") is not False:
            raise ValidationError(f"receipt_axiomas_novos:{receipt.get('axiomas_novos')}")
        source_in_receipt = require_regular_file_within(
            Path(str(receipt.get("fonte", ""))), self.workshop, "receipt_source"
        )
        if source_in_receipt != module_path.resolve(strict=True):
            raise ValidationError(f"receipt_source_mismatch:{source_in_receipt}")
        actual_hash = sha256_file(module_path)
        if str(receipt.get("sha256_fonte", "")).lower() != actual_hash:
            raise ValidationError("receipt_source_hash_mismatch")
        log_value = receipt.get("log")
        if not isinstance(log_value, str):
            raise ValidationError("receipt_log_missing")
        build_dir = self.workshop / "build"
        log_path = require_regular_file_within(Path(log_value), build_dir, "receipt_log")
        log_stat_before = log_path.stat()
        if log_stat_before.st_mtime_ns < freshness_floor:
            raise ValidationError("receipt_log_not_fresh_for_current_compile")
        log_bytes = log_path.read_bytes()
        log_stat_after = log_path.stat()
        if (
            log_stat_before.st_mtime_ns != log_stat_after.st_mtime_ns
            or log_stat_before.st_size != log_stat_after.st_size
            or log_stat_after.st_size != len(log_bytes)
        ):
            raise ValidationError("receipt_log_changed_during_validation")
        validated_log_sha256 = sha256_bytes(log_bytes)
        if sha256_file(log_path) != validated_log_sha256:
            raise ValidationError("receipt_log_hash_changed_during_validation")
        try:
            log_text = log_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValidationError("receipt_log_not_utf8") from exc

        header = re.match(
            r"\AFONTE: (?P<source>[^\r\n]+)\r?\n"
            r"SHA256: (?P<source_sha256>[0-9A-Fa-f]{64})\r?\n"
            r"LEAN: (?P<lean>[^\r\n]+)\r?\n"
            r"INICIO: (?P<started>[^\r\n]+)\r?\n"
            r"FIM: (?P<finished>[^\r\n]+)\r?\n"
            r"RC: (?P<rc>-?[0-9]+)\r?\n"
            r"SAIDA:\r?\n",
            log_text,
        )
        if header is None:
            raise ValidationError("receipt_log_header_invalid")
        log_source = require_regular_file_within(
            Path(header.group("source")), self.workshop, "receipt_log_source"
        )
        if log_source != module_path.resolve(strict=True):
            raise ValidationError(f"receipt_log_source_mismatch:{log_source}")
        if header.group("source_sha256").lower() != actual_hash:
            raise ValidationError("receipt_log_source_hash_mismatch")
        if int(header.group("rc")) != receipt.get("rc"):
            raise ValidationError("receipt_log_rc_mismatch")

        reports = receipt.get("axiomas_por_teorema")
        if spec.required_axiom_reports and not isinstance(reports, dict):
            raise ValidationError("receipt_axiom_reports_missing")
        merged_reports = dict(reports) if isinstance(reports, dict) else {}
        recovered_from_log: list[str] = []
        if spec.required_axiom_reports:
            log_reports = parse_required_axiom_reports_from_log(
                log_text, spec.required_axiom_reports
            )
            for qualified_name in spec.required_axiom_reports:
                log_axioms = log_reports[qualified_name]
                if qualified_name in merged_reports:
                    receipt_axioms = validate_axiom_names(
                        qualified_name,
                        merged_reports[qualified_name],
                        origin="receipt",
                    )
                    if set(receipt_axioms) != set(log_axioms):
                        raise ValidationError(
                            f"receipt_log_axiom_report_conflict:{qualified_name}"
                        )
                else:
                    recovered_from_log.append(qualified_name)
                merged_reports[qualified_name] = list(log_axioms)

        validated_receipt = dict(receipt)
        validated_receipt["axiomas_por_teorema"] = merged_reports
        validated_receipt["axiom_reports_recovered_from_log"] = recovered_from_log
        validated_receipt["validated_log_sha256"] = validated_log_sha256
        return validated_receipt

    def block(
        self,
        order: Order,
        reason: str,
        detail: str,
        *,
        prior: Mapping[str, object] | None = None,
    ) -> str:
        state: dict[str, object] = dict(prior or {})
        state.update(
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
                "block_reason": reason,
                "block_detail_sha256": sha256_bytes(detail.encode("utf-8", errors="replace")),
                "timestamp": utc_now(),
            }
        )
        state_path = self.save_state(state)
        response = self.responses_dir / f"{order.order_id}-BLOQUEIO.md"
        atomic_write_text(
            response,
            f"# {order.order_id} — BLOQUEIO\n\n"
            f"- ação: `{order.action}`\n"
            f"- módulo: `{order.module}`\n"
            f"- revisão: `{order.revision}`\n"
            f"- ordem sha256: `{order.sha256}`\n"
            f"- motivo: `{reason}`\n"
            f"- estado: `{state_path}`\n\n"
            "## Medida / erro integral\n\n"
            f"````text\n{detail}\n````\n",
        )
        self.event(order.order_id, order.action, f"BLOQUEADA:{reason}", response)
        return "BLOQUEADA"

    def complete(
        self,
        order: Order,
        spec: ActionSpec,
        module_path: Path,
        receipt_path: Path,
        receipt: Mapping[str, object],
        compile_result: Mapping[str, object],
        prior: Mapping[str, object],
    ) -> str:
        source_hash = sha256_file(module_path)
        receipt_hash = sha256_file(receipt_path)
        build_log = Path(str(receipt["log"]))
        state = dict(prior)
        state.update(
            {
                "estado": "CONCLUIDA",
                "stage": "completed",
                "source_sha256": source_hash,
                "receipt_path": str(receipt_path),
                "receipt_sha256": receipt_hash,
                "build_log": str(build_log),
                "build_log_sha256": sha256_file(build_log),
                "timestamp": utc_now(),
            }
        )
        state_path = self.save_state(state)
        response = self.responses_dir / f"{order.order_id}.md"
        theorem_lines = "\n".join(f"- `{name}`" for name in spec.expected_theorems)
        preflight_path = self.state_dir / f"{order.order_id}-preflight-v415.json"
        atomic_write_text(
            response,
            f"# {order.order_id} — CONCLUÍDA\n\n"
            "## Teoremas criados\n\n"
            f"{theorem_lines}\n\n"
            "## Recibos medidos\n\n"
            f"- fonte: `{module_path}`\n"
            f"- fonte sha256: `{source_hash}`\n"
            f"- recibo: `{receipt_path}`\n"
            f"- recibo sha256: `{receipt_hash}`\n"
            f"- log Lean: `{build_log}`\n"
            f"- preflight v415: `{preflight_path}`\n"
            f"- estado: `{state_path}`\n"
            f"- candidato: `{state.get('candidate_path')}`\n"
            f"- backup anterior: `{state.get('backup_path')}`\n"
            "- veredito do recibo: `rc=0`, `sorry=false`, `axiomas_novos=false`\n\n"
            "## Escopo\n\n"
            f"{spec.residual_work}\n\n"
            "## Próximo ponto exato\n\n"
            f"{spec.next_point}\n",
        )
        self.event(order.order_id, order.action, "CONCLUIDA", response)
        return "CONCLUIDA"

    def run_once_locked(self) -> dict[str, int]:
        with SingleInstanceLock(self.lock_path):
            return self.process_pending_once()

    def watch(self) -> None:
        with SingleInstanceLock(self.lock_path):
            while True:
                self.process_pending_once()
                time.sleep(5.0)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Executor fail-closed de pedidos do Kimi")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--once", action="store_true", help="processa a fila uma vez e termina")
    mode.add_argument("--watch", action="store_true", help="observa a fila a cada 5 segundos")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    executor = KimiExecutor()
    try:
        if args.once:
            summary = executor.run_once_locked()
            print(json.dumps(summary, ensure_ascii=False, sort_keys=True))
        else:
            executor.watch()
    except AlreadyLocked as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print(json.dumps({"ok": True, "stopped": "operator_interrupt"}, ensure_ascii=False))
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
