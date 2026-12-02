#!/usr/bin/env python3
"""Patch Bergamota so a build survives GitHub's macOS runners.

mkroot-full.py
  1/2) hdiutil detach on these runners often exits non-zero (DiskArbitration) AFTER the volume is really gone.
       The old retry loop kept hammering a mountpoint that no longer existed and died with ENOENT in stage
       seal, after copy/macho/cache/tweaks had all succeeded. force_unmount() decides on os.path.ismount(),
       never on the return code, and falls back to hdiutil -force then diskutil unmount force.
  3) the raw detach in copy's sysos branch (hfs_trim needs the volume gone) gets the same treatment.
  4) detach() wrapper used by copy/verify: retry, and treat a vanished device node as detached.
  5) a resume build (--skip-sources, image carried over from an earlier run) has no owners.tsv on disk.
       Rebuild it with walk_owners() from the source dmgs, otherwise --default-root flattens every owner
       to 0:0 and iOS cannot start a single daemon.
  6) verify() requires /bin/sh, which stock iOS does not have: it only appears when the ssh/jailbreak tweak
       stages dash. With --no-jb it is always absent, so verification fails and simg never runs.
  7) same for Library/Wallpaper/Collections (iOS 26 moved the wallpaper layout).

tools/remotezip.py
  8) the curl it shells out to has no retry; Apple's CDN resets the connection every few minutes on a
       9 GB ranged download (exit 56). Retry + resume.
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
        # 1) force_unmount(): ismount is the verdict, not hdiutil's exit code
        (
            """# --- stages: seal / verify / simg -----------------------------------------------------------------------------------
def stage_seal(a, img, rootmnt):""",
            """# --- stages: seal / verify / simg -----------------------------------------------------------------------------------
def force_unmount(mnt):
    \"\"\"Detach mnt for real. hdiutil detach on GitHub's runners routinely exits non-zero after the volume is
    already gone (DiskArbitration timeout); every later retry then dies with ENOENT. os.path.ismount() is the
    only trustworthy verdict, the return code is not.\"\"\"
    import time
    if not os.path.ismount(mnt):
        return
    for _i in range(6):
        r = rplat.detach(mnt)
        if not os.path.ismount(mnt):
            log('unmounted', mnt, '(hdiutil rc=%s)' % r.returncode)
            return
        time.sleep(3 + 3 * _i)
    log('still mounted, hdiutil -force:', mnt)
    rplat.detach(mnt, force=True)
    if not os.path.ismount(mnt):
        log('unmounted (forced)', mnt)
        return
    log('still mounted, diskutil unmount force:', mnt)
    subprocess.run(['diskutil', 'unmount', 'force', mnt])
    if not os.path.ismount(mnt):
        log('unmounted (diskutil)', mnt)
        return
    sys.exit('could not unmount ' + mnt)


def stage_seal(a, img, rootmnt):""",
        ),
        # 2) stage_seal: use force_unmount
        (
            """    if os.path.ismount(rootmnt):
        subprocess.run(['sync'])
        r = rplat.detach(rootmnt)
        if r.returncode:
            sys.exit('detach failed: ' + r.stderr)""",
            """    if os.path.ismount(rootmnt):
        subprocess.run(['sync'])
        force_unmount(rootmnt)""",
        ),
        # 3) copy's sysos branch detaches before hfs_trim
        (
            """            rplat.detach(rootmnt, check=True)""",
            """            force_unmount(rootmnt)""",
        ),
        # 4) detach() wrapper used by copy/verify
        (
            """def detach(dev):
    rplat.detach(dev)""",
            """def detach(dev):
    import time
    if not os.path.exists(dev):
        return
    for _i in range(4):
        r = rplat.detach(dev)
        if not r.returncode or not os.path.exists(dev):
            return
        time.sleep(2 + 2 * _i)
    rplat.detach(dev, force=True)""",
        ),
        # 5) resume: rebuild owners.tsv from the source volumes
        (
            """    if skip:
        prev = os.path.join(W, 'owners.tsv')
        old = load_map(prev) if os.path.exists(prev) else {}
        old.update(table)
        table = old""",
            """    if skip:
        prev = os.path.join(W, 'owners.tsv')
        old = load_map(prev) if os.path.exists(prev) else {}
        if not old:                    # resume from a prebuilt image: the map is not on disk, rebuild it
            log('resume: rebuilding owners.tsv from the source volumes')
            for _n in ('appos', 'sysos', 'os'):
                _m = os.path.join(W, 'src-' + _n)
                _d = rplat.attach_ipsw(dmgs[_n], _m, owners=True)
                try:
                    log('owner map rebuilt:', _n, walk_owners(_m, old), 'entries')
                finally:
                    detach(_d)
        old.update(table)
        table = old""",
        ),
        # 6) verify: stock iOS has no /bin/sh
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
        # 7) verify: the wallpaper dir may not exist at all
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
