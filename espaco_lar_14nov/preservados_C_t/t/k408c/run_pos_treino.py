# lancador SEM JANELA do orquestrador da v408 (tarefa agendada IALD_pos_treino_v408): roda pos_treino_v408.py com cwd no pacote, stdout/stderr acrescentados ao log; CREATE_NO_WINDOW (licao de 02/11: 26 janelas assustaram o operador). Molde: C:\t\k407c\run_pos_treino.py (v407). Gerencia c1, 04/11/2026.
import subprocess, sys, os
PY = r"C:\Python314\python.exe"
PK = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v408"
SCR = os.path.join(PK, "orquestrador", "pos_treino_v408.py")
out = open(os.path.join(PK, "orquestrador", "pos_treino_stdout.log"), "ab")
env = dict(os.environ); env["PYTHONIOENCODING"] = "utf-8"; env["PYTHONUNBUFFERED"] = "1"
r = subprocess.run([PY, "-B", "-X", "utf8", SCR], stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=PK, env=env, creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP)
open(os.path.join(PK, "orquestrador", "pos_treino_rc.txt"), "w").write(str(r.returncode))
