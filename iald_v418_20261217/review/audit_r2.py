"""Audit PUB011 independently of the package decision. Only reads local files and Git."""
import ast
import copy
import hashlib
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import quote

import audit_package_final as package
from audit_public import APP, REVIEW, REFERENCE, RAW, PUBLICATION, WORK, blob, check, digest, evidence, hash_file, inside, read, unique

R2 = WORK / "r2"
CHAT = APP / "iald_r2_chat.py"
MOTORS = APP / "iald_motores.py"
PINS = APP / "iald_r2_pins.json"


def public_roles(public):
    commit = public["commit"]
    documents = public["public_catalog_entries"]
    selected = {}
    selectors = {
        "anchor": ("um_forma_canonica_integral", lambda t: t.startswith("## A cadeia canônica (do Um à massa)")),
        "panel": ("readme_publico_integral", lambda t: public["gate"] in t and "four degrees unchanged, beside (row 10)" in t),
        "qualifiers": ("estado_atual_publico_integral", lambda t: t.startswith("## ") and "ressalvas_secao8" in t[:900])}
    for role, (docid, match) in selectors.items():
        doc = documents[docid]
        raw = blob(commit, doc["path"])
        check(digest(raw) == doc["sha256"], docid)
        text = raw.decode()
        bounds = {0, len(text), *(m.start() for m in re.finditer(r"(?m)^(?:#{1,2} |\\(?:section|chapter)\*?\{)", text))}
        starts = sorted(bounds)
        matches = []
        for i, (a, b) in enumerate(zip(starts, starts[1:])):
            body = text[a:b]
            if match(body):
                matches.append({"id": f"{docid}_section_{i}", "document_id": docid, "document_sha256": doc["sha256"],
                                "sha256": digest(body.encode()), "url": RAW + commit + "/" + quote(doc["path"], safe="/"),
                                "text": body, "whole_unit": True, "line_start": text.count("\n", 0, a)+1,
                                "line_end": text.count("\n", 0, b)+1})
        selected[role], = matches
    fields = json.loads(blob(commit, public["sources"]["result"]["path"]))["core"]["h0dn_bg1_v411"]
    check(all(s in selected["qualifiers"]["text"] for s in fields["ressalvas_secao8"] + fields["o_que_o_teste_nao_decide"]),
          "Ressalvas do painel")
    check(all(re.search(p, selected["panel"]["text"]) for p in (r"6[.,]11", r"4[.,]38")), "Par H0DN")
    readme = selected["panel"]["text"]
    primordial = digest(blob(commit, "PRIMORDIAL.json"))
    check("fonte PRIMORDIAL.json sha16 " + primordial[:16] in readme.splitlines()[2] and
          public["sources"]["program"]["sha256"] in readme, "Pino HTML PRIMORDIAL e programa")
    return selected


def consent(code, previous_code):
    import types
    def load(raw):
        mod = types.ModuleType("reviewed_access")
        mod.__file__ = str(MOTORS)
        exec(compile(raw, str(MOTORS), "exec"), mod.__dict__)
        return mod
    old, new = load(previous_code), load(code)
    motor = new.R2
    oldfield, newfield = (m.CAMPO_CONSENTIMENTO[motor] for m in (old, new))
    check(oldfield.endswith("_v417") and newfield.endswith("_v418") and "v418" in new.texto_do_consentimento(motor),
          "Chave e aviso de consentimento")
    prior = old.registro_de_consentimento("fixture", motor)
    current = new.registro_de_consentimento("fixture", motor)
    check(not new.consentiu({oldfield: prior}, motor) and not new.consentiu({}, motor) and
          new.consentiu({newfield: current}, motor) and
          not new.consentiu({newfield: {**current, "provedor": "openai"}}, motor) and
          not new.consentiu({newfield: {**current, "versao": 0}}, motor), "Consentimento R2 por versão")
    return {"old_field": oldfield, "new_field": newfield, "notice_version": current["versao"]}


def guard_controls(rows, identity, snapshot=None):
    tree = ast.parse(CHAT.read_bytes())
    funcs = [n for n in tree.body if isinstance(n, (ast.ClassDef, ast.FunctionDef))
             and n.name in ("Refusal", "science_context", "digest")]
    h0, = [n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "H0" for t in n.targets)]
    lookup = {r["id"]: {**r, "identity": identity} for r in rows.values()}
    ns = {"SCIENCE": identity, "R2_RELEASE": "v418", "ANCHOR": rows["anchor"]["id"], "PANEL": rows["panel"]["id"],
          "QUALIFIERS": rows["qualifiers"]["id"], "UNIT_HASHES": {k: r["sha256"] for k, r in lookup.items()},
          "hashlib": hashlib, "re": re, "json": json}
    exec(compile(ast.Module(body=[h0, *funcs], type_ignores=[]), str(CHAT), "exec"), ns)
    def exercise(active, payload):
        snap = SimpleNamespace(check=lambda: active, search=lambda *a, **kw: {"results":[]},
                               fetch=lambda k, **kw: payload[k])
        return ns["science_context"](snap, [{"role": "user", "content": "H0DN"}], "")[1]
    if snapshot is not None:
        prompt, meta = ns["science_context"](snapshot, [{"role": "user", "content": "H0DN"}], "", reference_only=True)
        full = {r["id"]: r["sha256"] for r in meta["references"] if r.get("coverage") != "REFERENCE_ONLY"}
        check(full == ns["UNIT_HASHES"] and meta["identity"] == identity and
              all(r["text"] in prompt for r in rows.values()), "Contexto R2 no leitor real")
    ok = exercise(identity, lookup)
    check({r["id"] for r in ok["references"]} == set(lookup) and ok["identity"] == identity, "Leitura das três unidades")
    negatives = {"other_release": ({**identity, "release": "v417"}, lookup),
                 "other_manifest": ({**identity, "manifest_sha256": "0"*64}, lookup)}
    for key, r in rows.items():
        # Internally consistent foreign bytes must still fail the independently pinned unit hash.
        mixed = r["text"] + "fixture"
        bad = {**lookup[r["id"]], "text": mixed, "sha256": digest(mixed.encode())}
        negatives[key] = (identity, {**lookup, r["id"]: bad})
    for name, (active, payload) in negatives.items():
        try:
            exercise(active, payload)
        except ns["Refusal"] as error:
            check(error.status == 503, name)
        else:
            raise ValueError("Mistura admitida: " + name)
    return {"source": evidence(CHAT), "positive_references": len(ok["references"]), "refused_503": list(negatives)}


def audit():
    public = read(REVIEW / "PUBLIC_REVIEW_R1.json")
    check(evidence(PUBLICATION) == public["publication"], "A publicação mudou")
    check(public["previous"]["catalog"] == evidence(APP/"iald_nucleo_fixo.json"), "Base histórica")
    rows = public_roles(public)
    roles = {k: {"id": v["id"], "sha256": v["sha256"]} for k, v in rows.items()}
    before = MOTORS.read_bytes()
    literal = b"R2_RELEASE = 'v417'"
    check(before.count(literal) == 1, "Baseline R2")
    after = before.replace(literal, b"R2_RELEASE = 'v418'")
    planfile, deliveryfile = R2 / "PLAN.json", R2 / "DELIVERY.json"
    stages = {"plan": planfile.is_file(), "delivery": deliveryfile.is_file()}
    check(all(stages.values()), "Falta plano ou entrega R2")
    receipt = {"preparation_files": [evidence(R2/"prepare.py"), evidence(R2/"install.py")], "roles": roles}
    delivery = read(deliveryfile)
    p = read(planfile)
    c = Path(p["candidate"]).resolve(strict=True)
    check(c == package.CANDIDATES.resolve()/"418" and (c/"SESSION_REFERENCE.json").read_bytes() == REFERENCE.read_bytes(),
          "Origem do plano R2")
    manifest = inside(c, "package/release.json")
    check(manifest == Path(p["manifest"]) and p["roles"] == roles, "Manifesto e unidades")
    release = read(manifest)
    identity = {**release["identity"], "manifest_sha256": hash_file(manifest)}
    check(identity == p["identity"] and identity["release"] == "v418" and identity["commit"] == public["commit"]
          and identity["source_sha256"] == public["sources"]["program"]["sha256"] and
          identity["cluster_sha256"] == public["sources"]["result"]["sha256"], "Identidade R2")
    inputs = {str(f) for f in (R2/"prepare.py", R2/"install.py", REFERENCE, manifest, CHAT, PUBLICATION)}
    updater = APP/"canonical_releases/v410_608b7108977e/continuous_update"
    maintenance = {str(updater/name) for name in ("maintenance.py","continuous_update_adapter.py","config.json")}
    for name, expected in (("artifacts", inputs), ("maintenance", maintenance)):
        pinned = unique(delivery[name], "path")
        check(set(pinned) == expected and all(hash_file(f) == r["sha256"] for f, r in pinned.items()), name)
    check(delivery["plan_sha256"] == hash_file(planfile), "Pino do plano")
    files = unique(p["files"], "path")
    check(set(files) == {str(MOTORS), str(PINS)}, "Dois destinos")
    for target in (MOTORS, PINS):
        record = files[str(target)]
        f = inside(R2/"files", target.name)
        check(f == Path(record["source"]) and target.resolve(strict=True) == target and f == R2/"files"/target.name and
              record["after"] == hash_file(f) and record["before"] == hash_file(target), target.name)
    check((R2/"files"/MOTORS.name).read_bytes() == after, "Diferença deve ser apenas o literal de release")
    oldpins = read(PINS)
    check(oldpins["science_identity"] == public["previous"]["identity"] and
          read(R2/"files"/PINS.name) == {**oldpins, "science_units": roles, "science_identity": identity}, "Pinos R2")
    from iald_science_snapshot import ScienceSnapshot
    snap = ScienceSnapshot.capture(manifest)
    units = unique(snap._units, "id")
    for role, row in rows.items():
        unit = units[row["id"]]
        actual = snap.fetch(row["id"], max_chars=50000)
        # Unit metadata addresses the document. fetch() addresses lines within this unit.
        check(all(unit[k] == row[k] for k in ("document_id", "line_start", "line_end")), role)
        check(all(actual[k] == row[k] for k in ("id", "text", "whole_unit", "sha256", "document_sha256", "url"))
              and actual["identity"] == identity and actual["offset"] == 0 and actual["next_offset"] is None
              and actual["total_chars"] == len(row["text"]) and actual["line_start"] == 1 and
              actual["line_end"] == row["line_end"] - row["line_start"] + 1, role)
        receipt.setdefault("addresses", {})[role] = {"document_lines": [unit["line_start"], unit["line_end"]],
                                                     "unit_lines": [actual["line_start"], actual["line_end"]]}
    limits = rows["qualifiers"]
    links = units[roles["panel"]["id"]]["related_sources"]
    check(any(link["unit_id"] == limits["id"] and link["sha256"] == limits["sha256"] and
              link["document_sha256"] == limits["document_sha256"] for link in links), "Relação painel/ressalvas")
    receipt.update(plan_sha256=hash_file(planfile), delivery_sha256=hash_file(deliveryfile))
    receipt.update(consent=consent(after, before), guard=guard_controls(rows, identity, snap),
                   status="CHECKED_REQUIRES_REVIEWER_DECISION", identity=identity,
                   observed=stages)
    receipt["primordial_sha256"] = digest(blob(public["commit"], "PRIMORDIAL.json"))
    receipt["comment"] = rows["panel"]["text"].splitlines()[2]
    check(read(c/"R2_ROLES.json")==roles and snap.check()==identity and
          all(hash_file(path)==record["before"] and hash_file(record["source"])==record["after"]
              for path,record in files.items()) and hash_file(planfile)==delivery["plan_sha256"] and
          read(deliveryfile)==delivery, "Reconfirmação dos pinos")
    return receipt


if __name__ == "__main__":
    check(sys.dont_write_bytecode, "Execute com python -B")
    package.local_execution()
    sys.path.insert(0, str(APP))
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
