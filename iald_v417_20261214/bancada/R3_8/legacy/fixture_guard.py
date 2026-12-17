"""Fail closed on external I/O in the legacy fixtures. This is a test guard, not an OS sandbox."""
import os
import runpy
import sys


def install():
    if getattr(sys, "_legacy_guard", False):
        return
    norm = lambda p: os.path.normcase(os.path.abspath(os.fsdecode(p)))
    root = norm(os.environ["LEGACY_ROOT"])
    if norm(os.getcwd()) != root and not norm(os.getcwd()).startswith(root + os.sep):
        raise RuntimeError("Invalid fixture cwd")
    local = root + os.sep
    python = norm(sys.executable)
    shell = norm(os.environ["LEGACY_SH"])
    forbidden = (norm("C:/IALD") + os.sep, norm("C:/t") + os.sep)
    changes = {"os.mkdir", "os.rmdir", "os.remove", "os.chmod", "os.utime", "os.chdir",
               "os.rename", "os.link", "shutil.copyfile", "shutil.rmtree"}
    def deny(event):
        with open(os.path.join(root, "IO_BLOCKED"), "a", encoding="utf8") as f:
            f.write(event + "\n")
        raise PermissionError("Outside legacy test boundary: " + event)

    def check(p, write=False):
        if isinstance(p, int) or p is None:
            return
        p = norm(p)
        if p == root or p.startswith(local) or p == norm(os.devnull):
            return
        if write or p.startswith(forbidden) or p.startswith("\\\\"):
            deny("path " + p)

    def audit(event, args):
        if event == "open":
            check(args[0], args[2] & (os.O_CREAT | os.O_TRUNC | os.O_WRONLY | os.O_RDWR | os.O_APPEND))
        elif event in changes:
            check(args[0], True)
            if event in ("os.rename", "os.link", "shutil.copyfile"):
                check(args[1], True)
        elif event in ("os.listdir", "os.scandir"):
            check(args[0])
        elif event.startswith("socket.") or event in ("os.system", "os.kill", "os.symlink",
                                                        "os.startfile", "os.exec", "urllib.Request"):
            deny(event)
        elif event == "subprocess.Popen":
            exe, cmd, cwd, _ = args
            if cwd:
                check(cwd, True)
            line = str(cmd).lower()
            if not exe:
                exe = line.split('"')[1] if line.startswith('"') else line.split(" ", 1)[0]
            if (norm(exe) not in (python, shell) or root not in line.replace("/", os.sep)
                    or "--check" in line or "/api/" in line or " -c " in line):
                deny("subprocess " + str(exe))
    # Both historical modules initialize HOSTS_LOCAIS at import time.
    import socket
    socket.gethostname = lambda: "legacy-fixture.invalid"
    socket.getfqdn = lambda name="": name or socket.gethostname()
    sys.addaudithook(audit)
    sys._legacy_guard = True


if __name__ == "__main__":
    from pathlib import Path
    root = Path(os.environ["LEGACY_ROOT"]).resolve(strict=True)
    suite = Path(sys.argv[1]).resolve(strict=True)
    folder = Path(sys.argv[2]).resolve()
    if not (sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize
            and root == Path(__file__).resolve().parent and root.parent.name == "legacy"
            and suite.is_relative_to(root) and folder.parent == root and not folder.exists()):
        raise SystemExit("Invalid legacy worker")
    install()
    sys._legacy_fixture = True
    sys.argv = [str(suite), str(folder)]
    runpy.run_path(str(suite), run_name="__main__")
