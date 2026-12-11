# 01_pid.py — TPSIT, modulo 2.2, lezione 1
# Dal programma al processo
# Codice illustrativo per Python 3; nessuna libreria esterna richiesta.

import os
import time
print("PID:", os.getpid())
print("PPID:", os.getppid() if hasattr(os, "getppid") else "n/d")
for secondo in range(5):
    print("In esecuzione:", secondo)
    time.sleep(1)
