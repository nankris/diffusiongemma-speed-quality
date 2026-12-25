import tarfile,pathlib
r=pathlib.Path('/content/dg-fair')
with tarfile.open('/content/fair-quality-results.tar.gz','w:gz') as t:
 for p in r.iterdir():t.add(p,arcname=p.name)
print('Archive bytes',pathlib.Path('/content/fair-quality-results.tar.gz').stat().st_size)
