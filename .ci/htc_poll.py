import subprocess

# k41: dump the first 16 bytes of every WMI command at the one place all of
# them pass through.  rx ring cfg is back to normal (k40 showed skipping it
# changes nothing), and the pdev params are 28 bytes where upstream builds 20,
# so the framing is what we want to see.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k41: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 200 && ep->tx_credits < credits"
assert old in src, "k41: credit loop not found"
src = src.replace(old, new, 1)
old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
src = src.replace(old2, new2)

exec(compile(src, "htc_poll_k41", "exec"), {"__name__": "htc_poll_k41"})

import glob
import os

N = chr(10)

wmi_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _wx = linux / 'ath10k' / 'wmi.c'",
    "    _ws = _wx.read_text()",
    "    _wo = ('int ath10k_wmi_cmd_send(struct ath10k *ar, struct sk_buff *skb, u32 cmd_id)' + _N +",
    "           '{' + _N + _T + 'int ret = -EOPNOTSUPP;' + _N + _N + _T + 'might_sleep();' + _N)",
    "    _fmt = (_Q + 'sweet wmi cmd %u len %d ' +
    "            '%02x%02x%02x%02x %02x%02x%02x%02x %02x%02x%02x%02x %02x%02x%02x%02x' + _Q)",
    "    _args = (', cmd_id, skb->len, skb->data[0], skb->data[1], skb->data[2], skb->data[3], ' +
    "             'skb->data[4], skb->data[5], skb->data[6], skb->data[7], skb->data[8], ' +
    "             'skb->data[9], skb->data[10], skb->data[11], skb->data[12], skb->data[13], ' +
    "             'skb->data[14], skb->data[15]')",
    "    _wn = _wo + _T + 'ath10k_dbg(ar, ATH10K_DBG_WMI, ' + _fmt + _args + ');' + _N",
    "    if _wo in _ws:",
    "        _wx.write_text(_ws.replace(_wo, _wn, 1))",
    "        print('k41: wmi cmd dump installed')",
    "    else:",
    "        print('k41: wmi anchor missing')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k41: anchor missing', _mk)
        continue
    if 'wmi cmd dump' not in s:
        s = s.replace(anchor, wmi_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k41: hooks installed in', _mk)
    else:
        print('k41: hooks already there')
print("k41: done")
