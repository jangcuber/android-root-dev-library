package dev.ardl.template.xposedmodern

import android.app.Activity
import android.os.Bundle
import android.widget.LinearLayout
import android.widget.Switch
import android.widget.TextView

/**
 * Minimal module settings screen: shows whether the framework service is bound and toggles the
 * "log_keys" remote preference that the hook in [ModuleMain] reads live in system_server.
 */
class MainActivity : Activity() {
    private lateinit var status: TextView
    private lateinit var toggle: Switch
    private val refresh: () -> Unit = { runOnUiThread { render() } }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val pad = (16 * resources.displayMetrics.density).toInt()
        status = TextView(this)
        toggle = Switch(this).apply { text = "Log volume keys (system_server hook)" }
        setContentView(LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL; setPadding(pad, pad * 3, pad, pad)
            addView(status); addView(toggle)
        })
        toggle.setOnCheckedChangeListener { _, on ->
            App.service?.getRemotePreferences("settings")?.edit()?.putBoolean("log_keys", on)?.apply()
        }
        App.listeners += refresh
        render()
    }

    override fun onDestroy() { App.listeners -= refresh; super.onDestroy() }

    private fun render() {
        val s = App.service
        status.text = if (s == null) "Framework service: not bound (module disabled, or no Xposed framework)"
        else "Framework service: ${s.frameworkName} ${s.frameworkVersion} (API ${s.apiVersion})\nscope: ${s.scope}\n" +
            "Note: Vector <= 2.2 gives system_server a boot snapshot of these settings, so changes apply " +
            "after a reboot (JingMatrix/Vector#1083, fix in PR #1109). App-process scopes update live."
        toggle.isEnabled = s != null
        if (s != null) toggle.isChecked = s.getRemotePreferences("settings").getBoolean("log_keys", true)
    }
}
