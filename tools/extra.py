"""Supplementary labs. All mutations stay inside the disposable workspace."""
from pathlib import Path
import os, subprocess, sys, socket, json, tempfile, shutil
D=Path('.practice').resolve()
def write(name,data):
    (D/name).write_text(data+'\n')
def git(*args):
    env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL='/dev/null',HOME=str(D))
    return subprocess.check_output(['git','-c','user.name=Lab','-c','user.email=lab@example.invalid',*args],cwd=D/'repo',env=env,text=True).strip()
def commit(msg):
    git('add','.')
    git('commit','-qm',msg)
def initialize(n,broken):
    if n==131:
        write('job.sh','set -eu\n'+('cat invoices' if broken else 'cat "$(dirname "$0")/invoices"'))
        write('invoices','paid')
    elif n==132:
        write('job.sh','set -eu\n'+('report' if broken else '/bin/bash "$(dirname "$0")/report"'))
        write('report','echo shipped')
        (D/'report').chmod(0o700)
    elif n==133:
        write('job.sh','set -eu\n'+('cat $1' if broken else 'cat "$1"'))
        write('daily report','ready')
    elif n==134:
        write('job.sh','set -eu\n'+('' if broken else 'set -o pipefail\n')+'cat "$1" | sort')
        write('orders','b\na')
    elif n<=137:
        configs={135:['127.0.0.2','127.0.0.1'],136:['127.0.0.1','127.0.0.1'],137:['127.0.0.1','127.0.0.2']}
        bind,dest=configs[n] if broken else ['127.0.0.1']*2
        write('service.json',json.dumps(dict(bind=bind,client=dest,port_offset=int(broken and n==136)),indent=2))
    elif n<=140:
        (D/'repo').mkdir()
        git('init','-q','-b','main')
        git("config","user.name","Practice Lab")
        git("config","user.email","lab@example.invalid")
        write('repo/app','workers=2\ntimeout=10')
        commit('Baseline')
        if n==138:
            git('switch','-qc','capacity')
            write('repo/app','workers=4\ntimeout=10')
            commit('Increase workers')
            git('switch','-q','main')
            write('repo/app','workers=2\ntimeout=30')
            commit('Allow longer requests')
            try: git('merge','--no-edit','capacity')
            except subprocess.CalledProcessError:
                if not git('ls-files','-u'):raise
            if not broken:
                write('repo/app','workers=4\ntimeout=30')
                commit('Resolve both')
        elif n==139:
            write('repo/app','workers=0\ntimeout=10')
            commit('Bad capacity change')
            git('tag','bad')
            write('repo/health','enabled')
            commit('Keep health check')
            git('tag','released')
            if not broken:git('revert','--no-edit','bad')
        else:
            git('switch','-qc','hotfix')
            write('repo/app','workers=2\ntimeout=30')
            commit('Repair timeout')
            git('switch','-q','main')
            git('branch','-D','hotfix')
            if not broken:git('cherry-pick','HEAD@{1}')
    elif n>=149:
        write('report.md',('Impact:\nOwner:\nAction:\nNext update:' if n==149 else 'Impact:\nEvidence:\nCause:\nRecovery:\nPrevention:') if broken else (Path('labs')/str(n)/'example.md').read_text())
    else:
        write('answer','pending' if broken else (Path('labs')/str(n)/'expected').read_text().strip())

def check(n):
    if n<=134:
        with tempfile.TemporaryDirectory() as tmp:
            def run(file):
                return subprocess.run(['/bin/bash',str(D/'job.sh'),str(D/file)],cwd=tmp,env={'PATH':'/usr/bin:/bin','HOME':tmp},capture_output=True,text=True,timeout=5)
            p=run({131:'invoices',132:'report',133:'daily report',134:'orders'}[n])
            print('exit',p.returncode,p.stdout,p.stderr)
            return p.returncode==0 and p.stdout.strip()==['paid','shipped','ready','a\nb'][n-131] and (n!=134 or run('missing').returncode!=0)
    if n<=137:
        c=json.loads((D/'service.json').read_text())
        if not all(c[k] in ('127.0.0.1','127.0.0.2') for k in ['bind','client']):return False
        if c['port_offset'] not in (0,1):return False
        with socket.socket() as s:
            s.bind((c['bind'],0))
            port=s.getsockname()[1]
            s.listen()
            target=(c['client'],port+c['port_offset'])
            print('Listener',s.getsockname(),'client destination',target)
            if shutil.which('ss'): subprocess.run(['ss','-lnt','sport','=',str(port)])
            with socket.socket() as client:
                client.settimeout(2)
                rc=client.connect_ex(target)
                print('TCP connect:',os.strerror(rc))
                return rc==0 and target==('127.0.0.1',port) and c['bind']=='127.0.0.1'
    if n<=140:
        print(git('status','--short','--branch'))
        if git('status','--porcelain') or git('branch','--show-current')!='main':return False
        if n==138 and (len(git('rev-list','--parents','-1','HEAD').split())!=3 or git('merge-base','HEAD','capacity')!=git('rev-parse','capacity')):return False
        if n==139 and (git('merge-base','HEAD','released')!=git('rev-parse','released') or git('show','HEAD:health')!='enabled'):return False
        return git('show','HEAD:app')=='workers=%s\ntimeout=%s'%(4 if n==138 else 2,10 if n==139 else 30)
    p=Path('labs')/str(n)
    if n<149:
        return (D/'answer').read_text().strip().lower()==(p/'expected').read_text().strip().lower()
    print('Structural check only. Review factual accuracy against the ticket.')
    lines=(D/'report.md').read_text().splitlines()
    return all(any(x.startswith(key+':') and len(x.split(':',1)[1].split())>=3 for x in lines) for key in (['Impact','Owner','Action','Next update'] if n==149 else ['Impact','Evidence','Cause','Recovery','Prevention']))

def main(cmd,n):
    p=Path('labs')/str(n)
    if cmd in ('start','setup','inject'):
        if cmd=='inject':
            if not (D/'baseline').exists():sys.exit('Use setup before inject')
            shutil.rmtree(D)
        D.mkdir()
        write('INC',str(n))
        initialize(n,cmd!='setup')
        if cmd=='setup':write('baseline','healthy')
        print((p/'ticket.md').read_text())
        return
    if not D.exists():sys.exit('Use ./lab start N')
    if cmd=='inspect':
        print((p/'ticket.md').read_text())
        if n<=134: print((D/'job.sh').read_text())
        elif n<=137: print((D/'service.json').read_text())
        elif n<=140:print(git('log','--all','--oneline','--graph'),git('status'))
        else: print((D/('answer' if n<149 else 'report.md')).read_text())
        return
    if cmd!='verify':sys.exit('Use inspect, verify, reset or cleanup')
    try:ok=check(n)
    except (AssertionError,ValueError,KeyError,TypeError,OSError,subprocess.SubprocessError) as e:
        print(e);ok=False
    if not ok:sys.exit('FAIL — review the ticket and evidence')
    print('PASS — explain the evidence and prevention in 60–90 seconds.')
