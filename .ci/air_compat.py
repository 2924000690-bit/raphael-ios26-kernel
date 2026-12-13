#!/usr/bin/env python3
"""Bridge Mesa 25.0.7 headers to the names Chlorophyll's ios26 tree uses.

Chlorophyll's air/ front end was written against Mesa 26, where
`gl_shader_stage` was renamed `mesa_shader_stage`; with the pinned
mesa-25.0.7 submodule the type is still called `gl_shader_stage`, so
nir_air.h does not compile. Add the alias in the air tree only (the
submodule itself is left alone).
"""
import sys
import os

root = sys.argv[1]
p = os.path.join(root, 'src', 'compiler', 'air', 'nir_air.h')
s = open(p, encoding='utf-8').read()

alias = 'typedef gl_shader_stage mesa_shader_stage;'
if alias not in s:
    marker = '#include "compiler/shader_enums.h"'
    if marker in s:
        s = s.replace(marker, marker + '\n' + alias, 1)
    else:
        s = alias + '\n' + s
    open(p, 'w', encoding='utf-8').write(s)
    print('air_compat: alias added to', p)
else:
    print('air_compat: already present')
