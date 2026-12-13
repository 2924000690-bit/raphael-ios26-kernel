#!/usr/bin/env python3
# Grow the __LINKEDIT segment to cover a fixed-size file so codesign's strict
# validation accepts trailing zero padding, then truncate/extend to that size.
import struct
import sys


def main(path, target):
    target = int(target)
    d = bytearray(open(path, 'rb').read())
    ncmds = struct.unpack_from('<I', d, 16)[0]
    o = 32
    seg = None
    for _ in range(ncmds):
        cmd, sz = struct.unpack_from('<II', d, o)
        if cmd == 0x19:                     # LC_SEGMENT_64
            name = d[o + 8:o + 24].rstrip(b'\x00')
            if name == b'__LINKEDIT':
                seg = o
                break
        o += sz
    if seg is None:
        raise SystemExit('no __LINKEDIT')
    fileoff, = struct.unpack_from('<Q', d, seg + 40)
    filesize, = struct.unpack_from('<Q', d, seg + 48)
    vmsize, = struct.unpack_from('<Q', d, seg + 32)
    new = target - fileoff
    if new < filesize:
        raise SystemExit('target smaller than current __LINKEDIT')
    print('__LINKEDIT off %d size %d vmsize %d -> size %d' % (fileoff, filesize, vmsize, new))
    struct.pack_into('<Q', d, seg + 48, new)
    struct.pack_into('<Q', d, seg + 32, new)
    if len(d) < target:
        d += b'\x00' * (target - len(d))
    else:
        del d[target:]
    open(path, 'wb').write(d)
    print('wrote %d bytes' % len(d))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
