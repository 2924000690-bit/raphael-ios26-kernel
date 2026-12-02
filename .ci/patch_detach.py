#!/usr/bin/env python3
"""Patch Bergamota for a CI build that must survive GitHub's macOS runners.

mkroot-full.py
  1) stage_seal calls rplat.detach() directly (no retry) and sys.exit()s on the
     hdiutil "timeout for DiskArbitration expired" these runners hit regularly.
     renegade_platform already has detach_retry(); use it.
  2) same for the small detach() wrapper used by copy/verify.
  3) verify() requires /bin/sh, which stock iOS does not have: it only appears
     when the ssh/jailbreak tweak stages dash. With --no-jb it is always absent,
     so verification fails and the simg stage never runs.
  4) same for Library/Wallpaper/Collections (iOS 26 moved the wallpaper layout).

tools/remotezip.py
  5) the curl it shells out to has no retry; Apple's CDN resets the connection
     every few minutes on a 9 GB ranged download (exit 56). Retry + resume.
"""
import pathlib
import sys

total = 0


def patch_file(path, pairs, label):
    global total
    p = pathlib.Path(path)
    if not p.exists():
        print(f"WARN {label}: {path} is missing")
        return
    s = p.read_text()
    n = 0
    for i, (old, new) in enumerate(pairs, 1):
        if old in s:
            s = s.replace(old, new, 1)
            n += 1
        else:
            print(f"WARN {label} #{i}: anchor not found")
    p.write_text(s)
    print(f"{label}: {n}/{len(pairs)} patched")
    total += n


patch_file(
    "tools/renegade/mkroot-full.py",
    [
        (
            """        r = rplat.detach(rootmnt)
        if r.returncode:
            sys.exit('detach failed: ' + r.stderr)""",
            """        r = None
        for _i in range(6):
            r = rplat.detach(rootmnt)
            if not r.returncode:
                break
            __import__('time').sleep(3 + 3 * _i)
        if r.returncode:
            log('detach retried 6x, forcing')
            r = rplat.detach(rootmnt, force=True)
            if r.returncode:
                sys.exit('detach failed: ' + r.stderr)""",
        ),
        (
            """def detach(dev):
    rplat.detach(dev)""",
            """def detach(dev):
    r = None
    for _i in range(4):
        r = rplat.detach(dev)
        if not r.returncode:
            return
        __import__('time').sleep(2 + 2 * _i)
    rplat.detach(dev, force=True)""",
        ),
        (
            """        for p in ('sbin/launchd', 'usr/lib/dyld', 'System/Library/CoreServices/SpringBoard.app/SpringBoard',
                  'usr/libexec/xpcproxy', 'System/Library/xpc/launchd.plist', 'Library/Wallpaper/Collections',
                  'System/Library/Caches/com.apple.dyld/dyld_shared_cache_arm64e', 'bin/sh',
                  'System/Library/CoreServices/SystemVersion.plist'):
            chk(os.path.exists(os.path.join(R, p)), 'exists /' + p)""",
            """        for p in ('sbin/launchd', 'usr/lib/dyld', 'System/Library/CoreServices/SpringBoard.app/SpringBoard',
                  'usr/libexec/xpcproxy', 'System/Library/xpc/launchd.plist',
                  'System/Library/Caches/com.apple.dyld/dyld_shared_cache_arm64e',
                  'System/Library/CoreServices/SystemVersion.plist'):
            chk(os.path.exists(os.path.join(R, p)), 'exists /' + p)
        # /bin/sh comes from the ssh/jailbreak tweak (dash); absent with --no-jb
        for p in ('bin/sh', 'Library/Wallpaper/Collections'):
            log(('OK   ' if os.path.exists(os.path.join(R, p)) else 'NOTE ') + 'optional /' + p)""",
        ),
        (
            """        n = len(os.listdir(os.path.join(R, 'Library/Wallpaper/Collections')))
        chk(n > 0, f'Library/Wallpaper/Collections has {n} entries')""",
            """        wpc = os.path.join(R, 'Library/Wallpaper/Collections')
        if os.path.isdir(wpc):
            n = len(os.listdir(wpc))
            chk(n > 0, f'Library/Wallpaper/Collections has {n} entries')
        else:
            log('NOTE Library/Wallpaper/Collections absent (iOS 26 layout)')""",
        ),
    ],
    "mkroot-full.py",
)

patch_file(
    "tools/remotezip.py",
    [
        (
            """return subprocess.run(['curl', '-sfL', '--max-time', '300', *args],""",
            """return subprocess.run(['curl', '-sfL', '--max-time', '300',
                            '--retry', '12', '--retry-all-errors', '--retry-delay', '3',
                            '--retry-max-time', '900', '--connect-timeout', '30', *args],""",
        ),
    ],
    "remotezip.py",
)

print(f"total {total} sites patched")
sys.exit(0)
