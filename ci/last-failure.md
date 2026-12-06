# build failure 47660009435

sha: ac768ffe05ba58bd5ee2f688de0dc9d461bfc2f6

## compile errors
```
```
## link errors
```
```
## patch problems
```
(none)
```
## build.log tail
```
Checksumming Protective Master Boot Record (MBR : 0)…
Protective Master Boot Record (MBR :: verified   CRC32 $2EE064F3
Checksumming GPT Header (Primary GPT Header : 1)…
 GPT Header (Primary GPT Header : 1): verified   CRC32 $36F6FEFC
Checksumming GPT Partition Data (Primary GPT Table : 2)…
GPT Partition Data (Primary GPT Tabl: verified   CRC32 $DCFE2F23
Checksumming Untitled 1 (Apple_HFSX : 3)…
         Untitled 1 (Apple_HFSX : 3): verified   CRC32 $80873B71
Checksumming  (Apple_Free : 4)…
                    (Apple_Free : 4): verified   CRC32 $00000000
Checksumming GPT Partition Data (Backup GPT Table : 5)…
GPT Partition Data (Backup GPT Table: verified   CRC32 $DCFE2F23
Checksumming GPT Header (Backup GPT Header : 6)…
  GPT Header (Backup GPT Header : 6): verified   CRC32 $8D9AA3F6
verified   CRC32 $EBE00898
/dev/disk7          	GUID_partition_scheme          	
/dev/disk7s1        	Apple_HFS                      	/Volumes/Kernel Debug Kit
installer: Package name is Kernel Debug Kit
installer: Installing at base path /
installer: The install was successful.
"disk7" ejected.
total 0
drwxr-xr-x  3 root  wheel    96B Dec  6 14:20 .
drwxr-xr-x  9 root  wheel   288B Dec  6 14:20 ..
drwxr-xr-x  5 root  wheel   160B Dec  6 14:20 KDK_26.5_25F71.kdk
[35;01m ⇒ [39;49;00m⬇️ Cloning xnu
Cloning into '/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu'...
warning: refs/tags/xnu-12377.121.6 9b6e7590204b89788e28b137ddfc897bb1292d8b is not a commit!
Updating files:  56% (3449/6113)Updating files:  57% (3485/6113)Updating files:  58% (3546/6113)Updating files:  59% (3607/6113)Updating files:  60% (3668/6113)Updating files:  61% (3729/6113)Updating files:  62% (3791/6113)Updating files:  63% (3852/6113)Updating files:  64% (3913/6113)Updating files:  65% (3974/6113)Updating files:  66% (4035/6113)Updating files:  67% (4096/6113)Updating files:  68% (4157/6113)Updating files:  69% (4218/6113)Updating files:  70% (4280/6113)Updating files:  71% (4341/6113)Updating files:  72% (4402/6113)Updating files:  73% (4463/6113)Updating files:  74% (4524/6113)Updating files:  75% (4585/6113)Updating files:  76% (4646/6113)Updating files:  77% (4708/6113)Updating files:  78% (4769/6113)Updating files:  79% (4830/6113)Updating files:  80% (4891/6113)Updating files:  81% (4952/6113)Updating files:  82% (5013/6113)Updating files:  83% (5074/6113)Updating files:  84% (5135/6113)Updating files:  85% (5197/6113)Updating files:  86% (5258/6113)Updating files:  87% (5319/6113)Updating files:  88% (5380/6113)Updating files:  89% (5441/6113)Updating files:  90% (5502/6113)Updating files:  91% (5563/6113)Updating files:  92% (5624/6113)Updating files:  93% (5686/6113)Updating files:  94% (5747/6113)Updating files:  95% (5808/6113)Updating files:  96% (5869/6113)Updating files:  97% (5930/6113)Updating files:  98% (5991/6113)Updating files:  99% (6052/6113)Updating files: 100% (6113/6113)Updating files: 100% (6113/6113), done.
[35;01m ⇒ [39;49;00m🩹 Patching xnu files
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/00_setup_coreentitlements.sh
Setting up CoreEntitlements V2 headers...
  Copying V2 headers from /Library/Developer/KDKs/KDK_26.5_25F71.kdk/System/Library/Frameworks/Kernel.framework/Versions/A/PrivateHeaders/platform/CoreEntitlements...
  Copying Kernel.h from /Library/Developer/KDKs/KDK_26.5_25F71.kdk/System/Library/KernelSupport/CoreEntitlements/V2/Kernel.h...
CoreEntitlements V2 setup complete.
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0019-stage-libpthread.sh
Staged libpthread-539.100.4 (1f4f5265b319111142f1bf3a27d4484ef5a98314) for SWEET
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0020-stage-bearssl.sh
bearssl: release tarball 0.6 (pinned commit 7bea48e5e850ab4cafbe68d3765cdaba13a86d6f unreachable)
Staged BearSSL portable AES, MD5, SHA-1 and SHA-384/512 (7bea48e5e850ab4cafbe68d3765cdaba13a86d6f) for SWEET
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0026-stage-hfs.sh
Staged hfs-715.120.4 (124b970fd5390f1c2cd6f985478616a04f6eeb1f) for SWEET
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-bergamota-0027-stage-coreentitlements-v2-stub.sh
CoreEntitlements V2 headers present (KDK): no stub
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0268-stage.sh
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zz-raphael-0274-stage.sh
[35;01m ⇒ [39;49;00mRunning script: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/zzz-hfsinc-once.sh
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
AssertionError: 0
```
