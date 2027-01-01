---
title: "Stripe Terminal: Example Applications"
type: source
date_ingested: 2026-04-24
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/example-applications"
raw_files:
  - "stripe-terminal-example-applications-2026-12-29.md"
  - "stripe-terminal-example-applications-2026-11-07.md"
  - "stripe-terminal-example-applications-2025.md"
tags: [stripe, terminal, in-person, example, github, simulated-reader, quickstart, ios, android, javascript, react-native]
---

## December 29, 2026 · Example applications

Developers can test Stripe Terminal with a JavaScript, iOS, Android or React Native example app and a simulated reader without physical hardware. The December 29, 2026 guide directs developers to keep the sandbox secret key on the backend and use the same sandbox and account context throughout the example.

- Create a general sandbox or select an existing sandbox in the Dashboard. Configure the shared Sinatra backend with its secret API key and run it locally or deploy it to Render with a free account. Never put the secret key in the point-of-sale app.
- Use the sandbox key for connection tokens. Create `PaymentIntent` objects and any persisted readers or locations in that same sandbox and account context. An SDK-simulated reader needs no persisted reader record.
- React Native uses the example’s local Expo CLI through `npx expo`. Select **Use simulator** in JavaScript or **Simulated** in the other apps. For the iOS Simulator, enable **Debug → Simulate Location** in Xcode.
- Follow the event log as the app creates a `PaymentIntent`, the simulated reader receives a card and the app and backend finalize the payment. Separate authorization and capture allow optional reconciliation. Automatic capture is also available.

On November 7, 2026, the guide directed developers to the Sinatra backend README and described local or Render deployment. December 29 retains those options and adds sandbox selection, backend-only secret storage, consistent sandbox and account context, and the simulated-reader record exception (November L18, December L18–22). React Native previously included `yarn global add expo-cli`. The revised guide uses the project’s Expo dependency and retains the `npx expo` launch commands (November L74–95, December L78–93). The November guide and the April 24, 2026 wiki summary described payment creation as collecting a payment method. December identifies creation as creating a `PaymentIntent`. Card collection and finalization remain separate subsequent steps, with the same capture options (November L135–141, December L133–139).

Evidence — [[raw/stripe-terminal-example-applications-2026-12-29|Example applications, December 29]] · December 29, 2026, L7–14 for integration scope, L16–22 for the backend, L24–93 for platform setup, L95–129 for simulated readers and L131–139 for the payment sequence and capture options.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Stripe Terminal: Example Applications

Official example apps for all Terminal SDKs, plus a shared Sinatra backend.

## Key Takeaways

### Example backend

- Repo: `github.com/stripe/example-terminal-backend` (Sinatra-based)
- Run locally or deploy to Render (free account)
- Authenticates Terminal SDK and finalizes payments — shared across all example apps

### Example app repos

| SDK | Repo | Setup notes |
| --- | --- | --- |
| JavaScript | `github.com/stripe/stripe-terminal-js-demo` | `npm run start`; enter backend URL in running app |
| iOS | `github.com/stripe/stripe-terminal-ios` | Open `Example/Example.xcworkspace`; set URL in `AppDelegate.swift` |
| Android | `github.com/stripe/stripe-terminal-android` | Import `Example` into Android Studio; set URL in `gradle.properties` |
| React Native | `github.com/stripe/stripe-terminal-react-native` | Expo CLI; copy `.env.example` → `.env`; `npx expo run:android/ios` |

### Simulated reader activation

- JavaScript: select **Use simulator**
- iOS / Android / React Native: select **Simulated**

### iOS Simulator location note

To run the iOS example in the Xcode Simulator, enable a simulated location via **Debug → Simulate Location**. Terminal uses device location for reader configuration.

### Payment collection sequence (examples)

1. Create payment (SDK collects payment method)
2. Collect payment method (simulated card received)
3. Process and capture (app + backend finalize)

Each example includes an **event log** to trace the full SDK interaction sequence.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-example-applications-2026-12-29|December 29, 2026 · Example applications]]

- [[raw/stripe-terminal-example-applications-2026-11-07|Previous capture for comparison]]

- [[stripe-terminal-example-applications-2025]] — verbatim example applications guide

## Related raw API references

- [[raw/stripe-terminal-example-applications-2026-11-07|terminal/example-applications · 2026-11-07]] — Stripe Terminal example applications for JavaScript, iOS, Android and React Native with simulated reader payment collection
