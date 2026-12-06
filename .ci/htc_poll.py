import glob
import os

# Linux 7.0.14 ath10k/htc.c: ath10k_htc_connect_service() waits one HZ for the
# CONNECT_SERVICE response and returns -ETIMEDOUT without ever looking at the
# copy engines again.  On this port the control-response completion is not
# delivered by interrupt reliably (ath10k_htc_wait_target() already needs its
# own poll-all-CEs workaround to see the ready message), so the HTT connect
# response can sit in CE2 while the driver gives up.  Mirror the wait_target
# workaround: poll every CE once and wait a second time.
#
# mk-ath10k.py applies W/patches/*.patch automatically (W = wifi/lx); the
# icnss patch lives in wifi/lx/ath10k/patches and is passed explicitly, so the
# new patch has to go to wifi/lx/patches to be picked up.
_patch = r'''--- a/ath10k/htc.c
+++ b/ath10k/htc.c
@@ -1084,9 +1084,18 @@
 	/* wait for response */
 	time_left = wait_for_completion_timeout(&htc->ctl_resp,
 						ATH10K_HTC_CONN_SVC_TIMEOUT_HZ);
 	if (!time_left) {
-		ath10k_err(ar, "Service connect timeout\n");
-		return -ETIMEDOUT;
+		ath10k_err(ar, "Service connect timeout, polling..\n");
+
+		for (int _i = 0; _i < CE_COUNT; _i++)
+			ath10k_hif_send_complete_check(htc->ar, _i, 1);
+
+		time_left = wait_for_completion_timeout(&htc->ctl_resp,
+							ATH10K_HTC_CONN_SVC_TIMEOUT_HZ);
+		if (!time_left) {
+			ath10k_err(ar, "Service connect timeout again\n");
+			return -ETIMEDOUT;
+		}
 	}
 
 	/* we controlled the buffer creation, it's aligned */
'''

for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _w = os.path.join(_root, 'wifi/lx/patches')
    if not os.path.isdir(os.path.join(_root, 'wifi/lx')):
        continue
    os.makedirs(_w, exist_ok=True)
    _p = os.path.join(_w, 'zz-htc-poll.patch')
    open(_p, 'w').write(_patch)
    print('htc_poll:', _p)
