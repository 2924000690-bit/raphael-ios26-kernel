# build failure 50589050330

sha: 657801f0307dad51ad819d161b526c76759e96bd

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
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0005-scanout-ios26-bgra.patch (already upstream, previously applied, or malformed): error: patch failed: iokit/Kernel/arm/SweetFramebuffer.cpp:2449
error: iokit/Kernel/arm/SweetFramebuffer.cpp: patch does not apply
[31;01m[error] [39;49;00mour patch does not apply: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0005-scanout-ios26-bgra.patch
```
## build.log tail
```
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0241-beryllium-fb-scanout-blit-async.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0242-beryllium-fb-backlight-follows-ios.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0243-beryllium-fb-backlight-service.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0244-beryllium-charger-sdp-typec-rp.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0245-beryllium-rtc-wall-clock.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0246-beryllium-fb-backlight-service-off.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0247-beryllium-fb-scanout-no-stale-frames.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0248-beryllium-charger-early-start.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0249-beryllium-fb-backlight-applearmbacklight.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0250-sweet-sandbox-skywalk-privileges.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0251-beryllium-gpu-scm-resume.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1000-sweet-xnu12377-link-fixes.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1001-sweet-wcomb-normal-noncacheable.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1002-sweet-log-sync-before-initproc-panic.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1003-sweet-log-refused-vm-protect.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1004-sweet-writable-shared-region.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1005-sweet-initproc-crash-report.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1006-sweet-slide-info-auth-pointers-without-ptrauth.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1007-sweet-amfi-lwcr-match.patch
[35;01m ⇒ [39;49;00mApplying patch: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-1008-sweet-bootlog-keep.patch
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
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0005-scanout-ios26-bgra.patch (already upstream, previously applied, or malformed): error: patch failed: iokit/Kernel/arm/SweetFramebuffer.cpp:2449
error: iokit/Kernel/arm/SweetFramebuffer.cpp: patch does not apply
[31;01m[error] [39;49;00mour patch does not apply: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-fix-0005-scanout-ios26-bgra.patch
```
