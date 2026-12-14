// bbg3.c — print addresses that need no fixups (PC-relative only), one full
// line per value so a later crash cannot eat the line. Then read the __got slot
// address and its raw value, each on its own line.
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
pline(const char *tag, unsigned long v)
{
	static const char dig[] = "0123456789abcdef";
	char b[40];
	int i = 0;
	while (tag[i] && i < 8) {
		b[i] = tag[i];
		i++;
	}
	b[i++] = '=';
	for (int k = 60; k >= 0; k -= 4) {
		b[i++] = dig[(v >> k) & 0xf];
	}
	b[i++] = '\n';
	sc4(4, 2, (long)b, (long)i, 0);
}

__attribute__((constructor))
static void
bbg3_init(void)
{
	pline("M1", (unsigned long)(void *)&bbg3_init);
	pline("P1", (unsigned long)(void *)&pline);
	pline("S1", (unsigned long)(void *)&getprogname);
	pline("V1", *(unsigned long *)(void *)&getprogname);
}