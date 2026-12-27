## What's Changed

> [!IMPORTANT]
> **Android release builds: use Android Gradle plugin (AGP) 9.4.1 or later.** Older AGP versions bundle an R8 version that breaks native 3D Secure 2 payments in release builds. The app can crash without an error, and debug builds are not affected, so test 3D Secure 2 payments on a release build. If you stay on AGP 8, pin R8 9.4.18 or later in your `android/settings.gradle`.

> [!IMPORTANT]
> CocoaPods trunk becomes read-only on December 2, 2026. From this release, `@adyen/react-native` gets [Adyen iOS](https://github.com/Adyen/adyen-ios) as a Swift package, in CocoaPods apps too. Most iOS apps need small changes, listed under **Action required** below.
> The minimum supported versions are now **React Native 0.79** and **Expo SDK 54**.
> For the integration steps per platform, see [Compatibility](https://github.com/Adyen/adyen-react-native/blob/develop/docs/Compatibility.md).

### Action required

**All iOS apps**

- Add `import adyen_react_native` in files that use `RedirectComponent` or `DropInComponent`, and drop the `Adyen.` prefix. For example, write `DropInComponent.Style`, not `Adyen.DropInComponent.Style`.

**iOS apps with CocoaPods** (React Native older than 0.87.1, and Expo apps)

- `pod install` and the first Xcode build download the Adyen iOS packages from GitHub.
- If your Podfile has a test target with `inherit! :complete` (for example `target 'MyAppTests'` from an older React Native template), change it to `inherit! :search_paths`. Otherwise the app fails to link with undefined Adyen symbols.
- `pod install` prints `[SPM] WARNING!!! Pod adyen-react-native is using swift package(s) ... with static linking`. You can ignore it, and you do not need `use_frameworks!`.

**Expo apps**

- The `@adyen/react-native` config plugin now supports only the Swift `AppDelegate`. `npx expo prebuild` fails if your project has an Objective-C `AppDelegate`.
- Remove the `useFrameworks` plugin option. It has no effect anymore, and `npx expo prebuild` prints a warning while it is set.
- Run `npx expo prebuild --clean`. The plugin adds `import adyen_react_native` to `AppDelegate.swift`.

### New

- On iOS: Swift Package Manager (SPM) support for React Native 0.87.1 and newer. `@adyen/react-native` ships its own `ios/Package.swift`. See [Swift Package Manager](https://github.com/Adyen/adyen-react-native/blob/develop/docs/Compatibility.md#ios-swift-package-manager).
- Support for React Native 0.87.1.

### Changed

- Peer dependencies: `react-native` `>=0.79.0` (was `>=0.76.0`) and `expo` `>=54` (was `>=52`).
- On iOS with CocoaPods: `Podfile.lock` no longer lists the `Adyen`, `Adyen3DS2` and `AdyenNetworking` pods.
- On Android: the library no longer pins its own Android Gradle plugin version and builds with the one from your app.

**Full Changelog**: https://github.com/Adyen/adyen-react-native/compare/2.14.0...2.15.0
