import subprocess

# k33 replaced the credit spin with lx_pause_ms() and the machine died in a
# watchdog stackshot (a core stopped answering IPIs for 10 ms), so that call is
# not safe from ath10k_htc_send.  Go back to the k32 body and only stretch the
# spin: 1 s instead of 100 ms, and report how long it actually took.
URL = ("https://raw.githubusercontent.com/2924000690-bit/"
       "raphael-ios26-kernel/a0056e6/.ci/htc_poll.py")

src = subprocess.check_output(["curl", "-sSL", "--max-time", "60", URL]).decode("utf-8")
print("k34: fetched htc_poll", len(src))

old = "_w < 100 && ep->tx_credits < credits"
new = "_w < 1000 && ep->tx_credits < credits"
assert old in src, "k34: credit loop not found"
src = src.replace(old, new, 1)

old2 = 'has %d", eid, credits, ep->tx_credits)'
new2 = 'has %d ms %d", eid, credits, ep->tx_credits, _w)'
n = src.count(old2)
src = src.replace(old2, new2)
print("k34: edits applied", n)

exec(compile(src, "htc_poll_k34", "exec"), {"__name__": "htc_poll_k34"})
print("k34: done")
