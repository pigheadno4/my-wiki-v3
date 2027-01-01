---
title: "Stripe — Mobile SDK versioning and support policy"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sdks/mobile-sdk-versioning"
raw_files:
  - "stripe-sdks-mobile-sdk-versioning-2026-11-07.md"
tags: [stripe, sdks]
---

## Overview

The November 7, 2026 guide described release numbering, update support and backend Stripe API compatibility for the iOS, Android and React Native SDKs.

## Key takeaways and detail locators

- **iOS and Android** followed semantic versioning. Major releases indicated incompatible API changes, minor releases added backward-compatible functionality and patches delivered backward-compatible bug fixes. Only the latest major version received new features and bug fixes. Older major versions remained available for use without further updates. (L15–21, L28–30, L36–42, L49–51)
- **React Native** used `0.x.y`. Minor releases incremented `x` and could introduce breaking changes as well as new features and APIs. Patches incremented `y` for critical bug fixes. Only the latest minor version received new features and bug fixes. Older minor versions remained available for use without further updates. (L57–65, L71–73)
- **Backend compatibility** extended to any Stripe API version used on the backend unless an individual SDK API specifically indicated otherwise. (L75–77)
- **Upgrade resources** included separate migration guides and changelogs for iOS and Android. The React Native changelog included migration information for major upgrades. (L23–26, L44–47, L67–69)

## Related

- [[stripe]]
- [[stripe-sdks]]

## Raw Sources

- [[raw/stripe-sdks-mobile-sdk-versioning-2026-11-07|sdks/mobile-sdk-versioning · 2026-11-07]]
