import subprocess
import time

# k41c: dump the first 16 bytes of every outgoing WMI command.  Same probe as
# k41/k41b, rewritten because the pushed file had an unterminated string.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = ""
for _try in range(3):
    src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
    print("k41c: fetched htc_poll", len(src), "try", _try)
    if len(src) > 9000:
        break
    time.sleep(5)
assert "_w < 100 && ep->tx_credits < credits" in src, "k41c: base script not usable"

src = src.replace("_w < 100 && ep->tx_credits < credits",
                  "_w < 200 && ep->tx_credits < credits", 1)
src = src.replace('has %d", eid, credits, ep->tx_credits)',
                  'has %d ms %d", eid, credits, ep->tx_credits, _w)')

exec(compile(src, "htc_poll_k41c", "exec"), {"__name__": "htc_poll_k41c"})

import glob
import os

N = chr(10)

wmi_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _wx = linux / 'ath10k' / 'wmi.c'",
    "    _ws = _wx.read_text()",
    "    _wo = _T + 'wait_event_timeout(ar->wmi.tx_credits_wq, ({' + _N",
    "    _fmt = _Q + 'sweet wmi cmd %u len %d %02x%02x%02x%02x %02x%02x%02x%02x %02x%02x%02x%02x %02x%02x%02x%02x' + _Q",
    "    _args = ', cmd_id, skb->len, skb->data[0], skb->data[1], skb->data[2], skb->data[3], skb->data[4], skb->data[5], skb->data[6], skb->data[7], skb->data[8], skb->data[9], skb->data[10], skb->data[11], skb->data[12], skb->data[13], skb->data[14], skb->data[15]'",
    "    _wn = _T + 'ath10k_dbg(ar, ATH10K_DBG_WMI, ' + _fmt + _args + ');' + _N + _wo",
    "    if 'sweet wmi cmd' not in _ws and _wo in _ws:",
    "        _wx.write_text(_ws.replace(_wo, _wn, 1))",
    "        print('k41c: wmi cmd dump installed')",
    "    else:",
    "        print('k41c: wmi anchor missing or already patched')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k41c: anchor missing', _mk)
        continue
    if 'wmi cmd dump' not in s:
        s = s.replace(anchor, wmi_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k41c: hooks installed in', _mk)
    else:
        print('k41c: hooks already there')
print("k41c: done")

import re

# --- 0285-bootbl: hold the boot-screen backlight below full -----------------
def _bootbl_edit(path):
    N = chr(10)
    lines = open(path, encoding="utf-8").read().split(N)
    if any("raphael_bootbl" in l for l in lines):
        print("bootbl: already patched", path)
        return True
    T = chr(9)
    out = []
    done1 = done2 = False
    seen_level_decl = False
    for i, ln in enumerate(lines):
        m = re.match(r"^\+([ \t]*)fBacklight->fLevel = fBacklight->fDcs \? 1023 : ", ln)
        if m and not done1:
            ind = "+" + m.group(1)
            body = [
                "/** 0290-bootbl: hold the logo and the progress bar below the bootloader maximum.",
                " *  The panel is at full until CoreBrightness applies the user setting, which on",
                " *  this port is late; raphael_bootbl=<percent> sets the hold level. */",
                "uint32_t bootbl = 30;",
                'if (!PE_parse_boot_argn("raphael_bootbl", &bootbl, sizeof(bootbl)) || bootbl > 100) {',
                T + "bootbl = 30;",
                "}",
                "fBacklight->fLevel = fBacklight->fDcs",
                "    ? (uint32_t)((uint64_t)RAPHAEL_DSI_LEVEL_MAX * bootbl / 100)",
                "    : (uint32_t)(fBlRaw[0] & 0xfff);",
                "if (fBacklight->fDcs) {",
                T + "raphael_dsi_set_brightness(fBacklight->fLevel);",
                "}",
            ]
            out += [ind + b for b in body]
            done1 = True
            continue
        if "const uint32_t level = range == 10000" in ln:
            out.append(re.sub(r"^\+([ \t]*)const uint32_t level", r"+\1uint32_t level", ln, count=1))
            seen_level_decl = True
            continue
        m = re.match(r"^\+([ \t]*)const int error = raphael_dsi_set_brightness\(level\);", ln)
        if m and seen_level_decl and not done2:
            ind = "+" + m.group(1)
            body = [
                "/* 0290-bootbl: CoreBrightness asks for full scale (>= 9900 of 10000) before it",
                " * knows the user setting; hold those requests at raphael_bootbl% while the boot",
                " * screen is up, then let the slider through untouched. */",
                "{",
                T + "uint32_t pct = 30, secs = 120;",
                T + "uint64_t ns = 0;",
                T + "static uint64_t bootStart;",
                T + 'if (!PE_parse_boot_argn("raphael_bootbl", &pct, sizeof(pct)) || pct > 100) {',
                T + T + "pct = 30;",
                T + "}",
                T + '(void)PE_parse_boot_argn("raphael_bootbl_secs", &secs, sizeof(secs));',
                T + "if (bootStart == 0) {",
                T + T + "bootStart = mach_absolute_time();",
                T + "}",
                T + "absolutetime_to_nanoseconds(mach_absolute_time() - bootStart, &ns);",
                T + "if (raw >= 9900u && ns < (uint64_t)secs * 1000000000ULL) {",
                T + T + "const uint32_t held = (uint32_t)((uint64_t)RAPHAEL_DSI_LEVEL_MAX * pct / 100);",
                T + T + "if (level > held) {",
                T + T + T + "level = held;",
                T + T + "}",
                T + "}",
                "}",
            ]
            out += [ind + b for b in body]
            out.append(ln)
            done2 = True
            continue
        out.append(ln)
    if not (done1 and done2):
        print("bootbl: anchors missing (1=%s 2=%s)" % (done1, done2), path)
        return False
    # recompute every hunk's line counts from what the hunk actually contains
    i = 0
    while i < len(out):
        m = re.match(r"^@@ -(\d+),(\d+) \+(\d+),(\d+) @@", out[i])
        if not m:
            i += 1
            continue
        a = b = 0
        j = i + 1
        while j < len(out) and not out[j].startswith("@@"):
            ch = out[j][:1]
            if ch in (" ", "-"):
                a += 1
            if ch in (" ", "+"):
                b += 1
            j += 1
        while j > i + 1 and out[j - 1] == "":
            j -= 1
        out[i] = "@@ -%s,%d +%s,%d @@" % (m.group(1), a, m.group(3), b)
        i = j
    open(path, "w", encoding="utf-8", newline=N).write(N.join(out))
    print("bootbl: patched", path)
    return True


def _bootbl_run():
    d = globals().get("patch_dir")
    if not d:
        import sys as _sys
        d = _sys.argv[1] if len(_sys.argv) > 1 else "dxb/patches/26.0"
    hits = sorted(glob.glob(os.path.join(d, "*0284*raphael*brightness*.patch")))
    if not hits:
        print("bootbl: no 0284 patch in", d)
        return
    for p in hits:
        _bootbl_edit(p)


_bootbl_run()
