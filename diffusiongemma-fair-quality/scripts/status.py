import subprocess
print(subprocess.getoutput('nvidia-smi --query-gpu=name,memory.total --format=csv,noheader'))
print(subprocess.getoutput('cat /content/dg-fair/status; tail -8 /content/dg-fair/build.log; tail -4 /content/dg-fair/dl_dg.log; tail -4 /content/dg-fair/dl_g4.log'))
