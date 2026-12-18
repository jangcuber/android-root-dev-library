package dev.ardl.logic

/** Root manager / framework / vendor detection from plain strings so it is unit-testable. */
enum class RootManager { NONE, MAGISK, KERNELSU, KERNELSU_NEXT, APATCH, SUKISU, UNKNOWN_SU }
enum class Vendor { SAMSUNG, XIAOMI, ONEPLUS, OPPO_REALME, GOOGLE, LINEAGE, CRDROID, OTHER }

data class RomInfo(val vendor: Vendor, val romName: String, val romVersion: String?)

object EnvironmentParser {
    /**
     * Classify `su -v` output and marker paths.
     *  Magisk: "27.0:MAGISKSU"   KernelSU: "1.0.3:KernelSU" (ksud also at /data/adb/ksud)
     *  APatch: su -v prints e.g. "10763:APatch"; /data/adb/apd exists
     */
    fun rootManager(suVersion: String?, existingPaths: Set<String> = emptySet()): RootManager {
        val v = suVersion?.trim().orEmpty()
        return when {
            v.contains("MAGISK", true) -> RootManager.MAGISK
            v.contains("SukiSU", true) -> RootManager.SUKISU
            v.contains("KernelSU-Next", true) || v.contains("KSU-Next", true) -> RootManager.KERNELSU_NEXT
            v.contains("KernelSU", true) || "/data/adb/ksud" in existingPaths -> RootManager.KERNELSU
            v.contains("APatch", true) || "/data/adb/apd" in existingPaths -> RootManager.APATCH
            "/data/adb/magisk" in existingPaths -> RootManager.MAGISK
            v.isNotEmpty() -> RootManager.UNKNOWN_SU
            else -> RootManager.NONE
        }
    }

    /** Module directory convention shared by Magisk/KernelSU/APatch. */
    fun moduleDir(id: String) = "/data/adb/modules/$id"

    /** Files that make the manager skip/remove a module on next boot (recovery lever). */
    fun disableFlag(id: String) = "${moduleDir(id)}/disable"
    fun removeFlag(id: String) = "${moduleDir(id)}/remove"

    fun rom(props: Map<String, String>): RomInfo {
        fun p(k: String) = props[k]?.takeIf { it.isNotBlank() }
        val brand = (p("ro.product.brand") ?: p("ro.product.manufacturer") ?: "").lowercase()
        return when {
            p("ro.crdroid.version") != null -> RomInfo(Vendor.CRDROID, "crDroid", p("ro.crdroid.version"))
            p("ro.lineage.version") != null -> RomInfo(Vendor.LINEAGE, "LineageOS", p("ro.lineage.version"))
            p("ro.build.version.oneui") != null -> RomInfo(Vendor.SAMSUNG, "One UI", oneUi(p("ro.build.version.oneui")!!))
            p("ro.mi.os.version.name") != null -> RomInfo(Vendor.XIAOMI, "HyperOS", p("ro.mi.os.version.name"))
            p("ro.miui.ui.version.name") != null -> RomInfo(Vendor.XIAOMI, "MIUI", p("ro.miui.ui.version.name"))
            p("ro.build.version.oplusrom") != null || p("ro.oxygen.version") != null ->
                if (brand.contains("oneplus")) RomInfo(Vendor.ONEPLUS, "OxygenOS", p("ro.build.version.oplusrom") ?: p("ro.oxygen.version"))
                else RomInfo(Vendor.OPPO_REALME, "ColorOS/realme UI", p("ro.build.version.oplusrom"))
            brand == "google" -> RomInfo(Vendor.GOOGLE, "Pixel", p("ro.build.id"))
            brand.contains("samsung") -> RomInfo(Vendor.SAMSUNG, "One UI", null)
            brand in setOf("xiaomi", "redmi", "poco") -> RomInfo(Vendor.XIAOMI, "MIUI/HyperOS", null)
            else -> RomInfo(Vendor.OTHER, p("ro.build.display.id") ?: "AOSP-based", null)
        }
    }

    /** ro.build.version.oneui = 60101 -> "6.1.1"; 70000 -> "7.0". */
    fun oneUi(raw: String): String? {
        val n = raw.trim().toIntOrNull() ?: return null
        val major = n / 10000; val minor = (n / 100) % 100; val patch = n % 100
        return if (patch == 0) "$major.$minor" else "$major.$minor.$patch"
    }
}
