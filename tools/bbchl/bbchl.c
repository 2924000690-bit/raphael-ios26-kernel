// bbchl.c — load the system Chlorophyll bundle into backboardd and register its
// Metal device, so QuartzCore builds CA::OGL::MetalContext instead of
// compositing on the CPU.
//
// This dylib is only ever loaded by backboardd (LC_LOAD_WEAK_DYLIB in its
// header), so no program-name gate: getprogname() answers an empty string in
// this root and used to make the constructor bail out silently.
//
// Stage markers go to stderr through a raw svc.
#define CHL_BUNDLE "/System/Library/Extensions/Chlorophyll.bundle/Chlorophyll"

extern void *dlopen(const char *path, int flags);
extern void *dlsym(void *handle, const char *name);
extern char *dlerror(void);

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

static unsigned long
slen(const char *s)
{
	unsigned long n = 0;
	while (s[n] && n < 400) n++;
	return n;
}

static void
smark(const char *s)
{
	sc4(4 /* write */, 2 /* stderr */, (long)s, (long)slen(s), 0);
}

static void
sstr(const char *tag, const char *s)
{
	smark(tag);
	sc4(4, 2, (long)s, (long)slen(s), 0);
	smark("\n");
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

__attribute__((constructor))
static void
bbchl_init(void)
{
	smark("BB M1 enter\n");

	void *h = dlopen(CHL_BUNDLE, 0x101);
	shex("BB M4 handle=", (unsigned long)h);
	if (h == 0) {
		char *e = dlerror();
		sstr("BB M5 dlopen-failed: ", e ? e : "(nil)");
		return;
	}

	void *(*create)(void) = (void *(*)(void))dlsym(h, "bgmtl_create_device");
	void (*add)(void *) = (void (*)(void *))dlsym((void *)-2, "MTLAddDevice");
	void *(*all)(void) = (void *(*)(void))dlsym((void *)-2, "MTLCopyAllDevices");
	shex("BB M6 create=", (unsigned long)create);
	shex("BB M7 add=", (unsigned long)add);
	shex("BB M8 copyall=", (unsigned long)all);
	if (create == 0 || add == 0 || all == 0) {
		smark("BB M9 symbols-missing\n");
		return;
	}

	smark("BB MA0 init-metal\n");
	void *arr = all();
	shex("BB MA1 all=", (unsigned long)arr);

	smark("BB MA create-start\n");
	void *dev = create();
	shex("BB MB dev=", (unsigned long)dev);
	if (dev == 0) {
		smark("BB MC create-nil\n");
		return;
	}
	smark("BB MD registering\n");
	add(dev);
	smark("BB ME registered\n");
}