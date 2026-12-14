// bbgot.c — read back the __auth_got slot for an imported function and print
// its raw 64-bit value *before* calling it. Tells apart "dyld never bound the
// import" (slot still holds the chained-fixup encoding 0xc009...000N) from
// "bound but braa authentication fails" (slot holds a signed 0x...8xxxx pointer).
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
bbgot_init(void)
{
	smark("GT M1\n");
	unsigned long *slot = (unsigned long *)(void *)&getprogname;
	shex("GT slot=", (unsigned long)(void *)slot);
	shex("GT val=", *slot);
	const char *pn = getprogname();
	shex("GT ret=", (unsigned long)(void *)pn);
	smark("GT done\n");
}