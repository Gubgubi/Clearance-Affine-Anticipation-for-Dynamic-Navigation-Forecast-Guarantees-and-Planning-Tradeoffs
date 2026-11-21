"""Verify historical source hashes by reading files; never execute a notebook."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
notebook = HERE.parent / 'notebooks/executed-03-result65.ipynb'
manifest = HERE.parent / 'results/large-study/frozen-manifest.json'
raw_sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
notebook_hash = raw_sha(notebook)
assert notebook_hash == 'bd6f66fee1851025d993081aa46a5ac96188944a0dbfc5fb7540e16550d10e7e'
data = json.loads(manifest.read_text(encoding='utf-8'))
canonical = {key: value for key, value in data.items() if key not in ('sha256', 'execute')}
canonical_bytes = json.dumps(canonical, sort_keys=True, allow_nan=False,
                            separators=(',', ':')).encode('utf-8')
canonical_hash = hashlib.sha256(canonical_bytes).hexdigest()
assert canonical_hash == 'b84856e7aa7b6ac38e12806bb2703540bc7e87749735ab6f7cff8ef93348a05a'
print(json.dumps({'status': 'PASS', 'notebook_raw_sha256': notebook_hash,
                  'manifest_raw_sha256': raw_sha(manifest),
                  'manifest_canonical_sha256': canonical_hash,
                  'canonicalization': 'Omit top-level sha256/execute; json.dumps(sort_keys=True, allow_nan=False, separators=(comma,colon)), default ASCII escaping, UTF-8',
                  'notebook_executed': False}, indent=2))
