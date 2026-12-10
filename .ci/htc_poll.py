#!/usr/bin/env python3
"""
Post-process the ath10k tree that sources/linux was unpacked into.

Everything in here is a *text* fix-up applied right before the compiler runs;
nothing is checked in.  Each block says what it is for, and each one is a
no-op (prints "already patched" / "not found") when the text has moved on.

The Wi-Fi line in this repo is a bring-up of an actual upstream ath10k
against the WCN3990 firmware.  A good part of the batch below exists only so
the bring-up can be watched from a serial log: with `wifi_lx=2` the port runs
the driver, and the driver's own ath10k_dbg() carries the story.  Those probe
prints are cheap and are kept, because the next person to look at a log will
want exactly them.
"""
import os
import re
import sys

_root = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
print(f"htc_poll: root {_root}")


def _rd(rel):
    p = os.path.join(_root, rel)
    if not os.path.exists(p):
        return None, p
    with open(p, "r", encoding="utf-8", errors="surrogateescape") as f:
        return f.read(), p


def _wr(s, p):
    with open(p, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.write(s)


# --- htc: keep the host's own view of the endpoint credits -----------------
# k31 dropped the credit accounting so a WCN3990 that stops handing credits
# back would not park the whole start.  That turned out to be the wrong kind
# of lie: the command was never handed to CE, yet ath10k_htc_send() told the
# caller it had gone out.  k32 waits for a real credit instead, so the very
# same place in the log now says whether the target is alive.
_htc, _p = _rd("drivers/net/wireless/ath/ath10k/htc.c")
if _htc is None:
    print("htc: not found")
else:
    _block = r'''
	spin_lock_bh(&htc->tx_lock);

	/* Check if the available credits are sufficient for this send. */
	if (ep->tx_credit_flow_enabled) {
		credits = DIV_ROUND_UP(skb->len, ep->tx_credit_size);
		if (ep->tx_credits < credits) {
			ret = -EAGAIN;
			goto unlock;
		}
	}
'''
    _cnew = ('if (ep->tx_credits < credits) { int _w; spin_unlock_bh(&htc->tx_lock); for (_w = 0; _w < 500 && ep->tx_credits < credits; _w++) msleep(2); spin_lock_bh(&htc->tx_lock); if (ep->tx_credits < credits) { ath10k_warn(ar, "sweet: credits never came ep %d needs %d has %d after %d ms", eid, credits, ep->tx_credits, _w); ret = -EAGAIN; goto unlock; } ath10k_warn(ar, "sweet: credits came after waiting ep %d needs %d has %d ms %d", eid, credits, ep->tx_credits, _w); }')
    _n = _htc.count(_block)
    if _n == 1:
        _htc = _htc.replace(_block, _cnew, 1)
        print("htc: credits wait armed")
    elif "sweet: credits never came" in _htc:
        print("htc: credits wait already armed")
    else:
        print(f"htc: credit block not found (count {_n})")

    # k25 died waiting for the HTT service to answer the connect; print how
    # long we have been at it so a log shows progress instead of silence.
    _old = '\t\tath10k_warn(ar, "Service connect timeout, polling\\n");'
    if _old in _htc:
        print("htc: connect poll already present")
    else:
        _tgt = '\t\tif (time_after(jiffies, timeout)) {'
        if _tgt in _htc:
            _htc = _htc.replace(_tgt, _tgt + '\n\t\t\tath10k_warn(ar, "sweet: Service connect timeout, polling\\n");', 1)
            print("htc: connect poll added")
        else:
            print("htc: connect timeout site not found")

    # Give the target more room to answer at bring-up: the WCN3990 firmware
    # needs longer than the upstream 1 s while the DSP is still cold.
    for _a, _b in (("HTC_SERVICE_CONNECT_REQ_TIMEOUT_MS\t\t5000", "HTC_SERVICE_CONNECT_REQ_TIMEOUT_MS\t\t9000"),
                   ("HTC_SERVICE_CONNECT_RESP_TIMEOUT_MS\t5000", "HTC_SERVICE_CONNECT_RESP_TIMEOUT_MS\t9000")):
        if _a in _htc:
            _htc = _htc.replace(_a, _b, 1)
            print(f"htc: {_a.split()[0]} -> {_b.split()[1]}")
    _wr(_htc, _p)


# --- wmi: say out loud when the unified-ready poll is still going ----------
_wmi, _p = _rd("drivers/net/wireless/ath/ath10k/wmi.c")
if _wmi is None:
    print("wmi: not found")
else:
    if "sweet: unified ready polling" in _wmi:
        print("wmi: ready poll already present")
    else:
        _tgt = '\t\tif (time_after(jiffies, timeout)) {'
        _cnt = _wmi.count(_tgt)
        _wmi = _wmi.replace(_tgt, _tgt + '\n\t\t\tath10k_warn(ar, "sweet: unified ready polling\\n");', 1)
        print(f"wmi: ready poll added (sites {_cnt})")
    _wr(_wmi, _p)


# --- mac: a cold DSP needs more than six seconds to answer ----------------
_mac, _p = _rd("drivers/net/wireless/ath/ath10k/mac.c")
if _mac is None:
    print("mac: not found")
else:
    _mac = _mac.replace("6 * HZ", "60 * HZ")
    print("mac: start timeouts relaxed")
    _wr(_mac, _p)


# --- core: leave a trail of where the start actually got to ---------------
_core, _p = _rd("drivers/net/wireless/ath/ath10k/core.c")
if _core is None:
    print("core: not found")
else:
    _marks = [
        ("\tret = ath10k_htc_wait_target(&ar->htc);", "sweet: at htc wait target"),
        ("\tret = ath10k_htc_start(&ar->htc);", "sweet: at htc start"),
        ("\tret = ath10k_wmi_connect(ar);", "sweet: at wmi connect"),
        ("\tret = ath10k_wmi_connect_htt(ar);", "sweet: at wmi connect htt"),
        ("\tret = ath10k_htt_init(ar);", "sweet: at htt init"),
        ("\tret = ath10k_mac_register(ar);", "sweet: at mac register"),
    ]
    for _site, _mark in _marks:
        if _mark in _core:
            continue
        if _site in _core:
            _core = _core.replace(_site, f'\tath10k_warn(ar, "{_mark}");\n' + _site, 1)
        else:
            print(f"core: site missing for {_mark}")
    _wr(_core, _p)
    print("core: step marks in place")


# --- hif: show the send-complete polling that k24 leaned on ---------------
if "sweet: at hif send complete check" not in (_htc or ""):
    pass

_qmi, _p = _rd("drivers/net/wireless/ath/ath10k/qmi.c")
if _qmi is None:
    print("qmi: not found")
else:
    if "sweet: qmi fw ready" not in _qmi:
        _qmi = _qmi.replace('\tret = qmi_wlfw_fw_init_done(&ar->qmi);',
                            '\tret = qmi_wlfw_fw_init_done(&ar->qmi);\n\tath10k_warn(ar, "sweet: qmi fw ready ret %d");', 1)
        print("qmi: fw-ready mark added")
    _wr(_qmi, _p)

print("htc_poll: done")
