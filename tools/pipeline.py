"""Local CI incident driver. Called by ./lab under its exclusive file lock."""
import os,sys,shutil,subprocess,json,hashlib,sqlite3,tarfile,time,tempfile,threading,fcntl,contextlib
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from fnmatch import fnmatchcase
from concurrent.futures import ThreadPoolExecutor
D=Path('.practice').absolute()
def put(name,text):
 p=D/name
 p.parent.mkdir(exist_ok=True,parents=True)
 p.write_text(str(text)+'\n')
def get(name):return (D/name).read_text().strip()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def log(message):
 with (D/'console.log').open('a') as f:print(message,file=f)
def run(*a,ok=(0,),cwd='repo'):
 r=subprocess.run(a,cwd=D/cwd,env={'PATH':os.environ['PATH'],'HOME':str(D),'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':'/dev/null','LC_ALL':'C'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=10)
 if r.returncode not in ok:raise RuntimeError(r.stdout[-500:])
 return r.stdout.strip()
def git(*a,**kw):return run('git',*a,**kw)
def commit(message):
 git('add','-A');git('commit','-qm',message)
def unit(test):
 try:run(sys.executable,'-B',test);return True
 except RuntimeError as exc:log(str(exc));return False
def setup(n):
 (D/'repo').mkdir()
 git('init','-q','-b','main')
 git('config','user.name','Practice Operator');git('config','user.email','operator@example.invalid')
 put('repo/build.txt','catalog 81')
 put('repo/invoice.py','def total(qty, price):\n    return qty * price')
 put('repo/test_invoice.py','from invoice import total\nassert total(2, 15)==30\nassert total(0, 9)==0')
 put('repo/rules','tax=12 shipping=paid' if n==119 else 'tax=18 shipping=free')
 put('repo/discount','10')
 put('repo/parse.py','def parse(value):\n    try: return int(value)\n    except ValueError: return None')
 put('repo/test_parse.py','from parse import parse\nassert parse("42")==42\nassert parse("bad") is None')
 commit('Build 81')
 put('previous',git('rev-parse','HEAD'))
 put('repo/build.txt','catalog 82')
 commit('Release 82')
 put('approved',git('rev-parse','HEAD'))
 if n==102:put('dependencies.lock','catalog-lib==1.3');put('cache.key','deps-{digest}')
 if n==103:put('agents','primary offline\nstandby online');put('journal','migration committed txn=82');put('resume','standby promote')
 if n==104:put('workers.json',json.dumps({'a':['linux','signed'],'b':['linux'],'c':['windows']}));put('labels','linux signed')
 if n==105:put('grants.json',json.dumps({'payments-reader':['payments:read'],'docs-reader':['docs:read']}));put('credential-id','payments-reader')
 if n==106:
    (D/'dist').mkdir()
    with tarfile.open(D/'dist/catalog-82.tgz','w:gz') as t:t.add(D/'repo/build.txt',arcname='build.txt')
    put('artifact-name','catalog-82.tgz');put('manifest.sha256',digest(D/'dist/catalog-82.tgz'))
 if n==107:
    put('workspace/audit.log','approved=82')
    (D/'workspace/active.bin').write_bytes(b'a'*1048576)
    put('workspace/expired/cache.bin','old')
 if n==108:
    put('repository','ap-south-1/catalog')
    put('actions','ecr:GetAuthorizationToken\necr:BatchCheckLayerAvailability\necr:InitiateLayerUpload\necr:UploadLayerPart\necr:CompleteLayerUpload\necr:PutImage')
 if n in [109,110,113,115,126,129]:
    put('releases.json',json.dumps({'81':{'/ready':200,'/checkout':200},'82':{'/ready':200,'/checkout':500 if n in (109,115,129) else 200},'83':{'/ready':200,'/checkout':200}}))
 if n==109:put('live','81')
 if n==110:put('steps','start82 ready82 switch82 stop81')
 if n==111:put('lock.key','deploy-{environment}')
 if n==112:put('dev.endpoint','dev-db');put('prod.endpoint','prod-db');put('inventory','dev dev-db\nprod prod-db')
 if n==113:put('readiness','/ready')
 if n==114:put('revisions','7 deployed api=7 ui=7\n8 pending-upgrade api=8 ui=7');put('ledger','order=42');put('helm.request','rollback 7')
 if n==115:put('gate','/checkout rollback')
 if n==116:
    put('workflow.json',json.dumps({'on':{'push':{'branches':['main'],'paths':['src/**']}},'jobs':{'ci':{'runs-on':'ubuntu-latest','steps':[{'run':'python3 -m unittest'}]}}},indent=2))
    put('event.json',json.dumps({'ref':'refs/heads/main','files':['src/catalog.py']}))
 if n==117:put('repo/audit','enabled');commit('Enable audit');put('shared',git('rev-parse','HEAD'))
 if n==118:
    put('revision',get('approved'))
    for sha in [get('previous'),get('approved')]:put('registry/'+sha,git('show',sha+':build.txt'))
    put('registry/latest','catalog 81')
 if n==119:
    git('switch','-qc','payments');put('repo/rules','tax=12 shipping=free');commit('Waive shipping')
    git('switch','-q','main');put('repo/rules','tax=18 shipping=paid');commit('Set tax rate')
    put('parent',git('rev-parse','HEAD'))
    merge();put('repo/rules','tax=18 shipping=free');commit('Merge payments')
 if n==120:put('policy','review tests scan same-sha pr-only')
 if n==121:put('inventory.json',json.dumps({'base-v1':'1.0','base-v2':'1.1','base-v3':'1.2'}));put('advisory.json',json.dumps({'id':'LAB-001','severity':'CRITICAL','affected':['1.0','1.1']}));put('base-image','base-v3')
 if n==122:
    put('response','revoke old\nrotate new\nrestrict-log\nreview trail\nmask');put('trail','10:05 old publish catalog\n10:06 old read archive denied')
    put('evidence/build.log','10:04 debug token=DUMMY-OLD')
    (D/'evidence/build.log').chmod(0o600)
 if n==124:
    put('issuer.json',json.dumps({'lease-a':['catalog','publish',900,990],'lease-b':['catalog','publish',990,1050],'lease-c':['docs','publish',995,1050]}))
    put('clock','1000');put('lease','lease-b')
 if n==125:put('bindings','dev dev-reader\nstage stage-reader\nprod prod-reader')
 if n==126:put('upstream','/checkout')
 if n==127:put('query-mode','batch')
 if n==128:
    with sqlite3.connect(D/'orders.db') as db:db.executescript("create table orders(id integer primary key,total integer,cents integer); insert into orders values(1,5,500),(2,17,null),(3,2,null);")
    put('recovery/guarded.sql','BEGIN;\nUPDATE orders SET cents=100*total WHERE cents IS NULL;\nPRAGMA user_version=2;\nCOMMIT;')
    put('migration.sql',get('recovery/guarded.sql'))
 if n==129:put('production/data','order 42');put('replay-target','snapshot 82')
 if n==130:put('alert','2 oncall');put('series','200 500 200 500 500 500 500 200')
def merge():
 git('merge','--no-commit','payments',ok=(1,))
 if not git('ls-files','-u'):raise RuntimeError('Expected conflict')
def inject(n):
 if n==101:put('repo/invoice.py',get('repo/invoice.py')+' + 1');commit('Update rounding')
 if n==107:(D/'workspace/expired/cache.bin').write_bytes(b'x'*3145728)
 if n==108:put('actions',get('actions').replace('ecr:PutImage',''))
 if n==116:
    put('workflow.json',get('workflow.json').replace('src/**','services/**'))
    put('repo/src/catalog.py','print("catalog ready")');commit('Update catalog source')
    put('event.json',json.dumps({'ref':'refs/heads/'+git('branch','--show-current'),'files':git('diff','--name-only','HEAD~1','HEAD').splitlines()}))
 if n==117:
    git('reset','--hard',get('approved'))
    put('repo/discount','90');commit('Change discount');put('repo/audit','enabled');commit('Enable audit');put('shared',git('rev-parse','HEAD'))
 if n==119:git('reset','--hard',get('parent'));merge()
 if n==123:
    put('repo/parse.py',get('repo/parse.py').replace('ValueError','Exception'))
    put('repo/test_parse.py','from parse import parse\nassert parse("42")==42');commit('Simplify parser')
 if n==128:
    # Baseline uses a throwaway copy. The incident database is the interrupted snapshot.
    put('migration.sql','ALTER TABLE orders ADD COLUMN cents INTEGER;\nUPDATE orders SET cents=total*100;')
 changes={102:('cache.key','deps-{run}'),103:('resume','primary migrate'),104:('labels','linux signed legacy'),105:('credential-id','docs-reader'),106:('artifact-name','catalog-81.tgz'),109:('live','82'),110:('steps','stop81 start82 ready82 switch82'),111:('lock.key','deploy-{run}'),112:('prod.endpoint','dev-db'),113:('readiness','/healthz'),114:('helm.request','continue 8'),115:('gate','/ready warn'),118:('revision','latest'),120:('policy','review'),121:('base-image','base-v1'),122:('response','ignore'),124:('lease','lease-a'),125:('bindings','dev shared\nstage shared\nprod shared'),126:('upstream','/retired'),127:('query-mode','per-item'),129:('replay-target','production 81'),130:('alert','6 dev')}
 if n in changes:put(*changes[n])
@contextlib.contextmanager
def server():
 releases=json.loads(get('releases.json'))
 class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        _,rev,route=self.path.split('/',2)
        self.send_response(releases.get(rev,{}).get('/'+route,404));self.end_headers()
 with HTTPServer(('127.0.0.1',0),Handler) as s:
    thread=threading.Thread(target=lambda:s.serve_forever(.01),daemon=True);thread.start()
    def request(rev,path):
        client=HTTPConnection(*s.server_address,timeout=2)
        try:
            client.request('GET','/'+rev+'/'+path.lstrip('/'));r=client.getresponse();r.read()
            log(f'GET {rev} {path} -> {r.status}');return r.status
        finally:client.close()
    try:yield request
    finally:s.shutdown();thread.join()
def web(n,req):
 if n==109:return req(get('live'),'/checkout')==200 and get('live')=='81'
 if n==110:
    ready={'81'};live='81';started=False;ok=True
    for step in get('steps').split():
        if step=='start82':started=True
        elif step=='ready82' and started and req('82','/ready')==200:ready.add('82')
        elif step=='switch82':live='82'
        elif step=='stop81':ready.discard('81')
        else:return False
        status=req(live,'/checkout') if live in ready else 503
        log(f'{step} customer={status}');ok &= status==200
    return ok and live=='82' and ready=={'82'}
 if n==113:
    for count in range(3):
        if req('82',get('readiness'))!=200:log('rollout timeout: 3 old / 0 new ready');return False
        log(f'{2-count} old / {count+1} new ready')
    return req('82','/checkout')==200
 if n==115:
    path,action=get('gate').split()
    for candidate in ['82','83']:
        code=req(candidate,path)
        selected='81' if action=='rollback' and code>=400 else candidate
        log('selected='+selected)
        if req(selected,'/checkout')!=200 or selected!=('81' if candidate=='82' else '83'):return False
    return path=='/checkout' and action=='rollback'
 if n==126:return req('82','/ready')==200 and req('82',get('upstream'))==200 and get('upstream')=='/checkout'
 if n==129:
    target,rev=get('replay-target').split()
    if target!='snapshot':log('Protection blocked replay against live store');return False
    before=digest(D/'production/data');shutil.copy(D/'production/data',D/'snapshot')
    with (D/'snapshot').open('a') as f:f.write('diagnostic transaction\n')
    return req('81','/checkout')==200 and req(rev,'/checkout')==500 and before==digest(D/'production/data') and get('production/data')=='order 42'
def check(n,baseline=False):
 if n in [109,110,113,115,126,129]:
    with server() as req:return web(n,req)
 if n==101:
    log('checkout '+git('rev-parse','--short','HEAD'))
    if not unit('test_invoice.py'):return False
    return git('show','HEAD:invoice.py')==get('repo/invoice.py') and run(sys.executable,'-B','-c','from invoice import total; print(total(7,8))')=='56'
 if n==102:
    cache={};durations=[]
    for i in [81,82]:
        key=get('cache.key').format(run=i,digest=digest(D/'dependencies.lock'));hit=key in cache
        durations.append(5 if hit else 30);cache[key]=True
        log(f'run={i} checkout=1 deps={1 if hit else 26} test=2 publish=1 cache={hit}')
    return durations[-1]<6 and '{digest}' in get('cache.key') and unit('test_invoice.py')
 if n==103:
    agent,step=get('resume').split();journal=get('journal').splitlines()
    if agent+' online' not in get('agents').splitlines():log(f'{agent} channel closed after {journal}');return False
    if step=='migrate':journal.append('migration committed txn=82')
    if step in ['migrate','promote']:journal.append('release 82 live')
    put('replayed.log','\n'.join(journal));log(str(journal))
    return journal==['migration committed txn=82','release 82 live']
 if n==104:
    labels=set(get('labels').split());matches=[k for k,v in json.loads(get('workers.json')).items() if labels<=set(v)]
    log(f'queue=3 eligible={matches}');return bool(matches) and {'signed','linux'}<=labels and matches==['a']
 if n==105:
    grants=json.loads(get('grants.json')).get(get('credential-id'),[])
    if grants!=['payments:read']:log('checkout denied by local grant table');return False
    with tempfile.TemporaryDirectory(dir=D) as t:
        git('clone','--no-local',str(D/'repo'),t)
        return (Path(t)/'build.txt').read_text().strip()=='catalog 82'
 if n==106:
    name=get('artifact-name');p=D/'dist'/name
    log('deploy resolving '+name)
    if p.name!=name or not p.is_file() or digest(p)!=get('manifest.sha256'):return False
    with tarfile.open(p) as archive:return archive.extractfile('build.txt').read().strip()==b'catalog 82'
 if n==107:
    used=sum(p.stat().st_size for p in (D/'workspace').rglob('*') if p.is_file())
    log(f'workspace bytes={used} required={2**21} limit={5*2**20}')
    if used+2**21>5*2**20:return False
    with tempfile.TemporaryFile(dir=D/'workspace') as f:f.write(b'x'*(2**21))
    return (D/'workspace/active.bin').read_bytes()==b'a'*1048576 and get('workspace/audit.log')=='approved=82'
 if n==108:
    needed=['ecr:'+x for x in 'GetAuthorizationToken BatchCheckLayerAvailability InitiateLayerUpload UploadLayerPart CompleteLayerUpload PutImage'.split()]
    grants=set(get('actions').split())
    for x in needed:
        log(x+(' allowed' if x in grants else ' denied'))
        if x not in grants:return False
    if grants!=set(needed) or get('repository')!='ap-south-1/catalog':return False
    shutil.copy(D/'repo/build.txt',D/'published');return get('published')=='catalog 82'
 if n==111:
    barrier=threading.Barrier(2);timeline=[]
    def deploy(i):
        key=get('lock.key').format(run=i,environment='prod')
        with (D/('lock-'+hashlib.sha256(key.encode()).hexdigest())).open('a') as f:
            barrier.wait(timeout=5);fcntl.flock(f,fcntl.LOCK_EX)
            timeline.append((i,'begin'));put('staging',i);time.sleep(.05)
            timeline.append((i,'end'));return get('staging')==str(i)
    with ThreadPoolExecutor(2) as pool:results=list(pool.map(deploy,[81,82]))
    log(str(timeline));return all(results) and timeline[0][0]==timeline[1][0] and '{environment}' in get('lock.key') and '{run}' not in get('lock.key')
 if n==112:
    for env in ['dev','prod']:
        endpoint=get(env+'.endpoint');log(env+' -> '+endpoint)
        if endpoint!=env+'-db':return False
    return True
 if n==114:
    op,rev=get('helm.request').split()
    log('reconcile '+op+' '+rev)
    if op!='rollback' or rev!='7' or '7 deployed api=7 ui=7' not in get('revisions'):return False
    put('reconciled',get('revisions')+'\n9 deployed api=7 ui=7')
    return get('ledger')=='order=42' and '8 pending-upgrade' in get('reconciled')
 if n==116:
    workflow=json.loads(get('workflow.json'));trigger=workflow['on']['push']
    push=json.loads(get('event.json'))
    for branch,path,expected in [(push['ref'].split('/')[-1],push['files'][0],True),('main','src/api/view.py',True),('main','docs/readme',False),('feature','src/catalog.py',False)]:
        match=branch in trigger['branches'] and any(fnmatchcase(path,g) for g in trigger['paths'])
        log(f'{branch} {path} triggered={match}')
        if match!=expected:return False
    return bool(workflow['jobs']['ci']['steps']) and unit('test_invoice.py')
 if n==117:
    log(git('log','-3','--oneline'));git('merge-base','--is-ancestor',get('shared'),'HEAD')
    return not git('status','--porcelain') and get('repo/discount')=='10' and get('repo/audit')=='enabled'
 if n==118:
    revision=get('revision');log('requested '+revision+' approved '+git('rev-parse','HEAD'))
    if revision!=git('rev-parse','HEAD'):return False
    return get('registry/'+revision)==git('show','HEAD:build.txt')=='catalog 82'
 if n==119:
    log(git('status','--short') or 'worktree clean')
    return not git('status','--porcelain') and get('repo/rules')=='tax=18 shipping=free' and git('show','-s','--format=%P').split()==[get('parent'),git('rev-parse','payments')]
 if n==120:
    required=set('review tests scan same-sha pr-only'.split());policy=set(get('policy').split())
    for missing in [None,*sorted(required)]:
        allowed=policy<=required-{missing};log(f'missing={missing} admitted={allowed}')
        if allowed!=(missing is None):return False
    return True
 if n==121:
    package=json.loads(get('inventory.json')).get(get('base-image'));advisory=json.loads(get('advisory.json'))
    log(f'package={package} finding={advisory["id"] if package in advisory["affected"] else "none"}')
    return package=='1.2' and package not in advisory['affected']
 if n==122:
    steps=get('response').splitlines();state={'old'}
    for step in steps:
        if step=='revoke old':state.discard('old')
        if step=='rotate new':state.add('new')
        if step=='review trail':put('review.log',get('trail'))
    evidence=D/'evidence/build.log'
    work=D/'build.log'
    shutil.copyfile(evidence,work)
    if 'restrict-log' in steps:
        work.write_text('Restricted incident evidence retained separately\n')
        evidence.chmod(0o600)
    masked='mask' in steps
    put('new-build.log','token=***' if masked else 'token=DUMMY-OLD')
    log(f'active identities={state} masked={masked}')
    return state=={'new'} and steps[0]=='revoke old' and 'restrict-log' in steps and 'review trail' in steps and masked and 'DUMMY-OLD' not in get('build.log') and 'DUMMY-OLD' in get('evidence/build.log') and (D/'evidence/build.log').stat().st_mode&0o077==0
 if n==123:
    if not unit('test_parse.py'):return False
    import ast,trace
    source=D/'repo/parse.py'
    tree=ast.parse(source.read_text())
    handlers=[x for x in ast.walk(tree) if isinstance(x,ast.ExceptHandler)]
    code='import trace; t=trace.Trace(count=True,trace=False); t.run("exec(open(\'test_parse.py\').read())");print(sorted(k[1] for k in t.results().counts if k[0].endswith("/parse.py")))'
    covered=json.loads(run(sys.executable,'-B','-c',code))
    lines={x.lineno for x in ast.walk(tree) if isinstance(x,(ast.Return,ast.FunctionDef))}
    score=len(lines.intersection(covered))/max(len(lines),1)
    log(f'coverage={score:.0%} broad_handlers={sum(isinstance(h.type,ast.Name) and h.type.id=="Exception" for h in handlers)}')
    return score>=.8 and len(handlers)==1 and isinstance(handlers[0].type,ast.Name) and handlers[0].type.id=='ValueError' and run(sys.executable,'-B','-c','from parse import parse;print(parse("7"),parse("x"))')=='7 None'
 if n==124:
    sub,aud,iat,exp=json.loads(get('issuer.json'))[get('lease')]
    log(f'issuer subject={sub} audience={aud} issued={iat} expires={exp} now=1000')
    return sub=='catalog' and aud=='publish' and iat<=1000<exp and exp-iat<=90
 if n==125:
    roles=dict(x.split() for x in get('bindings').splitlines());ok=True
    for env in ['dev','stage','prod']:
        for dest in ['dev','stage','prod']:
            allowed=roles[env] in ['shared',dest+'-reader'];log(f'{env} -> {dest}: {allowed}');ok &= allowed==(env==dest)
    return ok
 if n==127:
    db=sqlite3.connect(':memory:');db.execute('create table products(id integer primary key)')
    db.executemany('insert into products values(?)',[(i,) for i in range(20)])
    values=[]
    for i in range(20):
        calls=[];db.set_trace_callback(calls.append)
        rows=db.execute('select id from products order by id').fetchall() if get('query-mode')=='batch' else [db.execute('select id from products where id=?',(j,)).fetchone() for j in range(20)]
        if rows!=[(j,) for j in range(20)]:return False
        values.append(len(calls)*10+15+i%5)
    db.close();p95=sorted(values)[18];log(f'queries={len(calls)} modeled p95={p95}ms');return p95<100
 if n==128:
    with tempfile.TemporaryDirectory(dir=D) as t:
        p=Path(t)/'trial.db';shutil.copy(D/'orders.db',p)
        with contextlib.closing(sqlite3.connect(p)) as db:
            for i in range(2):
                db.executescript(get('migration.sql'));rows=db.execute('select * from orders order by id').fetchall()
                log(f'attempt={i+1} rows={rows}')
                if rows!=[(1,5,500),(2,17,1700),(3,2,200)] or db.execute('pragma user_version').fetchone()[0]!=2 or db.in_transaction:return False
        if not baseline:os.replace(p,D/'orders.db')
        return True
 if n==130:
    hold,dest=get('alert').split();events=[];streak=0;active=False
    for minute,status in enumerate(get('series').split(),1):
        streak=streak+1 if status=='500' else 0
        if streak==int(hold) and not active:events.append((minute,dest,'ALARM'));active=True
        if not streak and active:events.append((minute,dest,'OK'));active=False
    put('outbox',json.dumps(events));log('pages='+str(events))
    return events==[(5,'oncall','ALARM'),(8,'oncall','OK')]
 raise RuntimeError('Unknown incident')
def execute(n,baseline=False):
 log('--- INC-%d %s ---'%(n,time.strftime('%FT%TZ',time.gmtime())))
 try:ok=check(n,baseline)
 except (RuntimeError,ValueError,KeyError,IndexError,OSError,sqlite3.Error,tarfile.TarError,subprocess.SubprocessError) as e:
    log('stage error: '+str(e));ok=False
 log('PASS' if ok else 'FAIL')
 return ok
def main(cmd,n):
 n=int(n)
 ticket=Path('labs')/str(n)/'ticket.md'
 if cmd=='reset':
    if not D.exists():sys.exit('No active incident')
    shutil.rmtree(D);cmd='start'
 if cmd in ['start','setup']:
    if D.exists():sys.exit('Active exercise. Clean up first.')
    D.mkdir(mode=0o700);put('INC',n);setup(n)
    if not execute(n,True):sys.exit('Baseline failed. See .practice/console.log')
    put('phase','ready')
    if cmd=='setup':return
    cmd='inject'
 if not D.exists():sys.exit('Run ./lab start '+str(n))
 if cmd=='inject':
    if get('phase')!='ready':sys.exit('Already injected. Use ./lab reset.')
    inject(n);put('phase','incident')
    if execute(n):sys.exit('Fault not reproduced')
    print(ticket.read_text());print('Incident active. Review .practice/console.log')
 elif cmd=='inspect':
    print('Workspace files:',', '.join(sorted(p.name for p in D.iterdir())))
    print(get('console.log').split('--- INC-')[-1])
 elif cmd=='history':print(get('console.log'))
 elif cmd=='verify':
    if not execute(n,get('phase')=='ready'):sys.exit('FAIL · review .practice/console.log')
    print('PASS · INC-%s'%n)
 else:sys.exit('Edit .practice files directly. Use ./lab inspect, history, verify, reset or cleanup.')
