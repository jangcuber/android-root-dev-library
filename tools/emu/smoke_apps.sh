#!/usr/bin/env bash
# Install every template debug APK on an EMULATOR, launch it and check for crashes.
# Usage: tools/emu/smoke_apps.sh emulator-5554   (refuses non-emulator serials)
set -u
SERIAL=${1:?serial}
SHOT_DIR=${SHOT_DIR:-${TMPDIR:-/tmp}}   # where screenshots go
[[ $SERIAL == emulator-* ]] || { echo "refusing: $SERIAL is not an emulator"; exit 2; }
adb_() { adb -s "$SERIAL" "$@" </dev/null; }
AAPT=$(ls -d ~/Library/Android/sdk/build-tools/36* | head -1)/aapt2
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
while IFS= read -r -d '' apk; do
  b=$("$AAPT" dump badging "$apk")
  pkg=$(grep -oE "^package: name='[^']+'" <<<"$b" | cut -d"'" -f2)
  act=$(grep -oE "launchable-activity: name='[^']+'" <<<"$b" | cut -d"'" -f2)
  inst=$(adb_ install -r "$apk" 2>&1 | tail -1 | tr -d '\r')
  res="install=$inst"
  if [[ -n $act ]]; then
    adb_ logcat -c
    adb_ shell am start -W -n "$pkg/$act" >/dev/null 2>&1; sleep 4
    pid=$(adb_ shell pidof "$pkg" | tr -d '\r')
    crash=$(adb_ logcat -d -b crash | grep -c "$pkg")
    top=$(adb_ shell dumpsys activity activities | grep -m1 -E "topResumedActivity|mResumedActivity" | grep -o "$pkg" | head -1)
    res="$res pid=${pid:-none} crashes=$crash resumed=${top:-no}"
    adb_ exec-out screencap -p > "$SHOT_DIR/shot_${pkg##*.}.png"
  fi
  echo "$pkg $res"
done < <(find "$ROOT/templates/android" -path "*outputs/apk/debug/*.apk" -print0 | sort -z)
