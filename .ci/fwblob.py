# Wi-Fi firmware container on the root device.
#
# libguestfs cannot write this HFSX volume: uploads report success but the
# data fork ends up pointing at unrelated blocks (modem.mdt read back as 8
# bytes of a foreign ELF; md5 mismatch), so the firmware cannot be put on the
# root file system offline.  The volume is left untouched instead: the
# firmware lives in a container at a fixed offset inside the `darwin`
# partition and hakios reads it through the read-only block device this port
# already publishes (/dev/ufsroot0, bsd/dev/sweet_ufs.c, boot arg
# ufsroot=darwin).
#
# Container: "SWEETFW1", u32 count, u32 pad, then count * { char name[32];
# u32 offset; u32 length; }, offsets relative to the container start, payload
# 4 KiB aligned.  tools/mkfwblob.py builds it; it is written at 25 GiB inside
# the partition (the HFS volume is 24 GiB, the log ring sits at the very end).
import os

_pdir = os.path.abspath('dxb/patches/26.0')
_shim = os.path.join(_pdir, 'hakios.wifi_shim.c')

_HELPER = r'''
/* ---- the firmware container on the root device (tools/mkfwblob.py) ---- */
#define HAKIOS_FW_BLOB_DEV  "/dev/ufsroot0"
#define HAKIOS_FW_BLOB_OFF  (25ull << 30)
#define HAKIOS_FW_BLOB_MAX  (32u << 20)

struct hakios_fw_ent {
    char        name[32];
    uint32_t    offset;
    uint32_t    length;
};

static int
hakios_fw_blob_pread(uint64_t offset, void *buffer, size_t length)
{
    vnode_t vp = NULLVP;
    vfs_context_t ctx = vfs_context_kernel();
    int error, resid = 0;

    if (vnode_lookup(HAKIOS_FW_BLOB_DEV, 0, &vp, ctx) != 0 || vp == NULLVP) {
        return ENOENT;
    }
    error = vn_rdwr(UIO_READ, vp, (caddr_t)buffer, (int)length, (off_t)offset,
        UIO_SYSSPACE, IO_NODELOCKED | IO_UNIT, vfs_context_ucred(ctx), &resid,
        vfs_context_proc(ctx));
    vnode_put(vp);
    return (error != 0 || resid != 0) ? (error != 0 ? error : EIO) : 0;
}

static const uint8_t *
hakios_fw_blob_lookup(const char *name, uint64_t *size)
{
    static uint8_t header[4096];
    uint32_t count;
    const struct hakios_fw_ent *ent;
    uint32_t i;

    if (hakios_fw_blob_pread(HAKIOS_FW_BLOB_OFF, header, sizeof(header)) != 0 ||
        memcmp(header, "SWEETFW1", 8) != 0) {
        return NULL;
    }
    memcpy(&count, header + 8, sizeof(count));
    if (count == 0 || count > 64) {
        return NULL;
    }
    ent = (const struct hakios_fw_ent *)(const void *)(header + 16);
    for (i = 0; i < count; i++) {
        uint8_t *buffer;

        if (strncmp(ent[i].name, name, sizeof(ent[i].name)) != 0) {
            continue;
        }
        if (ent[i].length == 0 || ent[i].length > HAKIOS_FW_BLOB_MAX) {
            return NULL;
        }
        buffer = kalloc_data(ent[i].length, Z_WAITOK | Z_ZERO);
        if (buffer == NULL) {
            return NULL;
        }
        if (hakios_fw_blob_pread(HAKIOS_FW_BLOB_OFF + ent[i].offset, buffer,
            ent[i].length) != 0) {
            kfree_data(buffer, ent[i].length);
            return NULL;
        }
        *size = ent[i].length;
        printf("wifi: firmware %s: %u bytes from the container\n", name,
            ent[i].length);
        return buffer;
    }
    return NULL;
}

'''

_CALL = (
    '\t{\n'
    '\t\tuint64_t blob_size = 0;\n'
    '\t\tconst uint8_t *blob = hakios_fw_blob_lookup(name, &blob_size);\n'
    '\t\tif (blob != NULL) {\n'
    '\t\t\t*size = blob_size;\n'
    '\t\t\treturn blob;\n'
    '\t\t}\n'
    '\t}\n'
)
_ANCHOR = 'static const uint8_t *\nhakios_fw_read(const char *name, uint64_t *size)\n'
_PATH = '\tchar path[160];\n'

if not os.path.exists(_shim):
    print('fwblob: no hakios.wifi_shim.c in', _pdir)
else:
    s = open(_shim).read()
    if 'SWEETFW1' in s:
        print('fwblob: shim already carries the container reader')
    elif _ANCHOR in s and _PATH in s:
        s = s.replace(_ANCHOR, _HELPER + _ANCHOR, 1)
        s = s.replace(_PATH, _CALL + _PATH, 1)
        open(_shim, 'w').write(s)
        print('fwblob: shim reads the firmware container')
    else:
        print('fwblob: shim layout changed, not patched')
