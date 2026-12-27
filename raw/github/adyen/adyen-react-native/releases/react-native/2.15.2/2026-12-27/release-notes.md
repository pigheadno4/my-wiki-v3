## What's Changed

### Fixed

- On Android: Drop-in payments in the Advanced flow now complete on React Native 0.86 and later. Previously, Drop-in kept showing the loading spinner after the shopper selected **Pay**, because JavaScript timers and network responses were paused while Drop-in was open, so the result of your `/payments` request in `onSubmit` never reached Drop-in.

### Known limitations

- On Android: `onComplete` can be called with the `PresentToShopper` result code after you close Drop-in with `hide()`. To work around this, ignore `onComplete` calls that arrive after you call `hide()`.

**Full Changelog**: https://github.com/Adyen/adyen-react-native/compare/2.15.1...2.15.2
