#!/bin/sh
# SPDX-License-Identifier: GPL-3.0
# FM1 Rack (MODFM1): licensed GPL-3.0, see LICENSE.
# Installs FM1 Rack update 65 (Phase 2's look, knob layer and the bank of 45) on an FM-1 connected to this Mac by USB.
#   sh install_fm1rack-u65.sh
# Put this script and fm1rack-u65.fwsc in the same folder first.
# Plug the FM-1 straight into the Mac (no hub), and quit anything else using MIDI (DAWs, browser MIDI tabs).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
PKG="$HERE/fm1rack-u65.fwsc"
SUM=726b1f99288dfdfc3eb164dadbcc511b19ab8cbd46f1a2cce0c1159cf479eac2
FM1BASE="$HOME/fm1-work/fm1-base"
REV=2d8ed748cdade582c65d9fc8d8cf17da4ddadec8   # the fm1-base this package was built with

echo "== 1/4 checking the package"
[ -f "$PKG" ] || { echo "Can't find $PKG"; exit 1; }
[ "$(shasum -a 256 "$PKG" | cut -d' ' -f1)" = "$SUM" ] || { echo "fm1rack-u65.fwsc isn't the file that was built: stop: download it again"; exit 1; }
echo "   ok"

echo "== 2/4 the installer's MIDI library"
python3 -c "import mido, rtmidi" 2>/dev/null || python3 -m pip install --user mido python-rtmidi
echo "   ok"

echo "== 3/4 fm1-base's installer"
if [ ! -d "$FM1BASE/.git" ]; then
  mkdir -p "$(dirname "$FM1BASE")"
  git clone -q https://github.com/charlesvestal/fm1-base "$FM1BASE"
fi
git -C "$FM1BASE" checkout -q $REV 2>/dev/null || { git -C "$FM1BASE" fetch -q origin && git -C "$FM1BASE" checkout -q $REV; }
echo "   ok"

echo "== 4/4 looking for the FM-1"
cd "$FM1BASE"
python3 tools/fm1_install.py --info || {
  echo "The FM-1 wasn't found. Check: it's on, plugged straight into the Mac, nothing else has its MIDI port open. Then run this again."
  exit 1; }
echo
echo "Installing FM1 Rack update 65. Don't unplug the FM-1 until this says it's done."
python3 tools/fm1_install.py "$PKG"
echo
echo "Done. Your saved user presets still load."
echo "Please report what you hear and see: https://github.com/JoshCowley/MODFM1/issues"
