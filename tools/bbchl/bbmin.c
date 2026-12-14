// bbmin.c — control experiment: a dylib that imports nothing at all and only
// leaves a marker through raw syscalls. If backboardd survives with this loaded,
// dyld can map/sign/initialise our dylibs and the fault is in the real loader.
#define MARK_PATH \
	"/private/var/tmp/coreui-iconlayerstack-95B139AF-3DC1-4698-B1E6-20500FB786AD-235-000000008655392A.car"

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
bbmin_init(void)
{
	mark("MIN-A loaded\n", 13);
}