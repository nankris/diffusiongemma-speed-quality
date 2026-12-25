import subprocess
for c in ['cat /content/dg-fair/status','tail -5 /content/dg-fair/build.log','tail -15 /content/patch_probe.log','tail -3 /content/dg-fair/progress.txt','tail -5 /content/benchmark.log']:
 print(c);print(subprocess.getoutput(c))
