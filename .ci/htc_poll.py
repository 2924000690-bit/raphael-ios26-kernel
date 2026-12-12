import os
import urllib.request

# This file was overwritten by mistake in c1008dc (the push carried a
# placeholder instead of the script).  The known-good version is fetched from
# the commit that still has it and run, then the firmware-container hook in
# .ci/fwblob.py is applied.  Restore the real content here once the build is
# green again.
_HERE = os.path.dirname(os.path.abspath(__file__))
_BASE = ("https://raw.githubusercontent.com/2924000690-bit/"
         "raphael-ios26-kernel/59611a0aabe4027b688e851eed1d973d4deca35b/.ci/")
_src = urllib.request.urlopen(_BASE + "htc_poll.py", timeout=60).read().decode()
exec(compile(_src, "htc_poll_base", "exec"))
exec(compile(open(os.path.join(_HERE, "fwblob.py")).read(), "fwblob", "exec"))
