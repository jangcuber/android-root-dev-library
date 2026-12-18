package dev.ardl.template.shizuku

import android.content.pm.PackageManager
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
import dev.ardl.android.shell.ShizukuShell
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import rikka.shizuku.Shizuku

/**
 * Shizuku app skeleton: binder state, permission request, privileged command via UserService.
 * Works on unrooted phones (Shizuku started through Wireless debugging) and rooted ones.
 */
class MainActivity : ComponentActivity() {
    private val shell by lazy { ShizukuShell(packageName, 1) }
    private var status by mutableStateOf("")

    private val permListener = Shizuku.OnRequestPermissionResultListener { _, result ->
        status = if (result == PackageManager.PERMISSION_GRANTED) "permission granted" else "permission denied"
    }
    private val binderListener = Shizuku.OnBinderReceivedListener { status = "Shizuku binder received (uid ${Shizuku.getUid()})" }
    private val deadListener = Shizuku.OnBinderDeadListener { status = "Shizuku died — restart it from the Shizuku app" }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        Shizuku.addRequestPermissionResultListener(permListener)
        Shizuku.addBinderReceivedListenerSticky(binderListener)
        Shizuku.addBinderDeadListener(deadListener)
        setContent {
            MaterialTheme {
                var out by remember { mutableStateOf("") }
                val scope = rememberCoroutineScope()
                Scaffold { pad ->
                    Column(Modifier.fillMaxSize().padding(pad).padding(16.dp).verticalScroll(rememberScrollState())) {
                        Text("Status: $status")
                        Button(onClick = {
                            status = when {
                                !ShizukuShell.isAvailable() -> "Shizuku not running"
                                ShizukuShell.ensurePermission() -> "already granted"
                                else -> "requesting…"
                            }
                        }) { Text("Request Shizuku permission") }
                        Button(onClick = {
                            scope.launch {
                                out = withContext(Dispatchers.IO) {
                                    val r = shell.run("id", "pm list packages -d | head -20")
                                    "exit ${r.code}\n${r.text}\n${r.err.joinToString("\n")}"
                                }
                            }
                        }) { Text("Run `id` + list disabled packages") }
                        Text(out, style = MaterialTheme.typography.bodySmall)
                    }
                }
            }
        }
    }

    override fun onDestroy() {
        Shizuku.removeRequestPermissionResultListener(permListener)
        Shizuku.removeBinderReceivedListener(binderListener)
        Shizuku.removeBinderDeadListener(deadListener)
        shell.disconnect()
        super.onDestroy()
    }
}
