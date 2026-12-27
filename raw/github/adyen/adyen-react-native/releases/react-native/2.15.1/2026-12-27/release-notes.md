## What's Changed

### Important: Android release builds

Since 2.14 (React Native 0.87.1 / Android Gradle plugin 9+), minified **release** builds that use an older R8 version can crash silently in the native 3D Secure 2 SDK. Debug builds are not affected, so the problem may only show up after go-live.

**Before shipping a release build, use one of these:**

1. **Update to AGP 9.4.1 or later** (this needs Gradle 9.6.0 or later).
2. **Pin R8 9.4.18 or later** in `android/settings.gradle`:
   ```groovy
   buildscript {
     repositories { google(); mavenCentral() }
     dependencies { classpath("com.android.tools:r8:9.4.18") }
   }
   ```
3. **Add `-dontoptimize`** to your ProGuard rules, if that is acceptable for your app.
4. **Force `adyen-3ds2` 2.2.27:**
   ```groovy
   dependencies {
     implementation("com.adyen.threeds:adyen-3ds2") { version { strictly "2.2.27" } }
   }
   ```

Options 3 and 4 are not detected by the build check. If you use one of them, add `adyen.skipR8Check=true` to `android/gradle.properties`.

Details: [Android: R8 and 3D Secure 2 in release builds](docs/Compatibility.md).

### Added

- **Build-time check for affected R8 versions.** Release builds with an affected R8 now **fail** with a message explaining the fix. Debug builds are not checked.
  - `adyen.failOnAffectedR8=false` turns the failure into a warning.
  - `adyen.skipR8Check=true` skips the check.
- **Expo plugin options:**
  - `r8Version` sets the R8 version that the plugin pins in `settings.gradle` (default `9.4.18`). Set it to `false` to disable the pin. A pin you added yourself is never overwritten.
  - `skipR8Check` sets `adyen.skipR8Check=true` in `gradle.properties`.
- A README banner and a new Compatibility section covering the above.

### Changed

- CI now builds a minified release APK for each mitigation above, and for an affected R8 version that must fail.

### Known limitations

- The R8 version thresholds (AGP 9.4.1, R8 9.4.18) are based on Adyen's internal investigation.
- `-dontoptimize` and `adyen-3ds2` 2.2.27 are documented as workarounds, but we have not yet confirmed them with a runtime test of 3DS2 in a release build. Please test 3D Secure 2 on a release build before going live.
- An emulator test of 3DS2 in release builds, and a root-cause fix, are planned follow-ups.