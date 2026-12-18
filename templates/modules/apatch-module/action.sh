#!/system/bin/sh
# Executed when the user taps the module's Action button (Magisk 28+/KernelSU/APatch).
MODDIR=${0%/*}
. "$MODDIR/common/functions.sh"
echo "Manager: $(ardl_manager)"
echo "Android: $(getprop ro.build.version.release) (API $(getprop ro.build.version.sdk))"
echo "Last log lines:"
tail -n 20 "$MODDIR/logs/module.log" 2>/dev/null || echo "(no log yet)"
