// bbs2.c — same job as bbchl.c, but every external symbol is one the SDK's
// libSystem actually exports, so the dylib links with normal two-level binds
// (no -undefined dynamic_lookup). __sl_dlopen is looked up by name at runtime.
//
// Why: with flat-lookup imports the linker emits chained-fixup bind entries and
// dyld on this root left them unapplied; the first __auth_stubs braa then died
// with SIGILL. Normal binds avoid that table entirely.
#define CHL_BUNDLE "/System/Library/Extensions/Chlorophyll.bundle/Chlorophyll"

extern void *dlsym(void *handle, const char *name);
extern const char *getprogname(void);

typedef void *(*dlopen_fn)(const char *, int);
typedef void *(*create_fn)(void);
typedef void (*add_fn)(void *);
typedef void *(*all_fn)(void);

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

static void
smark(const char *s)
{
	const char *p = s;
	while (*p) p++;
	sc4(4, 2, (long)s, (long)(p - s), 0);
}

static void
shex(const char *tag, unsigned long v)
{
	static const char dig[] = "0123456789abcdef";
	char b[24];
	int i = 0;
	for (int k = 60; k >= 0; k -= 4) {
		b[i++] = dig[(v >> k) & 0xf];
	}
	b[i++] = '\n';
	smark(tag);
	sc4(4, 2, (long)b, (long)i, 0);
}

static unsigned long
slen(const char *s)
{
	unsigned long n = 0;
	while (s[n]) n++;
	return n;
}

static int
scmp(const char *a, const char *b)
{
	while (*a && *a == *b) { a++; b++; }
	return (unsigned char)*a - (unsigned char)*b;
}

__attribute__((constructor))
static void
bbs2_init(void)
{
	smark("B2 M1 enter\n");
	const char *pn = getprogname();
	smark("B2 M2 prog=");
	sc4(4, 2, (long)pn, (long)slen(pn), 0);
	smark("\n");
	if (scmp(pn, "backboardd") != 0) {
		return;
	}

	dlopen_fn dlo = (dlopen_fn)dlsym((void *)-2, "__sl_dlopen");
	shex("B2 M3 sl_dlopen=", (unsigned long)dlo);
	if (dlo == 0) {
		smark("B2 M3b no-sl_dlopen\n");
		return;
	}

	void *h = dlo(CHL_BUNDLE, 2 | 0x100);
	shex("B2 M4 handle=", (unsigned long)h);
	if (h == 0) {
		smark("B2 M5 dlopen-failed\n");
		return;
	}

	create_fn create = (create_fn)dlsym(h, "bgmtl_create_device");
	add_fn add = (add_fn)dlsym((void *)-2, "MTLAddDevice");
	all_fn all = (all_fn)dlsym((void *)-2, "MTLCopyAllDevices");
	shex("B2 M6 create=", (unsigned long)create);
	if (create == 0 || add == 0 || all == 0) {
		smark("B2 M9 symbols-missing\n");
		return;
	}

	smark("B2 MA create-start\n");
	void *dev = create();
	shex("B2 MB dev=", (unsigned long)dev);
	if (dev == 0) {
		smark("B2 MC create-nil\n");
		return;
	}
	smark("B2 MD registering\n");
	add(dev);
	smark("B2 ME registered\n");
}