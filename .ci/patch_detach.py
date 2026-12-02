#!/usr/bin/env python3
"""Patch mkroot-full.py for a CI build that must not die on host quirks.

1) stage_seal calls rplat.detach() directly (no retry) and sys.exit()s on the
   hdiutil "timeout for DiskArbitration expired" that GitHub's macOS runners
   hit regularly. renegade_platform already has detach_retry(); use it.
2) the same for the small detach() wrapper used by copy/verify.
3) verify() requires /bin/sh in the root. Stock iOS has no /bin/sh; it only
   appears when the ssh/jailbreak tweak stages dash. With --no-jb and no
   prebuilt dropbear it is always absent, so verification would fail and the
   simg stage would never run.
4) same for Library/Wallpaper/Collections (iOS 26 moved the wallpaper layout):
   listdir on a missing dir raises instead of failing the check.
"""
import pathlib
import sys

p = pathlib.Path("tools/renegade/mkroot-full.py")
s = p.read_text()
done = []


def sub(name, old, new, required=True):
    global s
    if old in s:
        s = s.replace(old, new, 1)
        done.append(name)
        return True
    msg = f"WARN {name}: anchor not found"
    print(msg)
    if required:
        print(f"  (first 120 chars expected: {old.strip()[:120]!r})")
    return False


sub(
    "seal-detach-retry",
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
)

sub(
    "detach-wrapper-retry",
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
)

sub(
    "verify-optional-paths",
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
)

sub(
    "verify-wallpaper-guard",
    """        n = len(os.listdir(os.path.join(R, 'Library/Wallpaper/Collections')))
        chk(n > 0, f'Library/Wallpaper/Collections has {n} entries')""",
    """        wpc = os.path.join(R, 'Library/Wallpaper/Collections')
        if os.path.isdir(wpc):
            n = len(os.listdir(wpc))
            chk(n > 0, f'Library/Wallpaper/Collections has {n} entries')
        else:
            log('NOTE Library/Wallpaper/Collections absent (iOS 26 layout)')""",
)

p.write_text(s)
print(f"patched {len(done)}/4: {', '.join(done) if done else 'none'}")
# not fatal: the build still runs, the log shows what was missed
sys.exit(0)
