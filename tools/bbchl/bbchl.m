// bbchl.m — load the system Chlorophyll bundle into backboardd and register
// its Metal device, so QuartzCore builds CA::OGL::MetalContext instead of
// compositing on the CPU.
//
// Loaded through a weak LC_LOAD_DYLIB; every failure path leaves backboardd
// stock. Kill switch: /private/var/tmp/bbchl.off.
#import <Foundation/Foundation.h>
#import <CoreFoundation/CoreFoundation.h>
#import <Metal/Metal.h>
#include <dlfcn.h>
#include <stdarg.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

#define CHL_BUNDLE "/System/Library/Extensions/Chlorophyll.bundle/Chlorophyll"
#define LOG_PATH "/private/var/tmp/bbchl.log"
#define OFF_PATH "/private/var/tmp/bbchl.off"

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
	if (strcmp(getprogname(), "backboardd") != 0) {
		return;
	}
	if (access(OFF_PATH, F_OK) == 0) {
		bblog("bbchl: %s present, stock", OFF_PATH);
		return;
	}

	bblog("bbchl: loading %s", CHL_BUNDLE);
	void *h = dlopen(CHL_BUNDLE, RTLD_NOW | RTLD_GLOBAL);
	if (h == NULL) {
		bblog("bbchl: dlopen failed: %s", dlerror());
		return;
	}

	id (*create)(void) = (id (*)(void))dlsym(h, "bgmtl_create_device");
	void (*add)(id) = (void (*)(id))dlsym(RTLD_DEFAULT, "MTLAddDevice");
	NSArray *(*all)(void) = (NSArray *(*)(void))dlsym(RTLD_DEFAULT, "MTLCopyAllDevices");
	if (create == NULL || add == NULL || all == NULL) {
		bblog("bbchl: symbols missing create=%p add=%p all=%p", create, add, all);
		return;
	}

	// Apple GPU layouts this driver does not write: keep them off.
	CFPreferencesSetAppValue(CFSTR("CAEnableFramebufferCompression"), kCFBooleanFalse,
	    kCFPreferencesCurrentApplication);
	CFPreferencesSetAppValue(CFSTR("CAEnableIOSurfaceCompression"), kCFBooleanFalse,
	    kCFPreferencesCurrentApplication);
	CFPreferencesSetAppValue(CFSTR("CAEnableDeepFramebuffer"), kCFBooleanFalse,
	    kCFPreferencesCurrentApplication);

	@autoreleasepool {
		id dev = create();
		if (dev == nil) {
			bblog("bbchl: bgmtl_create_device returned nil");
			return;
		}
		bblog("bbchl: devices before registration: %lu", (unsigned long)[all() count]);
		add(dev);
		bblog("bbchl: registered, devices now: %lu", (unsigned long)[all() count]);
	}
}
