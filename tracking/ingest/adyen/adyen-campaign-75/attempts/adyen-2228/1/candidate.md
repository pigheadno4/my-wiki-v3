---
title: "What we support in our Mobile solutions | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/ipp-mobile"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/ipp-mobile/2026-12-27.md"
  - "adyen/docs/point-of-sale/ipp-mobile/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, tap-to-pay, card-readers, solution-comparison]
---

## Overview

Adyen compares Android and iOS Mobile POS solutions for in-person payments. The merchant starts transactions from a POS app. Shoppers tap a card or wallet device against the merchant’s mobile device for Tap to Pay. A separate reader also accepts card insertion and swiping. With either interface, shoppers enter their PIN on the mobile device when necessary (2026-12-27, lines 19–33).

## Key takeaways

The POS app must integrate Terminal API whether it embeds the Mobile SDK or communicates with the Android Payments app. The SDK supports both interfaces side by side if the POS app allows selection. The Payments app supports only Tap to Pay (2026-12-27, lines 35–47).

Canada and Interac Debit each have checks for both Tap to Pay options and Pilot labels for both readers. UnionPay has checks across all four options. Adding Diners Club International or Discover automatically includes the other in setup. Both remain US-only on readers (lines 60–63, 79–87, 93–98).

Store and forward has limited availability on both Android interfaces and checks on both iOS interfaces. Surcharge lists NZ for Tap to Pay and limited US availability across all four options. Transaction status is checked for all four. Card acquisition is crossed out throughout (lines 104–122).

> [!warning] Contradiction
> Conflict between the dated support tables affects solution selection. On 2026-09-15, Canada and Interac Debit each had a check only for Tap to Pay on iPhone. On 2026-12-27, each also has a check for Android Tap to Pay and Pilot labels for both readers (both captures, lines 60–63 and 79–87). UnionPay changed from Tap to Pay only to checks across all four interfaces (both captures, line 93). The 2026-12-27 guide adds automatic inclusion of the other method when a merchant adds Diners Club International or Discover. Both captures retain US-only reader support for both methods (2026-09-15, lines 83–84 and 96–100, 2026-12-27, lines 83–84 and 96–102).
>
> Store and forward changed from crosses to limited availability on both Android interfaces, while both iOS checks remain. Surcharge changed from AU/NZ only on Tap to Pay and crosses for readers to NZ on Tap to Pay and limited US availability on all four interfaces. Australia’s omission does not establish withdrawal. The December table adds Transaction status checks for all four interfaces (2026-09-15, lines 102–119, 2026-12-27, lines 104–122). The integration choices and Terminal API requirement remain unchanged (both captures, lines 29–47).
>
> The 2026-10-14 wiki summary overstated what readers could verify by directing them to the regional table for current account and device enablement (wiki line 20). The 2026-09-15 and 2026-12-27 guides both list regional support by solution and refer readers elsewhere for hardware requirements (lines 49–73 in each). Neither establishes individual enablement. The earlier wiki also described several crosses as unmarked (wiki lines 20 and 22). The September table explicitly marked those combinations with crosses (2026-09-15, lines 63–67 and 112).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs comparison maps in-person Mobile POS solutions using a merchant Android or iOS device: Tap to Pay on that device or a mobile device paired with a card reader. In both cases a merchant POS app starts the transaction. The page compares an embedded Android/iOS Mobile SDK with the separate Android Payments app, then provides dated region, payment-method and feature matrices. It concerns merchant-device in-person payments, not Adyen Android-terminal app deployment or the native online Checkout SDK. See [[adyen]], [[adyen-mobile-pos]], and [[adyen-terminal-api]].

### Key takeaways · 2026-09-15

- In Tap to Pay, the merchant mobile device is the payment interface for contactless cards or wallet devices. The shopper can enter a PIN on the mobile device when required, but cannot insert or swipe a card. With the card-reader solution, the reader accepts tap, insert or swipe and wallets; the page still places PIN entry on the mobile device. The full device/reader hardware requirements live in separate Android and iOS guides.
- The POS app can embed Adyen's Android or iOS Mobile SDK, or communicate with an Adyen Payments app that contains the SDK. Either option still requires the POS app to integrate Terminal API. The embedded SDK can support Tap to Pay and card reader alongside each other if the POS app lets users choose the payment interface. In this snapshot, the Payments app is Android-only and Tap-to-Pay-only; the option table has no iOS Payments app or Payments-app card-reader route. No specific SDK or OS version is established here.
- The region matrix is solution-specific, not a global Mobile POS availability promise. For example, the 2026-09-15 table marks Tap to Pay on iPhone in Canada and Japan while the other three columns are unmarked there; Malaysia marks Tap to Pay on Android, Android card reader and iOS card reader, but not Tap to Pay on iPhone; its EU row excludes Greece for Android Tap to Pay, Android reader and iOS reader while listing named countries for Tap to Pay on iPhone. Consult the complete table for each country and current account/device enablement.
- Payment-method support also differs by interface and region: the snapshot marks Interac Debit and JCB for Tap to Pay on iPhone only; Diners and Discover card-reader entries are US-only; eftpos and UnionPay (CUP) are marked on Tap to Pay but not card readers. The complete matrix, rather than a method name alone, governs the page's advertised combination. These rows do not prove merchant or shopper eligibility or a successful authorization.
- The functionality table marks contactless and PIN across all four solution columns, EMV chip and magstripe only for reader columns, and card acquisition for none. It marks Store and Forward offline payments on the two iOS columns but not Android; surcharge is AU/NZ only for the two Tap-to-Pay columns and unmarked for readers. A table check is dated support information, not a guarantee that an offline payment, surcharge, refund, PIN flow or other feature works for a particular device, SDK release, merchant account, or transaction. Follow the detailed linked guides for operational rules.

### Detail locators · 2026-09-15

- `What we support in our Mobile solutions` and `Solution options`, pinned raw lines 15–47: mobile-device versus reader payment interface, PIN placement, SDK/Payments-app choices, Terminal API prerequisite and option table.
- `Supported device types`, lines 49–54: navigation to Android and iOS hardware requirement guides; exact models and OS versions are outside this page.
- `Supported countries/regions`, lines 56–73: four-column country/region matrix and exclusions.
- `Supported payment methods`, lines 75–96: per-interface scheme/wallet matrix and US-only reader qualifications.
- `Supported functionality`, lines 98–119: transaction, offline, surcharge, CVM, contactless/chip/magstripe and card-acquisition rows.
- `Next steps`, lines 121–133: separate Android and iOS requirements, integration and maintenance guide routes.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — main merchant-device Mobile POS solution hub.
- [[adyen-terminal-api]] — message interface required by the POS app in the compared routes.
- [[adyen-mobile-card-readers]] — paired reader-specific evidence.
- [[adyen-android-terminals]] — apps installed on Adyen terminals, a different hardware context.
- [[adyen-ios-sdk]] and [[adyen-android-sdk]] — native online Checkout SDK contexts, not this POS Mobile SDK.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/ipp-mobile/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/ipp-mobile/2026-09-15|Adyen Mobile solution support comparison, fetched 2026-09-15]]
