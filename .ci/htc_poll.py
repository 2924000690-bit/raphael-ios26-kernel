import subprocess

# k40: the firmware goes quiet right after the HTT setup messages.  Skip the
# rx ring configuration (the one HTT message that carries an address) and
# print that address, to see whether WMI survives the pdev params without it.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k40: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 200 && ep->tx_credits < credits"
assert old in src, "k40: credit loop not found"
src = src.replace(old, new, 1)
old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
src = src.replace(old2, new2)

exec(compile(src, "htc_poll_k40", "exec"), {"__name__": "htc_poll_k40"})

import glob
import os

N = chr(10)

htt_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _hx = linux / 'ath10k' / 'htt.c'",
    "    _hs = _hx.read_text()",
    "    _ho = _T + 'status = ath10k_htt_send_rx_ring_cfg(htt);' + _N",
    "    _hn = (_T + 'ath10k_warn(htt->ar, ' + _Q + 'sweet: htt rx ring paddr %pad size %d' + _Q + ', &htt->rx_ring.base_paddr, htt->rx_ring.size);' + _N +",
    "           _T + 'ath10k_warn(htt->ar, ' + _Q + 'sweet: rx ring cfg skipped' + _Q + ');' + _N + _T + 'status = 0;' + _N)",
    "    if _ho in _hs:",
    "        _hx.write_text(_hs.replace(_ho, _hn, 1))",
    "        print('k40: rx ring cfg skipped')",
    "    else:",
    "        print('k40: rx ring anchor missing')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k40: anchor missing', _mk)
        continue
    if 'rx ring cfg skipped' not in s:
        s = s.replace(anchor, htt_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k40: hooks installed in', _mk)
    else:
        print('k40: hooks already there')
print("k40: done")
