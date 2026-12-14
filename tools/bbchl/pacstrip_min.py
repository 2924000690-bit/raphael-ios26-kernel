#!/usr/bin/env python3
"""Standalone subset of Renegade's pacstrip.py: rewrite arm64e code so it runs on
a CPU without pointer authentication (4 bytes -> 4 bytes, nothing moves).

Only the rewrite is kept; signing is left to `codesign` in the build step.
Usage: pacstrip_min.py [-v] [--scan] IN [OUT]
"""
import os
import struct
import sys
from array import array
from collections import Counter

MH_MAGIC_64 = 0xFEEDFACF
FAT_MAGIC, FAT_MAGIC_64 = 0xCAFEBABE, 0xCAFEBABF
CPU_TYPE_ARM64 = 0x0100000C

LC_SEGMENT_64 = 0x19
LC_DATA_IN_CODE = 0x29
S_ZEROFILL, S_GB_ZEROFILL, S_THREAD_LOCAL_ZEROFILL = 0x1, 0xC, 0x12
S_ATTR_PURE_INSTRUCTIONS, S_ATTR_SOME_INSTRUCTIONS = 0x80000000, 0x00000400

NOP = 0xD503201F
RET = 0xD65F03C0

PREFIX = {0xD6, 0xD7, 0xDA, 0x9A, 0xF8, 0x1E}


def rewrite_word(w):
    top = w >> 24
    if top not in PREFIX:
        return None, None
    if top in (0xD6, 0xD7):
        if w in (0xD65F0BFF, 0xD65F0FFF):
            return RET, 'RETAA' if w == 0xD65F0BFF else 'RETAB'
        if (w & 0xFEFFF800) == 0xD61F0800:
            rn = (w >> 5) & 31
            return 0xD61F0000 | rn << 5, 'BRAA'
        if (w & 0xFEFFF800) == 0xD63F0800:
            rn = (w >> 5) & 31
            return 0xD63F0000 | rn << 5, 'BLRAA'
        return None, None
    if top == 0xDA:
        if (w & 0xFFFFC000) == 0xDAC10000:
            names = ('PACIA', 'PACIB', 'PACDA', 'PACDB', 'AUTIA', 'AUTIB', 'AUTDA', 'AUTDB')
            return NOP, names[(w >> 10) & 7] + ('Z' if w & 0x2000 else '')
        if (w & 0xFFFFFBE0) == 0xDAC143E0:
            return NOP, 'XPACD' if w & 0x400 else 'XPACI'
        return None, None
    if top == 0x9A:
        if (w & 0xFFE0FC00) == 0x9AC03000:
            rd, rn, rm = w & 31, (w >> 5) & 31, (w >> 16) & 31
            if rm == 31:
                return 0xAA0003E0 | rn << 16 | rd, 'PACGA'
            return 0xCA000000 | 3 << 22 | rm << 16 | 13 << 10 | rn << 5 | rd, 'PACGA'
        return None, None
    if top == 0xF8:
        if (w & 0xFF200400) == 0xF8200400:
            m, s, imm9, wb = (w >> 23) & 1, (w >> 22) & 1, (w >> 12) & 0x1FF, (w >> 11) & 1
            rn, rt = (w >> 5) & 31, w & 31
            imm = ((s << 9 | imm9) - (1 << 10 if s else 0)) * 8
            name = 'LDRAB' if m else 'LDRAA'
            if wb:
                if -256 <= imm <= 255:
                    return 0xF8400C00 | (imm & 0x1FF) << 12 | rn << 5 | rt, name
            elif imm >= 0:
                if imm % 8 == 0:
                    return 0xF9400000 | (imm // 8) << 10 | rn << 5 | rt, name
            elif imm >= -256:
                return 0xF8400000 | (imm & 0x1FF) << 12 | rn << 5 | rt, name
            return None, name + '(unencodable)'
        return None, None
    if top == 0x1E:
        if (w & 0xFFFFFC00) == 0x1E7E0000:
            return None, 'FJCVTZS(left)'
    return None, None


def code_ranges(buf, base):
    magic, cputype, cpusub, ftype, ncmds, sizeofcmds = struct.unpack_from('<IiiIII', buf, base)
    assert magic == MH_MAGIC_64, 'not a 64-bit little-endian Mach-O'
    sects, dice = [], []
    off = base + 32
    for _ in range(ncmds):
        cmd, size = struct.unpack_from('<II', buf, off)
        if cmd == LC_SEGMENT_64:
            nsects = struct.unpack_from('<I', buf, off + 64)[0]
            for i in range(nsects):
                so = off + 72 + i * 80
                sectname, segname = (x.split(b'\0')[0].decode() for x in struct.unpack_from('<16s16s', buf, so))
                addr, ssize, foff, align, reloff, nreloc, flags = struct.unpack_from('<QQIIIII', buf, so + 32)
                stype = flags & 0xFF
                if flags & (S_ATTR_PURE_INSTRUCTIONS | S_ATTR_SOME_INSTRUCTIONS) and stype not in (
                        S_ZEROFILL, S_GB_ZEROFILL, S_THREAD_LOCAL_ZEROFILL) and foff:
                    sects.append((base + foff, base + foff + ssize, f'{segname},{sectname}'))
        elif cmd == LC_DATA_IN_CODE:
            dataoff, datasize = struct.unpack_from('<II', buf, off + 8)
            for j in range(datasize // 8):
                o, length, kind = struct.unpack_from('<IHH', buf, base + dataoff + j * 8)
                dice.append((base + o, base + o + length))
        off += size
    out = []
    for s, e, n in sects:
        pos = s
        for ds, de in sorted(d for d in dice if d[0] < e and d[1] > s):
            if ds > pos:
                out.append((pos, ds, n))
            pos = max(pos, de)
        if pos < e:
            out.append((pos, e, n))
    return out


def process_slice(buf, base, write, verbose, counts, fj_sites):
    for s, e, secname in code_ranges(buf, base):
        n = (e - s) // 4
        words = array('I')
        words.frombytes(bytes(buf[s:s + n * 4]))
        changed = False
        for i, w in enumerate(words):
            if (w >> 24) not in PREFIX:
                continue
            nw, cls = rewrite_word(w)
            if cls is None:
                continue
            counts[cls] += 1
            if nw is None:
                if cls.startswith('FJCVTZS'):
                    fj_sites.append((secname, s + i * 4 - base))
                elif verbose:
                    print(f'  {cls} at file+0x{s + i * 4 - base:x} left as is', file=sys.stderr)
                continue
            if write:
                words[i] = nw
                changed = True
        if changed:
            buf[s:s + n * 4] = words.tobytes()


def slices(buf):
    magic = struct.unpack_from('>I', buf, 0)[0]
    if magic in (FAT_MAGIC, FAT_MAGIC_64):
        nfat = struct.unpack_from('>I', buf, 4)[0]
        for i in range(nfat):
            if magic == FAT_MAGIC:
                ct, cs, off, size, al = struct.unpack_from('>iiIII', buf, 8 + i * 20)
            else:
                ct, cs, off, size, al = struct.unpack_from('>iiQQI', buf, 8 + i * 32)[:5]
            if ct == CPU_TYPE_ARM64:
                yield off
    else:
        yield 0


def main():
    args = [a for a in sys.argv[1:]]
    scan = '--scan' in args
    verbose = '-v' in args or '--verbose' in args
    args = [a for a in args if a not in ('--scan', '-v', '--verbose')]
    if not args:
        raise SystemExit(__doc__)
    src = args[0]
    dst = args[1] if len(args) > 1 else src
    buf = bytearray(open(src, 'rb').read())
    counts, fj = Counter(), []
    for base in slices(buf):
        process_slice(buf, base, not scan, verbose, counts, fj)
    summary = ', '.join(f'{k}={v}' for k, v in sorted(counts.items())) or 'no PAC code'
    print(f'{os.path.basename(src)}: {summary}')
    for secname, off in fj[:20]:
        print(f'  FJCVTZS at file+0x{off:x} ({secname})')
    if not scan:
        open(dst, 'wb').write(buf)


if __name__ == '__main__':
    main()