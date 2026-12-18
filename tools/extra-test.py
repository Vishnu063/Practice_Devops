"""Check the full lab lifecycle in a disposable copy. Never call AWS."""
import shutil,subprocess,tempfile,json
from pathlib import Path
src=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    shutil.copy(src/'lab',root)
    (root/'tools').mkdir()
    shutil.copy(src/'tools/extra.py',root/'tools')
    d=root/'.practice'
    def run(*args,code=0):
        r=subprocess.run(['./lab',*args],cwd=root,text=True,capture_output=True,timeout=15)
        if r.returncode!=code or (code and 'FAIL' not in r.stderr):
            raise RuntimeError((n,args,r.stdout,r.stderr))
    for n in range(131,151):
        p=root/'labs'/str(n)
        shutil.copytree(src/'labs'/str(n),p)
        run('setup',str(n))
        run('verify')
        run('inject')
        run('inspect')
        run('verify',code=1)
        run('reset')
        run('verify',code=1)
        if n<135:
            f=d/'job.sh'
            s=f.read_text()
            if n==134:s='set -o pipefail\n'+s
            else:s='set -eu\n'+(p/'solution.md').read_text().split('`')[1]+'\n'
            f.write_text(s)
        elif n<138:
            (d/'service.json').write_text(json.dumps(dict(bind='127.0.0.1',client='127.0.0.1',port_offset=0)))
        elif n<141:
            def git(*args):subprocess.run(['git',*args],cwd=d/'repo',check=True)
            if n==138:
                (d/'repo/app').write_text('workers=4\ntimeout=30\n')
                git('add','app')
                git('commit','-qm','Resolve both')
            elif n==139:git('revert','--no-edit','bad')
            else:git('cherry-pick','HEAD@{1}')
        elif n<=148:shutil.copy(p/'expected',d/'answer')
        else:shutil.copy(p/'example.md',d/'report.md')
        run('verify')
        run('cleanup')
        assert not d.exists()
        print(n,'PASS')
