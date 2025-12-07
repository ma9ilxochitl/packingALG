import tarfile, os, sys
src = os.path.join('build', '_deps', 'boost-subbuild', 'boost-populate-prefix', 'src', 'boost-1.84.0.tar.xz')
dst = os.path.join('build', '_deps', 'boost-src')
print('src exists:', os.path.exists(src))
if not os.path.exists(src):
    print('Archive not found:', src)
    sys.exit(2)
os.makedirs(dst, exist_ok=True)
try:
    with tarfile.open(src, 'r:xz') as t:
        t.extractall(dst)
    print('extraction done')
    sys.exit(0)
except Exception as e:
    print('extract failed:', e)
    sys.exit(1)
