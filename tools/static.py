"""Offline render checks, not cluster tests."""
import runpy,sys,json,tempfile,subprocess
from pathlib import Path
src=Path(__file__).resolve().parents[1]
for f in [src/'lab',*list((src/'native').iterdir()),*src.glob('labs/*/scenario.py'),*src.glob('tools/*.py')]:
 if f.is_file():compile(f.read_text(),str(f),'exec')
for f in (src/'tools').glob('*.sh'):subprocess.run(['bash','-n',f],check=True)
for i in range(1,131):
 p=src/'labs'/('%03d'%i)
 for name in ('setup.sh','inject.sh','reset.sh','cleanup.sh','verify.sh','ticket.md','hint.md','solution.md','rca.md'):
    assert (p/name).stat().st_size
for mode,ids in [('k8s',range(45,65)),('compose',[*range(37,45),76,77]),('terraform-lab',range(65,75))]:
 m=runpy.run_path(str(src/'native'/mode))
 for i in ids:
    rendered=[]
    for bad in [False,True]:
        with tempfile.TemporaryDirectory() as t:
            d=Path(t)
            if mode=='terraform-lab':
                hcl=m['config'](i,bad);assert hcl.count('{')==hcl.count('}') and 'aws_' not in hcl
                continue
            render=m['render'];render.__globals__.update(d=d,n=i,name='practice-123456abcdef')
            if mode=='compose':
                render(i,bad);data=json.loads((d/'stack.json').read_text())
                assert 'web' in data['services']
                assert all(p.startswith('127.0.0.1:') for svc in data['services'].values() for p in svc.get('ports',[]))
            else:
                render(bad);data=json.loads((d/('objects.json' if i!=63 else 'chart/templates/app.yaml')).read_text())
                assert data['items'][-2]['kind']=='Deployment'
            rendered.append({str(f.relative_to(d)):f.read_bytes() for f in d.rglob('*') if f.is_file()})
    if mode!='terraform-lab' and i not in [54,57]:assert rendered[0]!=rendered[1],i
print('PASS: source, structure and offline rendering; no Docker, Kubernetes or Terraform execution')
