import subprocess
import time

# k41b: same as k41 (dump the head of every outgoing WMI command) but the
# fetch tolerates a rate-limited raw.githubusercontent reply, and the anchor
# is the unique wait_event_timeout line rather than the function's first lines.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = ""
for _try in range(3):
    src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
    print("k41b: fetched htc_poll", len(src), "try", _try)
    if len(src) > 9000:
        break
    time.sleep(5)
assert "_w < 100 && ep->tx_credits < credits" in src, "k41b: base script not usable"

src = src.replace("_w < 100 && ep->tx_credits < credits",
                  "_w < 200 && ep->tx_credits < credits", 1)
src = src.replace('has %d", eid, credits, ep->tx_credits)',
                  'has %d ms %d", eid, credits, ep->tx_credits, _w)')

exec(compile(src, "htc_poll_k41b", "exec"), {"__name__": "htc_poll_k41b"})

import glob
import os

N = chr(10)

wmi_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _wx = linux / 'ath10k' / 'wmi.c'",
    "    _ws = _wx.read_text()",
    "    _wo = _T + 'wait_event_timeout(ar->wmi.tx_credits_wq, ({' + _N",
    "    _fmt = (_Q + 'sweet wmi cmd %u len %d ' +
    "            '%02x%02x%02x%02x %02x%02x%02x%02x %02x%02x%02x%02x %02x%02x%02x%02x' + _Q)",
    "    _args = (', cmd_id, skb->len, skb->data[0], skb->data[1], skb->data[2], skb->data[3], ' +
    "             'skb->data[4], skb->data[5], skb->data[6], skb->data[7], skb->data[8], ' +
    "             'skb->data[9], skb->data[10], skb->data[11], skb->data[12], skb->data[13], ' +
    "             'skb->data[14], skb->data[15]')",
    "    _wn = _T + 'ath10k_dbg(ar, ATH10K_DBG_WMI, ' + _fmt + _args + ');' + _N + _wo",
    "    if 'sweet wmi cmd' not in _ws and _wo in _ws:",
    "        _wx.write_text(_ws.replace(_wo, _wn, 1))",
    "        print('k41b: wmi cmd dump installed')",
    "    else:",
    "        print('k41b: wmi anchor missing or already patched')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k41b: anchor missing', _mk)
        continue
    if 'wmi cmd dump' not in s:
        s = s.replace(anchor, wmi_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k41b: hooks installed in', _mk)
    else:
        print('k41b: hooks already there')
print("k41b: done")
