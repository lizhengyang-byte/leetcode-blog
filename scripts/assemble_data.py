import base64, gzip, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHUNK_DIR = os.path.join(ROOT, 'data', 'chunks')
OUT = os.path.join(ROOT, 'data', 'corpus.json')
parts = sorted(f for f in os.listdir(CHUNK_DIR) if f.endswith('.b64'))
if not parts:
    sys.exit('no data chunks found')
b64 = ''.join(open(os.path.join(CHUNK_DIR, p), encoding='utf-8').read().strip() for p in parts)
raw = base64.b64decode(b64)
if raw[:2] == b'\x1f\x8b':
    raw = gzip.decompress(raw)
open(OUT, 'wb').write(raw)
data = json.loads(raw)
print('assembled corpus:', len(data), 'problems,', len(raw), 'bytes')
