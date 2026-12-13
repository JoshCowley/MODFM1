#!/bin/sh
# SPDX-License-Identifier: GPL-3.0
# FM1 Rack (MODFM1): licensed GPL-3.0, see LICENSE.
# Installs ModFM1 1.67 (the new bank of 50 presets) on an FM-1 connected to this Mac by USB.
#   sh install_modfm1-1.67.sh
# Put this script and fm1rack-1.67.fwsc in the same folder first.
# Plug the FM-1 straight into the Mac (no hub), and quit anything else using MIDI (DAWs, browser MIDI tabs).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
PKG="$HERE/fm1rack-1.67.fwsc"
SUM=23b14c44e1e57194e4f77fcd74de6bb72c97f96c30b34e6735343f0ff7d34fb8
FM1BASE="$HOME/fm1-work/fm1-base"
REV=0a31f39f6cf4d263e34debda6ebf03375c799ffb   # the fm1-base this package was built with (both flash parts)

echo "== 1/4 checking the package"
[ -f "$PKG" ] || { echo "Can't find $PKG"; exit 1; }
[ "$(shasum -a 256 "$PKG" | cut -d' ' -f1)" = "$SUM" ] || { echo "fm1rack-1.67.fwsc isn't the file that was built: stop: download it again"; exit 1; }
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
echo "Installing ModFM1 1.67. Don't unplug the FM-1 until this says it's done."
python3 tools/fm1_install.py "$PKG"
echo
echo "Done. Your saved user presets still load."
echo "Please report what you hear and see: https://github.com/JoshCowley/MODFM1/issues"
