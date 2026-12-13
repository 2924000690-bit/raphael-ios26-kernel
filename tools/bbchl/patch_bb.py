import struct, sys, os

SRC = sys.argv[1]
DST = sys.argv[2]
NAME = sys.argv[3]
LIMIT = int(sys.argv[4])

d = bytearray(open(SRC, 'rb').read())
magic, cpu, sub, ft, ncmds, sizeofcmds, flags, res = struct.unpack_from('<IIIIIIII', d, 0)
assert magic == 0xfeedfacf and ft == 2, 'not MH_EXECUTE'
end = 32 + sizeofcmds

# first section file offset with data
off = 32
first = None
for _ in range(ncmds):
    cmd, cs = struct.unpack_from('<II', d, off)
    if cmd == 0x19:
        nsects = struct.unpack_from('<I', d, off + 64)[0]
        so = off + 72
        for _ in range(nsects):
            fo = struct.unpack_from('<I', d, so + 48)[0]
            sz = struct.unpack_from('<Q', d, so + 40)[0]
            if sz and fo and (first is None or fo < first):
                first = fo
            so += 80
    off += cs
print('load commands end %d, first data %d, pad %d' % (end, first, first - end))

cmdsize = (24 + len(NAME) + 1 + 7) & ~7
assert end + cmdsize <= first, 'no header pad for the load command'
assert d[end:end + cmdsize] == b'\x00' * cmdsize, 'pad not empty'

cmd = bytearray(cmdsize)
struct.pack_into('<II', cmd, 0, 0x80000018, cmdsize)  # LC_LOAD_WEAK_DYLIB
struct.pack_into('<I', cmd, 8, 24)                    # name offset
struct.pack_into('<III', cmd, 12, 2, 0x10000, 0x10000)  # timestamp, versions
cmd[24:24 + len(NAME)] = NAME.encode()
d[end:end + cmdsize] = cmd

struct.pack_into('<I', d, 16, ncmds + 1)
struct.pack_into('<I', d, 20, sizeofcmds + cmdsize)
open(DST, 'wb').write(d)
print('patched: ncmds %d sizeofcmds %d' % (ncmds + 1, sizeofcmds + cmdsize))
