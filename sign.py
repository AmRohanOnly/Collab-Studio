from pathlib import Path
import json,base64,sys,keyring
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
service='QwenStudioRelease-KRE8ECH'
def publish():
    root=Path(__file__).resolve().parent
    raw=keyring.get_password(service,'release-v1')
    if not raw:
        if (root/'release.pub').exists():raise SystemExit('Original release key unavailable. Do not rotate automatically.')
        raw=Ed25519PrivateKey.generate().private_bytes_raw().hex()
        keyring.set_password(service,'release-v1',raw)
    key=Ed25519PrivateKey.from_private_bytes(bytes.fromhex(raw))
    pub=key.public_key().public_bytes_raw().hex()
    if not (root/'release.pub').exists():(root/'release.pub').write_text(pub,'ascii')
    if pub!=(root/'release.pub').read_text().strip():raise SystemExit('Signing identity mismatch')
    if len(sys.argv)==1:return
    files={name:(root/name).read_text('utf-8-sig') for name in ['studio.py','kernel.py','bridge.py']}
    for name,text in files.items():compile(text,name,'exec')
    data=json.dumps(dict(version=(root/'VERSION').read_text().strip(),files=files,format=1),ensure_ascii=False).encode()
    Path(sys.argv[1]).write_bytes(key.sign(data)+data)
if __name__=='__main__':publish()
