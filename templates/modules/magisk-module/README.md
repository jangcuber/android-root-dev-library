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
