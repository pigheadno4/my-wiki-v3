---
title: "Stripe — Terminal SDK versioning and support"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/references/sdk-versioning"
raw_files:
  - "stripe-terminal-references-sdk-versioning-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 reference described the support lifecycle for Terminal mobile SDKs on iOS, Android and React Native. It listed end-of-life dates and minimum versions for reader connections, with a separate enforcement schedule still pending for React Native (L19–L39, L43–L61, L75–L77).

## Key takeaways and detail locators

- The mobile SDKs followed semantic versioning. Annual major releases included incompatible API changes, approximately monthly minor releases added backward-compatible functionality, and patches provided backward-compatible bug fixes (L11–L17).
- The standard lifecycle began at general availability with one year of full support, followed by one year limited to critical fixes and security or compliance patches. During the final year of deprecation, the SDK might still work but received no support or patches (L21–L33).
- Stripe required upgrading to a supported version before end of life. At that point, affected integrations would lose reader connectivity and the ability to process payments (L35–L39).
- The historical schedule differed from the standard one-year phases. Versions 1.x, 2.x and 3.x entered deprecation in January 2024, October 2024 and October 2025 respectively. Their maintenance start dates were undetermined. All three shared a January 2027 end of life, with a minimum of V4.0.0 after January 2027 (L43–L47, L56–L58).
- Versions 4.x, 5.x and 6.x were scheduled to reach end of life in October 2027, October 2028 and October 2029 respectively. After those months, the corresponding minimum versions for reader connections were V5.0.0, V6.0.0 and V7.0.0. The schedule gave no exact cutoff days (L43–L50, L54–L61).
- Tap to Pay could require earlier SDK upgrades because its security and compliance requirements could change independently (L75).
- The policy covered current and future mobile SDK major versions. React Native was in public preview, and Stripe advised using the latest release throughout the preview. Stripe planned to publish React Native enforcement dates at general availability (L76–L77).
- The reference linked to the [migration guide](https://docs.stripe.com/terminal/references/sdk-migration-guide.md) and the [iOS](https://github.com/stripe/stripe-terminal-ios/blob/master/CHANGELOG.md), [Android](https://github.com/stripe/stripe-terminal-android/blob/master/CHANGELOG.md) and [React Native](https://github.com/stripe/stripe-terminal-react-native/releases) changelogs (L65–L71).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-references-sdk-versioning-2026-11-07|terminal/references/sdk-versioning · 2026-11-07]]
