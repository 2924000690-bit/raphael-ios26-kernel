import hashlib, sys

def pad(src, dst, limit):
    d = open(src, 'rb').read()
    if limit >= 0:
        if len(d) > limit:
            print('%s: %d > %d, does not fit' % (src, len(d), limit))
            sys.exit(1)
        d += b'\x00' * (limit - len(d))
    open(dst, 'wb').write(d)
    print('%s -> %s  %d bytes  sha256 %s' % (src, dst, len(d), hashlib.sha256(d).hexdigest()))

pad(sys.argv[1], sys.argv[2], int(sys.argv[3]))
pad(sys.argv[4], sys.argv[5], int(sys.argv[6]))
