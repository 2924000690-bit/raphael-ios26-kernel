import subprocess

# k37: the target stops taking our WMI commands off copy engine 3's source
# ring.  Ask the ring itself: for every send on that pipe print the write
# index and the read index (the index the target has consumed).  Everything
# k36 added is gone; the 1 s credit wait is back to 200 ms.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k37: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 200 && ep->tx_credits < credits"
assert old in src, "k37: credit loop not found"
src = src.replace(old, new, 1)
old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
src = src.replace(old2, new2)

exec(compile(src, "htc_poll_k37", "exec"), {"__name__": "htc_poll_k37"})

import glob
import os

N = chr(10)

ce_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _cx = linux / 'ath10k' / 'ce.c'",
    "    _cs = _cx.read_text()",
    "    _co = _T + 'if (!(flags & CE_SEND_FLAG_GATHER))' + _N + _T + _T + 'ath10k_ce_src_ring_write_index_set(ar, ctrl_addr, write_index);' + _N",
    "    _cn = _co + _T + 'if (ce_state->id == 3)' + _N + _T + _T + 'ath10k_warn(ar, ' + _Q + 'sweet ce3 w %u r %u n %u' + _Q + ', write_index, ath10k_ce_src_ring_read_index_get(ar, ctrl_addr), nbytes);' + _N",
    "    if _co in _cs:",
    "        _cx.write_text(_cs.replace(_co, _cn, 1))",
    "        print('k37: ce3 ring probe installed')",
    "    else:",
    "        print('k37: ce3 anchor missing')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k37: anchor missing', _mk)
        continue
    if 'ce3 ring probe' not in s:
        s = s.replace(anchor, ce_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k37: hooks installed in', _mk)
    else:
        print('k37: hooks already there')
print("k37: done")
