// All Android templates in one build so a single `./gradlew assembleDebug test` verifies them.
// Generate a standalone project from one template with: python3 -I tools/new_project.py
pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google(); mavenCentral()
        maven("https://jitpack.io") { content { includeGroup("com.github.topjohnwu.libsu") } }
        maven("https://api.xposed.info/") { content { includeGroup("de.robv.android.xposed") } }
    }
}
rootProject.name = "ardl-templates"
include(":app-plain", ":app-compose", ":app-root", ":app-shizuku", ":app-automation", ":app-customizer",
    ":xposed-legacy", ":xposed-modern")
include(":ardl-logic", ":ardl-android")
project(":ardl-logic").projectDir = file("../../components/ardl-logic")
project(":ardl-android").projectDir = file("../../components/ardl-android")
