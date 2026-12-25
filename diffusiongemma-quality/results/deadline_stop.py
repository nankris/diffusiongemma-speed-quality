from pathlib import Path
import time,subprocess
time.sleep(max(0,1792120956.5721023-time.time()))
p=subprocess.run(["colab","stop","-s","dg-paired-quality"],capture_output=True,text=True)
(Path(__file__).resolve().parent / 'watchdog_stop.txt').write_text(p.stdout+p.stderr)
