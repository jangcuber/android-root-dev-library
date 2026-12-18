package dev.ardl.android.compat

import android.app.Notification
import android.app.PendingIntent
import android.app.Service
import android.content.BroadcastReceiver
import android.content.Context
import android.content.IntentFilter
import android.content.pm.ServiceInfo
import android.os.Build

/** Version branches that every root/system app ends up re-writing. */
object Compat {
    val SDK = Build.VERSION.SDK_INT

    fun registerReceiver(c: Context, r: BroadcastReceiver, f: IntentFilter, exported: Boolean) {
        if (SDK >= 33) c.registerReceiver(r, f, if (exported) Context.RECEIVER_EXPORTED else Context.RECEIVER_NOT_EXPORTED)
        else @Suppress("UnspecifiedRegisterReceiverFlag") c.registerReceiver(r, f)
    }

    /** Immutable unless the caller needs fill-in (e.g. inline reply). */
    fun piFlags(mutable: Boolean = false) = PendingIntent.FLAG_UPDATE_CURRENT or
        (if (mutable) (if (SDK >= 31) PendingIntent.FLAG_MUTABLE else 0) else PendingIntent.FLAG_IMMUTABLE)

    /** API 34+: type is mandatory and must match the manifest + FOREGROUND_SERVICE_<TYPE> permission. */
    fun startForeground(s: Service, id: Int, n: Notification, type: Int = ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE) {
        if (SDK >= 29) s.startForeground(id, n, type) else s.startForeground(id, n)
    }

    /** Hidden-API access: call once early (Application.attachBaseContext) when using reflection on framework classes. */
    fun exemptHiddenApis() {
        if (SDK >= 28) runCatching {
            Class.forName("org.lsposed.hiddenapibypass.HiddenApiBypass")
                .getMethod("addHiddenApiExemptions", Array<String>::class.java)
                .invoke(null, arrayOf("L"))
        }
    }
}
