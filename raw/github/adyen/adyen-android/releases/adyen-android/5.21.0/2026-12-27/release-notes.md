> [!IMPORTANT]
> On Android, **use** AGP 9.4.1 or later, because older AGP versions bundle an R8 version that breaks native 3D Secure 2 payments in release builds. Alternatively, pin R8 9.4.18 or later in your `android/settings.gradle`.

### Fixed
- For cards with address lookup enabled: The switch to store payment details no longer resets after the shopper returns from the address lookup screen.
- For redirect payment methods: A network failure while submitting the native redirect result no longer crashes the app. The error is now reported through the error callback.

### Changed
- Updated the Adyen 3DS2 SDK to version 2.2.28.

- Dependency versions:
  | Name | Version |
  |------|---------|
  | [Adyen 3DS2](https://github.com/Adyen/adyen-3ds2-android/releases/tag/2.2.28) | `2.2.27` -> `2.2.28` |
  | [AndroidX Activity](https://developer.android.com/jetpack/androidx/releases/activity#1.11.0) | `1.10.1` -> `1.11.0` |
  | [AndroidX Annotation](https://developer.android.com/jetpack/androidx/releases/annotation#1.11.0) | `1.9.1` -> `1.11.0` |
  | [AndroidX Appcompat](https://developer.android.com/jetpack/androidx/releases/appcompat#1.7.1) | `1.7.0` -> `1.7.1` |
  | [AndroidX Autofill](https://developer.android.com/jetpack/androidx/releases/autofill#1.3.0) | `1.3.0-rc01` -> `1.3.0` |
  | [AndroidX Browser](https://developer.android.com/jetpack/androidx/releases/browser#1.9.0) | `1.8.0` -> `1.9.0` |
  | [AndroidX ConstraintLayout](https://developer.android.com/jetpack/androidx/releases/constraintlayout#constraintlayout-2.2.2) | `2.2.1` -> `2.2.2` |
  | [AndroidX Fragment](https://developer.android.com/jetpack/androidx/releases/fragment#1.8.9) | `1.8.6` -> `1.8.9` |
  | [AndroidX Lifecycle Runtime](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.9.4) | `2.8.7` -> `2.9.4` |
  | [AndroidX Lifecycle ViewModel](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.9.4) | `2.8.7` -> `2.9.4` |
  | [AndroidX Activity Compose](https://developer.android.com/jetpack/androidx/releases/activity#1.11.0) | `1.10.1` -> `1.11.0` |
  | [AndroidX Compose BoM](https://developer.android.com/develop/ui/compose/bom/bom-mapping) | `2025.03.00` -> `2025.11.01` |
  | [AndroidX Lifecycle ViewModel Compose](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.9.4) | `2.8.7` -> `2.9.4` |
  | [Kotlin Coroutines Play Services](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.11.0) | `1.9.0` -> `1.11.0` |
  | [Kotlin Coroutines](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.11.0) | `1.9.0` -> `1.11.0` |
  | [Kotlin Coroutines Android](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.11.0) | `1.9.0` -> `1.11.0` |
  | [Material](https://github.com/material-components/material-components-android/releases/tag/1.13.0) | `1.12.0` -> `1.13.0` |
  | [Android Gradle Plugin](https://developer.android.com/build/releases/gradle-plugin) | `8.8.1` -> `9.4.1` |
  | [Kotlin](https://github.com/JetBrains/kotlin/releases/tag/v2.3.21) | `1.9.25` -> `2.3.21` |