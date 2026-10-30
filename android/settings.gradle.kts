pluginManagement {
    val flutterSdkPath =
        run {
            val properties = java.util.Properties()
            file("local.properties").let { localPropertiesFile ->
                if (localPropertiesFile.exists()) {
                    localPropertiesFile.inputStream().use { properties.load(it) }
                }
            }
            val flutterSdk = properties.getProperty("flutter.sdk")
                ?: System.getenv("FLUTTER_ROOT")
                ?: System.getenv("FLUTTER_HOME")
            require(flutterSdk != null) {
                "flutter.sdk not set in local.properties and FLUTTER_ROOT/FLUTTER_HOME environment variable is not set. " +
                "Please set flutter.sdk in local.properties (e.g. flutter.sdk=/path/to/flutter) or run 'flutter pub get' from the project root."
            }
            flutterSdk
        }

    includeBuild("$flutterSdkPath/packages/flutter_tools/gradle")

    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

plugins {
    id("dev.flutter.flutter-plugin-loader") version "1.0.0"
    id("com.android.application") version "9.1.0" apply false
    id("org.jetbrains.kotlin.android") version "2.4.0" apply false
}

include(":app")
