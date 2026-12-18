import subprocess,sys,shlex,shutil,tempfile,os
from pathlib import Path
src=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
 os.chdir(tmp)
 shutil.copy(src/'lab','lab')
 def run(*args,code=0):
    p=subprocess.run(args,capture_output=True,text=True)
    if p.returncode!=code or 'Traceback' in p.stderr or (code and args[0].endswith('verify.sh') and 'FAIL' not in p.stdout):
        sys.exit(str((n,args,p.stdout,p.stderr)))
 for i in range(1,101):
    n=f'{i:03}'
    # Copy the scenario so relative script paths resolve in the sandbox.
    if i==1:
        shutil.copytree(src/'labs','labs')
    path='labs/'+n+'/'
    def step(name,code=0):run(path+name+'.sh',code=code)
    step('setup');step('verify');step('inject');step('verify',1)
    run('./lab','inspect')
    run(*shlex.split(Path(path+'solution.md').read_text().splitlines()[5]))
    step('verify');step('reset');step('verify',1);step('cleanup')
    assert not Path('.practice').exists()
    print(n,'PASS',flush=True)
