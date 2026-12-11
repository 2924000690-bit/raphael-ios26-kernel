# trigger: k39 rebuild after the runner cancelled run 53
import subprocess

# k39: WCN3990 uses the 64-bit copy engine descriptors (ce_64_ops), so k38's
# probe sat in the 32-bit variant that this chip never calls.  Move it to
# _ath10k_ce_send_nolock_64: every send on a pipe prints its id, length, the
# ring's write index and the index the target has consumed.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k39: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 200 && ep->tx_credits < credits"
assert old in src, "k39: credit loop not found"
src = src.replace(old, new, 1)
old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
src = src.replace(old2, new2)

exec(compile(src, "htc_poll_k39", "exec"), {"__name__": "htc_poll_k39"})

import glob
import os

N = chr(10)

ce_block = N.join([
    "    _T = chr(9); _N = chr(10); _Q = chr(34)",
    "    _cx = linux / 'ath10k' / 'ce.c'",
    "    _cs = _cx.read_text()",
    "    _co = _T + _T + 'if (ar->hw_params.shadow_reg_support)' + _N",
    "    _cn = _T + _T + 'ath10k_warn(ar, ' + _Q + 'sweet ce send id %d n %u w %u r %u' + _Q + ', ce_state->id, nbytes, write_index, ath10k_ce_src_ring_read_index_get(ar, ctrl_addr));' + _N + _co",
    "    if _co in _cs:",
    "        _cx.write_text(_cs.replace(_co, _cn, 1))",
    "        print('k39: ce64 ring probe installed')",
    "    else:",
    "        print('k39: ce64 anchor missing')",
    "",
])

anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)" + N
for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    s = open(_mk).read()
    if anchor not in s:
        print('k39: anchor missing', _mk)
        continue
    if 'ce64 ring probe' not in s:
        s = s.replace(anchor, ce_block + anchor, 1)
        open(_mk, 'w').write(s)
        print('k39: hooks installed in', _mk)
    else:
        print('k39: hooks already there')
print("k39: done")
