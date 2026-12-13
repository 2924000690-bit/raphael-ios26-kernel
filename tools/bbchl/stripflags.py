#!/usr/bin/env python3
# Clear CS_REQUIRE_LV (0x20000) in the CodeDirectory flags of a Mach-O so dyld
# will load non-Apple (ad-hoc) dylibs into it. Page hashes and the entitlements
# special slot are untouched, so the kernel's per-page validation still passes.
import struct
import sys


def main(path):
    d = bytearray(open(path, 'rb').read())
    ncmds = struct.unpack_from('<I', d, 16)[0]
    o = 32
    off = None
    for _ in range(ncmds):
        cmd, sz = struct.unpack_from('<II', d, o)
        if cmd == 0x1d:                     # LC_CODE_SIGNATURE
            off, ln = struct.unpack_from('<II', d, o + 8)
            break
        o += sz
    if off is None:
        raise SystemExit('no LC_CODE_SIGNATURE')
    magic, length, cnt = struct.unpack_from('>III', d, off)
    for i in range(cnt):
        t, rel = struct.unpack_from('>II', d, off + 12 + i * 8)
        if t == 0:                          # CSSLOT_CODEDIRECTORY
            cd = off + rel
            fl = struct.unpack_from('>I', d, cd + 8)[0]
            print('cd flags before', hex(fl))
            struct.pack_into('>I', d, cd + 8, fl & ~0x20000)
            print('cd flags after ', hex(struct.unpack_from('>I', d, cd + 8)[0]))
    open(path, 'wb').write(d)


if __name__ == '__main__':
    main(sys.argv[1])
