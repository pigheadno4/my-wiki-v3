---
title: "Stripe — Terminal SDK versioning and support"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/references/sdk-versioning"
raw_files:
  - "stripe-terminal-references-sdk-versioning-2026-12-29.md"
  - "stripe-terminal-references-sdk-versioning-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Terminal SDK versioning and support

Stripe’s December 29, 2026 reference says Terminal apps using native iOS or Android SDKs 1.x–3.x or React Native `0.0.1-beta.23` and earlier lose reader connectivity and payment processing after January 2027. Stripe directs React Native users to upgrade to `6.0.0` or later before January 2027 for features and fixes.

- React Native `6.0.0` starts general availability and follows the native SDK schedule. Earlier betas receive no fixes, including security patches. Their reader connection deadlines depend on the bundled native SDK. `0.0.1-beta.24` is the earliest beta unaffected by the January 2027 cutoff (L43, L58–L79).
- The standard lifecycle gives each major version one year of full support from general availability, one year of critical fixes and security or compliance patches only, then one deprecated year without support or patches. Upgrade to a supported version before end of life (L21–L39).
- Minimum native versions for reader connections rise to `4.0.0` after January 2027, `5.0.0` after October 2027, `6.0.0` after October 2028 and `7.0.0` after October 2029. Tap to Pay security or compliance requirements may force earlier upgrades (L83–L88, L102).

On November 7, 2026, Stripe described React Native as a public preview, advised using the latest release and deferred enforcement dates until general availability (L77). On December 29, 2026, Stripe documented general availability from `6.0.0`, mapped earlier betas to native SDK deadlines and identified the January 2027 migration path (L43, L56–L79, L104). The native support dates and reader connection minimums stayed the same (November 7 L43–L61, December 29 L45–L54, L81–L88).

Evidence — [[raw/stripe-terminal-references-sdk-versioning-2026-12-29|Terminal SDK versioning and support, December 29]] · React Native SDK beta versions and Impact in January 2027 (L56–L79), Support schedule (L41–L54), Minimum supported version (L81–L88) and Additional notes (L100–L104).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-terminal-references-sdk-versioning-2026-12-29|December 29, 2026 · Terminal SDK versioning and support]]

- [[raw/stripe-terminal-references-sdk-versioning-2026-11-07|terminal/references/sdk-versioning · 2026-11-07]]
