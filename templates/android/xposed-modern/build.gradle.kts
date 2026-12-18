plugins {
    alias(libs.plugins.android.application)
}

android {
    namespace = "dev.ardl.template.xposedmodern"
    // libxposed 102 AARs declare minCompileSdk 37 (Android 17 SDK, as in libxposed/example).
    // -Pardl.verifySdk=36 lets CI/this KB compile-check without platform 37 installed.
    compileSdk = (findProperty("ardl.verifySdk") as String?)?.toInt() ?: 37
    defaultConfig {
        applicationId = "dev.ardl.template.xposedmodern"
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
    packaging {
        // keep the module descriptors, as in libxposed/example
        resources { merges += "META-INF/xposed/*" }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    compileOnly(libs.libxposed.api)
    implementation(libs.libxposed.service)
    testImplementation(libs.junit)
}

if (findProperty("ardl.verifySdk") != null) {
    tasks.matching { it.name.endsWith("AarMetadata") }.configureEach { enabled = false }
}
