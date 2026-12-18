plugins {
    alias(libs.plugins.android.application)
}

android {
    namespace = "dev.ardl.template.xposedlegacy"
    compileSdk = 36
    defaultConfig {
        applicationId = "dev.ardl.template.xposedlegacy"
        minSdk = 26
        targetSdk = 36
        versionCode = 1
        versionName = "0.1.0"
    }
    buildTypes {
        release {
            isMinifyEnabled = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            signingConfig = signingConfigs["debug"] // replace with your own key before distributing
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    compileOnly(libs.xposed.legacy)
    testImplementation(libs.junit)
}
