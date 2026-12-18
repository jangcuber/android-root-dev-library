package dev.ardl.android.shell

import android.content.ComponentName
import android.content.ServiceConnection
import android.content.pm.PackageManager
import android.os.IBinder
import dev.ardl.logic.CommandRunner
import dev.ardl.logic.Privilege
import dev.ardl.logic.ShellResult
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.TimeoutCancellationException
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import rikka.shizuku.Shizuku

/**
 * Shizuku command runner using a UserService (the officially supported way since
 * Shizuku API 13; Shizuku.newProcess is deprecated). Pattern from RikkaApps/Shizuku-API
 * demo (MIT) — see KB `shizuku:*user-service*`.
 *
 * Requires: provider in the manifest (rikka.shizuku.ShizukuProvider), Shizuku running,
 * permission granted ([ensurePermission]).
 */
class ShizukuShell(private val packageName: String, private val versionCode: Int) : CommandRunner {
    @Volatile private var service: IShellService? = null

    override val privilege: Privilege
        get() = if (Shizuku.pingBinder() && Shizuku.getUid() == 0) Privilege.SHIZUKU_ROOT else Privilege.SHIZUKU_ADB

    private val args by lazy {
        Shizuku.UserServiceArgs(ComponentName(packageName, ShellUserService::class.java.name))
            .daemon(false).processNameSuffix("shell").tag("ardl-shell").version(versionCode)
    }

    private var connection: ServiceConnection? = null

    companion object {
        const val REQUEST_CODE = 0xA5D1
        fun isAvailable(): Boolean = runCatching { Shizuku.pingBinder() }.getOrDefault(false)
        fun isGranted(): Boolean = isAvailable() && !Shizuku.isPreV11() &&
            Shizuku.checkSelfPermission() == PackageManager.PERMISSION_GRANTED

        /** Request permission; result arrives via Shizuku.addRequestPermissionResultListener. */
        fun ensurePermission(): Boolean {
            if (!isAvailable()) return false
            if (isGranted()) return true
            if (Shizuku.shouldShowRequestPermissionRationale()) return false // user chose "deny & don't ask"
            Shizuku.requestPermission(REQUEST_CODE)
            return false
        }
    }

    /** Bind the user service; suspends until connected or timeout. */
    suspend fun connect(timeoutMs: Long = 5000): Boolean {
        service?.let { if (it.asBinder().pingBinder()) return true }
        if (!isGranted()) return false
        val ready = CompletableDeferred<IShellService?>()
        val conn = object : ServiceConnection {
            override fun onServiceConnected(name: ComponentName?, binder: IBinder?) {
                if (binder != null && binder.pingBinder()) ready.complete(IShellService.Stub.asInterface(binder))
                else ready.complete(null)
            }
            override fun onServiceDisconnected(name: ComponentName?) { service = null }
        }
        connection = conn
        Shizuku.bindUserService(args, conn)
        service = try { withTimeout(timeoutMs) { ready.await() } } catch (e: TimeoutCancellationException) { null }
        return service != null
    }

    fun disconnect() {
        connection?.let { runCatching { Shizuku.unbindUserService(args, it, true) } }
        service = null
    }

    override fun run(vararg commands: String): ShellResult {
        val s = service ?: runBlocking { if (connect()) service else null }
            ?: return ShellResult(-1, emptyList(), listOf("Shizuku user service unavailable"))
        val out = ArrayList<String>(); val err = ArrayList<String>()
        val code = s.exec(arrayOf(*commands), out, err)
        return ShellResult(code, out, err)
    }
}
