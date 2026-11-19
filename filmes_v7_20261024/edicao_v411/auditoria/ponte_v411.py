"""Compatibilidade v411 e ensaio local. Não há modo de aplicar ao site."""
import argparse
import hashlib
import html
import re
import subprocess
import sys
import types
from pathlib import Path

import verificar_v411 as qa

NEW, AUDIT = qa.NEW, qa.AUDIT
STAGE = AUDIT / "staging_integracao"
SITE = Path("C:/IALD/Site/tgl/v3.0")
TOOL = SITE.parent / "v3.0_bancada/tools/integrar_filmes_v7.py"
PREFIX = "video/v411/"
ART = "video/editorial-v411/"
require = qa.require
read = qa.read


def save(path, data):
    require(path.resolve().is_relative_to(STAGE.resolve()) or
            path.resolve() in {NEW/"web/filmes.html", NEW/"data/hud.json", NEW/"data/film1.json", NEW/"data/film2.json"},
            f"Destino inesperado: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    qa.atomic(path, data)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def once(text, before, after):
    require(text.count(before) == 1, f"Esperada uma ocorrência: {before[:100]}")
    return text.replace(before, after, 1)


def compatibility():
    sources = qa.source_check()
    prov = read(NEW/"PROVENANCE_PUBLIC.json")
    require(prov["version"] == sources["version"] and prov["seal_timestamp"] == sources["timestamp"],
            "Versão/data da proveniência")
    log = (qa.SOURCES/"rodada_v411_stdout.txt").read_text(encoding="utf-8-sig").splitlines()
    require({"um.py", "um_absoluto_selo.json", "rodada_v411_stdout.txt", "HANDOFF_v411_CUSTODIA.md"}
            <= prov["sources"].keys(), "Fonte obrigatória ausente na proveniência pública")
    for name, pin in prov["sources"].items():
        require(Path(name).name == name and qa.measure(qa.SOURCES/name)["sha256"] == pin, f"Fonte divergente: {name}")
    anchors = qa.public_anchors()
    require(len(anchors) >= 20, "Menos de 20 âncoras exigidas pelo integrador")
    ladder = re.search(r"teoremas limpos:\s*(\d+)/(\d+)", prov["stdout_excerpt"]["1342"])
    require(ladder and ladder[1] == ladder[2], "Escada incompleta")
    hud = {"seal_version": sources["version"], "seal_timestamp": sources["timestamp"],
           "seal_pin": sources["files"]["um.py"]["sha256"], "extra": {"proof_ladder_clean": int(ladder[1])},
           "anchors_source": "rodada_v411_stdout.txt", "anchors": anchors, "anchors_all_ok": True}
    outputs = {"data/hud.json": qa.json_bytes(hud)}
    scenes = qa.assignment("scenes.js", "SCENES")
    for f, rows in scenes.items():
        old = read(qa.OLD/f"data/film{f}.json")
        target = 2*old["total_seconds"]+52
        qa.chapters(int(f), old, target, log)
        chapters = [{k: row[k] for k in ("key", "title", "start", "end")} for row in rows]
        outputs[f"data/film{f}.json"] = qa.json_bytes({"film": int(f), "source": "scenes.js", "version": "v411",
                "duration": target, "total_seconds": target, "scenes": rows, "chapters": chapters})
    # Nomes editoriais das abas existentes. Somente o título, sem números nem sinopse antiga.
    titles = re.findall(r'<button type="button" data-film="([12])"[^>]*><small>[^<]+</small>([^<]+?) · <span lang="en">',
                        (SITE/"index.html").read_text(encoding="utf8"))
    require([f for f, _ in titles] == ["1", "2"], "Títulos das abas não reconhecidos")
    options = "\n".join(f'<option value="{f}">{html.escape(html.unescape(t))}</option>' for f, t in titles)
    outputs["web/filmes.html"] = (f'<!doctype html>\n<html lang="pt-BR"><meta charset="utf-8">\n'
        '<title>A Ponte e o Um · Filmes</title>\n<meta http-equiv="refresh" content="0; url=../index.html">\n'
        '<a href="../index.html">Abrir o player dos dois filmes</a>\n'
        f'<template id="titulos-para-integracao"><select>\n{options}\n</select></template>\n</html>\n').encode()
    return outputs, hud, prov


def verify_aliases():
    outputs, hud, _ = compatibility()
    for name, data in outputs.items():
        require((NEW/name).read_bytes() == data, f"Metadado desatualizado: {name}; execute a preparação")
    return hud


def adapter():
    # Uma alteração de caminho no contrato de leitura. As demais verificações
    # de fatos(), inclusive a do RESULTADO quando fornecido, são as do original.
    raw = TOOL.read_bytes()
    require(sha(raw) == "c2010473082ed6c0a4de4dc167a6e246edcad16e5ccb88c352008cb829a2a390",
            "Integrador do site mudou. Rever o adaptador antes do ensaio.")
    code = once(raw.decode("utf-8-sig"), "pasta == 'delivery_v7'", "pasta == 'delivery_v411'")
    mod = types.ModuleType("integrador_em_staging")
    mod.__file__ = str(TOOL)
    exec(compile(code, str(TOOL), "exec"), mod.__dict__)
    mod.PREF = PREFIX
    return mod


def refs(directory, rows, manifest_data, hud, prov, resultado):
    mod = adapter()
    inputs = directory/"entrada"
    base = inputs/NEW.name
    root_pointer = inputs/qa.NAME
    save(base/qa.NAME, manifest_data)
    for name in ("data/hud.json", "data/film1.json", "data/film2.json", "web/filmes.html", "PROVENANCE_PUBLIC.json"):
        save(base/name, (NEW/name).read_bytes())
    pointer = {"schema": "tgl.delivery-pointer.v7", "source": "v411", "source_sha256": hud["seal_pin"],
               "delivery": f"{NEW.name}/{qa.NAME}", "sha256": sha(manifest_data),
               "public_files": [{**r, "path": NEW.name+"/"+r["path"]} for r in rows]}
    if directory.name == "previa":
        pointer["status"] = "PREVIA_PARCIAL"
    save(root_pointer, qa.json_bytes(pointer))
    # O integrador só precisa da vista tipada durante a leitura. A origem e o
    # arquivo público conservam todos os campos do replay.
    legacy_prov = {**prov, "seal_version": prov["version"], "selo": {"timestamp": prov["seal_timestamp"]},
                   "um_sha16": hud["seal_pin"][:16], "anchors": hud["anchors"], "anchors_all_ok": True,
                   "sources": {k: {"sha256": d} for k, d in prov["sources"].items()}}
    original_read = mod.lejson
    mod.lejson = lambda p: legacy_prov if Path(p) == base/"PROVENANCE_PUBLIC.json" else original_read(p)
    mod.VIDEO_UM, mod.SITE = str(inputs), str(SITE)
    mod.ORDEM022 = str(directory/("com_recibo" if resultado else "sem_recibo"))
    Path(mod.ORDEM022).mkdir(parents=True, exist_ok=True)
    if resultado:
        evidence = read(resultado)
        require(evidence["delivery"]["sha256"] == sha(root_pointer.read_bytes()), "RESULTADO não identifica este ponteiro")
        save(Path(mod.ORDEM022)/"ADENDO_I/RESULTADO.json", resultado.read_bytes())
    facts = mod.fatos()
    require(facts["selo_igual"] and facts["estado_igual"] and facts["nk"] == facts["ladder_hud"],
            "Cartão do site, selo e HUD divergem")
    facts["raiz"] = str(NEW)
    for film in (1, 2):
        cues = (NEW/f"subs/filme{film}/sync-en/en.vtt").read_text(encoding="utf8")
        numbers = re.findall(r"([\d][\d,\.]*)\s+(?:verified\s+)?named declarations", cues)
        require({int(re.sub(r"\D", "", n)) for n in numbers} == {facts["nk"]}, f"Escada narrada do filme {film}")
    return mod, facts, root_pointer


def frame(path, time, filters=None):
    args = [qa.FFMPEG, "-nostdin", "-v", "error", "-ss", str(time), "-i", path, "-frames:v", "1"]
    if filters:
        args.extend(["-vf", filters])
    cmd = [*args, "-q:v", "3", "-threads", "1", "-f", "image2pipe", "-vcodec", "mjpeg", "-"]
    r = subprocess.run(cmd, capture_output=True, check=True)
    require(r.stdout.startswith(b"\xff\xd8") and r.stdout.endswith(b"\xff\xd9"), f"JPEG incompleto em {time}s")
    return r.stdout


def stage_home(directory, mod, facts):
    dest = directory/"site"
    original = (SITE/"index.html").read_text(encoding="utf8")
    section = re.search(r'<section id="video-um" class="chapter">.*?</section>', original, re.S)
    require(section is not None, "Seção de filmes ausente")
    # A v411 disponibiliza conferência Python local. O texto legado promete Pyodide.
    mod.bloco_desc = lambda f: (
        f'<p class="s-desc">Film 1 · {f["dur1"]:g} s · {f["etapas1"]} chapters. '
        f'Film 2 · {f["dur2"]:g} s · {f["cap2"]} chapters. English and Brazilian Portuguese narration. '
        f'Os dois filmes acompanham a rodada {f["versao"]} de um.py (SHA-256 {f["sha16"]}…). '
        f'{f["anc_ok"]} excertos conferidos com o log. Legendas em português, inglês, francês e chinês. '
        'A conferência offline das fontes acompanha o pacote em replay/verify_offline.py.</p>\n')
    updated = mod.nova_secao(section[0], facts, retirar_nota=True)
    updated = once(updated, "films page: study and replay · página dos filmes", "Film player · Player dos filmes")
    updated = once(updated, 'srclang="en" label="Chapters"', 'srclang="pt-BR" label="Capítulos"')
    updated = updated.replace('preload="metadata"', 'preload="none"')
    for f in (1, 2):
        attr = f'data-webm="{PREFIX}render/filme{f}_1080p.webm"'
        updated = once(updated, attr, attr + f' data-webm-pt="{PREFIX}render/filme{f}_1080p_pt-BR.webm"')
    page = once(original, section[0], updated)
    hero = re.search(r'<video id="heroLoop"[^>]*>.*?</video>', page, re.S)
    require(hero, "Hero do site ausente")
    page = once(page, hero[0], f'<video id="heroLoop" muted="" loop="" playsinline="" preload="metadata" '
                f'poster="{PREFIX}render/filme1_poster.jpg"><source media="(max-width: 680px)" '
                f'src="{PREFIX}render/filme1_loop_titulo_640x360.webm" type="video/webm"><source '
                f'src="{PREFIX}render/filme1_loop_titulo_960x540.webm" type="video/webm"></video>')
    source = NEW/"render/filme1_1080p.mp4"
    before = qa.measure(source)
    scenes = {r["key"]: r for r in read(NEW/"data/film1.json")["chapters"]}
    images = {}
    for key in mod.STILLS.values():
        old = f"video/v7/render/stills/filme1_{key}_2560_dark.jpg"
        if old not in page:
            continue
        row = scenes[key]
        time = (row["start"]+row["end"])/2
        rel = ART+key+".jpg"
        save(dest/rel, frame(source, time))
        images[rel] = {**qa.measure(dest/rel), "film_time_s": time}
        page = page.replace(old, rel)
    og = ART+"og_1200x630.jpg"
    save(dest/og, frame(source, 8, "scale=1200:630:force_original_aspect_ratio=increase,crop=1200:630"))
    require(mod.jpeg_size(str(dest/og)) == (1200, 630), "Tamanho OG")
    images[og] = {**qa.measure(dest/og), "film_time_s": 8}
    require(qa.measure(source) == before, "Filme 1 mudou durante extração das imagens da home")
    page = once(page, "video/v7/render/og_1200x630.jpg", og)
    require("video/v7/" not in page, "Restou referência de mídia V7 na home")
    for reg in mod.REGIOES_PROTEGIDAS:
        rx = rf"<!-- CLAUDE:INICIO {reg}.*?<!-- CLAUDE:FIM {reg} -->"
        old_blocks = re.findall(rx, original, re.S)
        require(len(old_blocks) == 1 and re.findall(rx, page, re.S) == old_blocks, f"Região protegida {reg}")
    ui_path = SITE/"ui.js"
    ui = once(ui_path.read_text(encoding="utf8"), "[[b.dataset.mp4Pt,'video/mp4']]",
              "[[b.dataset.webmPt,'video/webm'],[b.dataset.mp4Pt,'video/mp4']]")
    ui = once(ui, "c.kind='chapters';c.srclang='en';c.label='Chapters'",
              "c.kind='chapters';c.srclang='pt-BR';c.label='Capítulos'")
    save(dest/"ui.js", ui.encode())
    save(dest/"index.html", page.encode())
    needed = set(re.findall(r'["\']video/v411/([^"\']+)["\']', page))
    needed.update(f"subs/filme{i}/sync-{voice}/{lang}.vtt" for i in (1,2) for voice in qa.VOICES for lang in qa.LANGS)
    needed.update(f"subs/filme{i}/chapters.vtt" for i in (1,2))
    missing = sorted(k for k in needed if not k.endswith("/") and k != qa.NAME and k not in facts["conjunto"])
    return {"site_before": {p: qa.measure(SITE/p) for p in ("index.html", "ui.js", "estado.json")},
            "site_candidate": {p: qa.measure(dest/p) for p in ("index.html","ui.js")},
            "editorial_source": {"path": "render/filme1_1080p.mp4", **before}, "editorial_images": images,
            "missing_referenced_files": missing}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--final", action="store_true", help="prepara metadados, executa QA final, replay e staging por hash")
    mode.add_argument("--resultado", type=Path, help="confere um RESULTADO já produzido pela gerência contra o pacote final")
    args = parser.parse_args()
    require(__debug__, "Execute Python sem -O. O integrador usa assert.")
    final = bool(args.final or args.resultado)
    directory = STAGE/("final" if final else "previa")
    directory.mkdir(parents=True, exist_ok=True)
    receipt = directory/"CONFERENCIA.json"
    save(receipt, qa.json_bytes({"status": "EM_EXECUCAO", "final": final}))
    try:
        marker = qa.remux_receipt() if final else None
        site_before = {p: qa.measure(SITE/p) for p in ("index.html", "ui.js", "estado.json")}
        outputs, hud, prov = compatibility()
        if not args.resultado:
            for name, data in outputs.items():
                save(NEW/name, data)
        verify_aliases()
        if args.final:
            subprocess.run([sys.executable, "-B", "-X", "utf8", AUDIT/"verificar_v411.py"], check=True)
        snapshot, excluded = qa.inventory()
        require(not excluded, f"Entradas externas ao contrato do replay: {excluded}")
        rows = [{"path": k, **qa.measure(NEW/k)} for k in snapshot]
        if final:
            manifest_data = (NEW/qa.NAME).read_bytes()
            audit = read(AUDIT/"QA_V411.json")
            require(audit["status"] == "APROVADO" and audit["manifest"] == qa.measure(NEW/qa.NAME), "QA final não corresponde")
            require(audit["remux_formula_r2"] == marker, "QA de outro remux")
            manifest = read(NEW/qa.NAME)
            require(manifest["public_files"] == rows, "Inventário final divergente")
            subprocess.run([sys.executable, "-B", "-X", "utf8", NEW/"replay/verify_offline.py", "--nos", qa.SOURCES], check=True)
        else:
            manifest_data = qa.json_bytes({"schema": "tgl.public-delivery.v7", "status": "PREVIA_PARCIAL",
                 "version": "v411", "source": "v411", "source_sha256": hud["seal_pin"], "anchors_all_ok": True,
                 "source_seal_timestamp": hud["seal_timestamp"], "public_files": rows})
        mod, facts, pointer = refs(directory, rows, manifest_data, hud, prov, args.resultado)
        page = stage_home(directory, mod, facts)
        require(site_before == page["site_before"], "Base do site mudou durante o ensaio")
        if final:
            require(not page["missing_referenced_files"], "Home aponta para arquivos ausentes")
            require(qa.remux_receipt() == marker and qa.measure(NEW/qa.NAME)["sha256"] == sha(manifest_data),
                    "Remux ou manifesto mudou durante o ensaio")
        require(qa.inventory()[0] == snapshot, "Pacote mudou durante o ensaio. Reexecute a ponte.")
        # Fontes/destinos relativos ao operador. A ponte só materializa o plano em staging.
        copies = [{"origem": str(NEW/r["path"]), "destino": PREFIX+r["path"],
                   "bytes": r["bytes"], "sha256": r["sha256"]} for r in rows]
        copies.append({"origem": str(NEW/qa.NAME if final else directory/"entrada"/NEW.name/qa.NAME),
                       "destino": PREFIX+qa.NAME, "bytes": len(manifest_data), "sha256": sha(manifest_data)})
        for name in sorted(page["site_candidate"].keys() | page["editorial_images"].keys()):
            path = directory/"site"/name
            copies.append({"origem": str(path), "destino": name, **qa.measure(path)})
        plan = directory/"PLANO_INTEGRACAO.json"
        save(plan, qa.json_bytes({"fase": "final" if final else "previa_sem_aceite", "base_do_site": site_before,
                                  "destinos_relativos_ao_site": copies, "ponteiro_somente_custodia": str(pointer)}))
        result = {"status": "FINAL_CONFERIDO" if final else "PREVIA_CONFERIDA", "publicado": False,
                  "remux_formula_r2": marker, "plano_integracao": qa.measure(plan),
                  "resultado_gerencia_sha256": qa.measure(args.resultado)["sha256"] if args.resultado else None,
                  "manifesto_standalone_sha256" if final else "manifesto_parcial_sha256": sha(manifest_data),
                  "ponteiro_staging_sha256": qa.measure(pointer)["sha256"], "arquivos": len(rows),
                  "source_sha256": hud["seal_pin"],
                  "bytes": sum(r["bytes"] for r in rows), "anchors": facts["anc_ok"], "escada": facts["ladder_hud"],
                  "integrador_sha256": qa.measure(TOOL)["sha256"], "ponte_sha256": qa.measure(Path(__file__))["sha256"], **page}
        save(receipt, qa.json_bytes(result))
        print(result["status"], receipt, "· pendências da home:", page["missing_referenced_files"])
    except Exception as exc:
        save(receipt, qa.json_bytes({"status": "INCOMPLETO", "motivo": str(exc), "final": final}))
        raise


if __name__ == "__main__":
    main()

