---
title: "Stripe Terminal: Apps on Devices"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/apps-on-devices/overview"
raw_files:
  - "stripe-terminal-features-apps-on-devices-overview-2026-12-29.md"
  - "stripe-terminal-features-apps-on-devices-overview-2026-11-07.md"
  - "stripe-terminal-apps-on-devices-2025.md"
tags: [stripe, stripe-terminal, apps-on-devices, android, smartpos, aosp, connect]
---

## December 29, 2026 · Apps on Devices

Deploy an Android POS app directly to a Stripe smart reader or run a customer-facing payment app on the reader paired with a separate POS over TCP/IP. Enable Apps on Devices in the Dashboard before ordering a DevKit or uploading and deploying apps.

- You need an Android POS app or resources to build one. In Terminal → Software, select **Create app**. If disabled, request access from your account manager. Connect platforms enable the feature on their platform account and can deploy only to connected accounts with `controller.is_controller` set to `true`.
- Development and testing require a DevKit. Contact Stripe Support for orders beyond the unspecified account limit. Standard API uploads are limited to 200 MB. Uploads up to 300 MB require private-preview access, which the request form does not grant immediately. Keep app storage at 8 GB or less.

November 7, 2026 directed readers to their sales representative for eligibility and pricing assessment or to the Stripe Support form for enablement if they had no sales representative. It allowed orders of up to five DevKits per user (lines 9–11, 86). December 29, 2026 gives Dashboard enablement steps, directs accounts without access to their account manager and specifies an unnumbered per-account DevKit limit (lines 25–38, 100). December names supported readers individually and adds `android.permission.MODIFY_AUDIO_SETTINGS` to the allowlist (November lines 66–72, 121–122, December lines 40–47, 137–139). Both retain the APK limits and Connect deployment test (November lines 52–56, 152, December lines 74–78, 169).

Evidence — [[raw/stripe-terminal-features-apps-on-devices-overview-2026-12-29|Apps on Devices, December 29]] · December 29, 2026 lines 25–47 for enablement and readers, 56–65 for integration modes, 72–90 for uploads and storage, 92–110 for Android and DevKit constraints, 112–169 for permissions and Connect.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Apps on Devices runs Android POS applications on Stripe smart readers. Both the May 1 and November 7, 2026 guides describe access for eligible merchants with an Android POS app or resources to build one. Eligible users on standard card-present pricing pay no extra cost. Contact Stripe Sales for eligibility and pricing assessment, or use the support form if you have no sales representative. Stripe handles payments and compliance through the Android or React Native Terminal SDK.

## Integration Modes

1. **POS on the reader.** The device starts in the merchant POS app. The Stripe Reader app takes the foreground during payment, then returns primary control to the POS app.
2. **POS and reader on separate devices.** The consumer-facing Android app runs on the smart reader and supports payment. The merchant manages communication between the apps over TCP/IP.

## Upload and Device Requirements

- **APK size.** Standard Stripe API uploads have a 200 MB limit in both captures. November documents a separate private preview for uploads up to 300 MB. The email form requests access and does not enable it immediately. See November raw lines 50–64.
- **Storage and Android environment.** Stripe manages updates over the air and caps app storage on the device at 8 GB. SmartPOS OS is based on AOSP. Google Play Services, notifications and a user-accessible home screen are unavailable. Production devices disable USB, ADB and debugging.
- **Development hardware.** May describes using a DevKit for development. November explicitly requires a DevKit for Apps on Devices development and testing and documents ordering up to five DevKits per user through Dashboard Readers. Operators with only a production reader can accept payments through a server-driven integration or use standalone mode on a supported reader.
- **T600 (November).** Without a main battery, app termination is more likely to leave partial writes. Apps must be able to handle these in data stores, logs and downloads. Each T600 DevKit includes the T-bridge required for DevKit power and data. See November raw lines 86–96.
- **Specifications by reader.** The May S700/S710 table lists Snapdragon 665 (QCM6125), 4 GB RAM, 64 GB storage, Android 10, 1080×1920 and 420 dpi. November routes to device-specific specifications for T600, S700/S710 and Verifone. See May raw lines 53–65 and November lines 66–72.

## Permissions and Connect

SmartPOS OS grants allowed manifest permissions during installation without a runtime prompt. Apps requesting permissions outside the allowlist are rejected. November adds `android.permission.CHANGE_WIFI_MULTICAST_STATE` to the documented allowlist (raw lines 98–116). Camera, Bluetooth and location are experimental. The overview scopes NFC to payments for Apps on Devices. See the separate [[source-stripe-terminal-collect-nfc-data]] route for Terminal’s tapped-data private-preview evidence and integration scope.

For direct charges, a single platform must control the connected account. Platforms deploy apps only to singly controlled connected accounts, with `controller.is_controller = true` documented as the qualification.

## App Lifecycle

Build and test, prepare for app review, submit, deploy to selected devices, then monitor. The May deploy step points to the [Deploy API](https://docs.stripe.com/terminal/features/apps-on-devices/deploy-with-API.md). November points to [[source-stripe-terminal-apps-on-devices-deploy-dashboard|Dashboard deployment]]. The [[source-stripe-terminal-apps-on-devices-deploy-api|separate API deployment guide]] documents private-preview access through Stripe Support.

## Related Pages

- [[stripe]] — company page
- [[stripe-terminal-apps-on-devices]] — Apps on Devices concept
- [[stripe-terminal#In-Person Fundamentals|Stripe Terminal in-person features]] — nearby integrations and the separate NFC route
- [[source-stripe-terminal-apps-on-devices-submit]] — app submission route

## Raw Sources

- [[raw/stripe-terminal-features-apps-on-devices-overview-2026-12-29|December 29, 2026 · Apps on Devices]]

- [[raw/stripe-terminal-features-apps-on-devices-overview-2026-11-07|November 7, 2026 Apps on Devices overview]]
- [[stripe-terminal-apps-on-devices-2025]] — May 1, 2026 verbatim overview
