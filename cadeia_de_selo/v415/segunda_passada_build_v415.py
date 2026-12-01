# -*- coding: utf-8 -*-
"""c1, v415: the second pass of the kernel build, as text the generator inserts into the um.py (gerar_candidato_v415.py imports this
module). Two insertions:
  FUNCS -- before the top-level function verify_tgl_kernel_formalization: the reader of the failed targets and the second pass;
  CALL  -- in verify_tgl_kernel_formalization, right after the first `lake build`.
Why: in the validation run of v415 the first `lake build` ended with one old module failed (Lean exited with code 1 after 20 s, with
no message), and the same module, from the same source, compiled alone afterwards in the run's own tree. A single pass turns such a
failure into a failed kernel for the whole run. The second pass rebuilds only what is not up to date and Lake replays the logs of the
rest, so the output read afterwards carries the messages of every module; a failure that repeats stays a failure."""

FUNCS = r'''def _v415_failed_targets(out):
    """The targets Lake lists after `Some required targets logged failures:` (empty when there is no such list)."""
    m = re.search(r"Some required targets logged failures:\n((?:- [^\n]*\n?)+)", out if isinstance(out, str) else "")
    return [ln[2:].strip() for ln in m.group(1).splitlines() if ln.startswith("- ")] if m else []


def _v415_build_second_pass(lake, first):
    """v415 -- one second pass of the same `lake build`, from the same sources on disk, only when the first pass ended with targets that
    logged failures (never after a timeout, never without the list). Lake rebuilds only what is not up to date and replays the logs of
    the rest. The first pass stays beside, with its capture; a failure that repeats stays a failure. Returns (passes, build to read)."""
    passes = [{"pass": 1, "returncode": first.get("returncode"), "timeout": bool(first.get("timeout")), "failed_targets": _v415_failed_targets(first.get("stdout")),
               "capture_sha256": first.get("capture_sha256"), "elapsed_seconds": first.get("elapsed_seconds")}]
    if first.get("returncode") == 0 or first.get("timeout") or not passes[0]["failed_targets"]:
        return passes, first
    try:
        with open(os.path.join(OUT, "tgl_kernel_build_capture_pass1%s.txt" % (_CAPTURE_STAGE or "")), "w", encoding="utf-8") as fh:
            fh.write("# stage: %s\n# cmd: %s\n# returncode: %s\n--- STDOUT ---\n%s\n--- STDERR ---\n%s\n"
                     % (_CAPTURE_STAGE or "principal", first.get("cmd"), first.get("returncode"), first.get("stdout"), first.get("stderr")))
    except OSError as e:
        print("[captura] AVISO: nao consegui gravar a captura da primeira passada do build: %r" % (e,))
    print("[kernel] a primeira passada do lake build terminou com alvos falhos (%s) -- segunda passada do mesmo build, das mesmas fontes"
          % ", ".join(passes[0]["failed_targets"][:5]))
    same = _v414_embedded_on_disk()
    second = run_process_checked([lake, "build"], FORMAL_DIR, 21600)
    passes.append({"pass": 2, "returncode": second.get("returncode"), "timeout": bool(second.get("timeout")), "failed_targets": _v415_failed_targets(second.get("stdout")),
                   "capture_sha256": second.get("capture_sha256"), "elapsed_seconds": second.get("elapsed_seconds"),
                   "sources_on_disk_are_the_embedded_ones": bool((same or {}).get("all_same") is True)})
    if not passes[1]["sources_on_disk_are_the_embedded_ones"]:
        second = dict(second, returncode=(second.get("returncode") or 1))
        passes[1]["returncode_read"] = second["returncode"]
    return passes, second


'''

ANCHOR_CALL = '    build = run_process_checked([lake, "build"], FORMAL_DIR, 21600)   # v414: do zero o kernel leva horas; o prazo so\' detecta travamento\n'
CALL = '    res["build_passes"], build = _v415_build_second_pass(lake, build)   # v415: a second pass of the same build only when the first one logged failed targets\n'


def apply(T0, span, top, anchor, edit):
    """Register the two insertions with the generator's edit machinery (positions in the LF text T0)."""
    import re as _re
    a, b = span(top("verify_tgl_kernel_formalization"))
    edit(a, a, FUNCS, "segunda_passada_funcs")
    m = anchor(r"^" + _re.escape(ANCHOR_CALL), "segunda_passada_anchor")
    edit(m.end(), m.end(), CALL, "segunda_passada_call")
