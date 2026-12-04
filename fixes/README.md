# fixes/

This directory is the only place `xnu-raphael.yml` picks local patches from.
Every `*.patch` here is copied to `dxb/patches/26.0/zz-fix-<name>.patch` and
applied **after** the Bergamota 12377 stack and the raphael 0260-0293 delta.
Unlike the stock dxb behaviour, a `zz-*` patch that fails to apply aborts the
build instead of being skipped silently.

Current run: baseline only. No fix patch present, so this build just re-verifies
that the full stack (248 Bergamota patches + raphael 0260-0293) still compiles
against KDK 26.5 / XNU 12377.121.6 on 2026-12-04.

Last known-good: run 46638995818 (2026-12-01), artifact `xnu-kernel` 162.2 MB.
