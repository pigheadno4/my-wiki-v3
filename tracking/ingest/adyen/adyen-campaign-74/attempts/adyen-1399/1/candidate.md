---
title: "Adyen Online banking Slovakia iOS Component"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/online-banking-slovakia/ios-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/online-banking-slovakia/ios-component/2026-12-27.md"
  - "adyen/docs/payment-methods/online-banking-slovakia/ios-component/2026-09-15.md"
tags: [adyen, online-banking-slovakia, ios, components, redirect]
---

## Overview

The 2026-12-27 guide covers adding Online banking Slovakia to an existing iOS Components integration using Sessions or Advanced. For either flow, add the method in Customer Area and prepare the app to handle redirect actions (lines 17–25, 35–38, 90–92).

## Key takeaways

Sessions requires Checkout API v68 or later and no extra method parameters in /sessions (lines 35–44). Advanced specifies no API minimum. Its integration link selects Drop-in despite the Components label, while the redirect and payment links select Components. The server must send the shopper’s selected bank in paymentMethod.issuer on /payments (lines 86–92, 125–129).

Both flows say no additional method configuration parameters are needed. The Swift examples check for InstantPaymentMethod before presenting OnlineBankingComponent and pass onlineBanking_SKConfiguration without showing how to create it. Sessions assigns the session as delegate and Advanced assigns self (lines 48–72, 96–119).

Test with real payment details and small amounts. Check status under Payments > Payment list in the test Customer Area. To accept live payments, add the method in Customer Area (lines 74–80, 796–802).

> [!warning] Contradiction
> Conflict. On 2026-09-15, both requirements tables named Android Components and linked to Android redirect handling despite the iOS title (lines 15, 33–36, 107–110). On 2026-12-27, both name iOS Components and link to iOS Components redirect handling, although the Advanced integration link selects Drop-in (lines 35–38, 90–92). The September Sessions Kotlin placeholder and blank Swift configuration arguments (lines 48–67, 77–89, 126–137) give way to an explicit statement that Sessions needs no extra configuration parameters and a named but undefined configuration object in both Swift examples (December lines 48–72, 96–119). Advanced already said no extra configuration parameters were needed (September line 116). Both Sessions examples check support before presentation (September lines 79–80, December lines 62–63).
>
> The blank Advanced API minimum on 2026-09-15 (line 108) becomes an omitted row on 2026-12-27 (lines 86–92). Neither establishes an Advanced minimum. Sessions retains v68 or later and no extra /sessions parameters, and Advanced still requires the shopper’s bank in paymentMethod.issuer (September lines 34, 42, 143–147, December lines 36, 44, 125–129). December splits the server library examples into latest and earlier versions while retaining the v72 test request in both groups (September lines 151–175, 427–459, December lines 133–159, 484–510, 762–794). Test and live setup instructions remain unchanged (September lines 91–97, 461–467, December lines 74–80, 796–802).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured, **iOS-titled** Online banking Slovakia method add-on describes Sessions and Advanced Components paths, bank issuer selection, redirect handling and test/live setup. Its body mixes Android prerequisites and Kotlin configuration with Swift Component snippets, so it is not a complete, internally consistent iOS implementation recipe. The [[source-adyen-docs-payment-methods-online-banking-slovakia|method overview]] identifies an SK/EUR bank-redirect method; the guide's sample EUR request does not establish current merchant eligibility or a successful payment. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Sessions as written:** The requirements row asks for an existing **Android Components Sessions** integration, Checkout API **v68 or later**, redirect handling, and addition of Online banking Slovakia in Customer Area. It says no extra method parameters for `/sessions`. The section then gives a nonrequired `setConfig` row with placeholder “value,” a Kotlin `Configuration.Builder` fragment, and a Swift `OnlineBankingComponent` example using `InstantPaymentMethod` with an empty `configuration:` argument. These are captured fragments, not a validated iOS configuration contract (raw lines 25–89).
- **Advanced as written:** The requirements again name **Android Components**, require redirect handling and Customer Area addition, but print “Checkout API v or later” with the version missing. Do not extend the Sessions v68 minimum to Advanced from this page. The prose says no additional Online banking Slovakia configuration parameters, while the Swift initializer still leaves `configuration:` empty (raw lines 99–137).
- **Advanced payment request:** The `/payments` table marks `paymentMethod.issuer` required as the bank the shopper selected. Test examples use `paymentMethod.type: onlineBanking_SK`, issuer `cs`, EUR 1000 minor units and an HTTPS `returnUrl`; these are sample values, not an exhaustive bank list or iOS return-route specification. The source gives no local final-result procedure beyond its redirect requirement and linked base guides (raw lines 139–459).
- **Testing and live setup:** Both flow sections say to test using real payment details and small amounts, check test payment status in the test Customer Area, and add the method in Customer Area to accept live payments. These are source instructions, not evidence of a completed test, live enablement, or current availability (raw lines 91–97, 461–467).

> [!warning] Mixed platform and incomplete examples
> Despite the iOS title and Swift `OnlineBankingComponent` snippets, the Sessions and Advanced requirement links and redirect links select **Android** (raw lines 33–35, 107–109); the Sessions configuration example is **Kotlin** (lines 56–67). The Swift initializers leave `configuration:` blank (lines 77–89, 126–137). The Sessions `setConfig(value)` row is a placeholder with no required mark (lines 48–67), while Advanced says no additional method configuration (line 116). The Advanced minimum-version row omits its version (line 108). Use the appropriate iOS base integration and active SDK/API contract before applying any of these fragments; do not turn Android snippets or the blank minimum into iOS requirements.

### Detail locators · 2026-09-15

- Sessions prerequisites, no extra request field, placeholder configuration and Swift initializer: pinned raw lines 25–89.
- Sessions test/live statements: raw lines 91–97.
- Advanced prerequisites, blank version and no-extra-configuration statement: raw lines 99–137.
- Required issuer and TEST payment examples: raw lines 139–459.
- Repeated test/live statements: raw lines 461–467.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-online-banking-slovakia]] — method overview for SK/EUR and bank redirect.

## Raw Sources

- [[raw/adyen/docs/payment-methods/online-banking-slovakia/ios-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/online-banking-slovakia/ios-component/2026-09-15|Online banking Slovakia iOS Component guide, captured 2026-09-15]]
