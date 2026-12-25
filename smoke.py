import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as s,tempfile,os,sys,contextlib,io,builtins,json,base64
from pathlib import Path
from unittest.mock import patch
from colab_cli import auth
from importlib import resources
from importlib.metadata import version
buf=io.StringIO()
try:
 with contextlib.redirect_stderr(buf),patch.object(builtins,'input',side_effect=EOFError):
  auth._run_remote_flow(json.loads(resources.files('colab_cli').joinpath('oauth_config.json').read_text()))
except EOFError:pass
assert any(t.strip().startswith('https://accounts.google.com/') for t in buf.getvalue().splitlines())
print('OAuth URL creation verified. CLI',version('google-colab-cli'))
a=s.QApplication([]);a.setStyleSheet(s.STYLE)
with tempfile.TemporaryDirectory() as d:
 s.STORE=s.updates.STORE=Path(d)
 w=s.Window();w.root=Path(d);w.confirm=lambda *a:True
 t=w.root/'hello.py';t.write_text('x=1')
 for n in ['../outside.py','C:/bad.py','.env','secrets.json','node_modules/file.js']:
  try:s.target(w.root,n)
  except ValueError:pass
  else:raise Exception(n)
 class Fake:
  progress=s.Job(None).progress if False else None
  def check(self):pass
  def prompt(self,k,*args):return w.apply(*args) if k=='write' else True
  def emit(self,msg):pass
  def cli(self,*args,code):
   assert 'studio(' in code
   reply=next(replies)
   return 'STUDIO_RESULT_'+base64.b64encode(json.dumps(dict(reply=reply,complete=True)).encode()).decode()
 f=Fake();f.progress=f
 replies=iter(['SEARCH hello','<<<FILE hello.py>>>\nx=23\n<<<END>>>\n<<<FILE src/new.py>>>\ny=1\n<<<END>>>','DONE complete'])
 w.fresh=True
 print(s.agent(f,'test',w.root,'build',[],True,None))
 assert t.read_text().strip()=='x=23'
 w.revert();assert t.read_text()=='x=1' and not (w.root/'src/new.py').exists()
 print('File edits, validation and undo passed')
 w.start('test',lambda j:'hello',lambda r:(w.answer('test',r),a.quit()))
 s.QTimer.singleShot(3500,a.quit);a.exec()
 assert w.chats[0][-1]['content']=='hello'
 print('GUI worker and chat passed')

assert s.failure("Session 'qwenstudio' appears to be lost (404/401). Cleaning up.")[0]=='lost'
assert s.failure('getaddrinfo failed')[0]=='network'
assert s.failure('SSLError unexpected EOF while reading')[0]=='network'
print('Colab failure classification passed')
with tempfile.TemporaryDirectory() as d:
    s.STORE=s.updates.STORE=Path(d)
    root=Path(d).resolve()
    for i in range(30):(root/f'page{i}.js').write_text('demo')
    assert len(s.scan(root,'page',[])[0])==30
    longfile=root/'large.py'
    longfile.write_text('x=1\n'*4000+'last = 10\n')
    w=s.Window();w.root=root;w.confirm=lambda *a:True;w.fresh=True
    replies=iter(['SEARCH query'+str(i) for i in range(9)]+['READ 4001 large.py','<<<FIND>>>\nlast = 10\n<<<REPLACE>>>\nlast = 11\n<<<END>>>','\n'.join(f'<<<FILE x{i}.py>>>\nx=1\n<<<END>>>' for i in range(14)),'DONE complete'])
    print(s.agent(f,'test',root,'build',[],True,None))
    assert len(w.undo)==15 and 'last = 11' in longfile.read_text()
    w.revert();assert 'last = 10' in longfile.read_text()
    print('Large files, long runs and multi-file undo passed')
    w.close()
