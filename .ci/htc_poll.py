import subprocess

# k36: the firmware stops fetching our WMI commands right after the HTT
# handshake.  The only hard evidence of what really goes over the wire are the
# "Unknown eventid" frames, so dump the head of every HTC RX payload and read
# the TLV framing off the log.  The frag-desc-bank message stays skipped (k35).
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k36: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 1000 && ep->tx_credits < credits"
assert old in src, "k36: credit loop not found"
src = src.replace(old, new, 1)
old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
src = src.replace(old2, new2)

exec(compile(src, "htc_poll_k36", "exec"), {"__name__": "htc_poll_k36"})

import glob
import os

N = chr(10)

htt_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _hx = linux / 'ath10k' / 'htt.c'",
    "    _hs = _hx.read_text()",
    "    _ho = _T + 'status = ath10k_htt_send_frag_desc_bank_cfg(htt);' + _N",
    "    _hn = _T + 'ath10k_warn(htt->ar, ' + _Q + 'sweet: frag desc bank skipped' + _Q + ');' + _N + _T + 'status = 0;' + _N",
    "    if _ho in _hs:",
    "        _hx.write_text(_hs.replace(_ho, _hn, 1))",
    "        print('k36: frag desc bank skipped')",
    "    else:",
    "        print('k36: frag desc bank pattern missing')",
    "",
])

rx_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _hx2 = linux / 'ath10k' / 'htc.c'",
    "    _hs2 = _hx2.read_text()",
    "    _ho2 = _T + 'eid = hdr->eid;' + _N",
    "    _f2 = _Q + 'sweet rx hex eid %d len %d %02x%02x%02x%02x %02x%02x%02x%02x' + _Q",
    "    _a2 = ', eid, skb->len, skb->data[0], skb->data[1], skb->data[2], skb->data[3], skb->data[4], skb->data[5], skb->data[6], skb->data[7]'",
    "    _d2 = _T + 'ath10k_warn(ar, ' + _f2 + _a2 + ');' + _N",
    "    if 'sweet rx hex eid' not in _hs2 and _ho2 in _hs2:",
    "        _hx2.write_text(_hs2.replace(_ho2, _ho2 + _d2, 1))",
    "        print('k36: rx hex dump installed')",
    "    else:",
    "        print('k36: rx hex dump skipped')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k36: anchor missing', _mk)
        continue
    if 'rx hex dump' not in s:
        s = s.replace(anchor, htt_block + rx_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k36: hooks installed in', _mk)
    else:
        print('k36: hooks already there')
print("k36: done")
