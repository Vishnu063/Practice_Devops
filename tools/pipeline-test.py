"""Exercise each public command in a disposable checkout."""
import subprocess,tempfile,shutil,sys,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as t:
 os.chdir(t);shutil.copy(root/'lab','lab');Path('tools').mkdir();shutil.copy(root/'tools/pipeline.py','tools')
 def call(*args,code=0):
    r=subprocess.run(args,capture_output=True,text=True,timeout=30)
    if r.returncode!=code or 'Traceback' in r.stderr or (code and 'FAIL' not in r.stderr):
        log=Path('.practice/console.log')
        sys.exit(str((n,args,r.stdout,r.stderr,log.read_text()[-800:] if log.exists() else '')))
 for n in range(101,131):
    folder=Path('labs')/str(n);shutil.copytree(root/folder,folder)
    def step(cmd,code=0):call(str(folder/(cmd+'.sh')),code=code)
    step('setup');step('verify');step('inject');step('verify',1);call('./lab','inspect')
    fix=(folder/'solution.md').read_text().split('```bash\n')[1].split('\n./lab verify')[0]
    call('bash','-ec',fix);step('verify');step('verify');call('./lab','history')
    step('reset');step('verify',1);step('cleanup')
    assert not Path('.practice').exists()
    print(n,'PASS',flush=True)
