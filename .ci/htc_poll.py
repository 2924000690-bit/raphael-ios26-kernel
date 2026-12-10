import subprocess

# k34 proved the firmware goes quiet right after the HTT setup burst: the WMI
# command after it is posted to CE but never fetched (no tx completion, no
# credit report), so the target's message thread is stuck in one of the three
# HTT config messages that ath10k_htt_tx_start() sends.  k35 skips the first
# and most exotic of them, the fragment descriptor bank (a 64-bit address
# array), and keeps everything else as k34 had it.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k35: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 1000 && ep->tx_credits < credits"
assert old in src, "k35: credit loop not found"
src = src.replace(old, new, 1)

old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
src = src.replace(old2, new2)

exec(compile(src, "htc_poll_k35", "exec"), {"__name__": "htc_poll_k35"})

# second injection, after the k32 block: drop the frag desc bank message
import glob
import os

T = chr(9)
N = chr(10)
lines = [
    "    _T = chr(9); _N = chr(10)",
    "    _hx = linux / 'ath10k' / 'htt.c'",
    "    _hs = _hx.read_text()",
    "    _ho = _T + 'status = ath10k_htt_send_frag_desc_bank_cfg(htt);' + _N",
    "    _hn = _T + 'ath10k_warn(htt->ar, \"sweet: frag desc bank skipped\");' + _N + _T + 'status = 0;' + _N",
    "    if _ho in _hs:",
    "        _hx.write_text(_hs.replace(_ho, _hn, 1))",
    "        print('k35: frag desc bank skipped')",
    "    else:",
    "        print('k35: frag desc bank pattern missing')",
    "",
]
blk = N.join(lines)
anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if 'k35: frag desc bank skipped' in s or anchor not in s:
        print('k35: hook already there or anchor missing', _mk)
        continue
    open(_mk, 'w').write(s.replace(anchor, blk + anchor, 1))
    print('k35: hook installed in', _mk)
print("k35: done")
