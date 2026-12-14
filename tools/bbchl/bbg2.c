// bbg2.c — crash-proof probe: read our own __got slot for getprogname and print
// (a) the slot address and (b) the raw 64-bit value, using only raw svc writes.
// No imports are called, no local arrays, no stack protector.
extern const char *getprogname(void);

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

__attribute__((noinline))
static void
shex(const char *tag, unsigned long v)
{
	static const char dig[] = "0123456789abcdef";
	smark(tag);
	for (int k = 60; k >= 0; k -= 4) {
		char c = dig[(v >> k) & 0xf];
		sc4(4, 2, (long)&c, 1, 0);
	}
	char nl = '\n';
	sc4(4, 2, (long)&nl, 1, 0);
}

__attribute__((constructor))
static void
bbg2_init(void)
{
	smark("G2 M1\n");
	unsigned long *slot = (unsigned long *)(void *)&getprogname;
	shex("G2 slot=", (unsigned long)(void *)slot);
	shex("G2 val=", *slot);
	smark("G2 done\n");
}