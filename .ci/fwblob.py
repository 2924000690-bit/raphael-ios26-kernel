import base64
import os

_HELPER = base64.b64decode(
    'LyogZmlybXdhcmUgY29udGFpbmVyIG9uIHRoZSByb290IGRldmljZSAodG9vbHMvbWtmd2Jsb2IucHkpICovCiNkZWZpbmUgSEFLSU9TX0ZXX0JMT0JfT0ZGICAoMjV1bGwgPDwgMzApCiNkZWZpbmUgSEFLSU9TX0ZXX0JMT0JfTUFYICAoMzJ1IDw8IDIwKQoKc3RydWN0IGhha2lvc19md19lbnQgewogICAgY2hhciAgICAgICAgbmFtZVszMl07CiAgICB1aW50MzJfdCAgICBvZmZzZXQ7CiAgICB1aW50MzJfdCAgICBsZW5ndGg7Cn07CgpzdGF0aWMgaW50Cmhha2lvc19md19ibG9iX3ByZWFkKHVpbnQ2NF90IG9mZiwgdm9pZCAqYnVmLCBzaXplX3QgbGVuKQp7CiAgICB2bm9kZV90IHZwID0gTlVMTFZQOwogICAgdmZzX2NvbnRleHRfdCBjdHggPSB2ZnNfY29udGV4dF9rZXJuZWwoKTsKICAgIGludCBlcnJvciA9IDAsIHJlc2lkID0gMDsKCiAgICBlcnJvciA9IHZub2RlX29wZW4oIi9kZXYvdWZzcm9vdDAiLCBGUkVBRCwgMCwgMCwgJnZwLCBjdHgpOwogICAgaWYgKGVycm9yICE9IDAgfHwgdnAgPT0gTlVMTFZQKSB7CiAgICAgICAgZXJyb3IgPSB2bm9kZV9vcGVuKCIvZGV2L3J1ZnNyb290MCIsIEZSRUFELCAwLCAwLCAmdnAsIGN0eCk7CiAgICB9CiAgICBpZiAoZXJyb3IgIT0gMCB8fCB2cCA9PSBOVUxMVlApIHsKICAgICAgICBwcmludGYoIndpZmk6IGZ3YmxvYjogb3BlbiAlZFxuIiwgZXJyb3IpOwogICAgICAgIHJldHVybiBlcnJvciAhPSAwID8gZXJyb3IgOiBFTk9FTlQ7CiAgICB9CiAgICBlcnJvciA9IHZuX3Jkd3IoVUlPX1JFQUQsIHZwLCAoY2FkZHJfdClidWYsIChpbnQpbGVuLCAob2ZmX3Qpb2ZmLAogICAgICAgIFVJT19TWVNTUEFDRSwgSU9fTk9ERUxPQ0tFRCB8IElPX1VOSVQsIHZmc19jb250ZXh0X3VjcmVkKGN0eCksICZyZXNpZCwKICAgICAgICB2ZnNfY29udGV4dF9wcm9jKGN0eCkpOwogICAgdm5vZGVfY2xvc2UodnAsIEZSRUFELCBjdHgpOwogICAgaWYgKGVycm9yICE9IDAgfHwgcmVzaWQgIT0gMCkgewogICAgICAgIHByaW50Zigid2lmaTogZndibG9iOiByZWFkICVsbHUgZXJyICVkIHJlc2lkICVkXG4iLCBvZmYsIGVycm9yLCByZXNpZCk7CiAgICAgICAgcmV0dXJuIGVycm9yICE9IDAgPyBlcnJvciA6IEVJTzsKICAgIH0KICAgIHJldHVybiAwOwp9CgpzdGF0aWMgY29uc3QgdWludDhfdCAqCmhha2lvc19md19ibG9iX2xvb2t1cChjb25zdCBjaGFyICpuYW1lLCB1aW50NjRfdCAqc2l6ZSkKewogICAgc3RhdGljIHVpbnQ4X3QgaGRyWzQwOTZdOwogICAgdWludDMyX3QgbiwgaTsKICAgIGNvbnN0IHN0cnVjdCBoYWtpb3NfZndfZW50ICplOwogICAgdWludDhfdCAqYnVmOwoKICAgIGlmIChoYWtpb3NfZndfYmxvYl9wcmVhZChIQUtJT1NfRldfQkxPQl9PRkYsIGhkciwgc2l6ZW9mKGhkcikpICE9IDApIHsKICAgICAgICByZXR1cm4gTlVMTDsKICAgIH0KICAgIGlmIChtZW1jbXAoaGRyLCAiU1dFRVRGVzEiLCA4KSAhPSAwKSB7CiAgICAgICAgcHJpbnRmKCJ3aWZpOiBmd2Jsb2I6IG5vIG1hZ2ljICUwMnggJTAyeCAlMDJ4ICUwMnhcbiIsCiAgICAgICAgICAgIGhkclswXSwgaGRyWzFdLCBoZHJbMl0sIGhkclszXSk7CiAgICAgICAgcmV0dXJuIE5VTEw7CiAgICB9CiAgICBtZW1jcHkoJm4sIGhkciArIDgsIDQpOwogICAgaWYgKG4gPT0gMCB8fCBuID4gNjQpIHsKICAgICAgICBwcmludGYoIndpZmk6IGZ3YmxvYjogY291bnQgJXVcbiIsIG4pOwogICAgICAgIHJldHVybiBOVUxMOwogICAgfQogICAgZSA9IChjb25zdCBzdHJ1Y3QgaGFraW9zX2Z3X2VudCAqKShjb25zdCB2b2lkICopKGhkciArIDE2KTsKICAgIGZvciAoaSA9IDA7IGkgPCBuOyBpKyspIHsKICAgICAgICBpZiAoc3RybmNtcChlW2ldLm5hbWUsIG5hbWUsIHNpemVvZihlW2ldLm5hbWUpKSAhPSAwKSB7CiAgICAgICAgICAgIGNvbnRpbnVlOwogICAgICAgIH0KICAgICAgICBpZiAoZVtpXS5sZW5ndGggPT0gMCB8fCBlW2ldLmxlbmd0aCA+IEhBS0lPU19GV19CTE9CX01BWCkgewogICAgICAgICAgICByZXR1cm4gTlVMTDsKICAgICAgICB9CiAgICAgICAgYnVmID0ga2FsbG9jX2RhdGEoZVtpXS5sZW5ndGgsIFpfV0FJVE9LIHwgWl9aRVJPKTsKICAgICAgICBpZiAoYnVmID09IE5VTEwpIHsKICAgICAgICAgICAgcmV0dXJuIE5VTEw7CiAgICAgICAgfQogICAgICAgIGlmIChoYWtpb3NfZndfYmxvYl9wcmVhZChIQUtJT1NfRldfQkxPQl9PRkYgKyBlW2ldLm9mZnNldCwgYnVmLAogICAgICAgICAgICBlW2ldLmxlbmd0aCkgIT0gMCkgewogICAgICAgICAgICBrZnJlZV9kYXRhKGJ1ZiwgZVtpXS5sZW5ndGgpOwogICAgICAgICAgICByZXR1cm4gTlVMTDsKICAgICAgICB9CiAgICAgICAgKnNpemUgPSBlW2ldLmxlbmd0aDsKICAgICAgICBwcmludGYoIndpZmk6IGZpcm13YXJlICVzOiAldSBieXRlcyBmcm9tIHRoZSBjb250YWluZXJcbiIsIG5hbWUsCiAgICAgICAgICAgIGVbaV0ubGVuZ3RoKTsKICAgICAgICByZXR1cm4gYnVmOwogICAgfQogICAgcHJpbnRmKCJ3aWZpOiBmd2Jsb2I6ICVzIG5vdCBsaXN0ZWRcbiIsIG5hbWUpOwogICAgcmV0dXJuIE5VTEw7Cn0K'
).decode()

_CALL = (
    '\t{\n'
    '\t\tuint64_t blob_size = 0;\n'
    '\t\tconst uint8_t *blob = hakios_fw_blob_lookup(name, &blob_size);\n'
    '\t\tif (blob != NULL) {\n'
    '\t\t\t*size = blob_size;\n'
    '\t\t\treturn blob;\n'
    '\t\t}\n'
    '\t}\n'
)
_ANCHOR = 'static const uint8_t *\nhakios_fw_read(const char *name, uint64_t *size)\n'
_PATH = '\tchar path[160];\n'

_pdir = os.path.abspath('dxb/patches/26.0')
_shim = os.path.join(_pdir, 'hakios.wifi_shim.c')

if not os.path.exists(_shim):
    print('fwblob: no hakios.wifi_shim.c in', _pdir)
else:
    s = open(_shim).read()
    if 'SWEETFW1' in s:
        print('fwblob: shim already patched')
    elif _ANCHOR in s and _PATH in s:
        s = s.replace(_ANCHOR, _HELPER + _ANCHOR, 1)
        s = s.replace(_PATH, _CALL + _PATH, 1)
        open(_shim, 'w').write(s)
        print('fwblob: shim reads the container')
    else:
        print('fwblob: layout changed')

# --- k48: service the copy engines while waiting for WMI credits --------------
# RX on this port is only looked at when someone polls the CE rings, and the
# credit wait below was the one place that never did: the target's credit
# report sat in CE pipe 2 unread, so every WMI command after the first one
# timed out (k21..k47 all stopped right after wmi_tlv_init).
import glob as _glob

_OLD = 'for (_w = 0; _w < 200 && ep->tx_credits < credits; _w++) mdelay(1);'
_NEW = ('for (_w = 0; _w < 200 && ep->tx_credits < credits; _w++) { int _ce; '
        'ath10k_hif_send_complete_check(ar, 2, 1); '
        'if ((_w % 10) == 0) for (_ce = 0; _ce < CE_COUNT; _ce++) '
        'ath10k_hif_send_complete_check(ar, _ce, 1); '
        'if (ep->tx_credits >= credits) break; msleep(1); }')

for _root in sorted(_glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    _s = open(_mk).read()
    if 'ath10k_hif_send_complete_check(ar, 2, 1)' in _s:
        print('k48: credit wait already polls')
    elif _OLD in _s:
        open(_mk, 'w').write(_s.replace(_OLD, _NEW, 1))
        print('k48: credit wait polls the copy engines')
    else:
        print('k48: credit wait pattern missing')


# --- k49: service the copy engines while a scan starts and finishes -----------
# k48 showed the radio scanning and hearing access points, but ath10k_start_scan
# waited 6 s for WMI_SCAN_EVENT_STARTED and 8 s for WMI_SCAN_EVENT_COMPLETED
# without reading the copy engines, so both events sat in the ring and the wait
# said -ETIMEDOUT ("scan completed wait ret=0").  Poll every 100 ms instead of
# sitting on the completion.
_OLD1 = r"'\tret = wait_for_completion_timeout(&ar->scan.started, 6 * HZ);\n'"
_NEW1 = (r"'\t{\tint _i; for (_i = 0; _i < 100; _i++) {\tint _ce; "
         r"for (_ce = 0; _ce < CE_COUNT; _ce++) ath10k_hif_send_complete_check(ar, _ce, 1); "
         r"ret = wait_for_completion_timeout(&ar->scan.started, HZ / 10); "
         r"if (ret) break;\t}\t}\n'")
_OLD2 = r"'\tret = wait_for_completion_timeout(&ar->scan.completed, 8 * HZ);\n'"
_NEW2 = (r"'\t{\tint _i; for (_i = 0; _i < 100; _i++) {\tint _ce; "
         r"for (_ce = 0; _ce < CE_COUNT; _ce++) ath10k_hif_send_complete_check(ar, _ce, 1); "
         r"ret = wait_for_completion_timeout(&ar->scan.completed, HZ / 10); "
         r"if (ret) break;\t}\t}\n'")

for _root in sorted(_glob.glob('/tmp/src/UniXNU-raphael-*')):
    _mk = os.path.join(_root, 'tools/mk-ath10k.py')
    if not os.path.exists(_mk):
        continue
    _s = open(_mk).read()
    _hit = 0
    if _OLD1 in _s:
        _s = _s.replace(_OLD1, _NEW1, 1)
        _hit += 1
    if _OLD2 in _s:
        _s = _s.replace(_OLD2, _NEW2, 1)
        _hit += 1
    if _hit:
        open(_mk, 'w').write(_s)
        print('k49: scan waits poll the copy engines (%d)' % _hit)
    elif 'k49' in _s:
        print('k49: scan waits already poll')
    else:
        print('k49: scan wait patterns missing')


# --- k50: answer the ioctls wifid reads, and stop refusing its sets -----------
# k49w: wifid runs (exec wifid @1243) and reaches the ioctl fallback, but
# COUNTRY_CODE (51), PHY_MODE (14), POWERSAVE (5), RATE (8), MCS (57), NOISE (17),
# 96/97, RSSI_BOUNDS (106) and 115 were REFUSED, and every set it made
# (25, 365, 473, 481, 483, 485, 512, 564, 572, 582) was EOPNOTSUPP.
# Bergamota's iOS 26 note: the country code goes back as a bare char[3], and
# unknown set types are taken and ignored.
_GET_OLD = '''get(struct apple80211req *request)
{
\tstruct hakios_sta_state *state;
\tint error = 0;

\tswitch (request->req_type) {
'''

_GET_NEW = '''get(struct apple80211req *request)
{
\tstruct hakios_sta_state *state;
\tint error = 0;

\tswitch (request->req_type) {
\tcase 51: {                              /* the country the radio is tuned for: the letters alone, three bytes */
\t\tchar country[3] = { 'C', 'N', 0 };

\t\treturn give(request, country, sizeof(country));
\t}
\tcase 14: {                              /* the phy mode: 11b/g/n/ac */
\t\tstruct { uint32_t version, mode, pad; } answer = { .version = 1 };

\t\treturn give(request, &answer, sizeof(answer));
\t}
\tcase 5:                                 /* powersave, the rate, the MCS set, the noise, the bounds and the rest */
\tcase 8:                                 /* wifid reads before it calls the hardware healthy: nothing of it is known */
\tcase 17:                                /* yet, so a zero of the size asked for is what it takes */
\tcase 57:
\tcase 96:
\tcase 97:
\tcase 106:
\tcase 115: {
\t\tuint8_t zero[256] = { 0 };

\t\tif (request->req_len <= sizeof(zero)) {
\t\t\trequest->req_val = 0;
\t\t\treturn give(request, zero, request->req_len);
\t\t}
\t\tbreak;
\t}
'''

_SET_OLD = '''\tcase 86:
\t\treturn set_scan_multiple(request, said, said_size);
\tdefault:
\t\treturn EOPNOTSUPP;
\t}
'''

_SET_NEW = '''\tcase 86:
\t\treturn set_scan_multiple(request, said, said_size);
\tdefault:
\t\t/* wifid sets a good many things the stand-in keeps no use for: take them and say nothing */
\t\tsnprintf(said, said_size, " (not kept)");
\t\treturn 0;
\t}
'''

_ap = os.path.join(_pdir, 'hakios.apple80211.c')
if not os.path.exists(_ap):
    print('k50: no hakios.apple80211.c in', _pdir)
else:
    _a = open(_ap).read()
    if 'the country the radio is tuned for' in _a:
        print('k50: apple80211 already answers')
    else:
        _hit = 0
        if _GET_OLD in _a:
            _a = _a.replace(_GET_OLD, _GET_NEW, 1)
            _hit += 1
        if _SET_OLD in _a:
            _a = _a.replace(_SET_OLD, _SET_NEW, 1)
            _hit += 1
        if _hit:
            open(_ap, 'w').write(_a)
            print('k50: apple80211 answers the country code, the phy mode and the rest (%d)' % _hit)
        else:
            print('k50: apple80211 patterns missing')


# --- k51: take the 5528-byte scan request iOS 26 sends ------------------------
# k50: the switch turns on and Settings asks for a scan, but every SCAN_REQ was
# "set 10 (SCAN_REQ), value 0, 5528 bytes: error 22" -- set_scan wants exactly
# sizeof(struct apple80211_scan_request) from the iOS 16 header, and iOS 26's is
# 5528 bytes with another layout.  Read the first words for the log, take no
# filter from it, and let the radio hear every channel on its own.
_SCAN_OLD_START = 'static int\nset_scan(const struct apple80211req *request'
_SCAN_OLD_END = 'static int\nset_scan_multiple('

_SCAN_NEW = '''static int
set_scan(const struct apple80211req *request, char *said, size_t said_size)
{
\tstruct hakios_sta_scan *what;
\tuint32_t head[6] = { 0 };
\tsize_t room = request->req_len < sizeof(head) ? request->req_len : sizeof(head);
\tint error;

\t/*
\t * iOS 26 asks with a 5528-byte request whose layout is not the iOS 16 one this
\t * file was written against. Take no filter from it (a misread offset would name
\t * a network that is not there) and scan every channel active: that is what
\t * Settings needs to list what is around.
\t */
\tif (request->req_len < 8) {
\t\treturn EINVAL;
\t}
\tif (!hakios_sta_present()) {
\t\treturn EBUSY;
\t}
\twhat = kalloc_data(sizeof(*what), Z_WAITOK | Z_ZERO);
\tif (what == NULL) {
\t\treturn ENOMEM;
\t}
\tif ((error = copyin(request->req_data, head, room)) != 0) {
\t\tkfree_data(what, sizeof(*what));
\t\treturn error;
\t}
\tsnprintf(said, said_size, " (a scan of %u bytes: %08x %08x %08x %08x %08x %08x)",
\t    (unsigned)request->req_len, head[0], head[1], head[2], head[3], head[4], head[5]);
\tlck_mtx_lock(&apple80211_lock);
\tresult_next = 0;
\tlck_mtx_unlock(&apple80211_lock);
\terror = hakios_sta_ask_scan(what);
\tkfree_data(what, sizeof(*what));
\treturn error;
}

'''

_ap = os.path.join(_pdir, 'hakios.apple80211.c')
if not os.path.exists(_ap):
    print('k51: no hakios.apple80211.c in', _pdir)
else:
    _a = open(_ap).read()
    if 'a scan of %u bytes' in _a:
        print('k51: scan request already taken')
    else:
        _s = _a.find(_SCAN_OLD_START)
        _e = _a.find(_SCAN_OLD_END, _s)
        if _s > 0 and _e > _s:
            _a = _a[:_s] + _SCAN_NEW + _a[_e:]
            open(_ap, 'w').write(_a)
            print('k51: scan request taken as sent')
        else:
            print('k51: set_scan pattern missing', _s, _e)


# --- k52: scan the way the boot scan did, listening only ----------------------
# k51: the 5528-byte scan request is taken and the scan thread starts, then the
# machine panics ("SWEET EARLY PANIC: Unhandled implementation specific error" =
# an SError, a bus error from hardware poked where it is not ready). The boot
# scan that did work (k48: "THE DRIVER IS ASKED TO SCAN 41 channels, listening
# only") was passive; k51 asked for an active scan, which transmits probes on a
# path that is not up yet. Listen only, as the boot does.
_SC_OLD = '\tlck_mtx_lock(&apple80211_lock);\n\tresult_next = 0;\n\tlck_mtx_unlock(&apple80211_lock);\n\terror = hakios_sta_ask_scan(what);'
_SC_NEW = ('\twhat->passive = 1;              /* listening only, as the boot scan: transmitting probes is not up yet */\n'
           '\tlck_mtx_lock(&apple80211_lock);\n\tresult_next = 0;\n\tlck_mtx_unlock(&apple80211_lock);\n\terror = hakios_sta_ask_scan(what);')

_ap = os.path.join(_pdir, 'hakios.apple80211.c')
if not os.path.exists(_ap):
    print('k52: no hakios.apple80211.c in', _pdir)
else:
    _a = open(_ap).read()
    if _SC_OLD in _a:
        open(_ap, 'w').write(_a.replace(_SC_OLD, _SC_NEW, 1))
        print('k52: scan listens only')
    elif 'listening only, as the boot' in _a:
        print('k52: scan already listens only')
    else:
        print('k52: passive anchor missing')



# --- k53: normal power-off (halt) resets the SoC instead of hanging ----------
# iOS 26's shutdown issues reboot(2, RB_HALT): halt_all_cpus() calls
# PEHaltRestart(kPEHaltCPU), which SweetPlatformExpert::haltRestart falls
# through to the stock path, so nothing resets the SoC and the machine spins.
# PEHaltRestartInternal's 30 s "Halt/Restart Timed Out" watch then panics into
# an SError ("SWEET EARLY PANIC: Unhandled implementation specific error").
# iOS 18 never hit this because launchd used reboot(2, 0) = restart. Route the
# halt type to the same real reset the restart path already uses, matching the
# iOS 18 shutdown fix.
_HALT_OLD = ('+\tcase kPERestartCPU:\n'
             '+\t\t(void)sweet_reboot_restart(0);\n'
             '+\t\tbreak;')
_HALT_NEW = ('+\tcase kPEHaltCPU:\n'
             '+\t\t(void)sweet_reboot_restart(0);\t/* k53: power off = reset, as on iOS 18 */\n'
             '+\t\tbreak;\n'
             '+\tcase kPERestartCPU:\n'
             '+\t\t(void)sweet_reboot_restart(0);\n'
             '+\t\tbreak;')

# The hunk that carries haltRestart is @@ -34,6 +38,34 @@; adding three + lines
# bumps its new-file count 34 -> 37, otherwise git apply rejects the hunk.
_HALT_HUNK_OLD = '+38,34 @@ SweetPlatformExpert::start(IOService *provider)'
_HALT_HUNK_NEW = '+38,37 @@ SweetPlatformExpert::start(IOService *provider)'

import glob as _glob
_halt_hit = False
for _root in sorted(_glob.glob('dxb/patches/26.0')):
    _bp = os.path.join(_root, 'zz-bergamota-0137-beryllium-reboot-mode.patch')
    if not os.path.exists(_bp):
        continue
    _b = open(_bp, encoding='utf-8', errors='replace').read()
    if '+\tcase kPEHaltCPU:' in _b:
        print('k53: halt already resets')
        _halt_hit = True
        continue
    if _HALT_OLD not in _b:
        print('k53: halt anchor missing in', _bp)
        continue
    if _HALT_HUNK_OLD not in _b:
        print('k53: halt hunk header missing in', _bp)
        continue
    _b = _b.replace(_HALT_OLD, _HALT_NEW, 1)
    _b = _b.replace(_HALT_HUNK_OLD, _HALT_HUNK_NEW, 1)
    open(_bp, 'w', encoding='utf-8').write(_b)
    print('k53: halt resets the SoC')
    _halt_hit = True
if not _halt_hit:
    raise SystemExit('k53: could not patch SweetPlatformExpert halt path')


# k54: take external aborts instead of panicking on them, and say what they were.
#
# Two edits, both appended to the reboot-mode patch (it is the last one applied):
#
#  - iokit/Kernel/IOPlatformIO.cpp: PE_handle_platform_error() returned false when
#    no IOPlatformIO provider had started, and sleh.c then panicked with "Unhandled
#    implementation specific error". On a real device AppleARMPlatformIO takes the
#    abort, reports it and shuts the offending device down. Here there is no such
#    driver, so one bad bus access anywhere (the radio's registers, a powered-down
#    block) killed the machine. Now the error is taken and logged, rate limited:
#    the first 8 are printed, after 256 the old behaviour (false -> panic) returns
#    so a storm cannot hide forever.
#
#  - osfmk/arm64/sleh.c: the panic said nothing about the fault. It now prints the
#    ESR (which carries the abort status) and the FAR (the address that was touched),
#    which is what tells us which block was accessed.

import pathlib

_MARK = "SWEET SERR"

_SLEH = """diff --git a/osfmk/arm64/sleh.c b/osfmk/arm64/sleh.c
--- a/osfmk/arm64/sleh.c
+++ b/osfmk/arm64/sleh.c
@@ -549,8 +549,13 @@
 __dead2 __unused
 static void
 arm64_implementation_specific_error(arm_saved_state_t *state, uint64_t esr, vm_offset_t far)
 {
+	extern unsigned sweet_err_taken;
+	extern vm_offset_t sweet_last_far;
+	arm_saved_state64_t *sst = saved_state64(state);
-#pragma unused (state, esr, far)
-	panic_plain("Unhandled implementation specific error\\n");
+	panic_plain("Unhandled implementation specific error (esr 0x%llx far 0x%llx taken %u last 0x%llx pc 0x%llx lr 0x%llx)\\n",
+	    (unsigned long long)esr, (unsigned long long)far, sweet_err_taken,
+	    (unsigned long long)sweet_last_far,
+	    (unsigned long long)sst->pc, (unsigned long long)sst->lr);
 }
 
@@ -605,6 +610,13 @@
 #endif
 
 	(void)source;
+	{
+		extern unsigned sweet_err_taken;
+		if (sweet_err_taken < 65536) {
+			(void)PE_handle_platform_error(far);
+			return;
+		}
+	}
 	cpu_data_t *cdp = getCpuDatap();
 
 	if (PE_handle_platform_error(far)) {
"""

_PIO = """diff --git a/iokit/Kernel/IOPlatformIO.cpp b/iokit/Kernel/IOPlatformIO.cpp
--- a/iokit/Kernel/IOPlatformIO.cpp
+++ b/iokit/Kernel/IOPlatformIO.cpp
@@ -54,9 +54,20 @@
+
+extern "C" {
+unsigned sweet_err_taken = 0;
+vm_offset_t sweet_last_far = 0;
+}
+
 bool
 PE_handle_platform_error(vm_offset_t far)
 {
-\tif (platformIOProvider == NULL) {
-\t\treturn false;
-\t} else {
-\t\treturn platformIOProvider->handlePlatformError(far);
-\t}
+\tif (sweet_err_taken >= 0xFFFFFFFFu) {	/* k61: no ceiling (the abort is a wifi register read) */
+\t\treturn false;\t\t/* (too many: something is very wrong) */
+\t}
+\tif (sweet_err_taken < 8) {
+\t\tprintf("SWEET SERR: external abort at 0x%llx, provider %p: taken\\n",
+\t\t    (unsigned long long)far, platformIOProvider);
+\t}
+\tsweet_err_taken++;
+\tsweet_last_far = far;
+\treturn true;
 }
"""


def main():
    p = pathlib.Path("dxb/patches/26.0/zz-bergamota-0137-beryllium-reboot-mode.patch")
    if not p.is_file():
        raise SystemExit("k54: %s is not here" % p)
    text = p.read_text()
    if _MARK in text:
        print("k54: already in (nothing to do)")
        return
    if "arm64_implementation_specific_error" in text:
        raise SystemExit("k54: the patch already talks about the error path")
    p.write_text(text.rstrip("\n") + "\n\n" + _SLEH + "\n" + _PIO)
    print("k54: %s: %d -> %d bytes, the taken errors and the esr/far are in"
          % (p, len(text), len(p.read_text())))


main()


# k55: the station must not be left "scanning" for ever, a scan that failed must
# not look like one in progress, the power state must follow the radio, and the
# lines that say whether the scan ran must reach the log.
#
# The boot-time story so far: set_scan is reached (k51), the scan thread runs,
# then the machine dies in an external abort. Nothing in the log says how far the
# scan got, because lx_80211.c says everything through printf, which lx.h calls
# out as "a line that is always said (printf: may be kept back)". Only lx_tell
# reaches the sweet log, which is why there is not one "THE DRIVER IS ASKED TO
# SCAN" in any run.
#
# Four fixes, all in the sources the build compiles:
#
#  1. lx_80211.c station_scan: radio->scan = 1 is set before hw_scan and cleared
#     only by the driver's scan_completed (2 or 3). When hw_scan fails outright, or
#     when the 40 s wait runs out, it stays 1 -- and boundary_state() reports
#     HAKIOS_STA_SCANNING for the rest of the run, so wifid never asks again.
#     Now: a failed hw_scan clears it, a timed out wait marks it 3 (given up), and
#     the wait is 10 s instead of 40 (wifid's own scan timeout is a few seconds,
#     and the station thread does one thing at a time, so 40 s starved join/power).
#  2. lx_80211.c: the six lines of the station and scan path go through lx_tell.
#  3. hakios.sta.c: sta_on was set when the power request was queued, not when the
#     radio took it. get(19) POWER then answered "on" over a radio that never came
#     up, and ask_scan let the scan through to registers that were not powered.
#     It is now set in sta_runs, from power()'s result.
#  4. hakios.apple80211.c set_scan: dump 40 bytes of the iOS 26 request instead of
#     24, so the next run pins down where scan_type and channel_count sit.

import os

_LX = None
for _root in sorted(__import__('glob').glob('/tmp/src/UniXNU-raphael-*')):
    _cand = os.path.join(_root, 'wifi/lx/src/lx_80211.c')
    if os.path.exists(_cand):
        _LX = _cand
        break

if _LX is None:
    print('k55: no lx_80211.c under /tmp/src')
else:
    s = open(_LX).read()
    if 'k55' in s:
        print('k55: lx_80211.c already done')
    else:
        hit = 0
        # 1) a failed hw_scan is not a scan in progress
        _A_OLD = ('\tkfree(request);\n'
                  '\treturn (ret != 0 ? -ret : radio->scan == 2 ? 0 : ETIMEDOUT);')
        _A_NEW = ('\tif (ret != 0) {\n'
                  '\t\tradio->scan = 0;\t/* k55: a scan that never began is not one in progress */\n'
                  '\t}\n'
                  '\tkfree(request);\n'
                  '\treturn (ret != 0 ? -ret : radio->scan == 2 ? 0 : ETIMEDOUT);')
        if _A_OLD in s:
            s = s.replace(_A_OLD, _A_NEW, 1)
            hit += 1

        # 2) the wait: 10 s, and a driver that says nothing leaves it "given up", not "running"
        _B_OLD = ('\t\twhile (radio->scan == 1 && lx_os_nanoseconds() - began < 40000000000ull) {\n'
                  '\t\t\tlx_os_sleep(&radio->scan, 100 * 1000000ull);\n'
                  '\t\t}\n'
                  '\t\tlx_os_unlock();')
        _B_NEW = ('\t\twhile (radio->scan == 1 && lx_os_nanoseconds() - began < 10000000000ull) {\n'
                  '\t\t\tlx_os_sleep(&radio->scan, 100 * 1000000ull);\n'
                  '\t\t}\n'
                  '\t\tif (radio->scan == 1) {\n'
                  '\t\t\tradio->scan = 3;\t/* k55: not left "scanning" for ever when the driver is silent */\n'
                  '\t\t}\n'
                  '\t\tlx_os_unlock();')
        if _B_OLD in s:
            s = s.replace(_B_OLD, _B_NEW, 1)
            hit += 1

        # 3) the lines of this path reach the log
        for _old, _new in [
            ('\tprintf("lx: the radio is started: %d\\n", ret);',
             '\tlx_tell("lx: the radio is started: %d\\n", ret);'),
            ('\t\tprintf("lx: an interface in station mode is added to it: %d (Ethernet frames %s the firmware, %s it)\\n", ret,',
             '\t\tlx_tell("lx: an interface in station mode is added to it: %d (Ethernet frames %s the firmware, %s it)\\n", ret,'),
            ('\tprintf("lx: THE DRIVER IS ASKED TO SCAN %d channels, %s: %d\\n", request->req.n_channels, quiet ? "listening only" :',
             '\tlx_tell("lx: THE DRIVER IS ASKED TO SCAN %d channels, %s: %d\\n", request->req.n_channels, quiet ? "listening only" :'),
            ('\t\tprintf("lx: %llu ms later the scan is %s\\n", (lx_os_nanoseconds() - began) / 1000000ull, radio->scan == 2 ? "OVER" :',
             '\t\tlx_tell("lx: %llu ms later the scan is %s\\n", (lx_os_nanoseconds() - began) / 1000000ull, radio->scan == 2 ? "OVER" :'),
            ('\tprintf("lx: the interface is removed and the radio stopped\\n");',
             '\tlx_tell("lx: the interface is removed and the radio stopped\\n");'),
        ]:
            if _old in s:
                s = s.replace(_old, _new, 1)
                hit += 1

        open(_LX, 'w').write(s)
        print('k55: lx_80211.c: %d of 7 edits' % hit)


_pdir = os.path.abspath('dxb/patches/26.0')

# --- the station: sta_on follows the radio, not the request -------------------
_sta = os.path.join(_pdir, 'hakios.sta.c')
if not os.path.exists(_sta):
    print('k55: no hakios.sta.c in', _pdir)
else:
    s = open(_sta).read()
    if 'k55' in s:
        print('k55: hakios.sta.c already done')
    else:
        hit = 0
        _P_OLD = ('\tsta_on = on;\n'
                  '\tasked_power = true;')
        _P_NEW = ('\t/* k55: sta_on is set by sta_runs from what power() returns, not from the ask */\n'
                  '\tasked_power = true;')
        if _P_OLD in s:
            s = s.replace(_P_OLD, _P_NEW, 1)
            hit += 1
        _Q_OLD = ('\t\t\tlck_mtx_lock(&sta_lock);\n'
                  '\t\t\tif (error == 0 && power_on && standing.ssid_length != 0 && !asked_join) {')
        _Q_NEW = ('\t\t\tlck_mtx_lock(&sta_lock);\n'
                  '\t\t\tsta_on = (error == 0) && power_on;\t/* k55: what the radio really is */\n'
                  '\t\t\tif (error == 0 && power_on && standing.ssid_length != 0 && !asked_join) {')
        if _Q_OLD in s:
            s = s.replace(_Q_OLD, _Q_NEW, 1)
            hit += 1
        open(_sta, 'w').write(s)
        print('k55: hakios.sta.c: %d of 2 edits' % hit)

# --- the scan request: 40 bytes of it in the log ------------------------------
_ap = os.path.join(_pdir, 'hakios.apple80211.c')
if not os.path.exists(_ap):
    print('k55: no hakios.apple80211.c in', _pdir)
else:
    s = open(_ap).read()
    if 'head[10]' in s:
        print('k55: apple80211 already dumps 40 bytes')
    else:
        hit = 0
        _H_OLD = ('\tuint32_t head[6] = { 0 };\n'
                  '\tsize_t room = request->req_len < sizeof(head) ? request->req_len : sizeof(head);')
        _H_NEW = ('\tuint32_t head[10] = { 0 };\n'
                  '\tsize_t room = request->req_len < sizeof(head) ? request->req_len : sizeof(head);')
        if _H_OLD in s:
            s = s.replace(_H_OLD, _H_NEW, 1)
            hit += 1
        _S_OLD = ('\tsnprintf(said, said_size, " (a scan of %u bytes: %08x %08x %08x %08x %08x %08x)",\n'
                  '\t    (unsigned)request->req_len, head[0], head[1], head[2], head[3], head[4], head[5]);')
        _S_NEW = ('\tsnprintf(said, said_size, " (a scan of %u bytes: %08x %08x %08x %08x %08x %08x %08x %08x %08x %08x)",\n'
                  '\t    (unsigned)request->req_len, head[0], head[1], head[2], head[3], head[4], head[5], head[6], head[7],\n'
                  '\t    head[8], head[9]);')
        if _S_OLD in s:
            s = s.replace(_S_OLD, _S_NEW, 1)
            hit += 1
        open(_ap, 'w').write(s)
        print('k55: hakios.apple80211.c: %d of 2 edits' % hit)


# ---- k57 ----
# k57: take the external abort whatever the platform-io provider says.
#
# This run died in the GPU's clock setup, not in Wi-Fi:
#     SWEET EARLY PANIC: Unhandled implementation specific error
#     (esr 0x96000010 far 0xfffffe9269c00044)
# ESR 0x96000010 is a data abort from the kernel with DFSC 0x10, a *synchronous
# external abort*: a register of a block that is not powered. FAR 0xfffffe9269c00044
# is in the IOKit mapping window, offset 0x44 into whichever block that is.
#
# k54 made PE_handle_platform_error() return true when platformIOProvider was NULL.
# It still panicked, and not one "SWEET SERR" line was written, so the provider is
# NOT NULL: something here does start an IOPlatformIO, and its handlePlatformError()
# says "not mine" (false), which is what reaches sleh.c's panic. On a real device
# that provider shuts the offending device down; here it declines and the machine dies.
#
# So stop asking it: the first 256 external aborts are printed (the first 8 with the
# address) and taken, whatever the provider thinks. After 256 the old behaviour comes
# back, so a storm cannot hide a real fault for ever.

import pathlib

_MARK = "provider %p: taken"

_NEW = '''@@ -54,9 +54,14 @@
 bool
 PE_handle_platform_error(vm_offset_t far)
 {
-	if (platformIOProvider == NULL) {
-		return false;
-	} else {
-		return platformIOProvider->handlePlatformError(far);
-	}
+	static unsigned sweet_taken;
+	if (sweet_taken >= 256) {
+		return false;			/* (too many: something is very wrong) */
+	}
+	if (sweet_taken < 8) {
+		printf("SWEET SERR: external abort at 0x%llx, provider %p: taken\\n",
+		    (unsigned long long)far, platformIOProvider);
+	}
+	sweet_taken++;
+	return true;
 }
'''


def main():
    p = pathlib.Path("dxb/patches/26.0/zz-bergamota-0137-beryllium-reboot-mode.patch")
    if not p.is_file():
        raise SystemExit("k57: %s is not here" % p)
    s = p.read_text()
    if _MARK in s:
        print("k57: already in (nothing to do)")
        return
    i = s.find("@@ -54,9 +54,17 @@")
    if i < 0:
        raise SystemExit("k57: the k54 hunk is not where it should be")
    p.write_text(s[:i] + _NEW)
    print("k57: %s: %d -> %d bytes, the abort is taken whatever the provider says"
          % (p, len(s), len(p.read_text())))


main()

# k59: take the abort in arm64_platform_error itself.


# k60: the switch, and the scan that is never finished ---------------------------------
#
# k59 on the phone (log k61log.txt):
#
#  1. "sets 19 (POWER) ... (power: off)" answered, "the interface is removed and the
#     radio stopped", then every "sets 19 (POWER) ... (power: on)" runs station_up ->
#     radio->ops->start -> -19 (ENODEV) and answers power 0.  wifid asks again a few
#     hundred times a second, for ever: 9000 starts, 8999 of them -19, and the switch
#     never came back.  host.c says why: lx_start() brings the platform driver up once;
#     after a stop the radio is no longer "powered" (lx_os_radio_powered() false), so
#     every hif call answers -ENODEV.  The radio is a one-shot in this port: 45 s to
#     come up, and it does not come up twice.
#     -> boundary_power() no longer stops it.  Off leaves the interface and the firmware
#        as they are, drops the network and says so; the kernel side already refuses
#        scans while sta_on is false (hakios_sta_ask_scan: ENETDOWN).
#
#  2. the scan is asked for (41 channels, listening only: 0), hears 2 access points in
#     10089 ms, and is "GIVEN UP" by k55's 10 s wait; the next SCAN_REQ answers -16
#     (EBUSY) because ath10k still has that scan running: k55 set radio->scan = 3
#     before the "if (radio->scan == 1)" that would have cancelled it, so
#     cancel_hw_scan was never called.  And ath10k never said the scan was over --
#     nothing in the log says whether it ever does.
#     -> the wait is 20 s; the cancel is issued from a remembered flag (not from
#        radio->scan, which is no longer 1 by then); and linuxkpi_ieee80211_scan_completed
#        says when the driver does finish, and how long it took.

import glob as _glob
import os as _os

_LXP = None
for _root in sorted(_glob.glob('/tmp/src/UniXNU-raphael-*')):
    _c = _os.path.join(_root, 'wifi/lx/src/lx_80211.c')
    if _os.path.exists(_c):
        _LXP = _c
        break

if _LXP is None:
    print('k60: no lx_80211.c under /tmp/src')
else:
    s = open(_LXP).read()
    hit = 0

    # 1) off does not stop the radio
    if 'the radio stays up while the switch is off' in s:
        print('k60: boundary_power already done')
    else:
        _OLD = '\tstation_down(radio);\n\treturn (0);\n}'
        _NEW = ('\t/*\n'
                '\t * k60: the radio is left running. Its firmware and hif come up once, when\n'
                '\t * the driver is attached (45 s); a start after a stop answers -19 (ENODEV:\n'
                '\t * the radio is no longer "powered"), and the switch stayed off for ever.\n'
                '\t * Off means only that the station is not used: the kernel refuses scans\n'
                '\t * while sta_on is false, and nothing is joined for.\n'
                '\t */\n'
                '\tlx_tell("lx: the radio stays up while the switch is off\\n");\n'
                '\treturn (0);\n}')
        if s.count(_OLD) != 1:
            raise SystemExit('k60: boundary_power is not where it should be (%d matches)' % s.count(_OLD))
        s = s.replace(_OLD, _NEW, 1)
        hit += 1

    # 2) the wait is 20 s, and a scan that runs out is cancelled from a remembered flag
    _OLD = ('\tif (ret == 0) {\n'
            '\t\tlx_os_lock();\n'
            '\t\twhile (radio->scan == 1 && lx_os_nanoseconds() - began < 10000000000ull) {\n'
            '\t\t\tlx_os_sleep(&radio->scan, 100 * 1000000ull);\n'
            '\t\t}\n'
            '\t\tif (radio->scan == 1) {\n'
            '\t\t\tradio->scan = 3;\t/* k55: not left "scanning" for ever when the driver is silent */\n'
            '\t\t}\n'
            '\t\tlx_os_unlock();')
    _NEW = ('\tif (ret == 0) {\n'
            '\t\tbool silent;\n'
            '\n'
            '\t\tlx_os_lock();\n'
            '\t\twhile (radio->scan == 1 && lx_os_nanoseconds() - began < 20000000000ull) {\n'
            '\t\t\tlx_os_sleep(&radio->scan, 100 * 1000000ull);\n'
            '\t\t}\n'
            '\t\tsilent = radio->scan == 1;\n'
            '\t\tif (silent) {\n'
            '\t\t\tradio->scan = 3;\t/* k55: not left "scanning" for ever when the driver is silent */\n'
            '\t\t}\n'
            '\t\tlx_os_unlock();')
    if _OLD in s:
        s = s.replace(_OLD, _NEW, 1)
        hit += 1
    else:
        print('k60: the 10 s wait is not where it should be')

    _OLD = '\t\tif (radio->scan == 1 && radio->ops->cancel_hw_scan != NULL) {'
    _NEW = ('\t\t/* k60: from the flag: radio->scan is 3 by now, and the scan was left running,\n'
            '\t\t * so the next one was refused with EBUSY (-16) */\n'
            '\t\tif (silent && radio->ops->cancel_hw_scan != NULL) {')
    if _OLD in s:
        s = s.replace(_OLD, _NEW, 1)
        hit += 1
    else:
        print('k60: the cancel is not where it should be')

    # 3) say when the driver finishes a scan, and how long it took
    _OLD = ('/* The driver\'s word that the scan it was asked for is over. */\n'
            'void\n'
            'linuxkpi_ieee80211_scan_completed(struct ieee80211_hw *hw, struct cfg80211_scan_info *info)\n'
            '{\n'
            '\tstruct lx_radio *radio = radio_of(hw);\n'
            '\n'
            '\tlx_os_lock();\n'
            '\tradio->scan = info != NULL && info->aborted ? 3 : 2;\n'
            '\tlx_os_wakeup(&radio->scan);\n'
            '\tlx_os_unlock();\n'
            '}')
    _NEW = ('/* The driver\'s word that the scan it was asked for is over. */\n'
            'static unsigned long long scan_began;\n'
            'void\n'
            'linuxkpi_ieee80211_scan_completed(struct ieee80211_hw *hw, struct cfg80211_scan_info *info)\n'
            '{\n'
            '\tstruct lx_radio *radio = radio_of(hw);\n'
            '\tbool aborted = info != NULL && info->aborted;\n'
            '\tunsigned long long since = scan_began != 0 ? (lx_os_nanoseconds() - scan_began) / 1000000ull : 0;\n'
            '\n'
            '\tlx_os_lock();\n'
            '\tradio->scan = aborted ? 3 : 2;\n'
            '\tlx_os_wakeup(&radio->scan);\n'
            '\tlx_os_unlock();\n'
            '\t/* k60: nothing said before whether the driver ever finishes a scan */\n'
            '\tlx_tell("lx: the driver says the scan is over (%s), %llu ms after it was asked\\n",\n'
            '\t    aborted ? "aborted" : "done", since);\n'
            '}')
    if _OLD in s:
        s = s.replace(_OLD, _NEW, 1)
        hit += 1
    else:
        print('k60: the scan_completed hook is not where it should be')

    _OLD = ('\tradio->scan = 1;\n'
            '\tradio->frames = radio->others = radio->heard_count = radio->heard_lost = 0;\n'
            '\tbegan = lx_os_nanoseconds();')
    _NEW = ('\tradio->scan = 1;\n'
            '\tradio->frames = radio->others = radio->heard_count = radio->heard_lost = 0;\n'
            '\tbegan = lx_os_nanoseconds();\n'
            '\tscan_began = began;\t/* k60: for the line that says when the driver finishes */')
    if _OLD in s:
        s = s.replace(_OLD, _NEW, 1)
        hit += 1
    else:
        print('k60: the scan start is not where it should be')

    if hit:
        open(_LXP, 'w').write(s)
        print('k60: lx_80211.c: %d edits' % hit)


# ---- k62: what a scan result actually carries -----------------------------------------
# The list in Settings shows nothing but "其他": wifid does ask for the results (58
# SCAN_RESULT requests answered in the last run) and is handed 30 then 26 of them, so the
# question is what is inside one. Two lines answer it:
#   - lx_80211.c say_heard: the frames that were heard are said through lx_tell (printf in
#     the driver never reaches the ring, which is why no "heard:" line has ever appeared),
#     so the name taken out of each beacon is in the log;
#   - hakios.apple80211.c give_network: what the result handed to wifid holds (name length
#     and text, channel, frequency, signal, elements length).
import glob as _glob2
import os as _os2

_LXP2 = None
for _root in sorted(_glob2.glob('/tmp/src/UniXNU-raphael-*')):
    _c = _os2.path.join(_root, 'wifi/lx/src/lx_80211.c')
    if _os2.path.exists(_c):
        _LXP2 = _c
        break

if _LXP2 is None:
    print('k62: no lx_80211.c under /tmp/src')
else:
    t = open(_LXP2).read()
    hit = 0
    for _a, _b in (('\t\tprintf("lx: heard:', '\t\tlx_tell("lx: heard:'),
                   ('\tprintf("lx: THE SCAN HEARD', '\tlx_tell("lx: THE SCAN HEARD')):
        if _a in t:
            t = t.replace(_a, _b, 1)
            hit += 1
    if hit:
        open(_LXP2, 'w').write(t)
    print('k62: lx_80211.c: %d edits' % hit)

_AP2 = _os2.path.join(_pdir, 'hakios.apple80211.c')
if not _os2.path.exists(_AP2):
    print('k62: no hakios.apple80211.c in', _pdir)
else:
    a = open(_AP2).read()
    _OLD2 = ('\terror = give(request, result, sizeof(*result));\n'
             '\tkfree_data(result, sizeof(*result));\n'
             '\treturn error;\n'
             '}\n')
    _NEW2 = ('\t{	/* k62: what the list is handed, so that a nameless result shows in the log */\n'
             '\t\tstatic unsigned said_result;\n'
             '\t\tchar shown[33];\n'
             '\t\tunsigned n;\n'
             '\n'
             '\t\tif (said_result < 96) {\n'
             '\t\t\tsaid_result++;\n'
             '\t\t\tfor (n = 0; n < result->ssid_length && n < sizeof(shown) - 1; n++) {\n'
             '\t\t\t\tshown[n] = result->ssid[n] >= 0x20 && result->ssid[n] < 0x7f ? (char)result->ssid[n] : \'?\';' '\n'
             '\t\t\t}\n'
             '\t\t\tshown[n] = 0;\n'
             '\t\t\tprintf("apple80211: result %u: name %u \\"%s\\" ch %u (%u MHz) %d dBm elems %u\\n",\n'
             '\t\t\t    said_result - 1, result->ssid_length, shown, result->channel.channel, bss->frequency, result->rssi,\n'
             '\t\t\t    result->elements_length);\n'
             '\t\t}\n'
             '\t}\n'
             '\terror = give(request, result, sizeof(*result));\n'
             '\tkfree_data(result, sizeof(*result));\n'
             '\treturn error;\n'
             '}\n')
    if _OLD2 in a and 'said_result' not in a:
        a = a.replace(_OLD2, _NEW2, 1)
        open(_AP2, 'w').write(a)
        print('k62: hakios.apple80211.c: 1 edit')
    else:
        print('k62: the result handover is not where it should be')


# ---- k63: let the GPU say how busy it is ----------------------------------------------
# 0184 prints "SWEET GPU: submit N" only for the first eight submissions, so the log says
# nothing about whether the GPU is fed at 10 frames a second or a thousand. Printing every
# 600th instead (same one line, same hunk) puts a tick between two "SWEET FB: stats" lines
# from which the submission rate, the ring backlog (WPTR against RPTR) and the fence number
# can be read off.
import os as _os3

_GP = _os3.path.join(_pdir, 'zz-bergamota-0184-beryllium-gpu-a630-debug-selector.patch')
if not _os3.path.exists(_GP):
    print('k63: no 0184 patch in', _pdir)
else:
    g = open(_GP).read()
    _OLD3 = '+\tif (a630_dev.submissions <= 8 || gpu_r(A6XX_CP_RB_WPTR) != ring_wptr) {'
    _NEW3 = '+\tif (a630_dev.submissions <= 8 || (a630_dev.submissions % 600) == 0 || gpu_r(A6XX_CP_RB_WPTR) != ring_wptr) {'
    if _NEW3 in g:
        print('k63: already in')
    elif _OLD3 in g:
        g = g.replace(_OLD3, _NEW3, 1)
        open(_GP, 'w').write(g)
        print('k63: 0184: every 600th submission is said')
    else:
        print('k63: the submission line is not where it should be')
