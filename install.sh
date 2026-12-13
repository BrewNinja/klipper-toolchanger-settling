#!/bin/bash
# Links the module into Klipper's extras folder.
SRC="$(dirname "$(readlink -f "$0")")/tool_probe_settling.py"
DST="$HOME/klipper/klippy/extras/tool_probe_settling.py"
ln -sf "$SRC" "$DST"
EXCL="$HOME/klipper/.git/info/exclude"
grep -qxF "klippy/extras/tool_probe_settling.py" "$EXCL" 2>/dev/null || echo "klippy/extras/tool_probe_settling.py" >> "$EXCL"
echo "Linked $DST"
