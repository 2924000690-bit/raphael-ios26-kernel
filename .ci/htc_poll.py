import glob
import os
import shutil

# Linux 7.0.14 ath10k: several waits rely on CE RX completions delivered as
# interrupts.  On this port the only reliable way to see a control message is
# to poll the copy engines (ath10k_htc_wait_target and the upstream
# ath10k_wmi_wait_for_service_ready workaround already do that).  Patch
# mk-ath10k.py so htc.c, wmi.c, htt.c and mac.c are edited right after the
# Linux source is extracted, before it is compiled.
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

    # WCN3990 never delivers the CE tx completions that return HTC credits.
    # After the first few WMI commands ep 2 reports "insufficient credits" and
    # every send returns -EAGAIN forever.  Keep the accounting but never block
    # the send; the CE ring still provides backpressure.
    _s = _htc.read_text()
    _cold = ('\tif (ep->tx_credits < credits) {\n'
             '\t\tath10k_dbg(ar, ATH10K_DBG_HTC,\n'
             '\t\t\t   "htc insufficient credits ep %d required %d available %d consume %d\\n",\n'
             '\t\t\t   eid, credits, ep->tx_credits, consume);\n'
             '\t\tret = -EAGAIN;\n'
             '\t\tgoto unlock;\n'
             '\t}\n')
    _cnew = ('\tif (ep->tx_credits < credits) {\n'
             '\t\t/* WCN3990: CE tx completions are not delivered, do not block */\n'
             '\t\tif (consume && ep->tx_credits > 0)\n'
             '\t\t\tep->tx_credits -= credits;\n'
             '\t\tgoto unlock;\n'
             '\t}\n')
    if _cold in _s:
        _htc.write_text(_s.replace(_cold, _cnew, 1))
        print('htc_poll: htc credits bypassed')
    else:
        print('htc_poll: htc credits pattern missing')

    _wmi = linux / 'ath10k' / 'wmi.c'
    _w = _wmi.read_text()
    _wold = ('int ath10k_wmi_wait_for_unified_ready(struct ath10k *ar)\n{\n'
             '\tunsigned long time_left;\n'
             '\n'
             '\ttime_left = wait_for_completion_timeout(&ar->wmi.unified_ready,\n'
             '\t\t\t\t\t\tWMI_UNIFIED_READY_TIMEOUT_HZ);\n'
             '\tif (!time_left)\n'
             '\t\treturn -ETIMEDOUT;\n'
             '\treturn 0;\n'
             '}\n')
    _wnew = ('int ath10k_wmi_wait_for_unified_ready(struct ath10k *ar)\n{\n'
             '\tunsigned long time_left;\n'
             '\tint _i;\n'
             '\n'
             '\ttime_left = wait_for_completion_timeout(&ar->wmi.unified_ready,\n'
             '\t\t\t\t\t\tWMI_UNIFIED_READY_TIMEOUT_HZ);\n'
             '\tif (!time_left) {\n'
             '\t\tint _ce;\n'
             '\t\tath10k_warn(ar, "failed to receive unified ready completion, polling..\\n");\n'
             '\t\tfor (_i = 0; _i < 30 && !time_left; _i++) {\n'
             '\t\t\tfor (_ce = 0; _ce < CE_COUNT; _ce++)\n'
             '\t\t\t\tath10k_hif_send_complete_check(ar, _ce, 1);\n'
             '\t\t\ttime_left = wait_for_completion_timeout(&ar->wmi.unified_ready, HZ / 10);\n'
             '\t\t}\n'
             '\t\tif (!time_left) {\n'
             '\t\t\tath10k_warn(ar, "unified ready polling timed out\\n");\n'
             '\t\t\treturn -ETIMEDOUT;\n'
             '\t\t}\n'
             '\t\tath10k_warn(ar, "unified ready received after polling\\n");\n'
             '\t}\n'
             '\treturn 0;\n'
             '}\n')
    if _wold in _w:
        _wmi.write_text(_w.replace(_wold, _wnew, 1))
        print('htc_poll: wmi patched', _wmi)
    else:
        print('htc_poll: wmi pattern missing')

    _htt = linux / 'ath10k' / 'htt.c'
    _h = _htt.read_text()
    _hold = ('\tstatus = wait_for_completion_timeout(&htt->target_version_received,\n'
             '\t\t\t\t\t     HTT_TARGET_VERSION_TIMEOUT_HZ);\n'
             '\tif (status == 0) {\n'
             '\t\tath10k_warn(ar, "htt version request timed out\\n");\n'
             '\t\treturn -ETIMEDOUT;\n'
             '\t}\n')
    _hnew = ('\tstatus = wait_for_completion_timeout(&htt->target_version_received,\n'
             '\t\t\t\t\t     HTT_TARGET_VERSION_TIMEOUT_HZ);\n'
             '\tif (status == 0) {\n'
             '\t\tint _i, _ce;\n'
             '\t\tath10k_warn(ar, "htt version request timed out, polling..\\n");\n'
             '\t\tfor (_i = 0; _i < 30 && status == 0; _i++) {\n'
             '\t\t\tfor (_ce = 0; _ce < CE_COUNT; _ce++)\n'
             '\t\t\t\tath10k_hif_send_complete_check(ar, _ce, 1);\n'
             '\t\t\tstatus = wait_for_completion_timeout(&htt->target_version_received, HZ / 10);\n'
             '\t\t}\n'
             '\t\tif (status == 0) {\n'
             '\t\t\tath10k_warn(ar, "htt version polling timed out\\n");\n'
             '\t\t\treturn -ETIMEDOUT;\n'
             '\t\t}\n'
             '\t\tath10k_warn(ar, "htt version received after polling\\n");\n'
             '\t}\n')
    if _hold in _h:
        _htt.write_text(_h.replace(_hold, _hnew, 1))
        print('htc_poll: htt patched', _htt)
    else:
        print('htc_poll: htt pattern missing')

    # mac.c: ath10k_start_scan waits 1 s for WMI_SCAN_EVENT_STARTED and then
    # aborts the scan.  On this port that event sits in a CE ring until the
    # caller gives up, so poll all copy engines before declaring the scan dead.
    _mac = linux / 'ath10k' / 'mac.c'
    _m = _mac.read_text()
    _mold = ('\tret = wait_for_completion_timeout(&ar->scan.started, 1 * HZ);\n'
             '\tif (ret == 0) {\n'
             '\t\tret = ath10k_scan_stop(ar);\n'
             '\t\tif (ret)\n'
             '\t\t\tath10k_warn(ar, "failed to stop scan: %d\\n", ret);\n'
             '\t\treturn -ETIMEDOUT;\n'
             '\t}\n')
    _mnew = ('\tret = wait_for_completion_timeout(&ar->scan.started, 1 * HZ);\n'
             '\tif (ret == 0) {\n'
             '\t\tint _i, _ce;\n'
             '\t\tath10k_warn(ar, "scan start timed out, polling..\\n");\n'
             '\t\tfor (_i = 0; _i < 30 && ret == 0; _i++) {\n'
             '\t\t\tfor (_ce = 0; _ce < CE_COUNT; _ce++)\n'
             '\t\t\t\tath10k_hif_send_complete_check(ar, _ce, 1);\n'
             '\t\t\tret = wait_for_completion_timeout(&ar->scan.started, HZ / 10);\n'
             '\t\t}\n'
             '\t}\n'
             '\tif (ret == 0) {\n'
             '\t\tret = ath10k_scan_stop(ar);\n'
             '\t\tif (ret)\n'
             '\t\t\tath10k_warn(ar, "failed to stop scan: %d\\n", ret);\n'
             '\t\treturn -ETIMEDOUT;\n'
             '\t}\n')
    _changed = False
    if _mold in _m:
        _m = _m.replace(_mold, _mnew, 1)
        _changed = True
        print('htc_poll: mac scan start patched', _mac)
    else:
        print('htc_poll: mac scan start pattern missing')

    _mold2 = ('\tret = wait_for_completion_timeout(&ar->scan.completed, 3 * HZ);\n'
              '\tif (ret == 0) {\n'
              '\t\tath10k_warn(ar, "failed to receive scan abortion completion: timed out\\n");\n'
              '\t\tret = -ETIMEDOUT;\n'
              '\t} else if (ret > 0) {\n'
              '\t\tret = 0;\n'
              '\t}\n')
    _mnew2 = ('\tret = wait_for_completion_timeout(&ar->scan.completed, 3 * HZ);\n'
              '\tif (ret == 0) {\n'
              '\t\tint _i, _ce;\n'
              '\t\tath10k_warn(ar, "scan abortion timed out, polling..\\n");\n'
              '\t\tfor (_i = 0; _i < 30 && ret == 0; _i++) {\n'
              '\t\t\tfor (_ce = 0; _ce < CE_COUNT; _ce++)\n'
              '\t\t\t\tath10k_hif_send_complete_check(ar, _ce, 1);\n'
              '\t\t\tret = wait_for_completion_timeout(&ar->scan.completed, HZ / 10);\n'
              '\t\t}\n'
              '\t}\n'
              '\tif (ret == 0) {\n'
              '\t\tath10k_warn(ar, "failed to receive scan abortion completion: timed out\\n");\n'
              '\t\tret = -ETIMEDOUT;\n'
              '\t} else if (ret > 0) {\n'
              '\t\tret = 0;\n'
              '\t}\n')
    if _mold2 in _m:
        _m = _m.replace(_mold2, _mnew2, 1)
        _changed = True
        print('htc_poll: mac scan abort patched', _mac)
    else:
        print('htc_poll: mac scan abort pattern missing')
    if _changed:
        _mac.write_text(_m)
        print('htc_poll: mac.c written', _mac)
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

# Bergamota 0155 turns hfs_mark_inconsistent() into a printf macro.  The kernel
# log lives on the same HFS volume, so every flag re-enters HFS through the log
# write and prints again: 1494 -> 9897 -> 17275 lines per boot until the 4 MB
# ring holds nothing but SWEET HFSINC (no ath10k lines left).  Drop the print;
# dxb applies *.patch after *.sh, so zzz- sorts past zz-bergamota-0155.
_src = os.path.abspath('.ci/zzz-hfsinc-once.patch')
_pdir = os.path.abspath('dxb/patches/26.0')
if os.path.isdir(_pdir) and os.path.exists(_src):
    shutil.copyfile(_src, os.path.join(_pdir, 'zzz-hfsinc-once.patch'))
    print('htc_poll: staged hfsinc patch')
else:
    print('htc_poll: hfsinc patch not staged', _src, _pdir)
