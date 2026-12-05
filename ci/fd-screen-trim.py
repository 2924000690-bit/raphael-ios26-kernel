#!/usr/bin/env python3
"""Apply Bergamota's fd-screen-trim additions to a Mesa 25.0.7 tree.

The upstream patch (Chlorophyll/patches/fd-screen-trim.patch) was written as
hunks anchored at end-of-file.  The Chlorophyll BO-cache patches touch the same
files before it, so `git apply` rejects it.  Everything it adds is an append
plus one constant, so apply it structurally instead of by line number.
"""
import os
import sys

root = sys.argv[1]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


BO_CACHE_CODE = r'''
/* Chlorophyll: what a device holds in buffers (alive, mapped into the process, kept in the two caches for reuse), and
 * a way to give back every cached one. iOS charges a process for its mapped GPU memory and kills an idle
 * iconservicesagent above 17 MB, so an idle process empties the caches (fd_screen_trim). */
void
fd_device_memory_stats(struct fd_device *dev, unsigned *live_bos, uint64_t *live_bytes, uint64_t *mapped_bytes,
                       unsigned *cached_bos, uint64_t *cached_bytes)
{
   *live_bos = *cached_bos = 0;
   *live_bytes = *mapped_bytes = *cached_bytes = 0;
   simple_mtx_lock(&table_lock);
   hash_table_foreach (dev->handle_table, e) {
      const struct fd_bo *bo = e->data;
      if (p_atomic_read(&bo->refcnt) == 0) {
         (*cached_bos)++;
         *cached_bytes += bo->size;
      } else {
         (*live_bos)++;
         *live_bytes += bo->size;
      }
      if (bo->map)
         *mapped_bytes += bo->size;
      if (getenv("FD_MEMSTATS_LIST"))
         fprintf(stderr, "  bo handle %u: %u bytes, refcnt %d, alloc_flags 0x%x, %s, iova 0x%llx\n", bo->handle, bo->size,
                 bo->refcnt, bo->alloc_flags, bo->map ? "mapped" : "not mapped", (unsigned long long)bo->iova);
   }
   simple_mtx_unlock(&table_lock);
}

void
fd_device_trim_caches(struct fd_device *dev)
{
   /* any time far past every buffer's free_time frees them all; each cache's own clock is put back so its next timed
    * cleanup is not skipped as "already done" */
   time_t t0 = dev->bo_cache.time, t1 = dev->ring_cache.time;
   fd_bo_cache_cleanup(&dev->bo_cache, (time_t)INT32_MAX);
   fd_bo_cache_cleanup(&dev->ring_cache, (time_t)INT32_MAX);
   dev->bo_cache.time = t0;
   dev->ring_cache.time = t1;
}
'''

DRMIF_DECLS = r'''/* Chlorophyll (freedreno_bo_cache.c) */
void fd_device_memory_stats(struct fd_device *dev, unsigned *live_bos, uint64_t *live_bytes, uint64_t *mapped_bytes,
                            unsigned *cached_bos, uint64_t *cached_bytes);
void fd_device_trim_caches(struct fd_device *dev);

'''

SCREEN_CODE = r'''
/* Chlorophyll: the screen's GPU buffer totals and the trim of its caches, for a user of the screen that sees only
 * struct pipe_screen (libbgair's rwa_device_memory / rwa_device_trim) */
void fd_screen_memory_stats(struct pipe_screen *pscreen, unsigned *live_bos, uint64_t *live_bytes, uint64_t *mapped_bytes,
                            unsigned *cached_bos, uint64_t *cached_bytes);
void fd_screen_trim(struct pipe_screen *pscreen);

void
fd_screen_memory_stats(struct pipe_screen *pscreen, unsigned *live_bos, uint64_t *live_bytes, uint64_t *mapped_bytes,
                       unsigned *cached_bos, uint64_t *cached_bytes)
{
   fd_device_memory_stats(fd_screen(pscreen)->dev, live_bos, live_bytes, mapped_bytes, cached_bos, cached_bytes);
}

void
fd_screen_trim(struct pipe_screen *pscreen)
{
   fd_device_trim_caches(fd_screen(pscreen)->dev);
}
'''

# 1. freedreno_bo_cache.c: the stats/trim implementation
p = os.path.join(root, "src/freedreno/drm/freedreno_bo_cache.c")
s = read(p)
if "fd_device_memory_stats(struct fd_device *dev" not in s:
    write(p, s.rstrip() + "\n" + BO_CACHE_CODE)
    print("APPEND fd_device_memory_stats/fd_device_trim_caches -> freedreno_bo_cache.c")
else:
    print("SKIP freedreno_bo_cache.c (already present)")

# 2. freedreno_drmif.h: declarations inside the include guard
p = os.path.join(root, "src/freedreno/drm/freedreno_drmif.h")
s = read(p)
if "fd_device_memory_stats(struct fd_device *dev" not in s:
    anchor = "#endif /* FREEDRENO_DRMIF_H_ */"
    assert anchor in s, "freedreno_drmif.h: include guard tail not found"
    s = s.replace(anchor, DRMIF_DECLS + anchor, 1)
    write(p, s)
    print("INSERT declarations -> freedreno_drmif.h")
else:
    print("SKIP freedreno_drmif.h (already present)")

# 3. freedreno_priv.h: 512 KB heap blocks instead of 4 MB (iOS jetsam)
p = os.path.join(root, "src/freedreno/drm/freedreno_priv.h")
s = read(p)
old = "#define FD_BO_HEAP_BLOCK_SIZE (4 * 1024 * 1024)"
if old in s:
    s = s.replace(old, "#define FD_BO_HEAP_BLOCK_SIZE (512 * 1024)", 1)
    write(p, s)
    print("REPLACE FD_BO_HEAP_BLOCK_SIZE -> 512 KB")
elif "#define FD_BO_HEAP_BLOCK_SIZE (512 * 1024)" in s:
    print("SKIP FD_BO_HEAP_BLOCK_SIZE (already 512 KB)")
else:
    raise SystemExit("freedreno_priv.h: FD_BO_HEAP_BLOCK_SIZE definition not found")

# 4. gallium/drivers/freedreno/freedreno_screen.c: pipe_screen entry points
p = os.path.join(root, "src/gallium/drivers/freedreno/freedreno_screen.c")
s = read(p)
if "fd_screen_memory_stats(struct pipe_screen *pscreen" not in s:
    write(p, s.rstrip() + "\n" + SCREEN_CODE)
    print("APPEND fd_screen_memory_stats/fd_screen_trim -> freedreno_screen.c")
else:
    print("SKIP freedreno_screen.c (already present)")
