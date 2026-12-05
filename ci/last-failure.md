# build failure 47537934122

sha: 55cf94a114aa81a94f0f0d4d38efe013a113297e

## compile errors
```
```
## link errors
```
```
## patch problems
```
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/link_kdk.patch (already upstream, previously applied, or malformed): error: patch failed: makedefs/MakeInc.def:1095
error: makedefs/MakeInc.def: patch does not apply
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/remove_applefeatures_include.patch (already upstream, previously applied, or malformed): error: patch failed: osfmk/vm/vm_resident.c:61
error: osfmk/vm/vm_resident.c: patch does not apply
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0291-hakios-wifi-files.patch (already upstream, previously applied, or malformed): error: patch failed: bsd/conf/files:117
error: bsd/conf/files: patch does not apply
[31;01m[error] [39;49;00mour patch does not apply: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0291-hakios-wifi-files.patch
```
## build.log tail
```
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1009-sweet-net-trace-bounds-safe.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1010-beryllium-touch-nvt-reset-first.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1011-sweet-touch-display-integrated-event.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1012-sweet-hid-authenticated.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1013-sweet-hid-touch-wire-dump.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1014-sweet-hid-touch-child-event-mask.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1015-sweet-hid-touch-builtin.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1016-sweet-denypath-bootarg.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1017-sweet-hid-digitizer-queue-wire.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1018-sweet-hid-queue-element-per-child.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1100-sweet-80211-wifi-standin.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1101-sweet-80211-boot23-fixes.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1102-sweet-80211-synthetic-scan-result.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1103-sweet-80211-hw-supported-channels.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1104-beryllium-wlan-probe-smem-layout.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1105-sweet-rpmh-arc-vote.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1106-beryllium-mss-mba-boot.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1107-beryllium-mss-step-trace.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1108-beryllium-mss-copy-mba-first.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1109-beryllium-mss-mba-copy-probe.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1110-beryllium-mss-mba-window-unmappable.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1111-beryllium-mpss-load.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1112-beryllium-mpss-smp2p-outbound.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0001-sweet-surface-ios26-probe.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0002-sweet-ios26-dump.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0003-hfs-event-timing-alias.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0004-sweet-amfi-entity-unescape.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0260-raphael-board-keys-touch.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0261-raphael-gpu-a640.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0262-raphael-rtc-battery.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0263-raphael-fb-mdp-and-smmu-scan.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0264-raphael-fb-pace-stats.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0265-raphael-fb-mdp-late-probe.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0268-sweet-fb-gpu-scanout.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0269-sweet-fb-swapwait-nolatch.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0270-sweet-fb-scanout-perf-and-off.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0271-sweet-fb-swapwait-at-submit.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0275-scanout-retire-before-submit.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0276-raphael-dsi-files.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0277-scanout-counters.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0278-gpu-ib-address-report.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0279-gpu-drop-unfinished-frames.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0280-scanout-pin-live-iova.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0281-scanout-drain-gpu-before-present.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0282-shot-capture-latched-surface.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0283-scanout-present-one-frame-late.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0284-raphael-brightness-selector.patch
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0291-hakios-wifi-files.patch (already upstream, previously applied, or malformed): error: patch failed: bsd/conf/files:117
error: bsd/conf/files: patch does not apply
[31;01m[error] [39;49;00mour patch does not apply: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0291-hakios-wifi-files.patch
```
