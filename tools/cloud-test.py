import subprocess,tempfile,shutil,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as t:
 os.chdir(t);Path('native').mkdir();shutil.copy(root/'native/cloud','native/cloud');Path('labs').symlink_to(root/'labs')
 def run(*args,expect=0):
    r=subprocess.run(['native/cloud',*args],capture_output=True,text=True)
    if r.returncode!=expect or 'Traceback' in r.stderr:raise RuntimeError((args,r.stderr,r.stdout))
 for n in [*range(11,37),83,88]:
    run('setup',str(n))
    d=Path('.cloud-lab')
    import json
    p=d/json.loads((d/'service').read_text());fix=p.read_text()
    run('inject');run('verify',expect=1);p.write_text(fix);run('verify');run('reset');run('cleanup');print(n,'PASS',flush=True)
