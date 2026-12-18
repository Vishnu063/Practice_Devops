from pathlib import Path
import os,shutil,tempfile,subprocess,runpy
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as t:
 os.chdir(t);Path('native').mkdir();shutil.copy(root/'native/replay','native/replay');Path('labs').symlink_to(root/'labs')
 for n in runpy.run_path('native/replay')['ids']:
    def run(*a,code=0):
        r=subprocess.run(['native/replay',*a],text=True,capture_output=True)
        if r.returncode!=code or r.stderr:raise RuntimeError((n,r.stdout,r.stderr))
    run('setup',str(n))
    files={p:p.read_bytes() for p in Path('.replay').glob('*') if p.name in ['runbook.json','report.md']}
    run('inject');run('verify',code=1)
    for p,v in files.items():p.write_bytes(v)
    run('verify');run('reset');run('cleanup');print(n,'PASS',flush=True)
