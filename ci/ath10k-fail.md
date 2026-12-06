# ath10k probe 47616749445

```
+ echo 'PWD=/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel RUNNER_TEMP=/Users/runner/work/_temp'
PWD=/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel RUNNER_TEMP=/Users/runner/work/_temp
+ curl -sSL -o /tmp/raph.tgz https://codeload.github.com/Gsjsjzhznsz/UniXNU-raphael-iOS18-K20Pro/tar.gz/refs/heads/main
+ echo 'curl rc=0'
curl rc=0
+ ls -l /tmp/raph.tgz
-rw-r--r--  1 runner  wheel  3445946 Dec  6 06:12 /tmp/raph.tgz
+ mkdir -p /tmp/src
+ tar xzf /tmp/raph.tgz -C /tmp/src
+ echo 'tar rc=0'
tar rc=0
+ ls -d /tmp/src/UniXNU-raphael-iOS18-K20Pro-main
/tmp/src/UniXNU-raphael-iOS18-K20Pro-main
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
+ echo 'cd rc=0 PWD=/tmp/src/UniXNU-raphael-iOS18-K20Pro-main'
cd rc=0 PWD=/tmp/src/UniXNU-raphael-iOS18-K20Pro-main
+ mkdir -p xnu-deps/host/bin
++ xcrun -f ld
+ printf '#!/bin/sh\nexec "%s" "$@"\n' /Applications/Xcode_26.6.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/ld
++ xcrun -f nm
+ printf '#!/bin/sh\nexec "%s" "$@"\n' /Applications/Xcode_26.6.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/nm
+ chmod +x xnu-deps/host/bin/ld64 xnu-deps/host/bin/nm
+ mkdir -p /Users/runner/work/_temp/theos/sdks
++ xcrun -sdk macosx --show-sdk-path
+ ln -sfn /Applications/Xcode_26.6.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk /Users/runner/work/_temp/theos/sdks/iPhoneOS16.5.sdk
+ ATH10K_TARGET=arm64-apple-macos26.0
+ THEOS=/Users/runner/work/_temp/theos
+ python3 tools/mk-ath10k.py
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  0  241M    0  399k    0     0   417k      0  0:09:51 --:--:--  0:09:51  417k  0  241M    0 1791k    0     0   932k      0  0:04:25  0:00:01  0:04:24  932k  2  241M    2 4975k    0     0  1684k      0  0:02:26  0:00:02  0:02:24 1683k  4  241M    4 11.2M    0     0  2948k      0  0:01:23  0:00:03  0:01:20 2948k  9  241M    9 24.0M    0     0  5019k      0  0:00:49  0:00:04  0:00:45 5018k 18  241M   18 43.9M    0     0  7636k      0  0:00:32  0:00:05  0:00:27 9032k 29  241M   29 71.2M    0     0  10.3M      0  0:00:23  0:00:06  0:00:17 13.9M 45  241M   45  110M    0     0  13.9M      0  0:00:17  0:00:07  0:00:10 21.2M 65  241M   65  157M    0     0  17.7M      0  0:00:13  0:00:08  0:00:05 29.3M 87  241M   87  212M    0     0  21.4M      0  0:00:11  0:00:09  0:00:02 37.6M100  241M  100  241M    0     0  23.1M      0  0:00:10  0:00:10 --:--:-- 43.5M
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  0  149M    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0  8  149M    8 13.1M    0     0  11.8M      0  0:00:12  0:00:01  0:00:11 11.8M 17  149M   17 26.0M    0     0  12.5M      0  0:00:11  0:00:02  0:00:09 12.5M 28  149M   28 43.2M    0     0  14.0M      0  0:00:10  0:00:03  0:00:07 14.0M 38  149M   38 58.1M    0     0  14.1M      0  0:00:10  0:00:04  0:00:06 14.1M 48  149M   48 72.1M    0     0  14.1M      0  0:00:10  0:00:05  0:00:05 14.3M 58  149M   58 88.1M    0     0  14.1M      0  0:00:10  0:00:06  0:00:04 14.6M 65  149M   65 98.0M    0     0  13.8M      0  0:00:10  0:00:07  0:00:03 14.4M 75  149M   75  113M    0     0  13.9M      0  0:00:10  0:00:08  0:00:02 13.9M 86  149M   86  130M    0     0  14.3M      0  0:00:10  0:00:09  0:00:01 14.4M 99  149M   99  149M    0     0  14.7M      0  0:00:10  0:00:10 --:--:-- 15.4M100  149M  100  149M    0     0  14.8M      0  0:00:10  0:00:10 --:--:-- 15.9M
Traceback (most recent call last):
  File "/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/tools/mk-ath10k.py", line 199, in <module>
    main()
    ~~~~^^
  File "/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/tools/mk-ath10k.py", line 183, in main
    objects = driver_build()
  File "/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/tools/mk-ath10k.py", line 162, in driver_build
    compile_all(jobs)
    ~~~~~~~~~~~^^^^^^
  File "/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/tools/mk-ath10k.py", line 84, in compile_all
    list(pool.map(compile_one, jobs))
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.15/3.15.2/Frameworks/Python.framework/Versions/3.15/lib/python3.15/concurrent/futures/_base.py", line 672, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.15/3.15.2/Frameworks/Python.framework/Versions/3.15/lib/python3.15/concurrent/futures/_base.py", line 312, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.15/3.15.2/Frameworks/Python.framework/Versions/3.15/lib/python3.15/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/homebrew/Cellar/python@3.15/3.15.2/Frameworks/Python.framework/Versions/3.15/lib/python3.15/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
  File "/opt/homebrew/Cellar/python@3.15/3.15.2/Frameworks/Python.framework/Versions/3.15/lib/python3.15/concurrent/futures/thread.py", line 86, in run
    result = ctx.run(self.task)
  File "/opt/homebrew/Cellar/python@3.15/3.15.2/Frameworks/Python.framework/Versions/3.15/lib/python3.15/concurrent/futures/thread.py", line 73, in run
    return fn(*args, **kwargs)
  File "/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/tools/mk-ath10k.py", line 81, in compile_one
    raise RuntimeError(f'{source}:\n{result.stdout.decode(errors="replace")}')
RuntimeError: /private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/linux/ath10k/ce.c:
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/linux/ath10k/ce.c:1464:13: error: __typeof__ on an expression of type 'void *[] __counted_by(nentries)' (aka 'void *[]') is not yet supported
 1464 |         src_ring = kzalloc_flex(*src_ring, per_transfer_context, nentries);
      |                    ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/slab.h:61:25: note: expanded from macro 'kzalloc_flex'
   61 |         const size_t __psize = struct_size_t(typeof(_p), _field, __n);  \
      |                                ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:453:2: note: expanded from macro 'struct_size_t'
  453 |         struct_size((type *)NULL, member, count)
      |         ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:436:18: note: expanded from macro 'struct_size'
  436 |                 sizeof(*(p)) + flex_array_size(p, member, count),       \
      |                                ^
note: (skipping 1 expansions in backtrace; use -fmacro-backtrace-limit=0 to see all)
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:87:28: note: expanded from macro '__must_be_array'
   87 | #define __must_be_array(a)      __same_type(a, &(a)[0])
      |                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler_types.h:43:56: note: expanded from macro '__same_type'
   43 | #define __same_type(a, b)       __builtin_types_compatible_p(typeof(a), typeof(b))
      |                                                              ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:63:29: note: expanded from macro 'typeof'
   63 | #define typeof(x)                       __typeof(x)
      |                                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/linux/ath10k/ce.c:1521:13: error: __typeof__ on an expression of type 'void *[] __counted_by(nentries)' (aka 'void *[]') is not yet supported
 1521 |         src_ring = kzalloc_flex(*src_ring, per_transfer_context, nentries);
      |                    ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/slab.h:61:25: note: expanded from macro 'kzalloc_flex'
   61 |         const size_t __psize = struct_size_t(typeof(_p), _field, __n);  \
      |                                ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:453:2: note: expanded from macro 'struct_size_t'
  453 |         struct_size((type *)NULL, member, count)
      |         ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:436:18: note: expanded from macro 'struct_size'
  436 |                 sizeof(*(p)) + flex_array_size(p, member, count),       \
      |                                ^
note: (skipping 1 expansions in backtrace; use -fmacro-backtrace-limit=0 to see all)
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:87:28: note: expanded from macro '__must_be_array'
   87 | #define __must_be_array(a)      __same_type(a, &(a)[0])
      |                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler_types.h:43:56: note: expanded from macro '__same_type'
   43 | #define __same_type(a, b)       __builtin_types_compatible_p(typeof(a), typeof(b))
      |                                                              ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:63:29: note: expanded from macro 'typeof'
   63 | #define typeof(x)                       __typeof(x)
      |                                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/linux/ath10k/ce.c:1576:14: error: __typeof__ on an expression of type 'void *[] __counted_by(nentries)' (aka 'void *[]') is not yet supported
 1576 |         dest_ring = kzalloc_flex(*dest_ring, per_transfer_context, nentries);
      |                     ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/slab.h:61:25: note: expanded from macro 'kzalloc_flex'
   61 |         const size_t __psize = struct_size_t(typeof(_p), _field, __n);  \
      |                                ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:453:2: note: expanded from macro 'struct_size_t'
  453 |         struct_size((type *)NULL, member, count)
      |         ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:436:18: note: expanded from macro 'struct_size'
  436 |                 sizeof(*(p)) + flex_array_size(p, member, count),       \
      |                                ^
note: (skipping 1 expansions in backtrace; use -fmacro-backtrace-limit=0 to see all)
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:87:28: note: expanded from macro '__must_be_array'
   87 | #define __must_be_array(a)      __same_type(a, &(a)[0])
      |                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler_types.h:43:56: note: expanded from macro '__same_type'
   43 | #define __same_type(a, b)       __builtin_types_compatible_p(typeof(a), typeof(b))
      |                                                              ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:63:29: note: expanded from macro 'typeof'
   63 | #define typeof(x)                       __typeof(x)
      |                                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/linux/ath10k/ce.c:1619:14: error: __typeof__ on an expression of type 'void *[] __counted_by(nentries)' (aka 'void *[]') is not yet supported
 1619 |         dest_ring = kzalloc_flex(*dest_ring, per_transfer_context, nentries);
      |                     ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/slab.h:61:25: note: expanded from macro 'kzalloc_flex'
   61 |         const size_t __psize = struct_size_t(typeof(_p), _field, __n);  \
      |                                ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:453:2: note: expanded from macro 'struct_size_t'
  453 |         struct_size((type *)NULL, member, count)
      |         ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/overflow.h:436:18: note: expanded from macro 'struct_size'
  436 |                 sizeof(*(p)) + flex_array_size(p, member, count),       \
      |                                ^
note: (skipping 1 expansions in backtrace; use -fmacro-backtrace-limit=0 to see all)
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:87:28: note: expanded from macro '__must_be_array'
   87 | #define __must_be_array(a)      __same_type(a, &(a)[0])
      |                                 ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler_types.h:43:56: note: expanded from macro '__same_type'
   43 | #define __same_type(a, b)       __builtin_types_compatible_p(typeof(a), typeof(b))
      |                                                              ^
/private/tmp/src/UniXNU-raphael-iOS18-K20Pro-main/xnu-deps/build/ath10k/freebsd/sys/compat/linuxkpi/common/include/linux/compiler.h:63:29: note: expanded from macro 'typeof'
   63 | #define typeof(x)                       __typeof(x)
      |                                                 ^
4 errors generated.

```
