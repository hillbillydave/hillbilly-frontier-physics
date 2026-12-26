"""Standard-library integrity check; no research or network execution."""
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parent
manifest=json.loads((root/'provenance/SHA256SUMS.json').read_text())
failed=[]
for name,expected in manifest.items():
    p=root/name
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
        failed.append(name)
if failed:
    print(json.dumps({'all_pass':False,'failed_files':failed},indent=2))
    sys.exit(1)
print(json.dumps({'all_pass':True,'payload_files_verified':len(manifest),'scope':'Listed payload SHA-256 integrity only; no empirical or legal certification.'},indent=2))
