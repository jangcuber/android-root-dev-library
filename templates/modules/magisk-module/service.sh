#!/system/bin/sh
# Runs NON-blocking (late_start service). Safe place for long-running work.
MODDIR=${0%/*}
. "$MODDIR/common/functions.sh"
ardl_wait_boot_completed
ardl_bootloop_guard_ok
ardl_log INFO "boot completed"
# Example: a reversible tweak, recorded so uninstall.sh can undo it.
# prev=$(settings get global animator_duration_scale); echo "$prev" > "$MODDIR/.prev_anim"
# settings put global animator_duration_scale 0.5
