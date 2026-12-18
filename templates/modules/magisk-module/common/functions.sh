# Shared helpers sourced by the boot scripts. POSIX sh (busybox ash) only.
# MODDIR must be set by the caller: MODDIR=${0%/*}

ardl_manager() {
  if [ "$KSU" = "true" ]; then echo kernelsu
  elif [ "$APATCH" = "true" ]; then echo apatch
  elif [ -n "$MAGISK_VER_CODE" ] || command -v magisk >/dev/null 2>&1; then echo magisk
  else echo unknown; fi
}

# Boot scripts can start with umask 0 (found on Magisk 31.1 / API 36: logs/ became 0777).
umask 077

ardl_log() {
  mkdir -p "$MODDIR/logs" && chmod 700 "$MODDIR/logs"
  # keep the log small: rotate at ~64 KB
  [ -f "$MODDIR/logs/module.log" ] && [ "$(wc -c < "$MODDIR/logs/module.log")" -gt 65536 ] && \
    mv -f "$MODDIR/logs/module.log" "$MODDIR/logs/module.log.1"
  echo "$(date '+%m-%d %H:%M:%S') [$1] $2" >> "$MODDIR/logs/module.log"
}

# Bootloop guard: post-fs-data increments a counter, service.sh clears it once boot completes.
# If three boots in a row never complete, the module disables itself (manager skips it next boot).
ardl_bootloop_guard_enter() {
  n=$(cat "$MODDIR/.boot_count" 2>/dev/null || echo 0)
  n=$((n + 1))
  echo "$n" > "$MODDIR/.boot_count"
  if [ "$n" -ge 3 ]; then
    ardl_log WARN "boot did not complete $n times: disabling module"
    touch "$MODDIR/disable"
    rm -f "$MODDIR/.boot_count"
    return 1
  fi
  return 0
}

ardl_bootloop_guard_ok() { rm -f "$MODDIR/.boot_count"; }

ardl_wait_boot_completed() {
  until [ "$(getprop sys.boot_completed)" = "1" ]; do sleep 2; done
  # wait for the user to unlock once (FBE storage ready) — /sdcard becomes writable
  until [ -d /sdcard/Android ]; do sleep 2; done
}
