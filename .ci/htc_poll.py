import glob
import os

# Linux 7.0.14 ath10k/htc.c: ath10k_htc_connect_service() waits one HZ for the
# CONNECT_SERVICE response and returns -ETIMEDOUT without looking at the copy
# engines again.  The control-response completion is not interrupt-reliable on
# this port (ath10k_htc_wait_target() needs its own poll-all-CEs workaround to
# see the ready message), so the HTT connect response can sit in CE2 while the
# driver gives up.  Patch mk-ath10k.py so htc.c is edited right after the Linux
# source is extracted, before it is compiled.
_block = r'''    _htc = linux / 'ath10k' / 'htc.c'
    _s = _htc.read_text()
    _old = '\t\tath10k_err(ar, "Service connect timeout\\n");\n\t\treturn -ETIMEDOUT;\n'
    _new = ('\t\tath10k_err(ar, "Service connect timeout, polling..\\n");\n'
            '\n'
            '\t\tfor (int _i = 0; _i < CE_COUNT; _i++)\n'
            '\t\t\tath10k_hif_send_complete_check(htc->ar, _i, 1);\n'
            '\n'
            '\t\ttime_left = wait_for_completion_timeout(&htc->ctl_resp,\n'
            '\t\t\t\t\t\t\tATH10K_HTC_CONN_SVC_TIMEOUT_HZ);\n'
            '\t\tif (!time_left) {\n'
            '\t\t\tath10k_err(ar, "Service connect timeout again\\n");\n'
            '\t\t\treturn -ETIMEDOUT;\n'
            '\t\t}\n')
    if _old in _s:
        _htc.write_text(_s.replace(_old, _new, 1))
        print('htc_poll: patched', _htc)
    else:
        print('htc_poll: pattern missing in', _htc)
'''

for _root in sorted(glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    _s = open(_mk).read()
    _anchor = "    objdir = B / 'obj'; objdir.mkdir(exist_ok=True)\n"
    if 'htc_poll: patched' not in _s and _anchor in _s:
        _s = _s.replace(_anchor, _block + _anchor, 1)
        print('htc_poll: hook installed in', _mk)
    # make the annotation handler print the first lines of any exception, so a
    # failed download or a rejected patch is visible without the Actions log
    _s = _s.replace("if 'error:' in line or 'Error' in line:", 'if True:')
    open(_mk, 'w').write(_s)
