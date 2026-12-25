from pathlib import Path
import time,subprocess,pathlib
time.sleep(max(0,1792124631.0-time.time()))
p=subprocess.run(["colab","stop","-s","dg-a100"],capture_output=True,text=True,timeout=90)
(Path(__file__).resolve().parent / 'watchdog_stop.txt').write_text(p.stdout+p.stderr)
