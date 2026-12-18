package dev.ardl.android.action

import android.accessibilityservice.AccessibilityService
import android.content.Context
import android.content.Intent
import android.hardware.camera2.CameraCharacteristics
import android.hardware.camera2.CameraManager
import android.media.AudioManager
import dev.ardl.android.settings.SettingsManager
import dev.ardl.logic.CommandRunner
import dev.ardl.logic.Privilege
import dev.ardl.logic.SettingChange
import dev.ardl.logic.Sh
import dev.ardl.logic.ShellResult

/** User-assignable actions, each tagged with the minimum privilege it needs. */
sealed class Action(val needs: Privilege) {
    data object ToggleTorch : Action(Privilege.NONE)
    data class LaunchApp(val pkg: String) : Action(Privilege.NONE)
    data class AdjustVolume(val stream: Int, val direction: Int) : Action(Privilege.NONE)
    data class Global(val action: Int) : Action(Privilege.NONE) // AccessibilityService.GLOBAL_ACTION_*
    data class InjectKey(val keyCode: Int, val longPress: Boolean = false) : Action(Privilege.ADB)
    data class Shell(val command: String, val asRoot: Boolean) : Action(if (asRoot) Privilege.ROOT else Privilege.ADB)
    data class PutSettings(val changes: List<SettingChange>) : Action(Privilege.ADB)
}

sealed interface ActionResult {
    data object Ok : ActionResult
    data class Failed(val reason: String) : ActionResult
    data class NeedsPrivilege(val needed: Privilege) : ActionResult
}

class ActionExecutor(
    private val context: Context,
    private val runnerFor: (Privilege) -> CommandRunner?,
    private val a11y: () -> AccessibilityService? = { null },
    private val settings: SettingsManager? = null,
) {
    private var torchOn = false
    private val torchCallback = object : CameraManager.TorchCallback() {
        override fun onTorchModeChanged(cameraId: String, enabled: Boolean) { torchOn = enabled }
    }

    init {
        runCatching { context.getSystemService(CameraManager::class.java).registerTorchCallback(torchCallback, null) }
    }

    fun execute(a: Action): ActionResult = runCatching {
        when (a) {
            Action.ToggleTorch -> {
                val cm = context.getSystemService(CameraManager::class.java)
                val id = cm.cameraIdList.firstOrNull {
                    cm.getCameraCharacteristics(it).get(CameraCharacteristics.FLASH_INFO_AVAILABLE) == true
                } ?: return ActionResult.Failed("no flash unit")
                cm.setTorchMode(id, !torchOn); ActionResult.Ok
            }
            is Action.LaunchApp -> {
                val i = context.packageManager.getLaunchIntentForPackage(a.pkg)
                    ?: return ActionResult.Failed("no launch intent for ${a.pkg}")
                context.startActivity(i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); ActionResult.Ok
            }
            is Action.AdjustVolume -> {
                context.getSystemService(AudioManager::class.java)
                    .adjustStreamVolume(a.stream, a.direction, AudioManager.FLAG_SHOW_UI); ActionResult.Ok
            }
            is Action.Global -> {
                val s = a11y() ?: return ActionResult.Failed("accessibility service not running")
                if (s.performGlobalAction(a.action)) ActionResult.Ok else ActionResult.Failed("global action refused")
            }
            is Action.InjectKey -> shell(a.needs, Sh.cmd("input", "keyevent", *(if (a.longPress) arrayOf("--longpress") else emptyArray()), a.keyCode.toString()))
            is Action.Shell -> shell(a.needs, a.command)
            is Action.PutSettings -> {
                val s = settings ?: return ActionResult.Failed("no SettingsManager")
                s.apply(a.changes); ActionResult.Ok
            }
        }
    }.getOrElse { ActionResult.Failed(it.message ?: it.javaClass.simpleName) }

    private fun shell(p: Privilege, cmd: String): ActionResult {
        val r: ShellResult = (runnerFor(p) ?: return ActionResult.NeedsPrivilege(p)).run(cmd)
        return if (r.isSuccess) ActionResult.Ok else ActionResult.Failed(r.err.joinToString("\n").ifBlank { "exit ${r.code}" })
    }
}
