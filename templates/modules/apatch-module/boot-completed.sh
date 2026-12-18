#!/system/bin/sh
# KernelSU/APatch: runs once ACTION_BOOT_COMPLETED is reached (Magisk ignores this file).
MODDIR=${0%/*}
. "$MODDIR/common/functions.sh"
ardl_log INFO "boot-completed.sh on $(ardl_manager)"
