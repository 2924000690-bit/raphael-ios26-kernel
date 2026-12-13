// bbchl.c — load the system Chlorophyll bundle into backboardd and register
// its Metal device, so QuartzCore builds CA::OGL::MetalContext instead of
// compositing on the CPU.
//
// dyld on this root has no `_dlopen` export (backboardd imports __sl_dlopen),
// so everything here uses only symbols that backboardd itself already binds:
// __sl_dlopen, dlsym, getprogname, open/close/write.
//
// Stage markers are written to the first bytes of a sacrificial cache file
// (size and catalog entry untouched) so the last reached stage can be read
// back with raw dd even if HFS metadata never flushes.
#define CHL_BUNDLE "/System/Library/Extensions/Chlorophyll.bundle/Chlorophyll"
#define MARK_PATH \
	"/private/var/tmp/coreui-iconlayerstack-95B139AF-3DC1-4698-B1E6-20500FB786AD-235-000000008655392A.car"
#define OFF_PATH "/private/var/tmp/bbchl.off"

extern void *__sl_dlopen(const char *path, int flags);
extern void *dlsym(void *handle, const char *name);
extern const char *getprogname(void);
extern int open(const char *path, int flags, ...);
extern int close(int fd);
extern long write(int fd, const void *buf, unsigned long len);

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

static void
mark(const char *s)
{
	int fd = open(MARK_PATH, 1 /* O_WRONLY */);
	if (fd < 0) return;
	write(fd, s, slen(s));
	close(fd);
}

__attribute__((constructor))
static void
bbchl_init(void)
{
	mark("M1 construct\n");
	if (scmp(getprogname(), "backboardd") != 0) {
		mark("M2 not-backboardd\n");
		return;
	}
	int off = open(OFF_PATH, 0 /* O_RDONLY */);
	if (off >= 0) {
		close(off);
		mark("M3 kill-switch\n");
		return;
	}

	mark("M4 dlopen-start\n");
	void *h = __sl_dlopen(CHL_BUNDLE, 2 | 0x100);
	if (h == 0) {
		mark("M5 dlopen-failed\n");
		return;
	}
	mark("M6 dlopen-ok\n");

	void *(*create)(void) = (void *(*)(void))dlsym(h, "bgmtl_create_device");
	void (*add)(void *) = (void (*)(void *))dlsym((void *)-2 /* RTLD_DEFAULT */, "MTLAddDevice");
	void *(*all)(void) = (void *(*)(void))dlsym((void *)-2, "MTLCopyAllDevices");
	if (create == 0 || add == 0 || all == 0) {
		mark("M7 symbols-missing\n");
		return;
	}
	mark("M8 create-start\n");

	void *pool = 0;
	void *(*push)(void) = (void *(*)(void))dlsym((void *)-2, "objc_autoreleasePoolPush");
	void (*pop)(void *) = (void (*)(void *))dlsym((void *)-2, "objc_autoreleasePoolPop");
	if (push != 0 && pop != 0) pool = push();

	void *dev = create();
	if (dev == 0) {
		mark("M9 create-nil\n");
	} else {
		mark("MA registering\n");
		add(dev);
		mark("MB registered\n");
	}
	if (pool != 0) pop(pool);
	mark("MC done\n");
}
