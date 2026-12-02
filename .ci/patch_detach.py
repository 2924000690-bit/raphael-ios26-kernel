#!/usr/bin/env python3
"""Patch mkroot-full.py so the seal/verify detaches retry and finally force.

On GitHub's macOS runners hdiutil detach regularly dies with
"timeout for DiskArbitration expired" while the volume is still busy for a
moment. stage_seal calls rplat.detach() directly (no retry) and exits, which
throws away an otherwise complete image. renegade_platform already has
detach_retry() for this, it is just not used there.
"""
import pathlib
import sys

p = pathlib.Path("tools/renegade/mkroot-full.py")
s = p.read_text()

old_seal = """        r = rplat.detach(rootmnt)
        if r.returncode:
            sys.exit('detach failed: ' + r.stderr)"""

new_seal = """        r = None
        for _i in range(6):
            r = rplat.detach(rootmnt)
            if not r.returncode:
                break
            __import__('time').sleep(3 + 3 * _i)
        if r.returncode:
            log('detach retried 6x, forcing')
            r = rplat.detach(rootmnt, force=True)
            if r.returncode:
                sys.exit('detach failed: ' + r.stderr)"""

old_det = """def detach(dev):
    rplat.detach(dev)"""

new_det = """def detach(dev):
    r = None
    for _i in range(4):
        r = rplat.detach(dev)
        if not r.returncode:
            return
        __import__('time').sleep(2 + 2 * _i)
    rplat.detach(dev, force=True)"""

n = 0
if old_seal in s:
    s = s.replace(old_seal, new_seal)
    n += 1
else:
    print("WARN seal block not found")

if old_det in s:
    s = s.replace(old_det, new_det)
    n += 1
else:
    print("WARN detach wrapper not found")

p.write_text(s)
print(f"patched {n}/2 sites")
sys.exit(0 if n == 2 else 1)
