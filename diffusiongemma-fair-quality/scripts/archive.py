import subprocess
print(subprocess.getoutput('tar -czf /content/dg-fair.tar.gz -C /content dg-fair'))
print('archive ready')
