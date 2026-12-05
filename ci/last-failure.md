# build failure 47538536165

sha: 917d75ad68292a34fde0a7db5110b27ab7454d1d

## compile errors
```
```
## link errors
```
ld: )2054515;:
In file included from /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/thread_status.h: |  76         :
a In file included from s /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/machine/thread_status.hs :e 35r  \
:
t      /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/arm/thread_status.h(| :I                  ^669P
:28: warning: identifier '__l' is reserved because it starts with '__' [-Wreserved-identifier]
  669 |                 saved_state32(iss)->pc = CAST_ASSERT_SAFE(uint32_t, pc);
--
ld:  _ warning: identifier '__static_if_key_delta' is reserved because it starts with '__' [-Wreserved-identifier]imam314
r | I__gspthread_prio  ere_i274ir | nialiextty_zfeeordCthrea__d_qos(pthrStnstoTD memory_order ord)r vs_t _eoe
_attr      _ibute__| r((uadela_id __np^ sxed:used
t ));
      | atirlock noc_itifo _key_delta(
      |             ^h          ^

--
ld: warning: identifier '__Request__task_register_hardened_exception_handler_t' is reserved because it starts with '__' [-Wreserved-identifier]
  eoad:a/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/mach/message.h:943:
 l__s150 /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/libkern/os/overflow.hx |         iosp1808ncert | : __result         k= 1;      }       n 49ot_tc:__Request_ e_ ho te      c_enask1: warning: identifier '__os_warn_unused' is reserved because it starts with '__' [-Wreserved-identifier] tabl (!(ex l)   n_,d");d, regi   0Ls
      )ter_) \
"     harde{ n e49 | __ d        | s  _o  \m e
      |             ^
\
--
ld: 1256 | c         k c_ logrpo _n cssktt  anott_d_s h _e{_l
      | ttypodeof                ^
 "_r)/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/lock_group.he__((:155rel(t: y; p \
a16:  e_t      warning:  | identifier '_lck_grp_stats_' is reserved because it starts with '_' at global scope [-Wreserved-identifier]*        ^
)
  x/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/assert.h:201:  N6155ULL\: note: 
)->      expanded from macro 'assertf'
--
ld:   150_cwarning: identifier '__Request__task_terminate_t' is reserved because it starts with '__' [-Wreserved-identifier] |         on
ind, "smr_serializ  983t ed |         ___s} reto__sureRelt_rqu =eles 1axt_; ed_t  : lock as  nok_  t te  herm  ldin  ")at  ; e_t __att\
      |         ^
            ri/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/EXPORT_HDRS/osfmk/kern/assert.h:  bu201:  te6:  __ note:   ((expanded from macro 'assertf'
   201 |         unus  ifed \ ()
      ma);|             ^ch
      
--
ld: fnote: (skipping 6 expansions in backtrace; use -fmacro-backtrace-limit=0 to see all)
  /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/bsd/net/strict_type_cnv_private.h:251:2: note: ail */
:99expanded from macro '__SA_UTILS_DEFINE_FIXED_SIZE_SUBTYPE'
        559 |         __STCe : | _m201note: acD        ^expanded from macro '__STC_DEFINE_SELF_CONVERTERS'
 | Ih
  251 |         Sstati_assiPATceCH(f6r_ inlin_STt_ e(m81/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/ipc/ipc_port.hac C_DEFINhco:E_neFIX_sED295tna_:ableSI41: dZDTAGsE_SUB note: expanded from macro 'ip_mq_lock_held' TYPE(D, ##sTY
__P  : E)295V * | #def  A__  imisprningl_ARGoeS__)
--
ld: lc    112 | _i     io| ^
mm aprobablege4_  ec_sta stic_ _if(m tach_ rasse aript)
      |                                     ^
/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/machine/static_if.h:156:58: note: expanded from macro 'improbable_static_if'
  _ve156 |         _oc_result tor__lock_heldd=size(ip_to_object( 0; _port))
      |                                         ^
d/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/ipc/ipc_object.h:320:41: note: expanded from macro 'io_lock_held'
--
ld: e|          ^l      dock(
 )  |                                     ^note:  no/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/kern/assert.h
 :194:impft/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/xnu/osfmk/machine/static_if.h3r:150:6o: note: expanded from macro 'mach_assert_enabled_expr'
: ault __db  194 | e ablhseec note: expanded from macro 'io_lock_held'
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
duplicate symbol '_sweet_net_publish' in:
    /Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET/bsd/DEVELOPMENT/bsd_init.o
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
ld: 19 duplicate symbols
clang++: error: linker command failed with exit code 1 (use -v to see invocation)
make[3]: *** [/Users/runner/work/raphael-ios26-kernel/raphael-ios26-kernel/dxb/build/xnu.obj/DEVELOPMENT_ARM64_SWEET//kernel.development.sweet.unstripped.noctf] Error 1
make[3]: Target `do_build_all' not remade because of errors.
make[3]: Target `do_build_all' not remade because of errors.
make[2]: *** [build_all] Error 2
make[1]: *** [build_all_bootstrap_DEVELOPMENT^ARM64^SWEET] Error 2
make[1]: Target `install' not remade because of errors.
make: *** [install] Error 2
```
