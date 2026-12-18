plugins {
    id("com.android.library")
}

android {
    namespace = "dev.ardl.android"
    compileSdk = 36
    defaultConfig { minSdk = 26 }
    buildFeatures { aidl = true; buildConfig = false }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    api(project(":ardl-logic"))
    api("com.github.topjohnwu.libsu:core:6.0.0")          // Apache-2.0
    api("dev.rikka.shizuku:api:13.1.5")                   // MIT
    api("dev.rikka.shizuku:provider:13.1.5")              // MIT
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.10.2")
    implementation("org.lsposed.hiddenapibypass:hiddenapibypass:6.1") // Apache-2.0
}
