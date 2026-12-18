# Magisk module template (also installs on KernelSU / APatch)

Layout follows Magisk docs (`docs/guides.md` in topjohnwu/Magisk) — see KB features
`magisk:*module*`. Build a flashable zip with:

    python3 -I tools/build_module.py templates/modules/magisk-module out/ardl_example.zip

Safety built in: bootloop guard (3 incomplete boots → creates `disable`), log rotation,
reversible changes recorded for `uninstall.sh`.

Manual recovery if the phone bootloops anyway (verified against each project's docs/CLI source):
- Magisk: built-in protection enters Safe Mode after **2** failed boots (docs/faq.md); manual Safe Mode =
  press volume-down a few seconds *before* the boot animation and release when it appears; or over adb
  `adb shell su -c touch /data/adb/modules/ardl_example/disable` / `magisk --remove-modules`.
- KernelSU: Safe Mode = press-release volume-down **3+ times** right after the first boot screen
  (website/docs/guide/rescue-from-bootloop.md); CLI `ksud module disable ardl_example`.
- APatch: `apd module disable ardl_example` (apd/src/cli.rs); system Safe Mode also disables modules.

## KernelSU specifics
- `system/` is mounted only when a **metamodule** (e.g. meta-overlayfs) is installed
  (website/docs/guide/module.md). Scripts, sepolicy.rule and system.prop work without it.
- Extra stages: `post-mount.sh`, `boot-completed.sh`. `$KSU=true`, `$KSU_VER_CODE` in scripts.
- `webroot/index.html` is opened by the manager in a WebView; `ksu.exec(cmd, opts, cb)` runs
  commands as root (manager/.../ui/webui/WebViewInterface.kt). Never interpolate untrusted text into commands.
