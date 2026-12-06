# build failure 47598964552

sha: 382679f4ef0cb76b78fb1fcb69da81a8294ff3c3

## compile errors
```
```
## link errors
```
ld:   svoi,td a649 const str _utc | lt        oc| ^
RESERVEDe         k not he lsf## className_a #vt _ d#__ dattindri/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/arm64/sleh.cex sb(e)et
      |                  ^
 *_p)
      u<scratch space>| "::38t72:d^warning: identifier '__result' is reserved because it starts with '__' [-Wreserved-identifier]
e__((unuse1: note: expanded from here
_s   );/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/smr.h
--
ld: _sl/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h ock::134:e_T> str22r) | 37: notauctenote:   expanded from macro 'mach_assert_enabled'rh
eed_e:mov  134 warning: variable length array folded to constant array as an extension [-Wgnu-folding-constant]esx_l | pd#o" i) n; terd \
p|      
ee rf | i         ^ne ((el
 /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h:201 em :a 6ch_mea  s :s  e note: r expanded from macro 'assertf'
 t1417 |           201_ena  | b         l ie fd  ( () mac _h x_{_   ctypb ede)ufh)); iiama ps_robT tasype&b; l}&e_sl;
       t| ea                ^rt
--
ld: 
tr__1180 |         }__Rt;
      |                ^
cond, "smr_serialized_store_relaxed: lock not held" __R/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/lock_group.he  p):e76:
In file included from /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/bsd/sys/proc_internal.h:78145;:
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/smr.hl \ply__h126:o | 16:
:1470st_yld"      |         ^
--
ld: lock not heldnu      | "f)d            ^isd
ns;e (\io)  
 __yidentifier '__l' is reserved because it starts with '__' [-Wreserved-identifier]eSTC_Dnc       /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/libkern/os/alloc_util.h:de    x|         ^
         a(/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h:201IO69:14bC:PU, 4)l;
e
      |         ^
asser note: /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/libkern/libkern/c++/OSMetaClass.h:2489t_(waitq:18: note: :_h s1,expanded from macro 'os_ptr_load_and_erase't __attelrib6d: expanded from macro 'OSMetaClassDeclareReservedUnused' 
--
ld: note: expanded from macro '__STC_DISPATCH1'
e  499_fine | #define  134 |    #mach_ass# e:de___exr# s  dtpuSontain_enabled(efin) r(ex) && __e  bubsy stem mach_assTC note: iert__DISPATCHenabelexpanded from macro '_OSDeclareDefaultStructors'
1(bi 1881 |         OSDrtmeclareCledpase, No()    iin, rmm_expect(!(e.om_of(io, sponr_v bable_statob..itcStru_if(macha)ble__x), 0asrucstacttors#tseL))rt)
      |                                     ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/machine/static_if.h:150ic_:6: note: expanded from macro 'improbable_static_if'
   150 | i _#i _pf(mac_entry_c(h_as        inCO csertNC_#)t __ {      \
      |             ^
--
ld: lock n/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/zalloc.h
(mach_asoesert_ena/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h:db802_/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/smr_types.ht:: e:194lxheld"); \99pr(:42: warning: identifier '__smrq_link_t' is reserved because it starts with '__' [-Wreserved-identifier]1:ee
3: note: expanded from macro 'mach_assert_enabled_expr'
   x) &&
99:        d194 |   | t         y| __bui(pwarning: (eltin_expec        ^
def) || __m
t(!(ex), 0L)builtin_constant_p(!(ach_assert_enabled( SMR_POINTER(st) {      \
--
ld:  670 |         }"_##); \ To_
b_      
Req2jec:      tues |                                      ^
| t__<scratch space>(po:96warning: identifier '__desc_3U' is reserved because it starts with '__' [-Wreserved-identifier]rt:
))
        ^/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/assert.h      
:mach1| _:                                        ^v 
--
ld:  ()    impr197(ioo |         (mac125:bable_static_if(mach_assert)
      |                                     ^
2: note: expanded from macro 'smr_serialized_load_assert'
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/machine/static_if.h:149:12: note: expanded from macro 'improbable_static_if'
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
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::MetaClass::MetaClass()' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::gMetaClass' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::superClass' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::IO80211Interface()' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::~IO80211Interface()' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::metaClass' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::MetaClass::MetaClass()' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::IO80211Interface()' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'vtable for IO80211Interface' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::~IO80211Interface()' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::operator new(unsigned long)' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::IO80211Interface(OSMetaClass const*)' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
duplicate symbol 'IO80211Interface::operator delete(void*, unsigned long)' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/RaphaelIO80211.cpo
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/iokit/DEVELOPMENT/SweetNetwork.cpo
ld: 18 duplicate symbols
clang++: error: linker command failed with exit code 1 (use -v to see invocation)
make[3]: *** [/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//kernel.development.sweet.unstripped.noctf] Error 1
make[3]: Target `do_build_all' not remade because of errors.
make[3]: Target `do_build_all' not remade because of errors.
make[2]: *** [build_all] Error 2
make[1]: *** [build_all_bootstrap_DEVELOPMENT^ARM64^SWEET] Error 2
make[1]: Target `install' not remade because of errors.
make: *** [install] Error 2
```
