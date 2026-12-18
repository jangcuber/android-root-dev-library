package dev.ardl.template.root

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import dev.ardl.android.env.AndroidEnvironment
import dev.ardl.android.recovery.SafeMode
import dev.ardl.android.settings.SettingsManager
import dev.ardl.android.shell.RootShell
import dev.ardl.logic.Namespace
import dev.ardl.logic.SettingChange
import dev.ardl.logic.SettingKey
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

/**
 * Root app skeleton: environment report, explicit root request (never on launch),
 * a reversible settings change and a restore button.
 */
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val settings = SettingsManager(this, RootShell)
        setContent {
            MaterialTheme {
                var log by remember { mutableStateOf("Safe mode: ${SafeMode.isSafeMode()}\n") }
                val scope = rememberCoroutineScope()
                fun bg(label: String, block: () -> String) = scope.launch {
                    val r = withContext(Dispatchers.IO) { runCatching(block).getOrElse { "error: ${it.message}" } }
                    log += "\n> $label\n$r\n"
                }
                Scaffold { pad ->
                    Column(Modifier.fillMaxSize().padding(pad).padding(16.dp).verticalScroll(rememberScrollState())) {
                        Button(onClick = { bg("environment") { AndroidEnvironment.detect(this@MainActivity, probeRoot = false).summary() } }) { Text("Environment") }
                        Button(onClick = { bg("request root") { AndroidEnvironment.detect(this@MainActivity, probeRoot = true).summary() } }) { Text("Request root") }
                        Button(onClick = { bg("id") { RootShell.run("id").let { if (it.isSuccess) it.text else "error ${it.code}: ${it.err.joinToString()}" } } }) { Text("Run `id` as root") }
                        Button(onClick = {
                            bg("animations 0.5x") {
                                val k = { n: String -> SettingKey(Namespace.GLOBAL, n) }
                                settings.apply(listOf(SettingChange(k("window_animation_scale"), "0.5"),
                                    SettingChange(k("transition_animation_scale"), "0.5"),
                                    SettingChange(k("animator_duration_scale"), "0.5"))).joinToString("\n")
                            }
                        }) { Text("Apply: animation scale 0.5x") }
                        Button(onClick = { bg("restore") { "restored ${settings.restoreAll()} keys" } }) { Text("Restore original settings") }
                        Text(log, style = MaterialTheme.typography.bodySmall, modifier = Modifier.padding(top = 12.dp))
                    }
                }
            }
        }
    }
}
