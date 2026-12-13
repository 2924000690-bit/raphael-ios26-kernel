#!/usr/bin/env python3
"""k67 diagnostic: print every process that opens the Adreno user client.

Insert the printf as the first statement of
SweetAdrenoUserClient::initWithTask, so even a refusal is logged.
"""
import os
import sys

root = sys.argv[1]
p = os.path.join(root, 'iokit', 'Kernel', 'arm', 'SweetAdreno.cpp')
s = open(p, encoding='utf-8', errors='surrogateescape').read()

MARK = 'SWEET GPU: open pid='
if MARK in s:
    print('k67: already instrumented')
    raise SystemExit(0)

needle = 'SweetAdrenoUserClient::initWithTask(task_t'
i = s.find(needle)
if i < 0:
    print('k67: initWithTask definition not found')
    raise SystemExit(1)

brace = s.find('{', i)
if brace < 0:
    print('k67: body brace not found')
    raise SystemExit(1)

insert = (
    '\n\textern int proc_selfpid(void);\n'
    '\tprintf("' + MARK + '%d ready=%d lock=%d task=%d\\n",\n'
    '\t    proc_selfpid(), sweet_gpu_ready() ? 1 : 0,\n'
    '\t    gClientsLock != NULL ? 1 : 0, owningTask != NULL ? 1 : 0);\n'
)

line_end = s.find('\n', brace)
s = s[:line_end + 1] + insert + s[line_end + 1:]
open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
print('k67: instrumented at char %d' % line_end)
print('k67: context: ' + s[i:i + 260].replace('\n', ' / '))
