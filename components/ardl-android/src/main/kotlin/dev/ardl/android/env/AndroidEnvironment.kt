package dev.ardl.android.env

import android.content.Context
import android.os.Build
import dev.ardl.android.shell.AppShell
import dev.ardl.android.shell.RootShell
import dev.ardl.android.shell.ShizukuShell
import dev.ardl.logic.EnvironmentParser
import dev.ardl.logic.RomInfo
import dev.ardl.logic.RootManager
import dev.ardl.logic.Sh

/** Snapshot of what the device offers: API level, ROM, root manager, Shizuku, Xposed. */
data class EnvReport(
    val sdk: Int, val release: String, val rom: RomInfo, val rootManager: RootManager?,
    val shizukuRunning: Boolean, val shizukuGranted: Boolean, val xposedActive: Boolean,
) {
    fun summary() = "Android $release (API $sdk), ${rom.romName} ${rom.romVersion ?: ""}, root=$rootManager, " +
        "shizuku=${if (shizukuGranted) "granted" else if (shizukuRunning) "running" else "no"}, xposed=$xposedActive"
}

object AndroidEnvironment {
    /** getprop works without privileges for ro.* properties. */
    fun props(): Map<String, String> = Sh.parseGetprop(AppShell.run("getprop").out)

    /**
     * @param probeRoot if true, asks su (may show the root prompt). Off by default so that
     *   simply opening the app never triggers a root request.
     */
    fun detect(context: Context, probeRoot: Boolean = false): EnvReport {
        val rom = EnvironmentParser.rom(props())
        val root = if (!probeRoot) null else runCatching {
            if (!RootShell.isGranted()) RootManager.NONE else {
                val v = RootShell.run("su -v").text
                val paths = RootShell.run("for p in /data/adb/ksud /data/adb/apd /data/adb/magisk; do [ -e \$p ] && echo \$p; done").out.toSet()
                EnvironmentParser.rootManager(v, paths)
            }
        }.getOrNull()
        return EnvReport(Build.VERSION.SDK_INT, Build.VERSION.RELEASE, rom, root, ShizukuShell.isAvailable(),
            ShizukuShell.isGranted(), XposedFlag.isActive())
    }
}

/**
 * "Is my Xposed module active?" — a module hooks [isActive] in its own process to return
 * true (legacy API: XposedHelpers.findAndHookMethod(..., XC_MethodReplacement.returnConstant(true));
 * modern libxposed: the service API XposedServiceHelper reports the framework instead).
 */
object XposedFlag {
    @JvmStatic fun isActive(): Boolean = false
}
