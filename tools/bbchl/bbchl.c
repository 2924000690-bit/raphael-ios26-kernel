// bbchl.c — load the system Chlorophyll bundle into backboardd and register
// its Metal device, so QuartzCore builds CA::OGL::MetalContext instead of
// compositing on the CPU. Plain C: no Foundation, no Metal link, just
// dlopen/dlsym, so the dylib stays inside the 25 KB slot it lives in.
//
// Loaded through a weak LC_LOAD_DYLIB; every failure path leaves backboardd
// stock. Kill switch: /private/var/tmp/bbchl.off.
//
// Stage markers are written to the first 4 KB of a sacrificial cache file
// (size and catalog entry untouched) so the last reached stage can be read
// back with raw dd even if HFS metadata never flushes.
#include <dlfcn.h>
#include <fcntl.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define CHL_BUNDLE "/System/Library/Extensions/Chlorophyll.bundle/Chlorophyll"
#define LOG_PATH "/private/var/tmp/bbchl.log"
#define OFF_PATH "/private/var/tmp/bbchl.off"
#define MARK_PATH \
	"/private/var/tmp/coreui-iconlayerstack-95B139AF-3DC1-4698-B1E6-20500FB786AD-235-000000008655392A.car"

static void
mark(const char *s)
{
	int fd = open(MARK_PATH, O_WRONLY);

	if (fd < 0) {
		return;
	}
	write(fd, s, strlen(s));
	close(fd);
}

static void
bblog(const char *fmt, ...)
{
	FILE *f = fopen(LOG_PATH, "a");
	va_list ap;

	if (f == NULL) {
		return;
	}
	va_start(ap, fmt);
	vfprintf(f, fmt, ap);
	va_end(ap);
	fprintf(f, "\n");
	fclose(f);
}

__attribute__((constructor))
static void
bbchl_init(void)
{
	mark("M1 construct");
	if (strcmp(getprogname(), "backboardd") != 0) {
		mark("M2 not-backboardd");
		return;
	}
	if (access(OFF_PATH, F_OK) == 0) {
		mark("M3 kill-switch");
		bblog("bbchl: %s present, stock", OFF_PATH);
		return;
	}

	mark("M4 dlopen-start");
	bblog("bbchl: loading %s", CHL_BUNDLE);
	void *h = dlopen(CHL_BUNDLE, RTLD_NOW | RTLD_GLOBAL);
	if (h == NULL) {
		mark("M5 dlopen-failed");
		bblog("bbchl: dlopen failed: %s", dlerror());
		return;
	}
	mark("M6 dlopen-ok");

	void *(*create)(void) = (void *(*)(void))dlsym(h, "bgmtl_create_device");
	void (*add)(void *) = (void (*)(void *))dlsym(RTLD_DEFAULT, "MTLAddDevice");
	void *(*all)(void) = (void *(*)(void))dlsym(RTLD_DEFAULT, "MTLCopyAllDevices");
	if (create == NULL || add == NULL || all == NULL) {
		mark("M7 symbols-missing");
		bblog("bbchl: symbols missing create=%p add=%p all=%p", create, add, all);
		return;
	}
	mark("M8 create-start");

	void *pool = NULL;
	void *(*push)(void) = (void *(*)(void))dlsym(RTLD_DEFAULT, "objc_autoreleasePoolPush");
	void (*pop)(void *) = (void (*)(void *))dlsym(RTLD_DEFAULT, "objc_autoreleasePoolPop");
	if (push != NULL && pop != NULL) {
		pool = push();
	}

	void *dev = create();
	if (dev == NULL) {
		mark("M9 create-nil");
		bblog("bbchl: bgmtl_create_device returned nil");
	} else {
		mark("MA registering");
		bblog("bbchl: device %p, registering", dev);
		add(dev);
		mark("MB registered");
		bblog("bbchl: registered");
	}

	if (pool != NULL) {
		pop(pool);
	}
	mark("MC done");
}
