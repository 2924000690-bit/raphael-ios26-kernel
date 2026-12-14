// bbsl.c — second control: same raw-syscall marker, but additionally call the
// System-level dlopen (__sl_dlopen) that backboardd itself imports, first on the
// small libdrm dylib and then on the Chlorophyll bundle. The marker keeps the
// last stage reached, so a crash inside the call shows up as "SL-C calling".
#define MARK_PATH \
	"/private/var/tmp/coreui-iconlayerstack-95B139AF-3DC1-4698-B1E6-20500FB786AD-235-000000008655392A.car"
#define LIBDRM "/System/Library/Extensions/Chlorophyll.bundle/libdrm.2.dylib"
#define CHL_BUNDLE "/System/Library/Extensions/Chlorophyll.bundle/Chlorophyll"

extern void *_sl_dlopen(const char *path, int flags);

static long
sc4(long n, long a, long b, long c, long d)
{
	register long x0 __asm("x0") = a;
	register long x1 __asm("x1") = b;
	register long x2 __asm("x2") = c;
	register long x3 __asm("x3") = d;
	register long x16 __asm("x16") = n;
	__asm volatile("svc #0x80" : "+r"(x0) : "r"(x1), "r"(x2), "r"(x3), "r"(x16) : "memory");
	return x0;
}

#define SYS_write 4
#define SYS_close 6
#define SYS_openat 463
#define AT_FDCWD (-2)
#define O_WRONLY 1

static void
mark(const char *s, unsigned long n)
{
	long fd = sc4(SYS_openat, AT_FDCWD, (long)MARK_PATH, O_WRONLY, 0);
	if (fd < 0) return;
	sc4(SYS_write, fd, (long)s, (long)n, 0);
	sc4(SYS_close, fd, 0, 0, 0);
}

__attribute__((constructor))
static void
bbsl_init(void)
{
	mark("SL-A start\n", 11);
	void *h = _sl_dlopen(LIBDRM, 2);
	mark(h ? "SL-B libdrm-ok\n" : "SL-C libdrm-nil\n", 16);
	void *c = _sl_dlopen(CHL_BUNDLE, 2);
	mark(c ? "SL-D chl-ok\n" : "SL-E chl-nil\n", 13);
}