#!/system/bin/sh
# Runs when the module is removed (from the manager). Undo anything done outside $MODDIR.
MODDIR=${0%/*}
# [ -f "$MODDIR/.prev_anim" ] && settings put global animator_duration_scale "$(cat "$MODDIR/.prev_anim")"
