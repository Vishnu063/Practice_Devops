"""Reproduce one failure in a disposable CI workspace without revealing the repair."""
from pathlib import Path
import sys, tempfile, os, shutil, subprocess
root=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2 or sys.argv[1] not in {str(i) for i in range(101,131)}:
    sys.exit('Usage: python3 tools/reproduce.py NUMBER (101 to 130)')
incident=sys.argv[1]
with tempfile.TemporaryDirectory(prefix='pipeline-drill-') as folder:
    os.chdir(folder)
    shutil.copy(root/'lab','lab')
    Path('tools').mkdir()
    shutil.copy(root/'tools/pipeline.py','tools')
    ticket=Path('labs')/incident/'ticket.md'
    ticket.parent.mkdir(parents=True)
    shutil.copy(root/ticket,ticket)
    def call(*args):
        subprocess.run(['./lab',*args],check=True)
    print('Stage 1 | Provision and verify baseline',flush=True)
    call('setup',incident)
    call('verify')
    print('Stage 2 | Inject and reproduce failure',flush=True)
    call('inject')
    result=subprocess.run(['./lab','verify'],capture_output=True,text=True)
    call('history')
    if result.returncode!=1 or not result.stderr.startswith('FAIL'):
        raise SystemExit('Unexpected outcome during fault reproduction')
    call('cleanup')
    print('PASS | Reproduced INC-'+incident+'. Run ./lab start '+incident+' locally to investigate.')
