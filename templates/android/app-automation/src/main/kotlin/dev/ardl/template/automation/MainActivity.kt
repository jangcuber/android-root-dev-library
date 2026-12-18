package dev.ardl.template.automation

import android.content.Intent
import android.os.Bundle
import android.provider.Settings
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import dev.ardl.android.settings.SettingsManager

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val sm = SettingsManager(this)
        setContent {
            MaterialTheme {
                Scaffold { pad ->
                    Column(Modifier.padding(pad).padding(16.dp)) {
                        Text("WRITE_SECURE_SETTINGS: ${sm.canWriteSecure()}  (adb shell pm grant $packageName android.permission.WRITE_SECURE_SETTINGS)")
                        Text("WRITE_SETTINGS: ${sm.canWriteSystem()}")
                        Button(onClick = { startActivity(Intent(Settings.ACTION_USAGE_ACCESS_SETTINGS)) }) { Text("Grant usage access") }
                        Button(onClick = { startActivity(Intent(Settings.ACTION_MANAGE_WRITE_SETTINGS)) }) { Text("Grant modify system settings") }
                        Button(onClick = { startForegroundService(Intent(this@MainActivity, ProfileService::class.java)) }) { Text("Start profiles") }
                        Button(onClick = { stopService(Intent(this@MainActivity, ProfileService::class.java)) }) { Text("Stop (restores settings)") }
                        Profiles.all.forEach { Text("• ${it.id}: ${it.packages.joinToString()} → ${it.settings}") }
                    }
                }
            }
        }
    }
}
