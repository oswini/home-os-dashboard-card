# Stops a commit that holds a home address, a key, an email or a name from the private list.
# python3 src/check.py [file with private words, one per line]
import os, re, sys
bad = [r'\b(?:192\.168|10\.\d+|172\.(?:1[6-9]|2\d|3[01]))\.\d+\.\d+\b', r'\b[\w-]+\.ts\.net\b', r'[\w.+-]+@[\w-]+\.\w{2,}', r'\beyJ[\w-]{20,}', r'\b[0-9a-f]{32}\b', r'/api/webhook/']
if len(sys.argv) > 1: bad += [re.escape(w.strip()) for w in open(sys.argv[1]) if w.strip()]
root, hits = os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 0
for d, ds, fs in os.walk(root):
    ds[:] = [x for x in ds if x != '.git']
    for f in fs:
        p = os.path.join(d, f)
        if f.endswith('.woff2') or f in ('check.py', 'OFL.txt'): continue
        t = re.sub(r'base64,[A-Za-z0-9+/=]{200,}', 'base64,', open(p, encoding='utf-8').read())
        for b in bad:
            for m in re.finditer(b, t, re.I): hits += 1; print(os.path.relpath(p, root), 'has', m.group(0)[:3] + '…')
print('Nothing private found' if not hits else f'{hits} to remove'); sys.exit(1 if hits else 0)
