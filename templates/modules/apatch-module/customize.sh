# Sourced by the manager's installer (Magisk util_functions / ksud / apd). Do not call exit.
# Available: $MODPATH $API $ARCH $IS64BIT $BOOTMODE, ui_print, abort, set_perm, set_perm_recursive
# KernelSU adds $KSU $KSU_VER_CODE; APatch adds $APATCH $APATCH_VER_CODE.

ui_print "- ARDL example module"
if [ "$KSU" = "true" ]; then
  ui_print "- KernelSU $KSU_VER_CODE detected"
  ui_print "  note: files under system/ are mounted only if a metamodule (e.g. meta-overlayfs) is installed"
elif [ "$APATCH" = "true" ]; then
  ui_print "- APatch $APATCH_VER_CODE detected"
else
  ui_print "- Magisk $MAGISK_VER_CODE detected"
fi

[ "$API" -lt 29 ] && abort "! Android 10+ (API 29) required, found API $API"
case "$ARCH" in arm64|x64) ;; *) ui_print "! untested architecture: $ARCH" ;; esac

# default permissions; set_perm <file> <owner> <group> <perm> [context]
set_perm_recursive "$MODPATH" 0 0 0755 0644
for f in post-fs-data.sh service.sh uninstall.sh action.sh boot-completed.sh; do
  [ -f "$MODPATH/$f" ] && set_perm "$MODPATH/$f" 0 0 0755
done
