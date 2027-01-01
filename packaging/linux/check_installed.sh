#!/bin/sh
# After `apt-get install ./kanzonaspdf_*.deb` (in a Debian or Ubuntu container, by the Linux
# job of .github/workflows/build-windows.yml): every library the installed program needs is
# on the computer, in a version it has (ldd says "not found" otherwise). Optional Qt plugins
# (embedded displays, VNC, Vulkan displays, Speech Dispatcher's) are left out, as
# make_appimage.py leaves them out of its check. Exits with 1 and lists what's missing.
set -u
lib=/usr/lib/kanzonaspdf
test -x "$lib/KanzonasPDF" || { echo "KanzonasPDF isn't installed in $lib"; exit 1; }
test -x /usr/bin/kanzonaspdf || { echo "/usr/bin/kanzonaspdf is missing"; exit 1; }
test -f /usr/share/applications/io.github.keithlyding.kanzonaspdf.desktop || {
  echo "The menu entry is missing"; exit 1; }
bad=$(find "$lib" -type f \( -name "*.so*" -o -name KanzonasPDF \) \
        ! -path "*/platforms/libqeglfs.so" ! -path "*/platforms/libqminimalegl.so" \
        ! -path "*/platforms/libqvkkhrdisplay.so" ! -path "*/platforms/libqlinuxfb.so" \
        ! -path "*/platforms/libqvnc.so" ! -path "*/egldeviceintegrations/*" \
        ! -path "*/texttospeech/libqtexttospeech_speechd.so" |
      while read -r f; do
        LD_LIBRARY_PATH="$lib/_internal" ldd "$f" 2>&1 | grep "not found" | sed "s|^|${f#$lib/}: |"
      done)
. /etc/os-release
if [ -n "$bad" ]; then
  echo "$PRETTY_NAME: libraries the installed KanzonasPDF needs and doesn't find:"
  echo "$bad"
  exit 1
fi
echo "$PRETTY_NAME: kanzonaspdf $(dpkg-query -W -f '${Version}' kanzonaspdf) installed, every library found"
