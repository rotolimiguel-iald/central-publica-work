"""Offline inspections of existing task artifacts. No rendering or evaluation."""
from __future__ import annotations

import ast
import csv
import hashlib
import io
import re
import tokenize
from graphlib import CycleError, TopologicalSorter
from html.parser import HTMLParser

import iald_task_artifacts as formats


class CheckFailure(ValueError):
    """Use only fixed internal codes, never exception text or input data."""


def require(condition, code):
    if not condition:
        raise CheckFailure(code)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def reopen(store, user, identifier, reference=None):
    # Resolve in the same authenticated account. Ignore links and paths in results.
    path, meta = store.resolve(user, identifier)
    require(meta["id"] == identifier and meta["owner_hash"] == formats._owner_hash(user),
            "artifact_scope_mismatch")
    raw = formats._read(path, formats.MAX_ARTIFACT_BYTES)
    require(len(raw) == meta["bytes"] and sha(raw) == meta["sha256"], "artifact_changed")
    if reference is not None:
        require(all(reference[k] == meta[k] for k in ("id", "sha256", "bytes", "filename"))
                and type(reference["bytes"]) is int, "reference_mismatch")
    return raw, meta


def _python(text):
    # Keep parser work small, including long unary/binary chains. Parsing creates
    # an AST only. Never compile to bytecode, resolve imports or run this source.
    require(len(text) <= 250_000, "python_check_limit")
    try:
        operators = 0
        for count, token in enumerate(tokenize.generate_tokens(io.StringIO(text).readline), 1):
            operators += token.type == tokenize.OP or token.string in ("not", "if", "else", "lambda", "await")
            require(count <= 40_000 and operators <= 1_500, "python_check_limit")
        tree = ast.parse(text, filename="<artifact>", mode="exec")
    except (SyntaxError, tokenize.TokenError, RecursionError, OverflowError):
        raise CheckFailure("python_parse_failed") from None
    require(tree.body, "python_empty")
    return dict(ast_parsed=True, statements=len(tree.body), executed_locally=False, tests_run=False)


def _check_cycles(formulas, rows, cols):
    # Only the grammar already accepted by _formula is supported. References
    # include ranges. Do not expand an arbitrary number of repeated ranges.
    graph = TopologicalSorter()
    remaining = 200_000
    refs = re.compile(r"^\$?[A-Z]{1,3}\$?[1-9][0-9]{0,6}$")
    for target, formula in formulas.items():
        tokens = formats._FORMULA_TOKEN.findall(formula[1:])
        dependencies = set()
        index = 0
        while index < len(tokens):
            token = tokens[index]
            index += 1
            if not refs.fullmatch(token):
                continue
            top, left = bottom, right = formats._cell_ref(token, rows, cols)
            if index < len(tokens) and tokens[index] == ":":
                bottom, right = formats._cell_ref(tokens[index + 1], rows, cols)
                index += 2
            remaining -= (bottom - top + 1) * (right - left + 1)
            require(remaining >= 0, "formula_dependency_limit")
            for r in range(top, bottom + 1):
                for c in range(left, right + 1):
                    if (r, c) in formulas:
                        dependencies.add((r, c))
        graph.add(target, *dependencies)
    try:
        graph.prepare()
    except CycleError:
        raise CheckFailure("circular_formula") from None


def _matches(value, expected):
    if expected is None or expected == "":
        return value is None or value == ""
    if type(expected) in (int, float):
        return type(value) in (int, float) and value == expected
    return type(value) is type(expected) and value == expected


def _workbook(raw, payload):
    from openpyxl import load_workbook

    formats._office_zip(raw, "spreadsheet")
    book = load_workbook(io.BytesIO(raw), data_only=False, keep_links=False)
    try:
        specs = payload["sheets"] if payload is not None else None
        require(1 <= len(book.worksheets) <= formats.MAX_SHEETS, "sheet_count")
        if specs is not None:
            require([s.title for s in book.worksheets] == [x["name"] for x in specs],
                    "sheet_names_mismatch")
        cells = formulas = populated = 0
        for index, sheet in enumerate(book.worksheets):
            rows, cols = sheet.max_row, sheet.max_column
            cells += rows * cols
            require(rows <= formats.MAX_ROWS + 1 and cols <= formats.MAX_COLUMNS
                    and cells <= formats.MAX_CELLS, "sheet_dimensions")
            if specs is not None:
                spec = specs[index]
                expected = [spec["headers"], *spec["rows"]]
                require((rows, cols) == (len(expected), len(expected[0])), "sheet_dimensions_mismatch")
                targets = {formats._cell_ref(k, rows, cols): formats._formula(v, rows, cols)
                           for k, v in spec.get("formulas", {}).items()}
            actual = {}
            for row in sheet.iter_rows():
                for cell in row:
                    key = (cell.row, cell.column)
                    require(not cell.hyperlink and cell.data_type != "e", "linked_or_error_cell")
                    if cell.value not in (None, ""):
                        populated += 1
                    if cell.data_type == "f":
                        actual[key] = formats._formula(cell.value, rows, cols)
                    else:
                        formats._scalar(cell.value)
                        if specs is not None:
                            require(_matches(cell.value, expected[cell.row - 1][cell.column - 1]),
                                    "sheet_value_mismatch")
            if specs is not None:
                require(actual == targets, "sheet_formulas_mismatch")
            _check_cycles(actual, rows, cols)
            formulas += len(actual)
        require(populated > 0, "empty_workbook")
        return dict(sheets=len(book.worksheets), cells=cells, populated=populated, formulas=formulas,
                    circular_references=False, recalculated=False, displayed_values_verified=False)
    finally:
        book.close()


def _slides(raw, payload):
    from pptx import Presentation

    formats._office_zip(raw, "slides")
    deck = Presentation(io.BytesIO(raw))
    require(1 <= len(deck.slides) <= formats.MAX_SLIDES, "slide_count")
    specs = payload["slides"] if payload is not None else None
    if specs is not None:
        require(len(deck.slides) == len(specs), "slides_count_mismatch")
    for index, slide in enumerate(deck.slides):
        require(len(slide.shapes) <= 100, "slide_shape_limit")
        texts = [formats._text(s.text, 20_000) for s in slide.shapes if s.has_text_frame]
        require(any(text.strip() for text in texts), "slide_without_text")
        if specs is not None:
            spec = specs[index]
            require(slide.shapes.title is not None and slide.shapes.title.text == spec["title"]
                    and slide.placeholders[1].text == "\n".join(spec["bullets"]), "slide_text_mismatch")
    return dict(slides=len(deck.slides), text_present_each_slide=True, rendered=False)


class _Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden = 0
        self.characters = 0
        self.headings = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"style", "head", "title"}:
            self.hidden += 1
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings += 1

    def handle_endtag(self, tag):
        if tag in {"style", "head", "title"}:
            self.hidden -= 1

    def handle_data(self, data):
        if self.hidden == 0:
            self.characters += len(data.strip())


def document_metrics(kind, raw):
    if kind == "pdf":
        from pypdf import PdfReader
        formats._validate_pdf(raw)
        reader = PdfReader(io.BytesIO(raw), strict=True)
        return dict(pages=len(reader.pages), rendered=False, page_content_verified=False)
    require(kind in {"text", "markdown"}, "unsupported_document")
    text = formats._text(raw.decode("utf-8-sig"))
    require(text.strip(), "empty_document")
    return dict(characters=len(text), lines=len(text.splitlines()), rendered=False)


def _metrics(kind, raw, payload):
    require(raw, "empty_artifact")
    if kind == "spreadsheet":
        return _workbook(raw, payload)
    if kind == "slides":
        return _slides(raw, payload)
    if payload is not None:
        # Deterministic formats use the exact host serializer, including escaping.
        require(raw == formats._generate(kind, payload), "serialized_bytes_mismatch")
    if kind in {"text", "markdown", "pdf"}:
        return document_metrics(kind, raw)
    if kind == "png":
        formats._validate_png(raw)
        return dict(png_structure=True, rendered=False)
    text = formats._text(raw.decode("utf-8-sig"))
    if kind == "python":
        return _python(text)
    if kind == "website":
        require(formats._static_html(text) == raw, "static_html_mismatch")
        parser = _Page()
        parser.feed(text)
        parser.close()
        require(parser.characters > 0, "empty_page")
        return dict(body_text_characters=parser.characters, headings=parser.headings,
                    static_policy=True, rendered=False, published=False)
    if kind == "json":
        value = formats._load_json(text)
        return dict(json_type=type(value).__name__, parsed=True)
    if kind == "csv":
        rows = csv.reader(io.StringIO(text, newline=""), strict=True)
        header = next(rows, [])
        width = len(header)
        require(1 <= width <= formats.MAX_COLUMNS and any(x.strip() for x in header), "csv_header")
        count = 0
        for count, row in enumerate(rows, 1):
            require(len(row) == width and count <= formats.MAX_ROWS
                    and (count + 1) * width <= formats.MAX_CELLS, "csv_dimensions")
        return dict(rows_excluding_header=count, columns=width, recalculated=False)
    raise CheckFailure("unsupported_kind")


def inspect_bytes(raw, meta, requested=None):
    kind = meta["kind"]
    if requested is not None:
        require(requested["kind"] == kind and formats._filename(requested["name"], kind)
                == meta["filename"], "requested_artifact_mismatch")
    metrics = _metrics(kind, raw, requested["payload"] if requested is not None else None)
    return dict(id=meta["id"], kind=kind, bytes=len(raw), sha256=sha(raw),
                compared_to_tool_input=requested is not None, checks=metrics)


def inspect_reference(store, user, reference, requested=None):
    raw, meta = reopen(store, user, reference["id"], reference)
    return inspect_bytes(raw, meta, requested)
