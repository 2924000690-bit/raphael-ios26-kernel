#!/usr/bin/env python3
"""k67 diagnostic: print every process that opens the Adreno user client.

The Chlorophyll device declines when the GPU is not ready; the question is
whether backboardd (pid 62, very early) ever asks at all, and with what GPU
state. This inserts one printf into SweetAdrenoUserClient::initWithTask after
the base-class init, so the attempt is logged even when it is refused.
"""
import os
import sys

root = sys.argv[1]
p = os.path.join(root, 'bsd', 'dev', 'sweet_a630.c')
s = open(p, encoding='utf-8', errors='surrogateescape').read()

if 'SWEET GPU: open pid=' in s:
    print('k67: already instrumented')
    raise SystemExit(0)

anchor = '\tif (!sweet_gpu_ready() || gAdrenoLock == NULL) {'
insert = (
    '\textern int task_pid(task_t);\n'
    '\tprintf("SWEET GPU: open pid=%d ready=%d lock=%d\\n",\n'
    '\t    task_pid(owningTask), sweet_gpu_ready() ? 1 : 0, gAdrenoLock != NULL ? 1 : 0);\n'
)

n = s.count(anchor)
if n != 1:
    print('k67: anchor count %d, not instrumenting' % n)
    raise SystemExit(1)

s = s.replace(anchor, insert + anchor, 1)
open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('k67: instrumented', p)
