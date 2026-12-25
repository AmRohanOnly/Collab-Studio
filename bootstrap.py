"""Desktop bootstrap. Only signed application source is eligible for live updates."""
import os,sys,re,subprocess,json,shutil,tempfile,threading,time
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from filelock import FileLock,Timeout
ROOT=Path(__file__).resolve().parent
STORE=Path(os.getenv('LOCALAPPDATA',str(Path.home())))/'QwenStudioDesktop'
CACHE=STORE/'updates'
REPO='AmRohanOnly/Collab-Studio'
BASE=(ROOT/'VERSION').read_text('ascii').strip()
current=BASE
message='Ready to check'
checking=False
FILES={'studio.py','kernel.py','bridge.py'}
def version(v):
    if not re.fullmatch(r'(0|[1-9]\d{0,5})\.(0|[1-9]\d{0,5})\.(0|[1-9]\d{0,5})',v):raise ValueError('Invalid version')
    return tuple(map(int,v.split('.')))
def store(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    try:os.replace(f.name,p)
    finally:Path(f.name).unlink(missing_ok=True)
def verify(raw):
    if len(raw)>4000000:raise ValueError('Excessive size')
    Ed25519PublicKey.from_public_bytes(bytes.fromhex((ROOT/'release.pub').read_text().strip())).verify(raw[:64],raw[64:])
    d=json.loads(raw[64:])
    version(d['version'])
    if d['format']!=1 or set(d['files'])!=FILES:raise ValueError('Unsupported package')
    for name,code in d['files'].items():compile(code,name,'exec')
    return d
def fetch():
    from urllib.request import urlopen
    with urlopen('https://raw.githubusercontent.com/'+REPO+'/main/updates/studio.qsu',timeout=30) as response:
        raw=response.read(4000001)
    v=verify(raw)['version']
    if version(v)<=version(current):return 'Up to date'
    if (CACHE/(v+'.failed')).exists():return 'Skipped failed update '+v
    p=CACHE/'pending.qsu'
    if p.exists():
        try:
            if version(verify(p.read_bytes())['version'])>version(v):return 'Newer release already staged'
        except Exception:pass
    store(p,raw)
    return 'Restart for v'+v
def check():
    global checking,message
    if checking:return
    checking=True;message='Checking GitHub…'
    def work():
        global checking,message
        try:
            CACHE.mkdir(parents=True,exist_ok=True)
            message=fetch()
        except Exception as e:message='Update deferred · '+type(e).__name__
        finally:checking=False
    threading.Thread(target=work,daemon=True).start()
def backup():
    p=STORE/'desktop.json'
    if not p.exists():return
    raw=p.read_bytes()
    if not isinstance(json.loads(raw).get('chats'),list):raise ValueError('Invalid profile')
    directory=STORE/'backups'
    store(directory/('desktop-'+str(time.time_ns())+'.json'),raw)
    for old in sorted(directory.glob('desktop-*.json'))[:-5]:old.unlink()
def boot():
    global current,message
    CACHE.mkdir(parents=True,exist_ok=True)
    active=CACHE/'active.qsu';pending=CACHE/'pending.qsu'
    candidates=[]
    for p in [active,pending,CACHE/'previous.qsu']:
        if not p.exists():continue
        try:
            raw=p.read_bytes();d=verify(raw)
            if version(d['version'])>version(BASE) and not (CACHE/(d['version']+'.failed')).exists():
                candidates.append((version(d['version']),p,raw,d))
        except Exception:message='Skipped invalid update'
    for _,p,raw,d in sorted(candidates,key=lambda x:x[0],reverse=True):
        v=d['version']
        marker=CACHE/(v+'.starting')
        try:
            if marker.exists():raise RuntimeError('Prior startup failed')
            if p==pending:backup()
            folder=CACHE/v
            for name,code in d['files'].items():store(folder/name,code.encode())
            store(marker,b'starting')
            current=v
            ns={'__name__':'qwen_desktop','__file__':str(folder/'studio.py')}
            exec(compile(d['files']['studio.py'],ns['__file__'],'exec'),ns)
            win=ns['Window']()
            if p==pending:
                if active.exists():store(CACHE/'previous.qsu',active.read_bytes())
                store(active,raw);pending.unlink(missing_ok=True)
            marker.unlink(missing_ok=True)
            win.show()
            return win
        except Exception as e:
            current=BASE;message='Rolled back v'+v
            store(CACHE/(v+'.failed'),type(e).__name__.encode())
    import studio
    win=studio.Window();win.show()
    return win
def main():
    from PySide6.QtWidgets import QApplication,QMessageBox
    import studio
    app=QApplication(sys.argv);app.setStyle('Fusion');app.setStyleSheet(studio.STYLE)
    sys.excepthook=lambda typ,e,tb:QMessageBox.warning(None,'Qwen Studio',str(e))
    STORE.mkdir(parents=True,exist_ok=True)
    lock=FileLock(str(STORE/'desktop.lock'))
    try:lock.acquire(timeout=0)
    except Timeout:
        QMessageBox.information(None,'Qwen Studio','Qwen Studio is already running.');return
    try:
        win=boot()
        return app.exec()
    finally:lock.release()
if __name__=='__main__':
    sys.modules['bootstrap']=sys.modules[__name__]
    sys.exit(main())
