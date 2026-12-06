#!/usr/bin/env python3
"""Make the BearSSL staging step survive www.bearssl.org's flaky git server.

Bergamota's `0020-stage-bearssl.sh` does

    git fetch --depth 1 https://www.bearssl.org/git/BearSSL <sha>

On 2026-12-04 that endpoint answered HTTP 502 on 9 of 10 probes (only 1/10
reached 200), so the step died with `error: RPC failed; HTTP 502` -> `fatal:` ->
exit 128, about two minutes into the build (run 47320003319, 2m45s, exit 128).
The same host serves the 0.6 release tarball over plain HTTPS reliably, so fetch
that first and only fall back to git.

The tarball carries everything the step copies: `inc/` (13 headers), `src/inner.h`,
`src/config.h`, the five aes_ct symcipher files, md5/sha1/sha2big and the
dec/enc 32/64 codecs. Version 0.6 vs the pinned commit makes no difference for
those files; the release is a superset of what this build consumes.

Verified end to end on 2026-12-04: the rewritten script stages
libkern/crypto/sweet_bearssl with all five symcipher files and rewrites inner.h.

Usage: patch_bearssl.py [patch-dir]     (default: dxb/patches/26.0)
"""
import glob
import os
import sys

patch_dir = sys.argv[1] if len(sys.argv) > 1 else "dxb/patches/26.0"

# --- raphael a640 GMU tables: give the WCOMB block whole 16 KiB pages -------
# dma_alloc() switches only size/PAGE_SIZE pages to WCOMB and PAGE_SIZE is
# 16 KiB, so GMEM_SIZE_A640 = 0x12000 (4.5 pages) left the fifth page cacheable
# - and GMEM_L2B (0x10000) plus GMEM_L3C (0x11000) both live there. The SMMU
# then walked zeroed tables: CB0 FSR 0x402 / FAR 0x57308 on the first GMU data
# read, the CM3 ran but never wrote 0xbabeface. 0x14000 gives five whole pages.
for _p in sorted(glob.glob(os.path.join(patch_dir, "*0261*raphael*gpu*a640*.patch"))):
    _t = open(_p).read()
    _old = "#define GMEM_SIZE_A640          0x12000"
    if _old not in _t:
        print(f"patch_raphael_gmem: {_p} has no {_old!r}")
        continue
    open(_p, "w").write(_t.replace(_old, "#define GMEM_SIZE_A640          0x14000"))
    print(f"patch_raphael_gmem: {_p} GMEM_SIZE_A640 -> 0x14000")


candidates = sorted(glob.glob(os.path.join(patch_dir, "*0020*stage*bearssl*.sh")))
if not candidates:
    sys.exit(f"FAIL patch_bearssl: no 0020-stage-bearssl.sh under {patch_dir}")

path = candidates[0]
text = open(path).read()

if "bearssl-0.6.tar.gz" in text:
    print(f"patch_bearssl: {path} already fetches the release tarball")
else:
    anchor = "\n".join([
        'bearssl_tmp=$(mktemp -d)',
        'trap \'rm -rf "$bearssl_tmp"\' EXIT',
        'git init -q "$bearssl_tmp"',
        'git -C "$bearssl_tmp" fetch -q --depth 1 \\',
        '    https://www.bearssl.org/git/BearSSL "$bearssl_sha"',
        'git -C "$bearssl_tmp" checkout -q FETCH_HEAD',
        '[[ "$(git -C "$bearssl_tmp" rev-parse HEAD)" == "$bearssl_sha" ]]',
        "python3 - \"$bearssl_tmp\" <<'PY'",
    ])

    if anchor not in text:
        sys.exit("FAIL patch_bearssl: fetch block layout changed, refusing to guess")

    replacement = "\n".join([
        'bearssl_tmp=$(mktemp -d)',
        'trap \'rm -rf "$bearssl_tmp"\' EXIT',
        '# www.bearssl.org/git answered HTTP 502 on 9 of 10 probes (2026-12-04) and the',
        '# failure surfaced as exit 128 two minutes into the build. Plain HTTPS on the',
        '# same host serves the release tarball reliably, so try that first and keep git',
        '# as the last resort (it carries the exact pinned commit).',
        'bearssl_src=""',
        'for attempt in 1 2 3 4 5 6; do',
        '    if curl -fsSL --connect-timeout 20 --max-time 180 \\',
        '            --retry 3 --retry-all-errors --retry-delay 5 \\',
        '            "https://www.bearssl.org/bearssl-0.6.tar.gz" -o "$bearssl_tmp/b.tgz"; then',
        '        break',
        '    fi',
        '    echo "bearssl: tarball attempt ${attempt} failed"',
        '    sleep 8',
        'done',
        'if tar xzf "$bearssl_tmp/b.tgz" -C "$bearssl_tmp" 2>/dev/null \\',
        '        && [ -f "$bearssl_tmp/bearssl-0.6/src/inner.h" ]; then',
        '    bearssl_src="$bearssl_tmp/bearssl-0.6"',
        '    echo "bearssl: release tarball 0.6 (pinned commit ${bearssl_sha} unreachable)"',
        'else',
        '    echo "bearssl: tarball failed, falling back to git"',
        '    git init -q "$bearssl_tmp/g"',
        '    for attempt in 1 2 3 4 5 6 7 8 9 10; do',
        '        if git -C "$bearssl_tmp/g" fetch -q --depth 1 \\',
        '                https://www.bearssl.org/git/BearSSL "$bearssl_sha"; then',
        '            break',
        '        fi',
        '        echo "bearssl: git attempt ${attempt} failed"',
        '        sleep 15',
        '    done',
        '    git -C "$bearssl_tmp/g" checkout -q FETCH_HEAD',
        '    [ "$(git -C "$bearssl_tmp/g" rev-parse HEAD)" = "$bearssl_sha" ]',
        '    bearssl_src="$bearssl_tmp/g"',
        'fi',
        "python3 - \"$bearssl_src\" <<'PY'",
    ])

    open(path, "w").write(text.replace(anchor, replacement, 1))
    print(f"patch_bearssl: rewrote {path} to prefer the 0.6 release tarball")

# --- ath10k: turn on every ath10k_dbg for the HTC/HTT bring-up --------------
# WCN3990 radio now comes up and QMI answers, but ath10k dies in
# ath10k_htc_connect_service(HTT) with "Service connect timeout" (-60).  The
# default mask prints nothing of the QMI CE config or of each HTC service
# connect, so set the global mask before the driver registers.  host.c is
# compiled from the RAPH tarball, not from this repo, hence the rewrite here.
for _root in sorted(glob.glob("/tmp/src/UniXNU-raphael-*")):
    _h = os.path.join(_root, "wifi/lx/ath10k/host.c")
    if not os.path.exists(_h):
        continue
    _s = open(_h).read()
    if "ath10k_debug_mask" in _s:
        print(f"ath10k_debug: {_h} already patched")
        continue
    _s = _s.replace('#include "snoc.h"',
                    '#include "snoc.h"\n\nextern unsigned int ath10k_debug_mask;', 1)
    _s = _s.replace('ath10k_frame_mode = ATH10K_HW_TXRX_ETHERNET;',
                    'ath10k_frame_mode = ATH10K_HW_TXRX_ETHERNET;\n\tath10k_debug_mask = 0xFFFFFFFF;', 1)
    open(_h, "w").write(_s)
    print(f"ath10k_debug: {_h} mask=0xffffffff")

# --- ath10k: watch the CE0 source ring while the driver starts --------------
# The HTC "Control" service is a pseudo service: ath10k_htc_connect_service()
# takes its local short cut and never sends a message for it.  The first real
# host->target transfer is the HTT connect request, and that is the one that
# times out.  Sample CE0's source-ring registers while core.c starts, so the
# log shows whether the request was queued (host write index) and whether the
# target consumed it (current source-ring read index).
for _root in sorted(glob.glob("/tmp/src/UniXNU-raphael-*")):
    _h = os.path.join(_root, "wifi/lx/ath10k/host.c")
    if not os.path.exists(_h):
        continue
    _s = open(_h).read()
    if "DIAG: CE0" in _s:
        print(f"ath10k_ce_diag: {_h} already patched")
        continue
    _anchor = ("\tstruct ath10k *ar = platform_get_drvdata(&phone);\n"
               "\tfor (unsigned ms = 0; ms < 20000 && !test_bit(ATH10K_SNOC_FLAG_REGISTERED, &ath10k_snoc_priv(ar)->flags); ms++) lx_pause_ms(1);\n")
    if _anchor not in _s:
        sys.exit(f"FAIL ath10k_ce_diag: start loop not found in {_h}")
    _diag = (
        "\tstruct ath10k *ar = platform_get_drvdata(&phone);\n"
        "\t{\n"
        "\t\tstruct ath10k_snoc *ar_snoc = ath10k_snoc_priv(ar);\n"
        "\t\tu32 ce0 = ar->regs ? ar->regs->ce0_base_address : 0;\n"
        "\t\tunsigned last_wr = ~0u, last_rri = ~0u;\n"
        "\n"
        "\t\tlx_tell(\"DIAG: msa paddr=%#llx size=%#llx vaddr=%p; ce_count=%u tgt_cfg=%u; mem_pa=%#llx ce0=%#x\\n\",\n"
        "\t\t    (unsigned long long)ar->msa.paddr, (unsigned long long)ar->msa.mem_size, ar->msa.vaddr,\n"
        "\t\t    ar->hw_values ? ar->hw_values->ce_count : 0,\n"
        "\t\t    ar->hw_values ? ar->hw_values->num_target_ce_config_wlan : 0,\n"
        "\t\t    (unsigned long long)ar_snoc->mem_pa, ce0);\n"
        "\t\tif (ce0 && ar->hw_ce_regs) {\n"
        "\t\t\tlx_tell(\"DIAG: CE0 src ring base %#x:%#x size %#x host wr %#x target rd %#x\\n\",\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->sr_base_addr_hi),\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->sr_base_addr_lo),\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->sr_size_addr),\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->sr_wr_index_addr),\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->current_srri_addr));\n"
        "\t\t}\n"
        "\t\tfor (unsigned ms = 0; ms < 20000; ms++) {\n"
        "\t\t\tif (test_bit(ATH10K_SNOC_FLAG_REGISTERED, &ar_snoc->flags)) {\n"
        "\t\t\t\tbreak;\n"
        "\t\t\t}\n"
        "\t\t\tlx_pause_ms(1);\n"
        "\t\t\tif (ce0 && ar->hw_ce_regs && (ms % 100) == 99) {\n"
        "\t\t\t\tu32 wr = ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->sr_wr_index_addr);\n"
        "\t\t\t\tu32 rri = ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->current_srri_addr);\n"
        "\n"
        "\t\t\t\tif (wr != last_wr || rri != last_rri) {\n"
        "\t\t\t\t\tlx_tell(\"DIAG: CE0 at %u ms: host wrote %u, target read %u\\n\", ms, wr, rri);\n"
        "\t\t\t\t\tlast_wr = wr;\n"
        "\t\t\t\t\tlast_rri = rri;\n"
        "\t\t\t\t}\n"
        "\t\t\t}\n"
        "\t\t}\n"
        "\t\tif (ce0 && ar->hw_ce_regs) {\n"
        "\t\t\tlx_tell(\"DIAG: CE0 final host wr %#x target rd %#x\\n\",\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->sr_wr_index_addr),\n"
        "\t\t\t    ar->hif.ops->read32(ar, ce0 + ar->hw_ce_regs->current_srri_addr));\n"
        "\t\t}\n"
        "\t}\n"
        "\tflush_work(&ar->register_work);\n"
    )
    _s = _s.replace(_anchor, _diag, 1)
    open(_h, "w").write(_s)
    print(f"ath10k_ce_diag: {_h} watches CE0")
