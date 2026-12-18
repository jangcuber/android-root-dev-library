#!/system/bin/sh
# Runs BLOCKING early in boot (before zygote). Keep it fast (< 10 s or boot continues anyway).
# Do not wait for boot_completed here.
MODDIR=${0%/*}
. "$MODDIR/common/functions.sh"
ardl_bootloop_guard_enter || exit 0
ardl_log INFO "post-fs-data on $(ardl_manager), API $(getprop ro.build.version.sdk)"
# e.g. resetprop -n ro.example.flag 1   (resetprop is provided by all three managers)
