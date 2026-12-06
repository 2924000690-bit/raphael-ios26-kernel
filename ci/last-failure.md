# build failure 47597057020

sha: 772c6816c61e9692cea0dcd5b0a89330e128fbf5

## compile errors
```
```
## link errors
```
ld:  194 |         (mac2: warning: _sethidentifier '_RESERVEDIOService35' is reserved because it starts with '_' followed by a capital letter [-Wreserved-identifier]_dyl_
d  asse_620rs | tt        _aOenabte_tSl Me_ed_t(aa)tC tl|ra|is bs__buute_Di_eltin_c(cl(oaunrnseutRsaeensdte)_r)p(!(vedU;en
xu      )s| )e          ^)d

      |          ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h:134:37: note: expanded from macro 'mach_assert_enabled'
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/task.h:(  2557I134:O | 4S#:e  r warning: v identifier '__Reply__task_register_dyld_get_process_state_t' is reserved because it starts with '__' [-Wreserved-identifier]id
--
ld:  _ 150 | cond, "        note: smr_siexpanded from macro 'improbable_static_if'
nEerialiSdt  149 |         ERVED ## z __rclaep)) _f__lesassNai__v meultn= (ve d =#_b# ie 1nsldex_to ;_()  r        e_   e__l;relaxed  :m  
      | lock                  ^  
  n   o<scratch space>:139ach_assert_)enabled()    :timpro  held");1   :   note: \ expanded from here

      |   139 |          ^
_b Rable_s tat/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/assert.h:   i                 201   c_if(mac; ___h_av; }:\
--
ld:  "201:6:116)  | ;note: # expanded from macro 'assertf'd\
ef
  i      201n|  | e        ^         
if_/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h _:(S201mT:aC6c_:hB _Ynote: a_expanded from macro 'assertf'sT
s  201 |         Oei_rfOt B_(Jem_naCacNbhVl_(eaTds)_s ee xr pt r_ (e en xa_)b_ && ls_et_dcb__uecixolpntrvi(ener_xte)_x bp&ye&tc et_s(__!bt(uoei_xl#)t#,iT n
0_      Le| )x                                     ^)p
 { <scratch space>:12:e 1c :t  ( note: ! \
--
ld: (In file included from /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/bsd/netinet/in.hp :o/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/bsd/sys/sysctl.h568r::twarning: 8: 3)  :: identifier '__u6_addr8' is reserved because it starts with '__' [-Wreserved-identifier]
     warning: identifier '__msfilterreq' is reserved because it starts with '__' [-Wreserved-identifier]
   568 | 161 |    st  note: expanded from macro 'mach_assert_enabled_expr' ruc  t          
 _1079:
In file included from  i  194 |  _ms        of _i/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/bsd/sys/proc_internal.hllte:        o(rc84rk   _eq _:
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/bsd/sys/proc_ro.h:u_ 79:3m{iheln
      | :d       ^t8_a(ipc  
--
ld:   " 50)warning:  | ;identifier '__sa_sigaction' is reserved because it starts with '__' [-Wreserved-identifier]e 
xt\  e
414r       | n|                  ^uv
seo/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/assert.hri:6d2014 :_ 6a :d     note: expanded from macro 'assertf'
dr   201 |         _t      i  f__ _e(snablmachae___aspsirsgeeaercmttp_itenaboilnoe;nd
(_      ve| ox                        ^ip
d);
--
ld: note: expanded from macro '__STC_DECONST_AND_CONVERT'
) *__ptr      73156= |  |           ( _p _t rrSe)Ts;Au Gl  t SIn file included from  = /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/tests/kernel_tests.c:29:
T0In file included from YPE ;/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/kern_types.h* :_ 36_ :
s In file included from i /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/mach/mach_types.hn :g 109l :
e /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/mach/vm_region.h  :_ 406_ :s 26a :u  _dec warning: onst    identifier '__pad' is reserved because it starts with '__' [-Wreserved-identifier]_ 
val   ; 406   |                i  n  t                                        \  
          |                                                                   ^  
--
ld: lock no:
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/ipc/ipc_object.h:460:/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h:194:3: t e2:note: d expanded from macro 'mach_assert_enabled_expr'he_ex
ld  pwarning: 194ridentifier '__ptr' is reserved because it starts with '__' [-Wreserved-identifier] | (
ex) &&/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/ipc/ipc_object.h:320:59: note: expanded from macro 'io_lock_held'
  320 | #define io_lock_held(io)  "); \
      |         ^
!(e/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/assert.h        (x        ):  _\_zalloc_fl
--
ld:  t_58expanded from macro 'smr_serialized_store_relaxed_assert'a: em_note: nt_to
p(!(ex))230 | __QUEUEexpanded from macro 'improbable_static_if'
       h  201 |         assertf(held_cond, "smr_serialized_store_relaxed: lock not held"); \
      |         ^
```
## patch problems
```
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/link_kdk.patch (already upstream, previously applied, or malformed): error: patch failed: makedefs/MakeInc.def:1095
error: makedefs/MakeInc.def: patch does not apply
[33;01m[warning] [39;49;00mSkipping patch /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/patches/26.0/remove_applefeatures_include.patch (already upstream, previously applied, or malformed): error: patch failed: osfmk/vm/vm_resident.c:61
error: osfmk/vm/vm_resident.c: patch does not apply
```
## build.log tail
```
  126 |                 bool __ovr = os_add_overflow(in, (__typeof__(*out))PAGE_MASK, out); \
      |                      ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/vm_param.h:461:6: warning: identifier '__ovr' is reserved because it starts with '__' [-Wreserved-identifier]
  461 |         if (round_page_overflow(x, &x)) {
      |             ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/vm_param.h:126:15: note: expanded from macro 'round_page_overflow'
  126 |                 bool __ovr = os_add_overflow(in, (__typeof__(*out))PAGE_MASK, out); \
      |                      ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/vm_param.h:470:6: warning: identifier '__ovr' is reserved because it starts with '__' [-Wreserved-identifier]
  470 |         if (round_page_overflow(x, &x)) {
      |             ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/vm_param.h:126:15: note: expanded from macro 'round_page_overflow'
  126 |                 bool __ovr = os_add_overflow(in, (__typeof__(*out))PAGE_MASK, out); \
      |                      ^
clang: warning: no such include directory: '/Applications/Xcode_26.6.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk/usr/local/include/iBoot' [-Wmissing-include-dirs]
clang: warning: no such include directory: '/Applications/Xcode_26.6.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk//System/Library/Frameworks/Kernel.framework/Versions/A/PrivateHeaders/AppleFeatures' [-Wmissing-include-dirs]
clang: warning: no such include directory: '/Applications/Xcode_26.6.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX26.5.sdk//System/Library/Frameworks/Kernel.framework/Versions/A/PrivateHeaders/platform' [-Wmissing-include-dirs]
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/libsa/lastkerneldataconst.c:49:65: warning: identifier '_lastkerneldataconst' is reserved because it starts with '_' at global scope [-Wreserved-identifier]
   49 | const vm_offset_t    __attribute__((section("__DATA,__data")))  _lastkerneldataconst         = (vm_offset_t)&data_const_padding[0];
      |                                                                 ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/libsa/lastkerneldataconst.c:50:65: warning: identifier '_lastkerneldataconst_padsize' is reserved because it starts with '_' at global scope [-Wreserved-identifier]
   50 | const vm_size_t      __attribute__((section("__DATA,__data")))  _lastkerneldataconst_padsize = sizeof(data_const_padding);
      |                                                                 ^
103 warnings generated.
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/version.c:39:12: warning: identifier '__kernelVersionString' is reserved because it starts with '__' [-Wreserved-identifier]
   39 | const char __kernelVersionString[] __attribute__((used)) = "@(#)VERSION: " OSTYPE " Kernel Version 25.5.0: Wed Jun 17 23:28:50 UTC 2026; runner:xnu-12377.121.6";
      |            ^
1 warning generated.
[[1marm64      sweet[m] [1;35m         LD[m kernel.development.sweet.unstripped.noctf[m
/bin/cat /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//osfmk/DEVELOPMENT/osfmk.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//bsd/DEVELOPMENT/bsd.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//libkern/DEVELOPMENT/libkern.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//iokit/DEVELOPMENT/iokit.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//pexpert/DEVELOPMENT/pexpert.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//libsa/DEVELOPMENT/libsa.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//security/DEVELOPMENT/security.filelist /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//san/DEVELOPMENT/san.filelist < /dev/null > link.filelist
if [ -n "" ]; then \
		for o in ; do \
			test -f "$o" || { echo "KERNEL_EXTRA_OBJECTS: $o is missing" >&2; exit 1; }; \
			printf '%s\n' "$o" >> link.filelist; \
		done; \
	fi
/Applications/Xcode_26.6.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/clang++ -nostdlib -nostdlib -fapple-kext -Wl,-e,__start -Wl,-sectalign,__TEXT,__text,0x1000 -Wl,-sectalign,__DATA,__common,0x1000 -Wl,-sectalign,__DATA,__bss,0x1000 -Wl,-sectcreate,__PRELINK_TEXT,__text,/dev/null -Wl,-segprot,__PRELINK_TEXT,r-x,r-x -Wl,-sectcreate,__PRELINK_INFO,__info,/dev/null -Wl,-pagezero_size,0x0 -Wl,-version_load_command -Wl,-function_starts -Wl,-headerpad,152 -L/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/fakeroot/usr/local/lib/kernel -lfirehose_kernel -L/Library/Developer/KDKs/KDK_26.5_25F71.kdk//usr/local/lib/kernel/platform -arch arm64   -Wl,-pie -Wl,-static -Wl,-segaddr,__PRELINK_TEXT,0xfffffe0004004000 -Wl,-image_base,0xfffffe0007004000 -Wl,-rename_section,__HIB,__text,__TEXT_EXEC,__hib_text -Wl,-rename_section,__HIB,__const,__DATA_CONST,__hib_const -Wl,-rename_section,__HIB,__cstring,__DATA_CONST,__hib_const -Wl,-rename_section,__HIB,__literal8,__DATA_CONST,__hib_const -Wl,-rename_section,__HIB,__literal16,__DATA_CONST,__hib_const -Wl,-rename_segment,__HIB,__HIBDATA -Wl,-sectalign,__DATA,__const,0x4000 -Wl,-sectalign,__DATA,__percpu,0x4000 -Wl,-sectalign,__DATA,__data,0x4000 -Wl,-rename_section,__DATA,__mod_init_func,__DATA_CONST,__mod_init_func -Wl,-rename_section,__DATA,__mod_term_func,__DATA_CONST,__mod_term_func -Wl,-rename_section,__DATA,__auth_ptr,__DATA_CONST,__auth_ptr -Wl,-rename_section,__DATA,__auth_got,__DATA_CONST,__auth_got -Wl,-rename_section,__DATA,__const,__DATA_CONST,__const -Wl,-segprot,__DATA_CONST,r--,r-- -Wl,-rename_section,__KLD,__const,__KLDDATA,__const -Wl,-rename_section,__KLD,__cstring,__KLDDATA,__cstring -Wl,-segprot,__KLDDATA,rw-,rw- -Wl,-segprot,__KLD,r-x,r-x -Wl,-rename_section,__TEXT,__text,__TEXT_EXEC,__text -Wl,-rename_section,__TEXT,__stubs,__TEXT_EXEC,__stubs -Wl,-sectcreate,"__PLK_TEXT_EXEC",__text,/dev/null -Wl,-sectcreate,__PRELINK_DATA,__data,/dev/null -Wl,-sectcreate,"__PLK_DATA_CONST",__data,/dev/null -Wl,-sectcreate,"__PLK_LLVM_COV",__llvm_covmap,/dev/null -Wl,-sectcreate,"__PLK_LINKEDIT",__data,/dev/null -Wl,-rename_section,__PPLDATA,__const,__PPLDATA_CONST,__const -Wl,-segment_order,__TEXT:__DATA_CONST:__DATA_SPTM:__LINKEDIT:__TEXT_EXEC:__TEXT_BOOT_EXEC:__KLD:__PPLTEXT:__PPLTRAMP:__PPLDATA_CONST:__LASTDATA_CONST:__LAST:__PPLDATA:__KLDDATA:__DATA:__HIBDATA:__BOOTDATA -Wl,-segprot,__TEXT,r--,r-- -Wl,-segprot,__TEXT_EXEC,r-x,r-x -Wl,-segprot,__TEXT_BOOT_EXEC,r-x,r-x -Wl,-segprot,__PPLTEXT,r-x,r-x -Wl,-segprot,__PPLTRAMP,r-x,r-x -Wl,-segprot,__PPLDATA_CONST,r--,r-- -Wl,-segprot,__LASTDATA_CONST,r--,r-- -Wl,-segprot,__LAST,r-x,r-x   -mmacosx-version-min=26.5 -DXNU_TARGET_OS_OSX   -Wl,-alias_list,/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//all-alias.exp -Wl,-sectcreate,__LINKINFO,__symbolsets,/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//symbolsets.plist -Wl,-segprot,__LINKINFO,r--,r-- -filelist link.filelist lastkerneldataconst.o lastkernelconstructor.o nonlto.o version.o -o /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//kernel.development.sweet.unstripped.noctf -lcc_kext -L/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/fakeroot/usr/local/lib/kernel -lfirehose_kernel -L/Library/Developer/KDKs/KDK_26.5_25F71.kdk//usr/local/lib/kernel/platform -lfirehose_kernel
ld: warning: ignoring duplicate libraries: '-lfirehose_kernel'
Undefined symbols for architecture arm64:
  "_hakios_io80211_stub_start", referenced from:
      _whole_thread in hakios.wifi.o
ld: symbol(s) not found for architecture arm64
clang++: error: linker command failed with exit code 1 (use -v to see invocation)
make[3]: *** [/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//kernel.development.sweet.unstripped.noctf] Error 1
make[3]: Target `do_build_all' not remade because of errors.
make[3]: Target `do_build_all' not remade because of errors.
make[2]: *** [build_all] Error 2
make[1]: *** [build_all_bootstrap_DEVELOPMENT^ARM64^SWEET] Error 2
make[1]: Target `install' not remade because of errors.
make: *** [install] Error 2
```
