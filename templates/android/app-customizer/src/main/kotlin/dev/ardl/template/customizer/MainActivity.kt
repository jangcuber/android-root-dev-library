package dev.ardl.template.customizer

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
import dev.ardl.logic.ApiLevels

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                Scaffold { pad ->
                    Column(Modifier.padding(pad).padding(16.dp)) {
                        Text("1. Enable the accessibility service (volume-up long-press → torch).")
                        Text("   Android 13+ sideloaded apps: App info ▸ ⋮ ▸ Allow restricted settings first.")
                        Button(onClick = { startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS)) }) { Text("Accessibility settings") }
                        Text("2. Add the 'Clock seconds' tile; grant WRITE_SECURE_SETTINGS via adb.")
                        ApiLevels.check(android.os.Build.VERSION.SDK_INT).forEach { Text("• $it", style = MaterialTheme.typography.bodySmall) }
                    }
                }
            }
        }
    }
}
