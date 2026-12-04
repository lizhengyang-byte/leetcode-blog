import base64, gzip, os, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data', 'corpus.json')
OUT = os.path.join(ROOT, 'data', 'chunks')
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith('.b64'):
        os.remove(os.path.join(OUT, f))
raw = open(SRC, 'rb').read()
buf = io.BytesIO()
with gzip.GzipFile(fileobj=buf, mode='wb', compresslevel=9, mtime=0) as g:
    g.write(raw)
gz = buf.getvalue()
b64 = base64.b64encode(gz).decode('ascii')
CHUNK = 900_000
parts = [b64[i:i+CHUNK] for i in range(0, len(b64), CHUNK)]
for i, part in enumerate(parts):
    open(os.path.join(OUT, f'corpus.{i:02d}.b64'), 'w').write(part)
print('raw', len(raw), 'gzip', len(gz), 'b64', len(b64), 'parts', len(parts))
