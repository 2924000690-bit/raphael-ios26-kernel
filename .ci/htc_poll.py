import subprocess

# k32's htc_poll.py is the one that works.  Re-fetch that blob instead of
# carrying a copy, then make two small edits to it:
#   - the credit wait sleeps with lx_pause_ms() instead of spinning mdelay(),
#     so the RX interrupt that carries the credit report can still be taken
#     while we wait (mdelay on this port may hold the CPU in a tight loop);
#   - the wait is 1 s and reports how long it actually took.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k33: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits; _w++) mdelay(1);"
new = ("_w < 500 && ep->tx_credits < credits; _w++) "
       "{ extern void lx_pause_ms(unsigned); lx_pause_ms(2); }")
assert old in src, "k33: credit loop not found"
src = src.replace(old, new, 1)

old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w * 2)'
n = src.count(old2)
src = src.replace(old2, new2)
print("k33: edits applied", n)

exec(compile(src, "htc_poll_k33", "exec"), {"__name__": "htc_poll_k33"})
print("k33: done")
