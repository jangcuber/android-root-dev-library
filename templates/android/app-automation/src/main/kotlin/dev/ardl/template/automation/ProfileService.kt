package dev.ardl.template.automation

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.content.Intent
import android.os.IBinder
import android.os.PowerManager
import dev.ardl.android.compat.Compat
import dev.ardl.android.log.Logs
import dev.ardl.android.profile.ForegroundAppDetector
import dev.ardl.android.settings.SettingsManager
import dev.ardl.logic.AppProfile
import dev.ardl.logic.ProfileResolver
import dev.ardl.logic.SettingKey
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch

/**
 * Polls the foreground app (UsageStats) and applies per-app settings.
 * Needs: usage access + WRITE_SECURE_SETTINGS (adb grant) — no root.
 * On stop, every change is restored from the journal (SettingsManager.restoreAll).
 */
class ProfileService : Service() {
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.Default)
    private lateinit var settings: SettingsManager
    private val resolver = ProfileResolver(Profiles.all)
    private var current: AppProfile? = null
    private lateinit var baseline: Map<SettingKey, String?>

    override fun onCreate() {
        super.onCreate()
        Logs.init(this)
        settings = SettingsManager(this)
        baseline = Profiles.touchedKeys.associateWith { settings.get(it) }
        val nm = getSystemService(NotificationManager::class.java)
        nm.createNotificationChannel(NotificationChannel("profiles", "App profiles", NotificationManager.IMPORTANCE_LOW))
        Compat.startForeground(this, 1, Notification.Builder(this, "profiles")
            .setSmallIcon(android.R.drawable.ic_menu_manage).setContentTitle("Per-app profiles active").build())
        val detector = ForegroundAppDetector(this)
        val pm = getSystemService(PowerManager::class.java)
        scope.launch {
            while (isActive) {
                if (pm.isInteractive) {
                    val next = resolver.profileFor(detector.current())
                    val changes = resolver.transition(current, next, baseline)
                    // only advance on success, so a failed transition is retried on the next tick
                    val ok = changes.isEmpty() || runCatching {
                        settings.apply(changes); Logs.i("Profiles", "${current?.id} -> ${next?.id}: $changes")
                    }.onFailure { Logs.e("Profiles", "apply failed", it) }.isSuccess
                    if (ok) current = next
                }
                delay(1000)
            }
        }
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int) = START_STICKY
    override fun onBind(intent: Intent?): IBinder? = null

    override fun onDestroy() {
        scope.cancel()
        runCatching { settings.restoreAll() }
        super.onDestroy()
    }
}
