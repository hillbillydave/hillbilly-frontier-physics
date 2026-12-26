"""Verify the as-distributed extracted payload before running scientific scripts."""
from pathlib import Path
import json,hashlib,sys
root=Path(__file__).resolve().parent
manifest=json.loads((root/'MANIFEST.json').read_text());bad=[]
for entry in manifest['files']:
 p=root/entry['path']
 try:p.resolve().relative_to(root)
 except ValueError:bad.append(entry['path']);continue
 if not p.is_file() or p.stat().st_size!=entry['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:bad.append(entry['path'])
print(json.dumps({'files_checked':len(manifest['files']),'all_match':not bad,'mismatches':bad},indent=2))
sys.exit(bool(bad))
