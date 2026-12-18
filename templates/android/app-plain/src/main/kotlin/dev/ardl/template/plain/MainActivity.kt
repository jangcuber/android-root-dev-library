package dev.ardl.template.plain

import android.app.Activity
import android.os.Build
import android.os.Bundle
import android.widget.TextView

/** Smallest possible app: no AndroidX, no Kotlin coroutines. Start here for tiny utilities. */
class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(TextView(this).apply {
            setPadding(48, 96, 48, 48)
            textSize = 18f
            text = "Android ${Build.VERSION.RELEASE} (API ${Build.VERSION.SDK_INT})\n${Build.MANUFACTURER} ${Build.MODEL}"
        })
    }
}
