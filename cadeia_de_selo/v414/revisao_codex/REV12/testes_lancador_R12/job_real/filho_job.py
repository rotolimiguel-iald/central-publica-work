import os, subprocess, sys, time
u = sys.stdin.readline().strip()
if u != "1":
    sys.exit(7)
n = subprocess.Popen([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "neto_job.py")], stdout=sys.stdout, stderr=subprocess.DEVNULL)
print("pronto %d" % n.pid, flush=True)
if len(sys.argv) > 1 and sys.argv[1] == "sai":
    sys.exit(0)
time.sleep(120)
