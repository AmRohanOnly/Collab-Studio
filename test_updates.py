import sys,json,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature
from PySide6.QtWidgets import QApplication
import bootstrap as b
import studio
app=QApplication([])
with tempfile.TemporaryDirectory() as td:
    import os
    os.environ['LOCALAPPDATA']=td
    root=Path(td)/'QwenStudioDesktop'
    root.mkdir()
    if len(sys.argv)>1:
        raw=Path(sys.argv[1]).read_bytes()
        assert b.verify(raw)['version']==b.BASE
    b.STORE=studio.STORE=root
    b.CACHE=root/'updates'
    b.ROOT=root
    key=Ed25519PrivateKey.generate()
    (root/'release.pub').write_text(key.public_key().public_bytes_raw().hex())
    original=b'{"active":false,"chats":[[{"role":"user","content":"history"}]]}'
    record=root/'desktop.json'
    record.write_bytes(original)
    def stage(v,broken=False):
        files={n:(Path(__file__).parent/n).read_text('utf-8-sig') for n in b.FILES}
        if broken:files['studio.py']='raise ValueError("simulated failure")'
        body=json.dumps(dict(format=1,version=v,files=files)).encode()
        raw=key.sign(body)+body
        b.store(b.CACHE/'pending.qsu',raw)
        return raw
    raw=stage('2.0.0')
    try:b.verify(raw+b' ')
    except InvalidSignature:pass
    else:raise AssertionError('tamper accepted')
    win=b.boot()
    assert b.current=='2.0.0' and win.chats[0][0]['content']=='history'
    win.close()
    stage('2.0.1',True)
    win=b.boot()
    assert b.current=='2.0.0' and (b.CACHE/'2.0.1.failed').exists()
    assert record.read_bytes()==original
    assert next((root/'backups').glob('*.json')).read_bytes()==original
    win.close()
    stage('1.5.0')
    win=b.boot();assert b.current=='2.0.0'
    win.close()
    print('Signature, upgrade, chat backup, rollback and downgrade tests passed')

