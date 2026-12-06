# ath10k probe 47617025421

```
+ echo 'PWD=/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel RUNNER_TEMP=/Users/runner/work/_temp'
PWD=/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel RUNNER_TEMP=/Users/runner/work/_temp
+ curl -sSL -o /tmp/raph.tgz https://codeload.github.com/Gsjsjzhznsz/UniXNU-raphael-iOS18-K20Pro/tar.gz/refs/heads/main
+ mkdir -p /tmp/src
+ tar xzf /tmp/raph.tgz -C /tmp/src
++ ls -d /tmp/src/UniXNU-raphael-iOS18-K20Pro-main
++ head -1
+ RAPH=/tmp/src/UniXNU-raphael-iOS18-K20Pro-main
+ echo RAPH=/tmp/src/UniXNU-raphael-iOS18-K20Pro-main
RAPH=/tmp/src/UniXNU-raphael-iOS18-K20Pro-main
+ brew install ripgrep
[32m==>[0m [1mDownloading bottle manifests[0m
✔︎ Bottle Manifest ripgrep (16.0.0)
[32m==>[0m [1mFetching downloads for: [32mripgrep[39m[0m
✔︎ Bottle ripgrep (16.0.0)
[34m==>[0m [1mPouring ripgrep--16.0.0.arm64_tahoe.bottle.tar.gz[0m
🍺  /opt/homebrew/Cellar/ripgrep/16.0.0: 14 files, 6.9MB
[32m==>[0m [1mCaveats[0m
Bash completion has been installed to:
  /opt/homebrew/etc/bash_completion.d
+ cd /tmp/src/UniXNU-raphael-iOS18-K20Pro-main
+ mkdir -p xnu-deps/host/bin
++ xcrun -f ld
+ printf '#!/bin/sh\nexec "%s" "$@"\n' /Applications/Xcode_26.6.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/ld
++ xcrun -f nm
+ printf '#!/bin/sh\nexec "%s" "$@"\n' /Applications/Xcode_26.6.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/nm
+ chmod +x xnu-deps/host/bin/ld64 xnu-deps/host/bin/nm
+ mkdir -p /Users/runner/work/_temp/theos/sdks
++ xcrun -sdk macosx --show-sdk-path
+ ln -sfn /Applications/Xcode_26.6.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk /Users/runner/work/_temp/theos/sdks/iPhoneOS16.5.sdk
+ python3 -
patched mk-ath10k.py
+ grep -n counted_by tools/mk-ath10k.py
+ head
121:        if '#if __has_attribute(__counted_by__)' in t:
122:            ch.write_text(t.replace('#if __has_attribute(__counted_by__)', '#if 0', 1))
+ ATH10K_TARGET=arm64-apple-macos26.0
+ THEOS=/Users/runner/work/_temp/theos
+ python3 tools/mk-ath10k.py
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  9  241M    9 22.2M    0     0  43.2M      0  0:00:05 --:--:--  0:00:05 43.1M 45  241M   45  110M    0     0  73.1M      0  0:00:03  0:00:01  0:00:02 73.1M 84  241M   84  203M    0     0  80.7M      0  0:00:02  0:00:02 --:--:-- 80.7M100  241M  100  241M    0     0  82.9M      0  0:00:02  0:00:02 --:--:-- 82.9M
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  2  149M    2 4175k    0     0  5837k      0  0:00:26 --:--:--  0:00:26 5832k  8  149M    8 13.1M    0     0  8347k      0  0:00:18  0:00:01  0:00:17 8346k 14  149M   14 21.1M    0     0  7919k      0  0:00:19  0:00:02  0:00:17 7917k 19  149M   19 29.1M    0     0  8006k      0  0:00:19  0:00:03  0:00:16 8006k 25  149M   25 38.1M    0     0  8227k      0  0:00:18  0:00:04  0:00:14 8227k 32  149M   32 49.1M    0     0  8943k      0  0:00:17  0:00:05  0:00:12 9395k 37  149M   37 56.1M    0     0  8644k      0  0:00:17  0:00:06  0:00:11 8740k 46  149M   46 69.1M    0     0  9144k      0  0:00:16  0:00:07  0:00:09 9813k 51  149M   51 77.0M    0     0  9170k      0  0:00:16  0:00:08  0:00:08  9.8M 55  149M   55 83.1M    0     0  8812k      0  0:00:17  0:00:09  0:00:08 9375k 62  149M   62 94.4M    0     0  9117k      0  0:00:16  0:00:10  0:00:06 9312k 73  149M   73  110M    0     0  9711k      0  0:00:15  0:00:11  0:00:04 10.8M 78  149M   78  118M    0     0  9482k      0  0:00:16  0:00:12  0:00:04  9.7M 84  149M   84  127M    0     0  9515k      0  0:00:16  0:00:13  0:00:03  9.8M 89  149M   89  134M    0     0  9371k      0  0:00:16  0:00:14  0:00:02 10.2M 98  149M   98  148M    0     0  9657k      0  0:00:15  0:00:15 --:--:-- 10.5M100  149M  100  149M    0     0  9692k      0  0:00:15  0:00:15 --:--:-- 9642k
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  5 3751k    5  208k    0     0   236k      0  0:00:15 --:--:--  0:00:15  236k100 3751k  100 3751k    0     0  2368k      0  0:00:01  0:00:01 --:--:-- 2369k
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100 5345k  100 5345k    0     0  18.9M      0 --:--:-- --:--:-- --:--:-- 18.9M
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/out/ath10k.o
+ echo 'mk-ath10k rc=0'
mk-ath10k rc=0
+ ls -l xnu-deps/build/ath10k/out/
+ head
total 3848
-rw-r--r--  1 runner  wheel  979139 Dec  6 06:17 all.o
-rw-r--r--  1 runner  wheel  979139 Dec  6 06:17 ath10k.o
-rw-r--r--  1 runner  wheel      44 Dec  6 06:17 exported.txt
```
