# Wiki Log

## [2027-01-01] lint | PayPal links and analysis tags

Resolved 11 validation findings across two analyses and six source pages. Preserved all 12 tags in the [[analysis-paypal-radio-button-payment-wall-zh|Chinese payment wall guide]] using inline YAML and indexed it beside the English guide. Corrected ten links covering SDK migration, Pay Later, Checkout, shipping, Venmo and saving PayPal Wallet during purchase.

Checked the destinations against the original ingestion records and the raw guides. Verified five section links against their headings. All eight affected pages and the full 7,962-file validation run passed. The raw files and validator are unchanged.

## [2027-01-01] ingest | PayPal limited-release payment methods

Added 27 sources for [[paypal-klarna|Klarna]] (15), [[paypal-afterpay|Afterpay]] (3) and [[paypal-zip|Zip]] (9). See [[paypal-log|PayPal ingest history]] and [[paypal-apm|alternative payment methods]].

## [2027-01-01] lint | PayPal limited-release payment methods

All 27 source pages passed the scoped checks. The full validator returned the same 11 earlier issues. [Quality report](../tracking/ingest/paypal-new/2027-01-01-limited-release-apms/quality.md)

## [2027-01-01] ingest | Stripe S65 documentation refresh

Reviewed all 102 remaining December 29 captures. The 92 factual updates span 7 existing and 81 new sources. The other 10 captures are available for direct lookup in [[stripe-index#Related raw API references]]. The catalog now has 2,636 sources. Topics include [[stripe-elements]], [[stripe-checkout]] and [[stripe-money-management-v2]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S65/results.md)

## [2027-01-01] ingest | Stripe AI `default-branch@335fe82`

Added the [Stripe AI snapshot](sources/stripe/github/source-github-ai.md) and [change history](sources/stripe/github/changelog-github-ai.md) for provider plugins, payment review and conflicting Express guidance. Preserved the August and November baselines. See [[stripe-log]].

## [2027-01-01] ingest | Braintree Web `4.0.0-alpha.0` preview

Added the pinned `9672fcf` prerelease and its migration guide to [[source-github-braintree-web]] and [[changelog-github-braintree-web]]. Preserved stable `3.148.0` and all v3 history. See [[braintree-log]] for scope and [[paypal-braintree-integration]] for the PayPal vaulting and return-flow boundaries.

## [2027-01-01] ingest | Stripe S64 documentation refresh

Reviewed 100 December 29 captures. The 97 factual updates span 21 existing and 68 new sources. The other 3 captures are available for direct lookup in [[stripe-index#Related raw API references]]. The catalog now has 2,555 sources. Topics include [[stripe-mobile-checkout-elements]], [[stripe-accounts-v2]] and [[stripe-money-management-v2]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S64/results.md)

## [2026-12-31] ingest | Stripe S63 documentation refresh

Reviewed 100 December 29 captures. The 98 factual updates span 55 existing and 20 new sources. The other 2 captures are available for direct lookup in [[stripe-index#Related raw API references]]. The catalog now has 2,487 sources. Topics include [[stripe-connect-embedded-components]], [[stripe-crypto-onramp]] and [[stripe-tax-reporting-forms]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S63/results.md)

## [2026-12-31] maintenance | Stripe S62 navigation and promotion codes

Moved five dated links to [[stripe-reserves#Reserve Hold]], [[stripe-terminal#Locations]], [[stripe-terminal#Fleet Management]] and [[stripe-cli#Checkout-Relevant Workflows]]. The independent follow-up on [[source-stripe-subscriptions-coupons#December 29, 2026 · Create a promotion code|promotion code creation]] confirmed both answers against the same linked object definition. No source wording or counts changed.

## [2026-12-31] ingest | PayPal Developer CLI `2124108`

Added the [[source-github-developer-cli|v6 scaffold and webhook assets]] and [[changelog-github-developer-cli|commit history]]. Distinguished mock events from payment confirmation and compared the listener with AI Toolkit Doctor. See [[paypal-log]].

## [2026-12-31] ingest | PayPal RulesHub `f46b10a`

Added the [[source-github-ruleshub|seven rule packs]] and [[changelog-github-ruleshub|independent history]]. Compared checkout, saved-payment and Fastlane examples with the AI Toolkit, PayPal JS and the direct v6 sample. See [[paypal-log]].

## [2026-12-31] ingest | PayPal AI Toolkit `89ac03f`

Added the [[source-github-ai-toolkit|coding-agent plugin]] and its [[changelog-github-ai-toolkit|commit history]]. Distinguished sandbox tools from application libraries and flagged version-specific checkout checks. See [[paypal-log]].

## [2026-12-30] ingest | Stripe S62 documentation refresh

Reviewed 100 December 29 captures. The 76 factual updates span 25 existing and 40 new sources. The other 24 captures are available for direct lookup in [[stripe-index#Related raw API references]]. The catalog now has 2,467 sources. Topics include [[stripe-customer-balance]], [[stripe-subscriptions-trial-offers]] and [[stripe-cli]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S62/results.md)

## [2026-12-30] ingest | Direct PayPal v6 sample `54e132e`

The checkout and save-payment guides add prerequisites and a production checklist. The demo still leaves capture checks and token persistence to the merchant. See [[paypal-log]] and [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-12-30] ingest | Stripe S61 documentation refresh

Reviewed 100 December 29 captures, covering 0 existing sources and 100 new sources. The [[stripe-index]] catalog now has 2,427 sources. The new guides cover [[stripe-agentic-commerce]], [[stripe-mobile-checkout-elements]], [[stripe-terminal]] and [[stripe-treasury-currency-conversions]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S61/results.md)

## [2026-12-30] ingest | paypal/paypal-sdk-logos `@paypal/sdk-logos@2.3.8`

The default bundle now requests CDN `2.3.7`, not the `2.3.8` path in source. Both supplements document the change in external PP monogram spacing. Inline artwork is unchanged. See [[source-github-paypal-sdk-logos]] and [[paypal-log]].

## [2026-12-30] ingest | Stripe S60 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. The refresh covers [[stripe-issuing]], [[stripe-invoicing]] and [[stripe-checkout]], with new topics for [[stripe-payment-records]] and [[stripe-payment-request]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S60/results.md)

## [2026-12-30] ingest | Metronome AI evaluation supplement at `59193aa`

Added the historical PLG billing testing guide and scorecard to [[source-github-ai]]. The October revision `0519b4b` remains current in the wiki. See [[metronome-log]].

## [2026-12-30] ingest | Stripe S59 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. The refresh covers [[stripe-connect-onboarding]], [[stripe-financial-connections]], [[stripe-disputes]] and [[stripe-invoicing]], including 19 new topics across the round. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S59/results.md)

## [2026-12-30] ingest | Adyen Node `@adyen/api-library@32.3.0`

Full additive: provisional Sessions, payment methods, tax-token differences from REST and webhook/Terminal migration. Earlier releases preserved; later branch commits excluded. See [[adyen-log]] and [[source-github-adyen-node-api-library]].

## [2026-12-30] ingest | Stripe Terminal Android 6.2.0

Full additive: five supplements, reader and checkout changes, and comparison with iOS 6.2.0. See [[stripe-log]] and [[source-github-stripe-terminal-android]].

## [2026-12-29] ingest | Stripe Terminal Android 6.1.0

Delta: WisePad 3 tipping fix and two supplemental API references. See [[stripe-log]] and [[source-github-stripe-terminal-android]].

## [2026-12-29] ingest | Stripe S58 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S58/results.md)

## [2026-12-29] ingest | Stripe S56 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S56/results.md)

## [2026-12-29] ingest | Stripe Terminal iOS 6.2.0

Full additive: line items, existing PaymentIntents, surcharge validation and reader recovery. See [[stripe-log]] and [[source-github-stripe-terminal-ios]].

## [2026-12-29] ingest | Stripe Terminal iOS 6.1.0

Full additive: offline simulation, reader handling and linked refunds. The offline guide conflict is version-qualified. See [[stripe-log]] and [[source-github-stripe-terminal-ios]].

## [2026-12-29] ingest | Stripe Terminal iOS 6.0.0 notes revision

Notes-only delta: Stripe confirms the offline Tap to Pay destination-charge fix on both 5.8.1 and 6.0.0 at unchanged tags. See [[stripe-log]] and [[source-github-stripe-terminal-ios]].

## [2026-12-29] ingest | Metronome M52 documentation refresh

Reviewed 18 December 29 captures, covering 0 existing sources and 18 new sources. The [[metronome-index]] catalog now has 250 sources. [Review record](../tracking/ingest/metronome/refresh-2026-12-29/M52/results.md)

## [2026-12-29] ingest | Stripe S54 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S54/results.md)

## [2026-12-29] ingest | Metronome M50 documentation refresh

Reviewed 8 December 29 captures, covering 8 existing sources and 0 new sources. The [[metronome-index]] catalog now has 232 sources. [Review record](../tracking/ingest/metronome/refresh-2026-12-29/M50/results.md)

## [2026-12-29] ingest | Stripe S53 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S53/results.md)

## [2026-12-29] ingest | Metronome M51 documentation refresh

Reviewed 12 December 29 captures, covering 12 existing sources and 0 new sources. The [[metronome-index]] catalog now has 232 sources. [Review record](../tracking/ingest/metronome/refresh-2026-12-29/M51/results.md)

## [2026-12-29] ingest | Metronome M49 documentation refresh

Reviewed 12 December 29 captures, covering 12 existing sources and 0 new sources. The [[metronome-index]] catalog now has 232 sources. [Review record](../tracking/ingest/metronome/refresh-2026-12-29/M49/results.md)

## [2026-12-29] ingest | Stripe S52 documentation refresh

Reviewed 100 December 29 captures, covering 100 existing sources and 0 new sources. The [[stripe-index]] catalog now has 2,327 sources. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S52/results.md)

## [2026-12-29] ingest | Stripe S51 documentation refresh

Reviewed 92 December 29 captures, covering 89 existing sources and 3 new sources. The [[stripe-index]] catalog now has 2,327 sources. The December additions cover the Metronome invoice and payment reference, setup steps and contract sign-up with Checkout. See [[stripe-usage-based-billing]] and [[stripe-checkout]]. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S51/results.md)

## [2026-12-29] ingest | Stripe S50 priority refresh

Reviewed 23 December 29 captures, covering 10 existing sources and 12 new sources. The [[stripe-index]] catalog now has 2,324 sources. The changes include the Visa CE 3.0 lookback window, meter summary boundaries and twelve breaking release notes. See [[stripe-identity]] and [[stripe-data-migration]] for the new topics. [Review record](../tracking/ingest/stripe/refresh-2026-12-29/S50/results.md)

## [2026-12-29] ingest | Metronome M47 priority refresh

Reviewed 8 December 29 captures, covering 8 existing sources and 0 new sources. The [[metronome-index]] catalog now has 232 sources. The updated references distinguish contract pagination, invoice previews, event ingestion and spend tracker settings. [Review record](../tracking/ingest/metronome/refresh-2026-12-29/M47/results.md)

## [2026-12-29] ingest | React Stripe.js `default-branch@9bc4341` (unreleased)

Full additive ingest with focused reading: [[source-github-react-stripe-js#Checkout Form demo at 9bc4341|Checkout Form example and access guidance]]. Stable release remains `8.0.1`. See [[stripe-log]].

## [2026-12-29] ingest | React Stripe.js `8.0.1`

Focused delta at `ab956d5`: publishing instructions only, no merchant migration. See [[source-github-react-stripe-js]] and [[stripe-log]].

## [2026-12-29] ingest | Stripe.js `default-branch@d733afe` (unreleased)

Full additive ingest with focused reading: [[source-github-stripe-js|Payment Request shipping status and Checkout Form access]]. Preserved stable `10.5.1` and earlier history. See [[changelog-github-stripe-js]] and [[stripe-log]].

## [2026-12-29] lint | Adyen corrections and query retest

The [audit recheck](../tracking/ingest/adyen/audits/2026-12-29-c71-c77-recheck/report.md) records the reviewed source changes, original evidence, regression cases and fresh answers.

Reviewed 27 source changes, including four linked guides outside the selection. Restored 35 secondary links across 31 current chapters. Previous captures, chapters and campaign approvals remain intact. See [[adyen-log]].

## [2026-12-29] lint | Adyen C71–C77 knowledge audit

The [631-page audit](../tracking/ingest/adyen/audits/2026-12-29-c71-c77/report.md) verified all current owners, 577 prior captures and 3,152 quoted passages. Scoped validation passed. Eight independent readers answered 48 new questions in 7m 25s. Forty-five passed all three checks. Review the POS refund warning, the capture amount exception and the inconsistent CashOut minimum before the next round. The audit left knowledge pages, rules and ingestion state unchanged.

## [2026-12-29] ingest | Stripe.js `10.5.1`

Recorded the typed Elements update result and migration for wrappers returning `Promise<void>`. See [[stripe-log]] and [[source-github-stripe-js]].

## [2026-12-29] ingest | Stripe Android `24.3.0`

Delta comparing Link billing and selection with iOS 27.2.0, plus wallet confirmation and per-item discounts. See [[stripe-log]] and [[source-github-stripe-android]].

## [2026-12-29] ingest | Stripe Android `24.2.0`

Delta on activity restoration, Google Pay and PaymentSheet result handling, and the public Connect banner. See [[stripe-log]] and [[source-github-stripe-android]].

## [2026-12-29] ingest | Stripe Android `24.1.0`

Delta covering Link reset, cleared billing fields and recalculated Google Pay totals in preview Checkout Elements. See [[stripe-log]] and [[source-github-stripe-android]].

## [2026-12-28] ingest | Adyen C77 website refresh

Added 54 Adyen guides and updated 36 API Explorer summaries. The December 27 shortlist is complete. See [[adyen-log]] for the evidence and separate review items.

## [2026-12-28] correct | Adyen Management API reader instructions

Clarified who monitors the Afterpay contact address and whose tipping app qualifies. See [[adyen-log]].

## [2026-12-28] ingest | Stripe iOS `27.2.0`

Delta covering opt-in Link billing defaults and the distinction between selecting a saved card and paying. Three exact-SHA supplements included. See [[stripe-log]] and [[source-github-stripe-ios]].

## [2026-12-28] ingest | Stripe iOS `27.1.0`

Full additive ingest covering native Link verification, preview Checkout wallet totals and Apple Pay cleanup with seven exact-SHA supplemental files. See [[stripe-log]] and [[source-github-stripe-ios]].

## [2026-12-28] ingest | Adyen C76 website refresh

Reviewed and updated 29 Adyen guides and 71 existing API Explorer sources using the December 27 captures. Retained each earlier summary and both dated raw versions. The Adyen catalog still contains 3,206 sources. See [[adyen-log]] for scope and validation.

## [2026-12-28] correct | Adyen Salesforce Commerce Cloud payment methods

Merchants request payment methods for their whole merchant account or for selected stores when the account has stores. See [[adyen-log]].

## [2026-12-28] ingest | Stripe React Native `0.88.1`

Delta for Apple Pay request forwarding, partial iOS addresses, Connect and Android 3DS. See [[stripe-log]] and [[source-github-stripe-react-native]].

## [2026-12-28] ingest | Stripe React Native `0.88.0`

Delta for the Connect banner, Android payout accounts and return routing. See [[stripe-log]] and [[source-github-stripe-react-native]].

## [2026-12-28] ingest | Stripe React Native `0.87.0`

Delta for Onramp card filters and demo session handling, with the Android mapper supplement. See [[stripe-log]] and [[source-github-stripe-react-native]].

## [2026-12-28] ingest | Stripe React Native `0.86.0`

Full additive update for deferred Intents, native Checkout Elements and build requirements, including the Onramp supplement. See [[stripe-log]] and [[source-github-stripe-react-native]].

## [2026-12-28] ingest | Adyen C75 website refresh

Reviewed and updated 100 existing Adyen guides using the December 27 captures. Retained each earlier summary and both dated raw versions. The Adyen catalog still contains 3,206 sources. See [[adyen-log]] for scope and validation.

## [2026-12-28] correct | Adyen C74 follow-ups

Clarified the gift card cancellation trigger, Google Pay one-click cryptograms and the PAD disclaimer with a merchant button in both Web integrations. Flagged the conflicting Czech CZK payout tables and specified how on-demand payouts try the ordered priorities. See [[adyen-log]].

## [2026-12-28] ingest | Braintree Android Drop-in `279ec67`

Corrected the v6 lifecycle dates, retaining the `drop-in@6.17.0` baseline and earlier certificate and tooling history. See [[source-github-braintree-android-drop-in]] and [[braintree-log]].

## [2026-12-28] ingest | Braintree iOS Drop-in `42749c1`

Reconciled the October lifecycle dates with the website guides. Preserved `BraintreeDropIn@9.14.0` and the earlier September notice. See [[source-github-braintree-ios-drop-in]] and [[braintree-log]].

## [2026-12-28] ingest | Adyen C74 website refresh

Reviewed and updated 100 existing Adyen guides using the December 27 captures. Retained each earlier summary and both dated raw versions. The Adyen catalog still contains 3,206 sources. See [[adyen-log]] for scope and validation.

## [2026-12-28] correct | Adyen C73 follow-ups

Clarified cancellation and refund conditions in the Cash App Afterpay guide and dated correction. Identified the API credential that needs the Alipay+ setup role. Updated the Afterpay answer to cite the manual capture prerequisite directly. See [[adyen-log]].

## [2026-12-28] ingest | Adyen C73 website refresh

Reviewed and updated 100 existing Adyen guides using the December 27 captures. Retained each earlier summary and both dated raw versions. The Adyen catalog still contains 3,206 sources. See [[adyen-log]] for scope and validation.

## [2026-12-28] correct | Adyen C72 follow-ups

The web SDK availability check throws `SCA_UNAVAILABLE` when the browser lacks SCA support. Corrected this attribution in three Business Accounts guides. Distinguished mandatory disclosure presentation from recommended point sizes in the Capital guide. See [[adyen-log]].

## [2026-12-28] ingest | GitHub braintree/graphql-api `default-branch@eb3aaef`

Braintree added Mastercard external-vault inputs, risk score factors and a card Account Updater result. PayPal and Venmo operations did not change. See [[source-github-graphql-api]] and [[braintree-log]].

## [2026-12-28] ingest | Adyen C72 website refresh

Reviewed and updated 100 existing Adyen guides using the December 27 captures. Retained each earlier summary and both dated raw versions. The Adyen catalog still contains 3,206 sources. See [[adyen-log]] for scope and validation.

## [2026-12-28] ingest | GitHub paypal/paypal-rest-api-specifications `default-branch@1d6f9b9`

PayPal's README now points to the Developer Portal for current REST specifications. All 13 schemas match `90e8041`. See [[source-github-paypal-rest-api-specifications]] and [[paypal-log]].

## [2026-12-27] ingest | Adyen C71 website refresh

Updated 41 existing Adyen sources after individual review, covering 39 guides and two API Explorer responses. Preserved all earlier snapshots and compared the changed claims with their prior wording. The Adyen source count remains 3,206. See [[adyen-log]] for scope and validation.

## [2026-12-27] lint | Braintree and PayPal corrections and query retest

The [377-page recheck](../tracking/ingest/paypal-new/audits/2026-12-27-b47-p04-recheck/report.md) found all selected routes intact. The 48 fresh answers earned 47 passes and one partial on SDK timing. The first submissions and separate follow-ups are preserved.

- Corrected cancellation, sending restrictions and currency qualifications in [[source-paypal-payouts-overview]] and [[paypal-payouts]]. Distinguished the two 93-row country tables from the 96-country Standard product description.
- Scoped the sales denominator in [[braintree-card-brand-monitoring]] and its older overview. Clarified partial capture in [[source-braintree-graphql-guides-transactions]] and [[braintree-server-sdk]].
- Reconciled US Venmo saving in [[paypal-vault]] and [[paypal]], dated the [[paypal-fxaas]] figures and distinguished validation error names in [[source-paypal-orders-api-troubleshooting]].
- Aligned the [[paypal-subscriptions]] caption and counted 413 PayPal summaries separately from changelogs. Updated historical claim review and catalog lookup.

## [2026-12-27] lint | Braintree B47–B48 and PayPal P01–P04

The [377-page audit](../tracking/ingest/paypal-new/audits/2026-12-27-b47-p04/report.md) verified 372 summaries, five direct routes and 419 scoped wiki files. All 48 fresh answers passed independent review. The highest-priority findings concern the legacy Payouts summary and the Mastercard monitoring denominator. Content fixes await review.

## [2026-12-27] ingest | Adyen React Native `2.15.2`

Adyen React Native 2.15.2 fixes the Android Advanced Drop-in spinner on RN 0.86+; late completion after hide remains possible. See [[adyen-log]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.15.1`

Adyen React Native 2.15.1 adds Android R8 validation and Expo pinning to the SwiftPM line, with the same guard logic as the 2.14.1 backport. See [[adyen-log]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.15.0`

Adyen React Native 2.15.0 moves iOS dependencies to SwiftPM, updates peer floors and clarifies return URLs without advancing native versions. See [[adyen-log]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.14.1`

Recorded the 2.14 branch R8 guard and the difference between Expo pinning and disabling checks. See [[adyen-log]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.14.0` notes revision

Separated the AndroidX minimum from the R8 requirement for native 3DS2 in release builds. See [[adyen-log]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.13.0` notes revision

Documented Apple Pay order forwarding after a gift card and corrected the native CocoaPods cutoff. See [[adyen-log]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen iOS `5.28.0`

Recorded the CocoaPods migration and UnionPay fix, and compared native payment method disclaimers, accessibility and 3DS2 with Android `5.23.0`. See [[adyen-log]] and [[adyen-ios-sdk]].

## [2026-12-27] ingest | PayPal developer portal P04

Added 63 reviewed sources for PayPal developer integrations including [[paypal-commerce-cart]]. See [[paypal-index]] and [[paypal-log]].

## [2026-12-27] ingest | Adyen Android `5.23.0`

Added payment method disclaimer behavior, accessibility updates and the `Configuration` binary compatibility change. See [[adyen-log]] and [[changelog-github-adyen-android]].

## [2026-12-27] ingest | Adyen Android `5.22.0` notes revision

Recorded the 3DS2 build guidance, its relevance to the React Native wrapper and five baseline API and layout files. See [[adyen-log]] and [[changelog-github-adyen-android]].

## [2026-12-27] ingest | Adyen Android `5.21.0` notes revision

Recorded Adyen's native 3DS2 release-build warning without changing the SDK baseline. See [[adyen-log]] and [[changelog-github-adyen-android]].

## [2026-12-27] ingest | PayPal developer portal P03

Added 84 reviewed sources for 28 PayPal payment methods. See [[paypal-apm]], [[paypal-index]] and [[paypal-log]].

## [2026-12-27] ingest | Adyen Web `6.51.0`

Recorded payment method disclaimers, Click to Pay, the BECS mandate link and Pay button wrapping. See [[adyen-log]] and [[changelog-github-adyen-web]].

## [2026-12-27] ingest | Adyen Web `6.50.0`

Added [[adyen-becs-direct-debit]] and recorded Secured Fields diagnostics, validation and button theme changes. See [[adyen-log]] and [[changelog-github-adyen-web]].

## [2026-12-27] ingest | PayPal developer portal P02

Added 48 reviewed sources and 0 direct reference routes for PayPal developer portal guides. Each route retains both dated captures. See [[paypal-log]] and [[paypal-index]].

## [2026-12-27] ingest | PayPal Messaging Components `95a481d` (unreleased)

Recorded the German long-term offer label changes and Canadian calculator Backspace fix. See [[paypal-log]] and [[changelog-github-paypal-messaging-components]].

## [2026-12-27] ingest | PayPal developer portal P01

Added 52 reviewed PayPal developer portal sources and one direct directory. Each route retains both dated captures. See [[paypal-log]] and [[paypal-index]].

## [2026-12-27] ingest | PayPal SDK Client `4.0.206`

Recorded v5/v6 load order and returning-buyer token handling in the independent [[source-github-paypal-sdk-client]] baseline. See [[paypal-log]].

## [2026-12-27] ingest | Braintree website B48

Added 80 reviewed Braintree website sources and four direct raw routes from the December 26 collection. See [[braintree-log]] and [[braintree-index]].

## [2026-12-27] ingest | PayPal SDK Release `811d1b3` (unreleased)

The branch now pins SDK Client `4.0.206`; the tagged assembly remains `5.0.588`. See [[paypal-log]] and [[changelog-github-paypal-sdk-release]].

## [2026-12-27] ingest | Braintree website B47

Refreshed 45 Braintree website sources against the December 26 captures and kept the September evidence. See [[braintree-log]].

## [2026-12-27] ingest | Braintree iOS `braintree-ios@7.14.0`

Documented the dedicated SwiftUI Pay Later checkout button, request isolation and migration off CocoaPods in [[source-github-braintree-ios]]. See [[braintree-log]].

## [2026-12-27] ingest | Braintree iOS `braintree-ios@7.13.1`

Recorded the released GraphQL correction and card BIN and Venmo response-format caveats in [[source-github-braintree-ios]]. See [[braintree-log]].

## [2026-12-26] ingest | Stripe S49 documentation

Reviewed 65 November 7 Stripe captures. Added 61 sources, updated 0 existing sources with new evidence and kept 4 captures for navigation. See [[stripe-log]].

## [2026-12-26] ingest | Braintree Android `braintree-android@5.35.0`

Documented PayPal and Venmo return recovery, Pay Later buttons and tokenization timing in [[source-github-braintree-android]]. See [[braintree-log]].

## [2026-12-26] ingest | Braintree Android `braintree-android@5.34.0`

Documented Google Pay and 3DS result routing, the Google Pay attempt ID and Compose SEPA launcher in [[source-github-braintree-android]]. See [[braintree-log]].

## [2026-12-26] ingest | Stripe S48 documentation

Reviewed 100 November 7 Stripe captures. Added 90 sources, updated 2 existing sources with new evidence and kept 8 captures for navigation. See [[stripe-log]].

## [2026-12-26] ingest | Braintree PHP `braintree_php@6.40.1`

Documented the integer ID fix and dispute messages in [[source-github-braintree-php]]. Compared PHP, Node.js and Ruby lookup rules in [[braintree-server-sdk]]. See [[braintree-log]].

## [2026-12-26] ingest | Braintree Node `braintree@3.41.1`

Restored safe integer ID support in existing vault and transaction paths. No change to sale or vault creation. See [[braintree-log]] and [[source-github-braintree-node]].

## [2026-12-26] ingest | Stripe S47 documentation

Reviewed 100 November 7 Stripe captures. Added 91 sources, updated 2 existing sources with new evidence and kept 7 captures for navigation. Added matching warnings to 3 earlier guides. See [[stripe-log]].

## [2026-12-22] ingest | Stripe S46 documentation

Reviewed 100 November 7 Stripe captures. Added 51 sources, updated 22 existing sources with new evidence and kept 27 captures for navigation. Added matching warnings to 2 earlier guides. See [[stripe-log]].

## [2026-12-22] ingest | Stripe S45 documentation

Reviewed 100 November 7 Stripe captures. Added 92 sources, updated 1 existing sources with new evidence and kept 7 captures for navigation. Added matching warnings to 1 earlier guides. See [[stripe-log]].

## [2026-12-22] ingest | Stripe S44 documentation

Reviewed 100 November 7 Stripe captures. Added 47 sources, updated 0 existing sources with new evidence and kept 53 captures for navigation. Added matching warnings to 6 earlier guides. See [[stripe-log]].

## [2026-12-21] ingest | Braintree v6 sample `cd61bc4`

Updated the PayPal React wrapper imports and documented how Braintree nonce processing differs from direct PayPal creation callbacks. Earlier checkout, vaulting and returning-buyer history retained. See [[paypal-log]] and [[paypal-braintree-integration]].

## [2026-12-21] ingest | Stripe S43 documentation

Reviewed 100 November 7 Stripe captures. Added 91 sources, updated 4 existing sources with new evidence and kept 5 captures for navigation. See [[stripe-log]].

## [2026-12-21] ingest | Stripe S42 documentation

Reviewed 100 November 7 Stripe captures. Added 34 sources, updated 27 existing sources with new evidence and kept 36 captures for navigation. See [[stripe-log]].

## [2026-12-21] ingest | Stripe S41 documentation

Reviewed 100 Stripe captures. Added 35 sources, updated 16 with new evidence and retained 47 captures for navigation. See [[stripe-log]].

## [2026-12-20] ingest | Stripe S40 documentation

Reviewed 100 Stripe captures. Added 74 sources, updated 17 with new evidence and kept nine captures as navigation only. See [[stripe-log]].

## [2026-12-19] ingest | Checkout Components `4d94f89` (unreleased)

Delta for saved-payment-methods iframe sizing; tagged `5.0.442` remains separate. See [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-12-19] ingest | Stripe S39 documentation

Promoted 4 reviewed Stripe captures across 3 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-19] ingest | Direct PayPal v6 sample `a8cdccf`

Full additive ingest for callback-based checkout and save-payment, twelve integration guides, and package import migration. See [[paypal-log]] and [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-12-17] ingest | Stripe S38 documentation

Promoted 10 reviewed Stripe captures across 8 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-17] ingest | PayPal JS core `12.0.0` and React `11.0.0`

Full additive shared-SHA ingest for v6 default imports, v5/server migration, and the pending script matching fix. See [[paypal-log]] and [[changelog-github-paypal-js]].

## [2026-12-17] ingest | Stripe S37 documentation

Promoted 34 reviewed Stripe captures across 33 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-17] ingest | Stripe S36 documentation

Promoted 88 reviewed Stripe captures across 88 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-13] ingest | PayPal iOS `ad5a8a8` (unreleased)

Full additive ingest for the native Venmo guide and demo refactor; the `3.2.0` release remains separate. See [[paypal-log]] and [[changelog-github-paypal-ios]].

## [2026-12-13] ingest | React Stripe.js `8.0.0`

Full additive ingest for removal of FinancialAccountDisclosure and migration to TreasuryDisclosure. See [[stripe-log]] and [[changelog-github-react-stripe-js]].

## [2026-12-13] ingest | Stripe.js `10.5.0`

Full additive ingest for the public card-wallet type narrowing and Checkout Form amount-summary option. See [[stripe-log]] and [[changelog-github-stripe-js]].

## [2026-12-13] ingest | PayPal Messaging Components `0fc759a` (unreleased)

Delta for APR disclosure fallback, the Spending Power card, and US content changes. See [[paypal-log]] and [[changelog-github-paypal-messaging-components]].

## [2026-12-13] ingest | PayPal SDK Release `546918e` (unreleased)

Manifest-only retained delta for the Checkout Components `5.0.442` pin. See [[paypal-log]] and [[changelog-github-paypal-sdk-release]].

## [2026-12-13] ingest | Direct PayPal v6 samples `b724ff9`

Dependency-only delta for loader, React wrapper and Zod. See [[paypal-log]] and [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-12-12] ingest | Stripe S35 documentation

Promoted 81 reviewed Stripe captures across 81 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-12] ingest | PayPal Checkout Components `5.0.442`

Focused delta for stable and alpha npm publishing. See [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-12-12] ingest | PayPal Checkout Components `5.0.441`

Focused delta for internal Card Fields cookie-setting propagation. See [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-12-12] ingest | PayPal JS core `11.3.1` and React `10.6.2`

One focused delta covering v6 declaration checks, React 19 JSX compatibility, and the PayPal Credit save-payment fix. See [[paypal-log]] and [[changelog-github-paypal-js]].

## [2026-12-06] ingest | Stripe S34 documentation

Promoted 78 reviewed Stripe captures across 76 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-06] ingest | Stripe Android `24.0.0`

Full additive with focused reading; v23 and earlier history retained. See [[stripe-log]] and [[changelog-github-stripe-android]].

## [2026-12-06] ingest | Stripe iOS `27.0.0`

Full additive with focused reading; v26 and earlier history preserved. See [[stripe-log]] and [[changelog-github-stripe-ios]].

## [2026-12-06] ingest | Stripe PHP `23.1.0`

Full additive with focused reading; older history preserved. See [[stripe-log]] and [[changelog-github-stripe-php]].

## [2026-12-06] ingest | Stripe PHP `23.0.0`

Full additive with focused reading; older history preserved. See [[stripe-log]] and [[changelog-github-stripe-php]].

## [2026-12-06] ingest | Stripe PHP `22.1.0`

Full additive with focused reading; older history preserved. See [[stripe-log]] and [[changelog-github-stripe-php]].

## [2026-12-06] ingest | Stripe PHP `22.0.1`

Full additive with focused reading; older history preserved. See [[stripe-log]] and [[changelog-github-stripe-php]].

## [2026-12-06] ingest | Stripe S33 documentation

Promoted 93 reviewed Stripe captures across 78 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-06] ingest | Stripe S32 documentation

Promoted 82 reviewed Stripe captures across 68 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-05] ingest | Stripe Node `23.2.0`

Full additive with focused reading; preserved earlier history. See [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-12-05] ingest | Stripe Node `23.1.0`

Full additive with focused reading; preserved earlier history. See [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-12-05] ingest | Stripe Node `23.0.1`

Delta with focused reading; preserved earlier history. See [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-12-05] ingest | Adyen Web `6.49.0`

Full additive ingest with eight exact-SHA supplements covering wallet cancellation, Sessions Donation decline, details callback typing and Drop-in fixes. Preserved earlier history and source count. Details [[adyen-log]], [[source-github-adyen-web]] and [[changelog-github-adyen-web]].

## [2026-12-03] ingest | Stripe S31 documentation

Promoted 80 reviewed Stripe captures across 72 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-03] ingest | Stripe S30 documentation

Promoted 37 reviewed Stripe captures across 35 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-03] ingest | Stripe S29 documentation

Promoted 79 reviewed Stripe captures across 59 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-03] ingest | Stripe S28 documentation

Promoted 72 reviewed Stripe captures across 57 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-02] ingest | Stripe S27 documentation

Promoted 77 reviewed Stripe captures across 55 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-02] ingest | Stripe S26 documentation

Promoted 67 reviewed Stripe captures across 48 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-02] ingest | Stripe S25 documentation

Promoted 69 reviewed Stripe captures across 51 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-02] ingest | Stripe S24 documentation

Promoted 72 reviewed Stripe captures across 57 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-02] ingest | Stripe S23 documentation

Promoted 64 reviewed Stripe captures across 40 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-02] ingest | Stripe S22 documentation

Promoted 35 reviewed Stripe captures across 29 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S21 documentation

Promoted 6 reviewed Stripe captures across 6 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S20 documentation

Promoted 2 reviewed Stripe captures across 2 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S19 documentation

Promoted 31 reviewed Stripe captures across 31 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S18 documentation

Promoted 78 reviewed Stripe captures across 71 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S17 documentation

Promoted 66 reviewed Stripe captures across 64 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S16 documentation

Promoted 69 reviewed Stripe captures across 66 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S15 documentation

Promoted 38 reviewed Stripe captures across 28 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S14 documentation

Promoted 63 reviewed Stripe captures across 46 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S13 documentation

Promoted 55 reviewed Stripe captures across 41 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S12 documentation

Promoted 63 reviewed Stripe captures across 45 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S11 documentation

Promoted 59 reviewed Stripe captures across 55 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-12-01] ingest | Stripe S10 documentation

Promoted 59 reviewed Stripe captures across 53 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-11-30] ingest | PayPal v6 Web SDK sample `default-branch@8c60d0d`

Recorded the Nequi and PSE sample-only Address Line 2 validation change. See [[paypal-log]].

## [2026-11-30] ingest | Stripe Sync Engine `default-branch@559fc8e`

Recorded CLI, remote sync, and Postgres migration changes while preserving the August baseline. See [[stripe-log]].

## [2026-11-30] ingest | Adyen SDK Automation `default-branch@ae7e576`

Recorded the shared generation catalog, PHP generator changes, and SDK PR tooling while retaining the August baseline. See [[adyen-log]].

## [2026-11-30] ingest | Stripe S09 API documentation

Promoted 50 reviewed Stripe API captures across 39 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-11-30] ingest | Adyen Release Automation Action `default-branch@3a1c5cb`

Recorded a dependency-only delta and preserved the earlier baseline. See [[adyen-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.15`

Recorded the full ingest of `stripe-cli@1.55.15`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.14`

Recorded the delta ingest of `stripe-cli@1.55.14`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.13`

Recorded the delta ingest of `stripe-cli@1.55.13`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.12`

Recorded the full ingest of `stripe-cli@1.55.12`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.11`

Recorded the delta ingest of `stripe-cli@1.55.11`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.10`

Recorded the delta ingest of `stripe-cli@1.55.10`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.9`

Recorded the full ingest of `stripe-cli@1.55.9`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.8`

Recorded the full ingest of `stripe-cli@1.55.8`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.7`

Recorded the full ingest of `stripe-cli@1.55.7`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.6`

Recorded the delta ingest of `stripe-cli@1.55.6`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe CLI `1.55.4`

Recorded the delta ingest of `stripe-cli@1.55.4`, preserving earlier history. See [[stripe-log]].

## [2026-11-30] ingest | Stripe iOS SPM `26.16.1`

Recorded the SwiftPM mirror's packaging, toolchain, and deployment baseline. The main Stripe iOS SDK history is unchanged. See [[stripe-log]].

## [2026-11-30] ingest | Stripe S08 API documentation

Promoted 42 reviewed Stripe API captures across 33 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-11-30] ingest | Braintree Mobile SDK Tooling `42661bf`

Recorded the Slack review-stage routing delta and retained the August baseline. Details in [[braintree-log]].

## [2026-11-29] ingest | React Stripe.js `7.1.0`

Recorded the Stripe.js 10.3.0 peer minimum, beta Pricing provider/hooks, and beta Payment Element field events. Preserved previous release history. Details in [[stripe-log]].

## [2026-11-29] ingest | React Stripe.js `7.0.1`

Recorded the Embedded Checkout wrapper attribution fix; no payment-flow or peer-range change. Details in [[stripe-log]].

## [2026-11-29] ingest | Stripe.js `10.4.0`

Delta ingest records billing-name payloads and the Checkout Sessions Express Checkout availability event type. See [[stripe-log]].

## [2026-11-29] ingest | Stripe.js `10.3.0`

Delta ingest records the beta Payment Element field-state event and its validation payload. See [[stripe-log]].

## [2026-11-29] ingest | Stripe.js `10.2.1`

Delta ingest records the beta Pricing SDK and Canary Islands NIF declaration changes. See [[stripe-log]].

## [2026-11-29] ingest | Stripe.js `10.2.0`

Full additive ingest preserves previous releases and records the Payment Element creation-versus-update boundary. See [[stripe-log]].

## [2026-11-29] ingest | Stripe S07 documentation

Promoted 52 reviewed Stripe documentation captures across 50 source summaries. See [[stripe-log]] for the catalog changes.

## [2026-11-29] ingest | PayPal Messaging unreleased `8ebcac2`

Recorded message-refresh context, UK layout rules and the modal logo markup. Stable `1.101.0` and earlier history are unchanged. Details in [[paypal-log]].

## [2026-11-29] ingest | Stripe React Native `0.85.1`

Added the iOS 15 baseline, native dependency pins, callback and Messaging fixes, and the internal Android Express Checkout boundary. Earlier history is unchanged. Details in [[stripe-log]].

## [2026-11-29] ingest | Stripe React Native `0.85.0`

Recorded additional Onramp KYC and terms, the iOS Messaging fix, and the internal Checkout Elements boundary. Included both Android supplements and preserved earlier history. Details in [[stripe-log]].

## [2026-11-25] ingest | Stripe Android `23.26.0`

Recorded public-preview PaymentSheet API configuration and beta copying, private-preview Klarna declarations, and the bank visibility and warm-up lifecycle announcements. Details in [[stripe-log]].

## [2026-11-25] ingest | Stripe Android `23.25.2`

Recorded the PaymentSheet warm-up fix announcement, Onramp presenter setup, and scoped Identity build changes. Details in [[stripe-log]].

## [2026-11-24] ingest | Stripe S06 approved documentation updates

Updated 62 existing summaries. Attached 38 November captures as dated factual evidence and linked 24 as references. Audited 21 existing concepts and updated 20. The recorded source count is 666. The campaign verified 124 query answers and three coordinator audits. Details in [[stripe-log]].

## [2026-11-24] ingest | Stripe iOS `26.16.1`

Delta ingest: card-entry title announcement plus retained Checkout Apple Pay/shipping, customer routing and SwiftPM changes. Preserved the earlier baseline and recorded the Identity heading correction. Details in [[stripe-log]].

## [2026-11-24] ingest | Stripe iOS `26.16.0`

Full additive ingest: Checkout polling and Session state, native Link preview and SwiftPM Identity changes. Preserved `26.15.1` and earlier history. Details in [[stripe-log]].

## [2026-11-23] ingest | Stripe AI `default-branch@1bb4869`

Added the full November baseline for hosted MCP, active skills/plugins and checkout benchmarks. Recorded the five package deprecations and preserved the August baseline. Details in [[stripe-log]].

## [2026-11-22] ingest | Stripe S05 approved documentation updates

Updated 93 existing summaries from 99 reviewed documentation captures. Attached 70 full captures as dated evidence, routed one broad Link capture separately, and linked 28 variant selectors. Audited 35 concept pages and updated 34. The recorded source count is 666. The campaign records 198 verified answers and three coordinator audits. Details in [[stripe-log]].

## [2026-11-22] ingest | Stripe S04 approved documentation updates

Updated 97 existing summaries from 100 reviewed documentation captures. Attached 63 full captures as dated evidence and linked 37 variant selectors. Audited 40 concept pages and updated 39. Kept the recorded source count at 666. The campaign records independently reviewed candidates, 200 query answers and three coordinator audits. Details in [[stripe-log]].

## [2026-11-19] ingest | PayPal SDK Release `5.0.588`

Checkout Components advances from `5.0.439` to exactly `5.0.440`; the other 11 direct pins are unchanged. The independently ingested component tag reverts the temporary buyer-IP masking signal and retains the protected Hosted Buttons fix. Serial focused delta; older assembly history preserved. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No deployment test or publication.


## [2026-11-19] ingest | PayPal SDK Release `5.0.587`

Checkout Components advances from `5.0.438` to `5.0.439`; the other 11 direct pins are unchanged. The independently ingested component tag contains the protected Hosted Buttons helper fix and the temporary buyer-IP masking signal. Serial focused delta; older assembly history preserved. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No deployment test or publication.


## [2026-11-19] ingest | PayPal SDK Release `5.0.586`

Version-only retained change; all 12 direct dependency pins are unchanged, including Checkout Components `5.0.438`. Serial focused delta; older assembly history preserved. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No deployment test or publication.

## [2026-11-19] ingest | Checkout Components `5.0.440`

Reverts the 5.0.439 masking signal and interaction relay while retaining the protected Hosted Buttons export. Delta ingest with focused reading; prior history retained. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. No build, runtime test or publication.


## [2026-11-19] ingest | Checkout Components `5.0.439`

Tagged release carries the protected Hosted Buttons helper and pre-interaction masking metadata across checkout components. Full additive ingest with focused reading; prior history retained. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. No build, runtime test or publication.

## [2026-11-15] ingest | Stripe S03 approved documentation updates

Updated 98 existing source summaries from 97 approved raw contributions, with 45 existing concept audits and bounded reciprocal corrections. The 54 full November captures and 43 navigation-only variant indexes retain distinct authority; historical raw references and unresolved dated conflicts remain. All source candidates received independent review, all 194 fixed query answers passed separate audits, and the three predetermined coordinator full audits passed. Stripe catalogs were reconciled, including 20 missing selected company routes; no source pages were created and the recorded source count remains 666. Details are in `tracking/ingest/stripe/stripe-campaign-03/updates/`. No new collection, SDK/payment execution, commit or push.

## [2026-11-15] ingest | PayPal iOS `3.2.0`

Approved full additive ingest with focused reading and ten-file exact-SHA supplement: native Venmo client, return-dependent callback/async lifecycle, server finalization, unused request options and shared analytics/concurrency changes. All older history/warnings preserved and source_count unchanged. Details [[paypal-log]], [[source-github-paypal-ios]] and [[changelog-github-paypal-ios]]. No SDK/device/browser/payment execution, commit or push.

## [2026-11-15] ingest | PayPal Android `3.2.0`

Approved full additive ingest with focused reading and ten-file supplement: new separate Venmo client, browser-mediated launch, return/capture safeguards and documentation mismatch, plus PayPal URL telemetry. All older version history/warnings retained; source_count unchanged. Details [[paypal-log]], [[source-github-paypal-android]] and [[changelog-github-paypal-android]]. No SDK/device/browser/payment execution, commit or push.

## [2026-11-09] ingest | Checkout Components unreleased `f2c422a`

Approved focused-reading delta: Hosted Buttons gains the existing PayPal-domain-protected `allowIframe` export, not a new merchant iframe API. All earlier release/ref history and Vite evidence preserved; selection omission is not an upstream deletion. Accepted release remains `5.0.438`, source_count unchanged. Details [[paypal-log]], [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. No upstream/browser/payment execution, commit or push.

## [2026-11-08] ingest | Adyen Web `6.48.1`

Approved focused delta after completed 6.48.0, including constants supplement: hosted secured fields 6.4.1 / PayPal JS 11.2.1 pins; IRIS/UPI/beta-host announcements qualified. All older history/warnings preserved; source_count unchanged. Details [[adyen-log]], [[source-github-adyen-web]] and [[changelog-github-adyen-web]]. No SDK/browser/compliance/payment execution, commit or push.

## [2026-11-08] ingest | Adyen Web `6.48.0`

Approved focused delta with five-file supplement: optional Session continuation, detached-3DS2 callbacks, bounded Apple Pay errors and secured-field diagnostics. All prior history/warnings preserved; source_count unchanged. Details [[adyen-log]], [[source-github-adyen-web]] and [[changelog-github-adyen-web]]. No SDK/browser/payment execution, commit or push; complete this cycle before 6.48.1.

## [2026-11-07] ingest | Adyen React Native `2.14.0`

Approved focused-reading full additive ingest preserves all earlier history: Android support/toolchain migration, AGP9/Expo classpath fixes, iOS embedded CardView appearance and native Android 5.22.0 / iOS 5.27.0 pins. Metadata/support contradictions qualified; source_count unchanged. Details [[adyen-log]], [[source-github-adyen-react-native]] and [[changelog-github-adyen-react-native]]. No SDK/device/payment execution, commit or push.

## [2026-11-07] ingest | Adyen iOS `5.27.0`

Approved focused-reading full additive ingest after the notes delta: VoiceOver controls/format, guarded submission, scanner constraints and corrected CocoaPods notice. All older source/notes history preserved; source_count unchanged. Details [[adyen-log]], [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]]. No runtime execution, commit or push.

## [2026-11-07] ingest | Adyen iOS `5.26.0` notes revision

Approved notes-only delta preserves all SDK/history evidence while recording removal of the CocoaPods cutoff notice from revised `5.26.0` notes. Source_count unchanged; details [[adyen-log]], [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]]. No runtime execution, commit or push.

## [2026-11-07] ingest | Adyen Android `5.22.0`

Approved focused-reading full additive ingest after `5.21.0`, preserving all history: attributed eMudhra security release claim, OkHttp `4.12.1`, shared image loading and bitmap-ownership change. No independent blocklist/device-rejection proof; source_count unchanged by this ingest. Details [[adyen-log]], [[source-github-adyen-android]] and [[changelog-github-adyen-android]]. No upstream execution, commit or push.

## [2026-11-07] ingest | Adyen Android `5.21.0`

Approved focused-reading full additive ingest preserves all `5.20.0` history: card storage-switch restoration, native-redirect failure callbacks and broad dependency/build migration. Exact-SHA supplement distinguishes Android Java 11 from tooling 17. Source_count unchanged by this ingest; details [[adyen-log]], [[source-github-adyen-android]] and [[changelog-github-adyen-android]]. No upstream execution, commit or push.

## [2026-11-07] ingest | Adyen API Explorer C69

- All 47 remaining complete-body local API Explorer sources independently approved; 10 concepts touched (0 new). Source_count 3206 = 2547 General Docs + 643 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 94 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-69/`; details [[adyen-log]]. No commit/push.

## [2026-11-07] ingest | Card detector `10.3.1`

Approved serial delta after the notes revision: two added Elo prefix ranges, unchanged API/algorithm and explicit recognition-versus-acceptance boundary. Original history and source_count preserved; details [[braintree-log]], [[source-github-credit-card-type]] and [[changelog-github-credit-card-type]]. No upstream suite/build/payment execution, commit or push.

## [2026-11-07] ingest | Card detector 10.3.0 notes revision

Approved same-SHA notes-only delta confirms already-retained Troy support; original empty note and all history preserved. Dates and evidence remain distinct; details [[braintree-log]], [[source-github-credit-card-type]] and [[changelog-github-credit-card-type]]. No build/tests/payment execution, commit or push.

## [2026-11-07] ingest | Adyen API Explorer C68

- All 50 remaining complete-body local API Explorer sources independently approved; 5 concepts touched (0 new). Source_count 3159 = 2547 General Docs + 596 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 100 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-68/`; details [[adyen-log]]. No commit/push.

## [2026-11-06] ingest | Adyen API Explorer C67

- All 50 remaining complete-body local API Explorer sources independently approved; 6 concepts touched (0 new). Source_count 3109 = 2547 General Docs + 546 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 100 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-67/`; details [[adyen-log]]. No commit/push.

## [2026-11-06] ingest | Braintree Web `3.148.0`

Approved focused-reading delta preserves all earlier history: v6 frame cleanup, conditional shopper-session metadata forwarding, the Instant Verification fingerprint-shim fix and dependency pin. Concepts, cumulative source/changelog and Braintree catalog updated; source_count unchanged. Details: [[braintree-log]], [[source-github-braintree-web]], [[changelog-github-braintree-web]]. No upstream suite/browser/payment execution, commit or push.

## [2026-11-03] ingest | Direct PayPal v6 samples `c4333b4`

Approved focused-reading full additive ingest: Fastlane 3DS and 24 new local-method HTML examples, with method-specific session inputs, demo carts and explicit sample/payment-state limits. Earlier saved-payment, ACH, React and server history preserved; source_count unchanged. Details: [[paypal-log]], [[source-github-v6-web-sdk-sample-integration]], [[changelog-github-v6-web-sdk-sample-integration]]. No upstream SDK/browser/payment execution, commit or push.

## [2026-11-03] ingest | Adyen API Explorer C66

- All 50 remaining complete-body local API Explorer sources independently approved; 5 concepts touched (0 new). Source_count 3059 = 2547 General Docs + 496 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 100 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-66/`; details [[adyen-log]]. No commit/push.

## [2026-11-03] ingest | PayPal Messaging unreleased `b0a201e`

Approved focused-reading delta `github-35bb69190c7798090909` preserves all released `1.101.0` and earlier history. Adds server-provided prequalification `payer_id`, empty-schedule presentment guard/FR content changes and US Credit date/terms-link copy. This untagged checkpoint is not a new package release or hosted-rollout claim. Concept, cumulative source/ref ledger and PayPal company/catalog updated; source_count stays 177. Full details: [[paypal-log]], [[source-github-paypal-messaging-components]], [[changelog-github-paypal-messaging-components]]. No commit or push.

## [2026-11-03] ingest | Adyen API Explorer C65

- All 50 remaining complete-body local API Explorer sources independently approved; 4 concepts touched (0 new). Source_count 3009 = 2547 General Docs + 446 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 100 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-65/`; details [[adyen-log]]. No commit/push.

## [2026-11-03] ingest | PayPal SDK release `5.0.585`

- Approved serial delta after completed `5.0.584`: package version only, all twelve direct pins and ten other retained files unchanged. Messaging stays `1.101.0`, Checkout `5.0.438`; excluded artifacts/deployment and unreleased Checkout inclusion remain unverified. Prior history preserved; details [[paypal-log]], [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No upstream execution, commit or push.

## [2026-11-03] ingest | PayPal SDK release `5.0.584`

- Approved serial delta: Messaging component pin `1.99.1` -> `1.101.0`, other eleven direct pins unchanged; Checkout remains `5.0.438`, not evidence of unreleased `dcd6abf` inclusion. Earlier history preserved; Checkout concept, company/catalog/logs updated, source_count unchanged. Details [[paypal-log]], [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No upstream execution, commit or push.

## [2026-11-03] ingest | Checkout Components unreleased `dcd6abf`

- Approved full additive ingest with focused reading: pre-interaction masking metadata and flush-before-interaction relay across component instances; not proof of server masking, deployed behavior, compliance or new merchant APIs. Exact SHA checkpoint remains separate from accepted release `5.0.438`. Earlier history/raw preserved; concept first, company/catalog/logs updated, source_count unchanged. Details [[paypal-log]], [[source-github-paypal-checkout-components]], [[changelog-github-paypal-checkout-components]]. No upstream build/browser/payment execution, commit or push.

## [2026-11-02] ingest | Adyen API Explorer C64

- All 50 remaining complete-body local API Explorer sources independently approved; 4 concepts touched (0 new). Source_count 2959 = 2547 General Docs + 396 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 100 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-64/`; details [[adyen-log]]. No commit/push.

## [2026-11-02] ingest | Adyen API Explorer C63

- All 10 remaining complete-body local API Explorer sources independently approved; 6 concepts touched (0 new). Source_count 2909 = 2547 General Docs + 346 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 20 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-63/`; details [[adyen-log]]. No commit/push.

## [2026-11-02] ingest | PayPal React `10.6.1`

- Approved focused-reading delta: raises core dependency minimum to `^11.3.0` with unchanged React implementation; core `11.3.0` knowledge already ingested. Older source/changelog history and warnings retained; checkout concept first, company/catalog/logs updated, source_count unchanged. Details [[paypal-log]], [[source-github-paypal-js]], [[changelog-github-paypal-js]]. No build, browser, payment execution, commit or push.

## [2026-11-02] ingest | Adyen API Explorer C62

- All 36 remaining complete-body local API Explorer sources independently approved; 7 concepts touched (0 new). Source_count 2899 = 2547 General Docs + 336 API Explorer + 16 GitHub. Remaining 27 title-only stubs excluded; raw unchanged. 72 actual query answers, three full-read exemplars and validation: `tracking/ingest/adyen/adyen-campaign-62/`; details [[adyen-log]]. No commit/push.

## [2026-10-31] ingest | Adyen API Explorer C61

- Fifty independently approved API Explorer sources; first full-review approvals 46/50 and 3 targeted correction reviews. 7 concepts touched (0 new); source_count 2863 = 2547 General Docs + 300 API Explorer + 16 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-61/`; details [[adyen-log]]. No commit/push.

## [2026-10-31] ingest | Adyen API Explorer C60

- Fifty independently approved API Explorer sources; first full-review approvals 40/50 and 10 targeted correction reviews. 14 concepts touched (0 new); source_count 2813 = 2547 General Docs + 250 API Explorer + 16 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-60/`; details [[adyen-log]]. No commit/push.

## [2026-10-31] ingest | Metronome Node `@metronome/sdk@3.11.0`

- Approved full additive ingest with focused reading, preserving all `3.10.0` source/changelog history. Captures breaking contract cursor pagination/response types, quantity balances, pricing units, lifecycle controls and additional Stripe type narrowing; stale Payments index fixed without rewriting history. Six existing concepts updated first; source_count unchanged. Details [[metronome-log]], [[source-github-metronome-node]], [[changelog-github-metronome-node]]. No SDK/provider/payment execution, commit or push.

## [2026-10-31] ingest | Adyen API Explorer C59

- Fifty independently approved API Explorer sources; first full-review approvals 39/50 and 11 targeted correction reviews. 7 concepts touched (0 new); source_count 2763 = 2547 General Docs + 200 API Explorer + 16 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-59/`; details [[adyen-log]]. No commit/push.

## [2026-10-31] ingest | Adyen API Explorer C58

- Fifty independently approved API Explorer sources; first full-review approvals 45/50 and 5 targeted correction reviews. 4 concepts touched (0 new); source_count 2713 = 2547 General Docs + 150 API Explorer + 16 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-58/`; details [[adyen-log]]. No commit/push.

## [2026-10-31] ingest | Metronome AI `default-branch@0519b4b`

- Approved full additive ingest with focused reading, preserving the complete August source/changelog baseline. Nine skills now include group-key and token-billing workflows; timestamp/rate examples corrected and unresolved conflicts retained. Four existing concepts updated first; source_count unchanged. Details [[metronome-log]], [[source-github-ai]], [[changelog-github-ai]]. No credential/provider/payment execution, commit or push.

## [2026-10-31] ingest | Adyen API Explorer C57

- Fifty independently approved API Explorer sources; first full-review approvals 44/50 and 6 targeted correction reviews. 9 concepts touched (0 new); source_count 2663 = 2547 General Docs + 100 API Explorer + 16 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-57/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | AdyenPOS TEST repository `3.22.0`

- Approved full baseline, all 30 assigned paths read completely. Independent TEST-only distribution/source/history; shared sample registration gap and distinct SwiftUI build settings retained. Main-repository and website history preserved. Details [[adyen-log]], [[source-github-adyen-pos-mobile-ios-test]], [[changelog-github-adyen-pos-mobile-ios-test]]. No build/payment execution, commit or push.

## [2026-10-30] ingest | Adyen API Explorer C56

- Fifty independently approved API Explorer sources; first full-review approvals 46/50 and 4 targeted correction reviews. 11 concepts touched (0 new); source_count 2612 = 2547 General Docs + 50 API Explorer + 15 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-56/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | AdyenPOS `3.22.0`

- Approved full baseline with complete 30-path reading: binary distribution plus SwiftUI/UIKit POS samples, incomplete setupToken forwarding, build/provisioning limits and version-specific NYC1 PIN expiry. Existing concept first; prior histories preserved. Details: [[adyen-log]], [[source-github-adyen-pos-mobile-ios]], [[changelog-github-adyen-pos-mobile-ios]]. No SDK/payment execution, commit or push.

## [2026-10-30] ingest | Adyen website C55

- Four independently approved firmware, Sessions, online release and Advanced flow documentation sources; first full-review approvals 2/4 and 2 targeted correction reviews. 3 concepts touched (0 new); source_count 2561 = 2547 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-55/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | Stripe CLI `1.55.3`

- Final serial focused delta records grouped accounts, stale-context reporting and invalid_scope recovery limits; all seven approved releases now documented without replacing history. Details: [[stripe-log]], [[source-github-stripe-cli]], [[changelog-github-stripe-cli]].

## [2026-10-30] ingest | Stripe CLI `1.55.2`

- Serial approved focused delta records release-packaging announcements with excluded implementation qualified; all prior history preserved. Details: [[stripe-log]], [[source-github-stripe-cli]], [[changelog-github-stripe-cli]].

## [2026-10-30] ingest | Stripe CLI `1.55.1`

- Approved serial focused delta: multipart parameter/file/error-handling fixes with explicit buffering, dry-run and generated-code boundaries. Earlier history retained; details [[stripe-log]] and [[source-github-stripe-cli]]. No CLI/upload/API/payment execution, commit or push.

## [2026-10-30] ingest | Stripe CLI `1.55.0`

- Approved serial focused delta: bounded signal cleanup and request-local HTTP-outcome telemetry, including findings beyond the brief release notes. Earlier history preserved; details [[stripe-log]] and [[source-github-stripe-cli]]. No CLI/API/payment execution, commit or push.

## [2026-10-30] ingest | Stripe CLI `1.54.1`

- Approved serial focused delta: daily version-check and opt-out announcement, unchanged retained source and explicit implementation limits. Earlier history retained; details [[stripe-log]] and [[source-github-stripe-cli]]. No CLI/API/payment execution, commit or push.

## [2026-10-30] ingest | Stripe CLI `1.54.0`

- Approved serial focused-reading additive full: path validation, paginated accounts and bounded context/tooling helpers. All earlier history retained; details [[stripe-log]] and [[source-github-stripe-cli]]. No CLI/API/payment execution, commit or push.

## [2026-10-30] ingest | Stripe CLI `1.53.1`

- Approved focused-reading additive full: profile-scoped OAuth sessions and bounded path-escaping findings, with all earlier history preserved. Details [[stripe-log]] and [[source-github-stripe-cli]]. No CLI/API/payment execution, commit or push.

## [2026-10-30] ingest | Adyen website C54

- Three independently approved plugin release notes, native 3DS2 and dispute reason codes documentation sources; first full-review approvals 1/3 and 2 targeted correction reviews. 6 concepts touched (0 new); source_count 2557 = 2543 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-54/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | Adyen website C53

- Three independently approved NFC tags, Issuing KYC and raw acquirer responses documentation sources; first full-review approvals 2/3 and 1 targeted correction reviews. 3 concepts touched (0 new); source_count 2554 = 2540 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-53/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | Adyen website C52

- Three independently approved Pay by Link API, split-management API and Checkout migration documentation sources; first full-review approvals 3/3 and 0 targeted correction reviews. 3 concepts touched (0 new); source_count 2551 = 2537 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-52/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | Braintree iOS `default-branch@9cfa623`

- Approved full ingest with focused reading: unreleased GraphQL header correction, announced BIN/country response formats and unchanged parser/fallback caveat. All released 7.13.0 and earlier history preserved; details [[braintree-log]], [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]]. No SDK/payment execution, commit or push.

## [2026-10-30] ingest | Adyen website C51

- Thirty-four independently approved Pix, gift cards and PayTo chooser documentation sources; first full-review approvals 26/34 and 8 targeted correction reviews. 1 concepts touched (0 new); source_count 2548 = 2534 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-51/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | Adyen website C50

- Fifty independently approved Online banking Poland, Finland Online banking, Online banking Czech Republic and selected PayTo documentation sources; first full-review approvals 45/50 and 5 targeted correction reviews. 1 concepts touched (0 new); source_count 2514 = 2500 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-50/`; details [[adyen-log]]. No commit/push.

## [2026-10-30] ingest | Braintree Node `3.41.0`

- Approved focused-reading delta: reversal with Node-specific options/result handling, external-vault signature additions and validation diagnostics; all earlier history preserved. Details [[braintree-log]] and [[source-github-braintree-node]]. No SDK/payment execution, commit or push.

## [2026-10-29] ingest | Braintree PHP `6.40.0`

- Approved focused-reading delta after completed 6.39.0: dynamic-property compatibility fixes and version-qualified runtime guidance/advisory, without claiming an interpreter security patch. All earlier history preserved; details [[braintree-log]] and [[source-github-braintree-php]]. No PHP/runtime/payment execution, commit or push.

## [2026-10-29] ingest | Braintree PHP `6.39.0`

- Approved focused-reading delta: gateway-selected reversal, exception/result distinctions and external-vault link inputs; all 6.37.0/6.38.0 history preserved. Details [[braintree-log]] and [[source-github-braintree-php]]. No PHP/gateway/payment execution, commit or push.

## [2026-10-29] ingest | Adyen website C49

- Fifty independently approved Online banking Slovakia, Boleto Bancario, Cash App Pay, OXXO and econtext Konbini documentation sources; first full-review approvals 48/50 and 2 targeted correction reviews. 1 concepts touched (0 new); source_count 2464 = 2450 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-49/`; details [[adyen-log]]. No commit/push.

## [2026-10-29] ingest | Braintree Ruby `4.42.0`

- Approved focused-reading delta after completed 4.41.0: reversal, Mastercard external-vault inputs and validation diagnostics with client/server limits. All earlier history preserved; details [[braintree-log]] and [[source-github-braintree-ruby]]. No Ruby/gateway/payment execution, commit or push.

## [2026-10-29] ingest | Braintree Ruby `4.41.0`

- Approved focused-reading additive full: preferred-token generation, broad path-ID checks, ACH/refund/query changes with language-specific and frontend/server boundaries. All4.40.0 history preserved; details [[braintree-log]] and [[source-github-braintree-ruby]]. No Ruby/gateway/payment execution, commit or push.

## [2026-10-29] ingest | Adyen website C48

- Fifty independently approved Paysafecard, Multibanco, MB WAY and Pay by Bank Europe documentation sources; first full-review approvals 47/50 and 3 targeted correction reviews. 1 concepts touched (0 new); source_count 2414 = 2400 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-48/`; details [[adyen-log]]. No commit/push.

## [2026-10-29] ingest | Adyen PHP `30.1.0`

- Approved additive full with focused reading: classic Payments transactionLinkId, bounded region setter and release-note-only broader API updates; unchanged runtime/Checkout/security-table boundaries qualified. All 30.0.2 history preserved. Details [[adyen-log]] and [[source-github-adyen-php-api-library]]. No Composer/PHP/Terminal/payment execution, commit or push.

## [2026-10-29] ingest | Adyen website C47

- Fifty independently approved PayPo, Walley, Titres-Restaurant, ANCV, IRIS and Online banking India documentation sources; first full-review approvals 44/50 and 6 targeted correction reviews. 1 concepts touched (0 new); source_count 2364 = 2350 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-47/`; details [[adyen-log]]. No commit/push.

## [2026-10-29] ingest | Android Drop-in `default-branch@55fc0bd`

- Approved focused-reading delta for Gradle documentation/build/test tooling only; unchanged payment code, stable 6.17.0 baseline and earlier lifecycle history preserved. Maintenance is not evidence of renewed support. Details [[braintree-log]] and [[source-github-braintree-android-drop-in]]. No Android/build/device/payment execution, commit or push.

## [2026-10-29] ingest | Adyen website C46

- Fifty independently approved Cash App Afterpay, Zip, Atome, Riverty and Ratepay documentation sources; first full-review approvals 44/50 and 6 targeted correction reviews. 1 concepts touched (0 new); source_count 2314 = 2300 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-46/`; details [[adyen-log]]. No commit/push.

## [2026-10-29] ingest | Stripe React Native `0.84.0`

- Approved additive full with focused reading and exact-SHA SPM supplement: mandatory SPM/RN floor, removed public Checkout preview exports, internal appearance/Apple Pay options, Android callback and Connect repairs. All earlier history retained; details [[stripe-log]] and [[source-github-stripe-react-native]]. No SDK/device/payment test, commit or push.

## [2026-10-29] ingest | Stripe React Native `0.83.0`

- Approved full additive with focused reading: shipping-address preview/type migration, Connect configuration fix, address deprecation and native pins. All earlier history retained; details [[stripe-log]] and [[source-github-stripe-react-native]]. No SDK/device/payment test, commit or push.

## [2026-10-29] ingest | Adyen website C45

- Fifty independently approved Afterpay, Clearpay, Alma and Oney documentation sources; first full-review approvals 38/50 and 12 targeted correction reviews. 1 concepts touched (0 new); source_count 2264 = 2250 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-45/`; details [[adyen-log]]. No commit/push.

## [2026-10-29] ingest | Adyen website C44

- Fifty independently approved Klarna, Klarna Debit Risk, PayBright and Scalapay documentation sources; first full-review approvals 33/50 and 18 targeted correction reviews. 1 concepts touched (0 new); source_count 2214 = 2200 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-44/`; details [[adyen-log]]. No commit/push.

## [2026-10-29] ingest | Stripe iOS `26.15.1`

- Approved full additive ingest with focused reading and the exact-SHA CocoaPods migration supplement. Records SPM/XCFramework migration after 26.15.0, announced React Native initialization fix and bounded internal Checkout/SPI changes; all earlier history preserved. Details [[stripe-log]] and [[source-github-stripe-ios]]. No SDK/device/payment test, commit or push.

## [2026-10-27] ingest | Adyen website C43

- Fifty independently approved Bancontact, EPS and Affirm documentation sources; first full-review approvals 44/50 and 6 targeted correction reviews. 6 concepts touched (0 new); source_count 2164 = 2150 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-43/`; details [[adyen-log]]. No commit/push.

## [2026-10-27] ingest | Stripe Android `23.25.1`

- Approved serial focused-reading delta after 23.25.0: Link-return error-display fix announcement and WebKit dependency declaration; all older knowledge preserved. Details [[stripe-log]] and [[source-github-stripe-android]]. No build/device/payment test, commit or push.

## [2026-10-27] ingest | Stripe Android `23.25.0`

- Approved focused-reading delta: Touch 'n Go/TrueMoney declarations, Onramp display getter and qualified address/retrospective Link findings; all older history retained. Details [[stripe-log]] and [[source-github-stripe-android]]. No build/device/payment test, commit or push.

## [2026-10-27] ingest | Adyen website C42

- Fifty independently approved ACH Direct Debit, BACS, SEPA Direct Debit, PAD, bank transfer and Revolut Pay documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 7 concepts touched (0 new); source_count 2114 = 2100 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-42/`; details [[adyen-log]]. No commit/push.

## [2026-10-27] ingest | Adyen website C41

- Fifty independently approved Trustly, TWINT, BLIK and Pay by Bank US documentation sources; first full-review approvals 46/50 and 4 targeted correction reviews. 5 concepts touched (0 new); source_count 2064 = 2050 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-41/`; details [[adyen-log]]. No commit/push.

## [2026-10-27] ingest | Braintree iOS Drop-in documentation ref

- Approved focused-reading delta for `default-branch@ae66bc6`: lifecycle/migration notices and date/status contradictions, preserving all `9.14.0` history. Details [[braintree-log]], [[source-github-braintree-ios-drop-in]] and [[changelog-github-braintree-ios-drop-in]]. No SDK/payment execution, commit or push.

## [2026-10-27] ingest | Adyen website C40

- Fifty independently approved iDEAL, GoPay, DuitNow and PromptPay documentation sources; first full-review approvals 44/50 and 6 targeted correction reviews. 4 concepts touched (0 new); source_count 2014 = 2000 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-40/`; details [[adyen-log]]. No commit/push.

## [2026-10-26] ingest | Stripe Terminal Android `6.0.0`

- Serial additive full with approved focused reading: capture/consent/model/listener/build migrations, advisory Tap to Pay update notices, preview refund reconciliation and capture contradiction. All v5 history retained; details [[stripe-log]] and [[source-github-stripe-terminal-android]]. No SDK execution, commit or push.

## [2026-10-26] ingest | Stripe Terminal Android `5.8.2`

- Serial focused-reading delta: UnionPay/Tap to Pay payment-failure fix; original support announcement and all earlier history preserved. Details [[stripe-log]] and [[source-github-stripe-terminal-android]]. No SDK execution, commit or push.

## [2026-10-26] ingest | Stripe Terminal Android `5.8.1`

- Serial focused-reading delta: Hong Kong UnionPay/Tap to Pay announcement; version-only API regeneration, proprietary-runtime limits and earlier history preserved. Details [[stripe-log]] and [[source-github-stripe-terminal-android]]. No SDK execution, commit or push.

## [2026-10-26] ingest | Adyen website C39

- Fifty independently approved MobilePay, Vipps, Swish and Bizum documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 5 concepts touched (0 new); source_count 1964 = 1950 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-39/`; details [[adyen-log]]. No commit/push.

## [2026-10-25] ingest | Adyen website C38

- Fifty independently approved FPX Malaysia, online banking Thailand, Alipay+ and PayMe documentation sources; first full-review approvals 48/50 and 2 targeted correction reviews. 4 concepts touched (0 new); source_count 1914 = 1900 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-38/`; details [[adyen-log]]. No commit/push.

## [2026-10-25] ingest | Stripe Terminal iOS `6.0.0`

- Serial additive full with approved focused reading: SPM/iOS 16, capture/consent/models/delegates and preview boundaries; both divergent branch comparisons reviewed, capture contradiction recorded, all v5 history preserved. Details [[stripe-log]] and [[source-github-stripe-terminal-ios]]. No SDK execution, commit or push.

## [2026-10-25] ingest | Stripe Terminal iOS `5.8.1`

- Serial focused-reading delta: offline Tap to Pay/onBehalfOf maintenance fix, with binary/runtime limits and all prior history preserved. Details [[stripe-log]] and [[source-github-stripe-terminal-ios]]. No upstream execution, commit or push.

## [2026-10-25] ingest | Adyen website C37

- Fifty independently approved Rakuten Pay, PAYCO, South Korea bank transfer/KCP and Napas Card documentation sources; first full-review approvals 48/50 and 2 targeted correction reviews. 2 concepts touched (0 new); source_count 1864 = 1850 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-37/`; details [[adyen-log]]. No commit/push.

## [2026-10-25] ingest | Messaging Components `1.101.0`

- Serial focused-reading delta with exact-SHA component/style supplement: TikTok information sections, authored HTML and style wiring. Earlier history and runtime/security boundaries preserved; details [[paypal-log]] and [[source-github-paypal-messaging-components]]. No upstream execution, commit or push.

## [2026-10-25] ingest | Messaging Components `1.100.0`

- Serial focused-reading delta: inline-handler tracking metadata, UK cashback presentment, French links and US disclosures. Source contradictions and earlier history preserved; details [[paypal-log]] and [[source-github-paypal-messaging-components]]. No upstream execution, commit or push.

## [2026-10-25] ingest | Messaging Components `1.99.1`

- Serial focused-reading delta: AT/DE warning/disclosure content, Tile accessibility markup and Apple-wallet copy. Prior history preserved; details [[paypal-log]] and [[source-github-paypal-messaging-components]]. No upstream execution, commit or push.

## [2026-10-25] ingest | Adyen website C36

- Fifty independently approved GrabPay, Touch n Go, Boost and PayNow documentation sources; first full-review approvals 47/50 and 3 targeted correction reviews. 1 concepts touched (0 new); source_count 1814 = 1800 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-36/`; details [[adyen-log]]. No commit/push.

## [2026-10-25] ingest | Adyen website C35

- Fifty independently approved DANA, MoMo, GCash and DOKU documentation sources; first full-review approvals 49/50 and 1 targeted correction reviews. 3 concepts touched (0 new); source_count 1764 = 1750 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-35/`; details [[adyen-log]]. No commit/push.

## [2026-10-25] ingest | SDK release assembly `5.0.583`

- Approved additive delta: four direct pins advance (Checkout, Common, Messaging and SDK Client); only retained `package.json` changes. Earlier history and source count preserved. Details [[paypal-log]], [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]]. No component-behavior/hosted-rollout inference, upstream execution, commit or push.


## [2026-10-24] ingest | Adyen website C34

- Fifty independently approved WeChat Pay, UPI including AutoPay and KakaoPay documentation sources; first full-review approvals 45/50 and 5 targeted correction reviews. 3 concepts touched (0 new); source_count 1714 = 1700 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-34/`; details [[adyen-log]]. No commit/push.

## [2026-10-24] ingest | Adyen website C33

- Fifty independently approved Alipay, AlipayHK, PayPay and NaverPay documentation sources; first full-review approvals 49/50 and 1 targeted correction reviews. 2 concepts touched (0 new); source_count 1664 = 1650 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-33/`; details [[adyen-log]]. No commit/push.

## [2026-10-24] ingest | Adyen website C32

- Fifty independently approved Apple Pay, Google Pay, PayPal, Samsung Pay, India-wallet and express-checkout documentation sources; first full-review approvals 44/50 and 6 targeted correction reviews. 5 concepts touched (0 new); source_count 1614 = 1600 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-32/`; details [[adyen-log]]. No commit/push.

## [2026-10-24] ingest | Checkout Components `5.0.438`

- Approved additive delta: experiment-gated iframe tools permission and Webpack development range, with changelog omission and generated-bundle limits explicit. Earlier history/source count preserved. Details [[paypal-log]], [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. No build/browser/payment execution, commit or push.

## [2026-10-24] ingest | PayPal JS core `11.3.0`

- Approved additive delta: v6 client-token replacement declaration, 60-second loader timeout and non-v6 namespace exclusion. React remains `10.6.0`; earlier history and source count preserved. Details [[paypal-log]], [[source-github-paypal-js]] and [[changelog-github-paypal-js]]. No hosted/payment execution, commit or push.


## [2026-10-24] ingest | Adyen website C31

- Fifty independently approved VX820 non-Duet, payment-method catalog/setup, cards and Apple Pay foundation documentation sources; first full-review approvals 42/50 and 8 targeted correction reviews. 5 concepts touched (0 new); source_count 1564 = 1550 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-31/`; details [[adyen-log]]. No commit/push.

## [2026-10-24] ingest | Adyen website C30

- Fifty independently approved historical VX675/VX680/VX690/VX820 Duet manuals and plugin/release directory documentation sources; first full-review approvals 45/50 and 5 targeted correction reviews. 3 concepts touched (0 new); source_count 1514 = 1500 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-30/`; details [[adyen-log]]. No commit/push.

## [2026-10-23] ingest | Braintree GraphQL `default-branch@9f76e60`

- Approved focused-reading additive full ingest: PayPal shipping/search migrations, nullable subscription response, 3DS additions, refund-surcharge attribution and OAuth documentation. All `3a89f42` history preserved; source count unchanged. Details [[braintree-log]], [[source-github-graphql-api]] and [[changelog-github-graphql-api]]. No API/payment execution, commit or push.

## [2026-10-23] ingest | Adyen website C29

- Fifty independently approved general/setup and historical deprecated-terminal documentation sources; first full-review approvals 47/50 and 4 targeted correction reviews. 8 concepts touched (0 new); source_count 1464 = 1450 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-29/`; details [[adyen-log]]. No commit/push.

## [2026-10-21] ingest | Adyen website C28

- Fifty independently approved Payout Service third-party disbursement/funding/reporting, Standard integration and legacy Classic 3DS1 references documentation sources; first full-review approvals 45/50 and 5 targeted correction reviews. 8 concepts touched (0 new); source_count 1414 = 1400 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-28/`; details [[adyen-log]]. No commit/push.

## [2026-10-21] ingest | Adyen React Native `2.13.0`

- Approved additive delta with focused reading; Google Pay merchant info, Apple Pay type export, iOS embedded layout fixes, native SDK pins and demo-client limitations recorded. All `2.12.0` history preserved; source count unchanged. Details [[adyen-log]], [[source-github-adyen-react-native]] and [[changelog-github-adyen-react-native]]. No SDK/device/payment execution, commit or push.

## [2026-10-21] ingest | Adyen website C27

- Fifty independently approved Marketplace compliance/risk/tax/onboarding and Payout Service foundation/funds references documentation sources; first full-review approvals 41/50 and 9 targeted correction reviews. 8 concepts touched (0 new); source_count 1364 = 1350 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-27/`; details [[adyen-log]]. No commit/push.

## [2026-10-21] ingest | Stripe React Native `0.82.0`

- Approved additive full ingest with focused reading: private-preview currency selector, incompatible view/options, native mutation gaps closed and Onramp contact/hint mapping. Android lifecycle/font/build fixes and retrospective 0.81.0 note attribution remain qualified; older history/source count preserved. Details [[stripe-log]], [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]]. No SDK/device/payment execution, commit or push.

## [2026-10-21] ingest | Adyen website C26

- Fifty independently approved Marketplace balance/top-up/reporting/reconciliation/component and financial-product overview references documentation sources; first full-review approvals 46/50 and 4 targeted correction reviews. 6 concepts touched (0 new); source_count 1314 = 1300 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-26/`; details [[adyen-log]]. No commit/push.

## [2026-10-21] ingest | Adyen website C25

- Fifty independently approved Marketplace payment/split/fee/FX/settlement/payout/cash-out/internal-transfer references documentation sources; first full-review approvals 42/50 and 8 targeted correction reviews. 5 concepts touched (0 new); source_count 1264 = 1250 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-25/`; details [[adyen-log]]. No commit/push.

## [2026-10-21] ingest | Stripe iOS `26.15.0`

- Approved full additive ingest after 26.14.0, with focused reading and eight exact-SHA supplements. Recorded alpha KYC rename, funding-label forwarding, Identity test-mode image substitution, presentation and scoped Radar changes; older history/source count retained. Details [[stripe-log]], [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]]. No SDK/payment execution, commit or push.

## [2026-10-21] ingest | Stripe iOS `26.14.0`

- Approved full additive ingest with focused reading and five exact-SHA supplements: nine method bindings, presentation/label changes and alpha Apple Pay KYC-region recollection. Prior history/source count retained; excluded implementation and runtime limits explicit. Details [[stripe-log]], [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]]. No SDK/payment execution, commit or push.

## [2026-10-20] ingest | Adyen website C24

- Fifty independently approved Classic reports/reconciliation/release/partner/POS and Marketplace foundation/onboarding/verification references documentation sources; first full-review approvals 47/50 and 3 targeted correction reviews. 2 concepts touched (0 new); source_count 1214 = 1200 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-24/`; details [[adyen-log]]. No commit/push.

## [2026-10-20] ingest | Stripe Android `23.24.0`

- Approved additive full override with focused reading: preview annotation migration, four method declarations/support announcements and restricted KYC delegation. UI/test-mode announcements, excluded implementation and retrospective Identity notes remain qualified; all older history and source count preserved. Details [[stripe-log]], [[source-github-stripe-android]] and [[changelog-github-stripe-android]]. No SDK/device/payment execution, commit or push.

## [2026-10-20] ingest | Adyen website C23

- Fifty independently approved Issuing card-data/PIN and Classic Platforms foundations, verification, payments/funds/payouts and risk references documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 2 concepts touched (1 new); source_count 1164 = 1150 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-23/`; details [[adyen-log]]. No commit/push.

## [2026-10-20] ingest | Adyen website C22

- Fifty independently approved Issuing funding/balance/report/dispute/token/component/OOB references documentation sources; first full-review approvals 40/50 and 11 targeted correction reviews. 3 concepts touched (0 new); source_count 1114 = 1100 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-22/`; details [[adyen-log]]. No commit/push.

## [2026-10-20] ingest | Android Drop-in `default-branch@72c0586`

- Approved focused-reading delta from the preserved 6.17.0 baseline: lifecycle/certificate notices and development metadata, not a new stable release or payment implementation. Documented historical redaction and stale-status caveats; source count unchanged. Details [[braintree-log]], [[source-github-braintree-android-drop-in]] and [[changelog-github-braintree-android-drop-in]]. No SDK/payment execution, commit or push.

## [2026-10-19] ingest | Braintree Web `3.147.0`

- Approved focused-reading additive full ingest: v6 app-switch return helpers, shared locale handling and BIN-length hardening, with cached-failure and locale-comment caveats. Earlier history and source counts preserved. Details [[braintree-log]], [[source-github-braintree-web]] and [[changelog-github-braintree-web]]. No SDK/payment execution, commit or push.

## [2026-10-19] ingest | Adyen Web `6.47.0`

- Approved focused-reading additive full ingest: construction diagnostics, plan-only installments, Drop-in/3DS2 resilience and dependency updates; out-of-capsule gift-card/locale announcements explicitly qualified. Earlier history, warning and source count retained. Details [[adyen-log]], [[source-github-adyen-web]], [[changelog-github-adyen-web]]. No SDK execution, commit or push.

## [2026-10-19] ingest | Adyen website C21

- Fifty independently approved Issuing account/onboarding/KYC/card/payment/authorization/3DS foundations documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 1 concepts touched (0 new); source_count 1064 = 1050 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-21/`; details [[adyen-log]]. No commit/push.

## [2026-10-18] ingest | Adyen website C20

- Fifty independently approved Business Accounts funds/SCA/open-banking/transactions/compliance and Issuing foundations documentation sources; first full-review approvals 42/50 and 9 targeted correction reviews. 3 concepts touched (1 new); source_count 1014 = 1000 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-20/`; details [[adyen-log]]. No commit/push.

## [2026-10-18] ingest | Stripe PHP `22.0.0`

- Approved focused-reading full Endive/PHP7.4 baseline: callback context/singletons, scoped request/Billing changes and preserved subscription-status conflict. All v21 history/counts retained; fifth serial update after 21.2.1/21.3.0/21.3.1/21.3.2. Details [[stripe-log]] and [[source-github-stripe-php]]. No SDK execution, commit or push.

## [2026-10-18] ingest | Stripe PHP `21.3.2`

- Approved focused-reading delta: empty webhook secret guard with exact PHP/prefix/tolerance limits. Preserved history/counts. Details [[stripe-log]] and [[source-github-stripe-php]]. No SDK execution, commit or push.

## [2026-10-18] ingest | Stripe PHP `21.3.1`

- Approved focused-reading delta: request paths, header injection guards and thin-event ID encoding. Preserved history/counts. Details [[stripe-log]] and [[source-github-stripe-php]]. No SDK execution, commit or push.

## [2026-10-18] ingest | Stripe PHP `21.3.0`

- Approved focused-reading full: typed thin handlers, V2 coercion and checkout/Billing contracts. Prior history/counts retained. Details [[stripe-log]] and [[source-github-stripe-php]]. No SDK execution, commit or push.

## [2026-10-18] ingest | Stripe PHP `21.2.1`

- Approved focused-reading delta: load-time hint removal, CLI/test/environment guards and one-attempt boundary. Preserved history/counts. Details [[stripe-log]] and [[source-github-stripe-php]]. No SDK execution, commit or push.

## [2026-10-18] ingest | Adyen website C19

- Fifty independently approved Capital detailed grants/offers/components/compliance and Business Accounts foundations documentation sources; first full-review approvals 48/50 and 2 targeted correction reviews. 2 concepts touched (1 new); source_count 964 = 950 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-19/`; details [[adyen-log]]. No commit/push.

## [2026-10-18] ingest | Stripe Node `23.0.0`

- Approved full Endive baseline plus exact-SHA handler supplement; explicit focused reading, Node20/API migration, context fix, webhook tolerance nuance and checkout/Billing contracts. Concepts first; v22 history and source count retained. Details [[stripe-log]], [[source-github-stripe-node]], [[changelog-github-stripe-node]]. No SDK execution, commit or push.

## [2026-10-18] ingest | Adyen website C18

- Fifty independently approved Platforms reconciliation/components/tax/compliance and Capital foundations documentation sources; first full-review approvals 40/50 and 11 targeted correction reviews. 6 concepts touched (2 new); source_count 914 = 900 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-18/`; details [[adyen-log]]. No commit/push.

## [2026-10-18] ingest | Adyen website C17

- Fifty independently approved Platforms payouts/transfers/top-ups/settlement/reporting documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 4 concepts touched (1 new); source_count 864 = 850 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-17/`; details [[adyen-log]]. No commit/push.

## [2026-10-18] ingest | Stripe.js `10.1.0`

- Serial delta after the 10.0.0 full baseline: shared loader cache fix, accordion trigger colors and WeChat mobile_web typing, with stale README snippet/availability limits. Changed source fully read; generated evidence mechanically verified under approval. Historical knowledge and counts retained. Details [[stripe-log]], [[source-github-stripe-js]], [[changelog-github-stripe-js]]. No commit/push.

## [2026-10-18] ingest | Stripe.js `10.0.0`

- Full Endive baseline: button/Elements type removals, retained PaymentRequest, loader retry with shared-cache limitation, Pay by Bank/BLIK setup types and stale README warning. All 79 retained files read; generated evidence mechanically verified under approval. V8/v9 and counts retained. Details [[stripe-log]], [[source-github-stripe-js]], [[changelog-github-stripe-js]]. No commit/push.

## [2026-10-18] ingest | Adyen website C16

- Fifty independently approved Platforms payments/splits/fees/FX/Giving/multi-pay-in documentation sources; first full-review approvals 41/50 and 9 targeted correction reviews. 7 concepts touched (2 new); source_count 814 = 800 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-16/`; details [[adyen-log]]. No commit/push.

## [2026-10-16] ingest | React Stripe.js `7.0.0`

- Full additive major baseline: Payment Request Button React wrapper removal, Stripe JS v10 peer requirement, React 19 lifecycle guard and retained deprecated hook despite its stale removal comment. All 57 retained source files and assigned prior files read; generated evidence mechanically verified under approval. V6 history and source count preserved. Details [[stripe-log]], [[source-github-react-stripe-js]], [[changelog-github-react-stripe-js]]. No commit/push.


## [2026-10-16] ingest | PayPal iOS `3.1.1`

- Delta after full `3.0.0` and full `3.1.0`: BN session forwarding/demo settings and later unsupported-3.0.0 notice. Nine changed files read; original release histories preserved. Details [[paypal-log]], [[source-github-paypal-ios]], [[changelog-github-paypal-ios]]. No commit/push.

## [2026-10-16] ingest | PayPal iOS `3.1.0`

- Full compatibility baseline: iOS 16+, external risk dependency, corrected session action and revised installed-app routing. All 162 source files read; old history retained. Details [[paypal-log]], [[source-github-paypal-ios]], [[changelog-github-paypal-ios]]. No commit/push.

## [2026-10-16] ingest | PayPal iOS `3.0.0`

- Full additive baseline: session-first PayPalClient, app-switch/return routing, migration and implementation cautions. All 162 retained files read; generated files mechanically verified under approval. V1/v2 preserved. Details [[paypal-log]], [[source-github-paypal-ios]], [[changelog-github-paypal-ios]]. No commit/push.

## [2026-10-16] ingest | Adyen website C15

- Fifty independently approved Platforms foundation/onboarding/verification/account-management documentation sources; first full-review approvals 45/50 and 5 targeted correction reviews. 2 concepts touched (1 new); source_count 764 = 750 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-15/`; details [[adyen-log]]. No commit/push.

## [2026-10-16] ingest | Adyen website C14

- Fifty independently approved connector/partner/industry/reporting documentation sources; first full-review approvals 40/50 and 10 targeted correction reviews. 19 concepts touched (11 new); source_count 714 = 700 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-14/`; details [[adyen-log]]. No commit/push.

## [2026-10-16] ingest | PayPal Android `3.1.0`

- Serial delta after completed `3.0.0`: public TokenType fix, initialized card-vault demo client, BN-code session forwarding, demo user-action cleanup and Magnes import relocation. Versioned history/evidence limits preserved. Details: [[paypal-log]], [[source-github-paypal-android]], [[changelog-github-paypal-android]]. No commit/push.

## [2026-10-16] ingest | PayPal Android `3.0.0`

- Approved additive full baseline: session-first PayPalClient, app-switch/return routing, migration and source cautions; all 278 retained files read, generated files checked under the approved exception. V1/v2 history and source count preserved. Details: [[paypal-log]], [[source-github-paypal-android]], [[changelog-github-paypal-android]]. No commit/push.

## [2026-10-16] ingest | Adyen website C13

- Fifty independently approved commerce/ERP/hospitality plugin documentation sources; first full-review approvals 41/50 and 9 targeted correction reviews. 7 concepts touched (6 new); source_count 664 = 650 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-13/`; details [[adyen-log]]. No commit/push.

## [2026-10-16] ingest | Adyen website C12

- Fifty independently approved account balance/payment-management and reporting/reconciliation documentation sources; first full-review approvals 45/50 and 5 targeted correction reviews. 6 concepts touched (3 new); source_count 614 = 600 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-12/`; details [[adyen-log]]. No commit/push.

## [2026-10-15] ingest | Messaging Components `1.99.0`

Approved focused serial delta from `1.98.0`: prequalification amount forwarding, calculator/heading semantics and legacy disclaimer deduplication. Preserved earlier knowledge and added dated resolution notes for the SDK assembly's former Messaging-reading gap; hosted behavior remains unproven. Details: [[paypal-log]], [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]]. No commit/push.

## [2026-10-15] ingest | Adyen website C11

- Fifty independently approved batch request/result formats and Customer Area structure/access/settings documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 5 concepts touched (2 new); source_count 564 = 550 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-11/`; details [[adyen-log]]. No commit/push.

## [2026-10-15] ingest | SDK release assembly `5.0.582`

Serial delta after completed `5.0.581`: pins Checkout `5.0.437` and Messaging `1.99.0`; other ten direct pins and ten other retained files unchanged. Manifest inclusion is not hosted deployment; Messaging behavior remains a separate evidence gap. Additive history preserved; see [[paypal-log]], [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]]. No commit/push.

## [2026-10-15] ingest | SDK release assembly `5.0.581`

Serial delta from `5.0.580`: retained package version only; twelve component pins and ten other retained files unchanged. Full assigned reading, additive history, concept-first updates and preserved earlier knowledge; see [[paypal-log]], [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]]. Excluded artifacts and hosted rollout remain unproven. No commit/push.

## [2026-10-15] ingest | Checkout Components `5.0.437`

- Approved focused-reading delta from `5.0.436`: origin-qualified payment permission in Buttons/Checkout iframes; existing popup/callback behavior preserved. Verified 428 current/prior hashes and sizes; older history/count retained. Details [[paypal-log]] and [[changelog-github-paypal-checkout-components]]. No build/browser/payment testing, commit or push. Next: scoped commit/push approval after validation.

## [2026-10-15] ingest | Adyen website C10

- Fifty independently approved developer authentication, security/privacy/PCI, operations/testing, versioning, migration and batch-processing documentation sources; first full-review approvals 48/50 and 2 targeted correction reviews. 17 concepts touched (5 new); source_count 514 = 500 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-10/`; details [[adyen-log]]. No commit/push.

## [2026-10-15] ingest | Adyen website C09

- Fifty independently approved unified-commerce, Pay by Link, Classic API, authentication, tokenization, modification and PCI-DSS documentation sources; first full-review approvals 46/50 and 4 targeted correction reviews. 10 concepts touched (0 new); source_count 464 = 450 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-09/`; details [[adyen-log]]. No commit/push.

## [2026-10-15] ingest | Adyen iOS `5.26.0`

- Approved focused-reading additive full ingest from `5.25.1`: Apple Pay partial-order propagation, sanitized CVC limits, currency-table conversion, adaptive presentation and distribution discrepancy. All 1,375 prior/current hashes and sizes verified; older knowledge and source count preserved. Details [[adyen-log]] and [[changelog-github-adyen-ios]]. No SDK build/device/payment testing, commit or push. Next: scoped review and commit/push approval after validation.

## [2026-10-14] ingest | Adyen website C08

- Fifty independently approved shopper-interaction, recognition, loyalty, autonomous-store and unified-commerce documentation sources; first full-review approvals 43/50 and 7 targeted correction reviews. 10 concepts touched (6 new); source_count 414 = 400 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-08/`; details [[adyen-log]]. No commit/push.

## [2026-10-14] ingest | Adyen website C07

- Fifty independently approved Mobile POS, alternative-payment, physical-manual and support documentation sources; first full-review approvals 39/50 and 11 targeted correction reviews. 8 concepts touched (3 new); source_count 364 = 350 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-07/`; details [[adyen-log]]. No commit/push.

## [2026-10-14] ingest | React Native `0.81.0`

- Approved focused-reading additive full ingest from 0.80.0: private-preview Checkout presentation/confirmation, CustomerSession request correlation, host lifecycle and event/FutureUsage mappings. Verified 484 hashes/sizes; historical knowledge/count and implementation limits retained. Details [[stripe-log]] and [[changelog-github-stripe-react-native]]. No SDK build/device/payment tests, commit or push. Next: scoped commit/push approval after validation.

## [2026-10-14] ingest | Adyen website C06

- Fifty independently approved terminal administration, Android app, standalone and manual documentation sources; first full-review approvals 42/50 and 8 targeted correction reviews. 6 concepts touched (5 new); source_count 314 = 300 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-06/`; details [[adyen-log]]. No commit/push.

## [2026-10-14] ingest | Stripe Android `23.23.0`

- Approved focused-reading additive full ingest from 23.22.0: security/error announcements, legacy next-action caller changes, Onramp restoration and new method declarations. All 104 hashes/sizes verified; older history/count retained, excluded implementations explicit. Details [[stripe-log]] and [[changelog-github-stripe-android]]. No build/device/security/payment tests, commit or push. Next: scoped commit approval; two-release serial ingest complete after validation.

## [2026-10-14] ingest | Stripe Android `23.22.0`

- Approved focused-reading additive full ingest from 23.21.0; FlowController callback ownership, Onramp wallet/contact and method declarations. All 104 hashes/sizes verified; older history/count retained, announcements/gaps qualified. Details [[stripe-log]] and [[changelog-github-stripe-android]]. No build/device/payment tests, commit or push. Next: approved 23.23.0 serial ingest.

## [2026-10-13] ingest | Adyen website C05

- Fifty independently approved in-person documentation sources; first full-review approvals 47/50 and 3 targeted correction reviews. 8 concepts touched (0 new); source_count 264 = 250 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-05/`; details [[adyen-log]]. No commit/push.

## [2026-10-13] ingest | Adyen website C04

- Fifty independently approved in-person documentation sources; first full-review approvals 48/50 and 2 targeted correction reviews. 7 concepts touched (1 new); source_count 214 = 200 website + 14 GitHub. Raw unchanged. Query/exemplar/validation evidence: `tracking/ingest/adyen/adyen-campaign-04/`; details [[adyen-log]]. No commit/push.

## [2026-10-13] ingest | Adyen website C03

- Fifty independently approved sources; four targeted review corrections and one bounded Cartes Bancaires attribution reconciliation. Nine existing concepts updated; source_count 164 = 150 website + 14 GitHub. Raw unchanged. Query, exemplar and validation evidence: `tracking/ingest/adyen/adyen-campaign-03/`; details [[adyen-log]]. No commit/push.

## [2026-10-13] ingest | Stripe iOS `26.13.0`

- Approved focused serial delta from 26.12.1: wallet processing distinctions, FlowController plumbing, alpha pre-auth Apple Pay and additional-KYC caller. Verified 558 file hashes/sizes; older source history/counts and retrospective attribution preserved. Announcements and excluded internals remain qualified. Details [[stripe-log]] and [[changelog-github-stripe-ios]]. No SDK/device/payment testing, commit or push. Next: scoped commit/push approval.

## [2026-10-13] ingest | Adyen website C02

- Fifty approved General Docs retrieval sources; 47 first-pass approvals and three targeted second attempts. Added 9 provider concepts, reconciled Giving and Account Updater scope, and closed catalog/count updates at 114 = 100 website + 14 GitHub. Raw unchanged. Fixed query and exemplar evidence plus validation: `tracking/ingest/adyen/adyen-campaign-02/`; details [[adyen-log]]. No commit/push.

## [2026-10-12] maintenance | GitHub monorepo index ordering

- Corrected same-date shared-package/core-only ordering and added a reproducing regression; generated PayPal JS last accepted ref now shows core `11.2.2`. No raw or ingest-policy change. Details [[paypal-log]].

## [2026-10-12] ingest | PayPal JS core `11.2.2`

- Approved focused serial delta after core `11.2.1`/React `10.6.0`: namespace-exists-at-timeout resolves a missing-load-event case; 324 file hashes/sizes verified. Historical sections/counts and warnings preserved. Details [[paypal-log]] and [[changelog-github-paypal-js]]. No runtime/build, commit or push. Next: scoped commit/push approval.

## [2026-10-12] ingest | PayPal JS core `11.2.1` and React `10.6.0`

- Approved focused serial delta: 30-second v6 timeout handling and Venmo purchase/save-only React paths; 328 file hashes/sizes verified. Existing concepts/source/changelog/company/catalog updated; prior knowledge, counts and product-eligibility warnings preserved. Details [[paypal-log]] and [[changelog-github-paypal-js]]. No runtime/build, commit or push. Next: core `11.2.2`.

## [2026-10-11] ingest | Adyen website C01

- Fifty approved General Docs retrieval sources; initial review40/50, ten targeted retries, no repeated full review or rejection. Three bounded query-audit corrections and six mechanical concept-category corrections retained with evidence. Catalog64=50website+14GitHub; raw unchanged. Details [[adyen-log]] and `tracking/ingest/adyen/adyen-campaign-01/`. Execution interruptions make wall time unsuitable as a throughput comparison. No commit/push.

## [2026-10-11] ingest | braintree_php@6.37.0 to 6.38.0

- Approved focused-reading serial delta: path-ID checks across 14 gateways, settlement shipping inherited by partial settlement, ACH search and explicit surcharge-refund options. Both snapshots verified (452 hashes/sizes); `6.37.0` history preserved. Updated existing concept, source/changelog, company and provider catalog; source count unchanged. Details [[braintree-log]] and [[changelog-github-braintree-php]]. No live gateway execution, commit or push.

## [2026-10-08] ingest | Braintree website C46

- Forty-five retrieval sources and seven existing reciprocal concepts; first review44/45, one targeted review, no repeated full review or terminal rejection. Fixed queries90/90PASS; catalog797=780website+17GitHub; raw unchanged. Of785collected website raws,784are referenced; the single heavy validation-errors page remains separately deferred. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-46/`. No commit/push.

## [2026-10-07] ingest | Android Messages untagged `aede075`

- Approved focused-reading serial delta: demo Compose containers 40dp to 100dp and XML wrapper 80dp to 100dp; two capsules plus XML supplements hash-verified (248 files). Preserved `1.3.0` release and policy history; no library/API change or readiness proof. Source count unchanged. Details [[paypal-log]] and [[changelog-github-paypal-messages-android]]. No device QA, commit or push.

## [2026-10-07] ingest | paypal-messages-ios@1.2.0 to 2.0.0

- Approved additive full serial ingest; all 66 assigned current-capsule files, source/changelog, release records, comparisons and manifests read completely. Both release snapshots verified: 132 file hashes/sizes. Six retained files changed and 60 unchanged; twelve upstream paths have dispositions, with Xcode/Carthage/test exclusions preserved. iOS floor rises to 15 in SPM/CocoaPods and the Braintree-only policy now appears in a tagged release; no new runtime account check, messaging API or checkout API established. Existing config-replacement risk and v1/untagged history retained. Updated two existing concepts, cumulative source/changelog, company/catalog and historical analysis addendum; source count unchanged. No commit/push or device/binary QA.

## [2026-10-07] ingest | Adyen Postman `ecb2907` to `78874d7`

- Approved focused-reading delta records stored-method credential-role documentation and two removed donation examples; prior payloads preserved, Terminal API unchanged. Packet-file limit corrected with historical policy retained. Source count unchanged. Details [[adyen-log]] and [[changelog-github-adyen-postman]]. No commit/push.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.52.2 to 1.53.0

Approved focused serial ingest; Notes announce stripe version --notes; 120 retained files unchanged. Version command/library/tests are excluded upstream changes, so detailed command behavior requires a pinned supplement. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Qualified the empty comparison upstream list against the packet's four excluded upstream changes; prior warnings preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.52.1 to 1.52.2

Approved focused serial ingest; OAuth server-provided user-code-prefilled URLs with validated fresh flows and pending-session fallback; qualified Accounts v1 fixture error guidance. Boolean normalization/OpenAPI announcements retain excluded-implementation boundaries. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Qualified the fixture guidance as a broad 400-error hint rather than a verified eligibility diagnosis; earlier warnings preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.52.0 to 1.52.1

Approved focused serial ingest; Custom request headers with overwrite and output-disclosure limits; Endive/preview defaults and expanded snapshot/thin event names. Backend plugin-update defaults follow local override precedence; config field deletion and removed invocation-time chmod. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Version-qualified older plugin default-off behavior and recorded custom-header output/precedence limits; prior warnings preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub additive full ingest: stripe-cli@1.51.1 to 1.52.0

Approved focused serial ingest; Automatic binary-update entrypoint hooks; updater verification/recovery is note-backed with excluded implementation. Plugin metadata no longer sends machine_uuid; auto_install remains. Grok setup announced. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Version-qualified the earlier plugin rollout parameter and separated update wiring from unverified internals; historical warnings preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub additive full ingest: stripe-cli@1.51.0 to 1.51.1

Approved focused serial ingest; Reusable pending-login discovery/resume/single-check helpers; caller-cancel preservation and persisted expiry. Legacy pending files need a fresh login; network-error cleanup, expiry floor and uncoordinated writers are qualified. Reserved-name profile migration and new-v2-file stamping library added. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Qualified comments against broader error cleanup, local expiry floor and nonexclusive file creation; earlier contradictions preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub additive full ingest: stripe-cli@1.50.11 to 1.51.0

Approved focused serial ingest; Explicit webhook payload/source selection and incompatible forwarding/wildcard validation; deprecated thin flags preserved. Preferred switch command with JSON/legacy alias; OAuth whoami near-expiry refresh and corrected help. Configured-endpoint errors propagate, role errors gain guidance; removed-command shims and other excluded tooling remain qualified. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Historical whoami wording correction and recursive-refresh retry-bound contradiction recorded; reauthorization scope/signature warning preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub additive full ingest: stripe-cli@1.50.10 to 1.50.11

Approved focused serial ingest; Existing-session login now reauthorizes with a separate non-interactive continuation; completion proxy/cancel limits preserved. Shared device poll/save detaches cancellation after token issuance. API default headers advance, preview events added and uninstall steps documented. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Qualified the scope-change comment against the actual ID/name/mode signature and distinguished current login behavior from historical informational returns. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.9 to 1.50.10

Approved focused serial ingest; Release-note announcement of agent report_usage telemetry command; retained capsule unchanged and detailed command behavior outside collection policy. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. No new contradiction identified; an empty retained diff is explicitly not an unchanged-repository claim. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.8 to 1.50.9

Approved focused serial ingest; Telemetry delegates installation detection to a shared helper. Docs context headers, pre-run/telemetry restoration and upgrade-command guidance are note-backed with excluded implementation. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. No new contradiction identified; earlier evidence limitations preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.7 to 1.50.8

Approved focused serial ingest; Plugin metadata recognizes minimum-core-version errors and optionally extracts the upgrade floor; installation enforcement is note-backed with excluded implementation. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. No new contradiction identified; prior qualified findings preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub additive full ingest: stripe-cli@1.50.6 to 1.50.7

Approved focused serial ingest; Config-v2 migration library and dual-layout compatibility, unchanged keyring identities, new-profile validation, parsed-host base-URL checks, explicit OAuth switch results and listen 429 classification. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Qualified the stale no-migration comment and excluded orchestration/plugin/reporting evidence. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.5 to 1.50.6

Approved focused serial ingest; OAuth JSON support added with an auth-specific schema; no-network/universal-key help claims remain inaccurate. Refresh preserves profile metadata. Plugin metadata carries auto_install/machine_uuid; actual installer and preview Data API guidance are excluded. Scripts should distinguish OAuth and API-key output. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. Prior whoami contradiction is version-qualified: JSON support is fixed, help/schema/network mismatch remains. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.4 to 1.50.5

Approved focused serial ingest; OAuth login prompt reordered/reformatted; retained auth-flow logic unchanged. Notes announce Codex detection and docs scroll restoration, with implementation gaps explicit. No payment integration migration established. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. No new factual contradiction identified; prior whoami warning preserved. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.3 to 1.50.4

Approved focused serial ingest; OAuth whoami adds optional identity/role and fetched account names. Optional identity failures are ignored, account-fetch errors fail; OAuth bypasses --format json and contradicts the no-network help claim. Provision alias, docs-search rendering, sandbox messaging and plugin hints are note-backed with excluded implementations. Updated cumulative source/changelog, existing concept, company/catalog; preserved prior history and source count. The whoami help/implementation contradiction is flagged in both source and concept. No cross-company comparison warranted.

## 2026-10-07 - GitHub delta ingest: stripe-cli@1.50.2 to 1.50.3

Approved focused serial ingest; inventories and 117 unchanged retained files verified. Recorded the plugin RPC announcement as note-only, with the excluded handler/protocol boundary explicit. Updated existing concept, cumulative source/changelog, company and provider index; preserved history and source count. No cross-company comparison or contradiction identified.

## [2026-10-07] ingest | Stripe CLI `1.50.1 -> 1.50.2`

- Serial delta with approved loop-wide focused reading: 18 changed files fully read; 99 unchanged paths hash-checked. Profile cleanup, reauthorization limitations and sandbox terminology captured; older evidence retained. Source/changelog, concept, company and index updated. No commit/push.

## [2026-10-07] ingest | GitHub stripe/stripe-cli `stripe-cli@1.50.1`

- Additive full ingest of SHA `4a89968de966ca1978eb4c8da558367233769b4c` from `1.50.0`, with the user-approved one-time focused-reading exception: all 32 changed/new retained files and affected prior code read; unchanged evidence and inventories hash-checked. Prior history and immutable raw preserved.
- Updated [[stripe-cli]], [[source-github-stripe-cli]], [[changelog-github-stripe-cli]], company and provider catalog. Captured OAuth destination/redirect safeguards, attempted session revocation, shared credential helper, error categories, telemetry and internal transport. Qualified note-only feedback/RPC/host-mapping details and 28 policy-excluded tests.
- No cross-company comparison or factual contradiction identified. Stop before `1.50.2`; no commit/push authorized.

## [2026-10-07] ingest | Braintree website C45

- Fifty retrieval sources and ten existing reciprocal concepts; initial review43/50, seven targeted reviews, no repeated full review. One supplemental-quote handoff corrected; one coordinator stale-artifact failure recovered without semantic reanalysis. Fixed queries100/100PASS; catalog752=735website+17GitHub; raw unchanged. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-45/`. No commit/push.


## [2026-10-07] ingest | Braintree website C44

- Fifty retrieval sources and thirteen existing reciprocal concepts; initial accepted review47/50, three targeted reviews, no repeated full review. One mechanical concept insertion repair, no semantic source amendment. Catalog702=685website+17GitHub; raw unchanged. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-44/`. No commit/push.

## [2026-10-07] ingest | Braintree website C43

- Fifty retrieval sources and twelve existing reciprocal concepts; initial review45/50, six targeted reviews, no repeated full review. One supplemental-quote handoff mechanically corrected; fixed queries100/100 without source amendments. Catalog652=635website+17GitHub; raw unchanged. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-43/`. No commit/push.

## [2026-10-07] ingest | Braintree website C42

- Fifty retrieval sources and thirteen existing reciprocal concepts; initial review34/50, sixteen targeted corrections, no repeated full review. Fixed queries100/100 after three bounded source amendments; unchanged raw retained. Catalog602=585website+17GitHub. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-42/`. No commit/push.

## [2026-10-06] ingest | Braintree website C41

- Fifty retrieval sources; first pass41/50, initial-review pass43/50, seven targeted corrections and two pre-review quote-handoff fixes, no repeated full review. Fixed queries100/100. Catalog552=535website+17GitHub. New In-Person and Custom Prompts retrieval routes; raw unchanged. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-41/`. No commit/push.

## [2026-10-06] ingest | Braintree Node `3.40.0`

- Full additive/focused from `3.39.0`: path-ID security, ACH search and qualified refund surcharge announcement; older history preserved. Details [[braintree-log]]. No commit/push.

## [2026-10-05] ingest | Braintree website C40

- Fifty retrieval sources; first pass35/50, fifteen targeted corrections, no repeated full review; fixed queries100/100. Catalog502=485website+17GitHub. Immutable raw and qualified conflicts retained; rolling ingestion and ready-query overlap. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-40/`. No commit/push.

## [2026-10-04] ingest | Braintree website C39

- Twenty NAB and general disputes/risk/compliance retrieval sources; first pass19/20, one targeted correction, fixed queries40/40. Catalog452=435website+17GitHub. Raw unchanged; scoped conflicts retained. Details [[braintree-log]] and `tracking/ingest/braintree/braintree-campaign-39/`. No commit/push.

## [2026-10-04] ingest | Direct v6 saved-method sample `a318bcf`

- Full additive/focused; history and demo limits retained. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.580`

- Delta/focused: Checkout `5.0.436`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.579`

- Delta/focused: Common `1.0.62`, Messaging `1.98.0`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.578`

- Delta/focused: Common `1.0.61`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.577`

- Delta/focused: Checkout `5.0.435`, Messaging `1.97.0`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.576`

- Delta/focused: version-only; twelve pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.575`

- Delta/focused: version-only; twelve pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.574`

- Delta/focused: Checkout `5.0.434`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.573`

- Delta/focused: Checkout `5.0.433`, Messaging `1.96.0`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.572`

- Delta/focused: Checkout `5.0.432`; other pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.571`

- Delta/focused: version-only; twelve pins unchanged. Details [[paypal-log]]. No commit/push.

## [2026-10-04] ingest | SDK release assembly `5.0.570`

- Delta: Checkout `5.0.431`, Messaging `1.95.1`; other pins/tooling unchanged. Composition, not deployment proof. Details [[paypal-log]]. No commit/push. Next: `5.0.571`.

## [2026-10-04] ingest | Braintree website C38

- Twenty BR/Brazil and Moneris website sources approved; first pass19/20, twenty full initial reviews and one targeted correction, no repeated full review. Catalog432(415website+17GitHub), seven existing concepts updated; fixed queries40/40 passed. An auditor's historical-provider mixup was excluded and only that group rerun; known conflicts remain explicit. Details [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-38/`. Raw unchanged; no commit/push or next campaign authorized.

## [2026-10-04] ingest | Messaging Components `1.98.0`

- Additive full/focused reading: Canadian bilingual long-term presentment, currency formatting, FR/AT/DE credit warnings/layouts and modal Tab guard. Eligibility and visual/accessibility outcomes remain unproven; earlier history preserved. Details [[paypal-log]] and [[changelog-github-paypal-messaging-components]]. No runtime/payment test, commit or push. Next: scoped commit review.

## [2026-10-04] ingest | Braintree website C37

- Twenty AIB/APAC/AU/Brazil website sources approved; initial first pass20/20, twenty full independent reviews, zero retries. Fixed queries40/40 passed with regional/account/event/support conflicts and prerequisites preserved. Catalog412(395website+17GitHub), six existing concepts updated,28typed pages validated. Details [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-37/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | Braintree website C36

- Twenty AIB AF/BF website sources approved through ten rolling child slots; first pass 18/20, twenty full initial reviews plus two targeted reviews, no repeated full review. Fixed queries 40/40 passed; pricing identification conflict and settlement chronology corrected without expanding source scope. Catalog 392 (375 website + 17 GitHub); six existing concepts updated, 28 typed pages validated. Details [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-36/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | Adyen Node `32.2.0`

- Serial delta/focused reading after 32.1.0: HTTPS agent reuse and redirect preservation, configurable keep-alive, certificate-path cache limits; Payments App data remains notes-only. Older history retained; 14 repository sources/21 releases. Details [[adyen-log]] and [[changelog-github-adyen-node-api-library]]. No SDK/payment execution, commit or push. Next: scoped commit review.

## [2026-10-04] ingest | Adyen Node `32.1.0`

- Additive full with approved focused reading: Session amount finalization, discriminator/model compatibility, PayPal shipping/discount and multipart transport. Historical `32.0.0` retained; concept-first updates, 14 repository sources/20 releases. Details [[adyen-log]] and [[changelog-github-adyen-node-api-library]]. No SDK/payment execution, commit or push. Next: serial `32.2.0` delta.

## [2026-10-04] ingest | Braintree website C35

- Twenty Wells IC/Wells Flat sources approved through ten rolling child slots; initial first pass 17/20, twenty full initial reviews plus five targeted reviews, no repeated full review. Final queries 40/40 after preserving a Marketplace/pricing rounding contradiction in both sources and the concept; original failure and targeted recheck retained. Catalog 372 (355 website + 17 GitHub); seven existing concepts updated, 28 typed pages plus three amended-page rechecks passed. Details [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-35/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | Stripe React Native `0.80.0`

- Delta/focused reading: private-preview consent with original acceptance time and inline Checkout rendering; modal/confirmation gaps retained. Details [[stripe-log]] and [[changelog-github-stripe-react-native]]. Older knowledge/count preserved. No native build/test, commit or push. Next: scoped commit review of the completed 0.76-0.80 loop.

## [2026-10-04] ingest | Stripe React Native `0.79.0`

- Delta/focused reading: native upgrades, Connect loading colors, reactive Checkout and server-update handshake with remaining payment gaps. Older history/count retained. Details [[stripe-log]] and [[changelog-github-stripe-react-native]]. No native build/test, commit or push. Next: 0.80.0 delta.

## [2026-10-04] ingest | Stripe React Native `0.78.0`

- Additive full/focused reading: SPM migration, partial Checkout bridge and explicit remaining gaps. Older history/count retained. Details [[stripe-log]] and [[changelog-github-stripe-react-native]]. No native build/test, commit or push. Next: 0.79.0 delta.

## [2026-10-04] ingest | Stripe React Native `0.77.0`

- Additive full with focused reading: new architecture, Google Pay lifecycle and KYC typing; Checkout still scaffold-only. Older history retained. Details [[stripe-log]] and [[changelog-github-stripe-react-native]]. No runtime test, commit or push. Next: 0.78.0 serial ingest.

## [2026-10-04] ingest | Stripe React Native `0.76.0`

- Additive full override with focused reading: wallet deletion and corrected Checkout preview boundary, with historical knowledge retained. Details [[stripe-log]] and [[changelog-github-stripe-react-native]]. No runtime test, commit or push. Next: 0.77.0 serial ingest.

## [2026-10-04] ingest | Braintree website C34

- Twenty website sources approved through ten rolling child slots; first pass 19/20, twenty full initial reviews plus one targeted correction, no repeated full review. Final queries 40/40 after one index-edge repair and targeted A/E route rechecks; original failure evidence retained. Catalog 352 (335 website + 17 GitHub); two provider concept hubs, 30 typed pages validated. Details [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-34/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | Braintree website C33

- Twenty Orchestration/Forward API website sources independently reviewed and promoted through five rolling child slots; first pass 15/20, twenty full plus five targeted reviews, no repeated full review. Five dispatch-order query groups passed 40/40. Catalog: 332 sources (315 website + 17 GitHub). Details: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-33/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | `@adyen/react-native@2.12.0` note revision

- Documentation-only delta: linked native dependency table and formatting; same SHA, 301 unchanged retained files, no integration change. Historical baseline preserved. Details [[adyen-log]] and [[changelog-github-adyen-react-native]]. No commit or push.

## [2026-10-04] ingest | `braintree-android@5.33.0`

- Serial Compose CardFields/controller delta with nonce/server handoff and explicit submit/saved-state caveats; preserved older history. Details [[braintree-log]] and [[changelog-github-braintree-android]]. Focused reading approved for this release only; no Android build/UI/payment test, commit or push.

## [2026-10-04] ingest | Braintree website C32

- Twenty Extend OAuth/Forward API website sources independently reviewed and promoted through five shared rolling child slots; first pass 16/20, twenty full plus four targeted reviews, no repeated full review. Five query groups passed 40/40. Catalog: 312 sources (295 website + 17 GitHub). Details: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-32/`. Raw unchanged; no commit or push.


## [2026-10-04] ingest | `braintree-android@5.32.0`

- Serial campaign/error/expiry, Venmo identity and Google Pay constructor delta; earlier history and Browser Switch mismatch preserved. Details [[braintree-log]] and [[changelog-github-braintree-android]]. Focused reading approved for this release only; no build/payment test, commit or push.

## [2026-10-04] ingest | `braintree-android@5.31.0`

- Serial PayPal app-switch device-context delta; preserved 5.30.0 history and Browser Switch dependency-document mismatch. Details [[braintree-log]] and [[changelog-github-braintree-android]]. Focused reading approved; no build/payment test, commit or push.

## [2026-10-04] ingest | Braintree website C31

- Twenty Local Payment Methods website sources independently reviewed and promoted through five shared rolling child slots; first pass 14/20, twenty full plus six targeted reviews, no repeated full review. Catalog: 292 sources (275 website + 17 GitHub). Details and fixed query/close evidence: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-31/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | `braintree-ios@7.13.0`

- Serial iOS 15/PayPal return-handling delta with version-qualified Apple Pay and cancellation limits. Prior history preserved; details [[braintree-log]] and [[changelog-github-braintree-ios]]. No commit or push.

## [2026-10-04] ingest | `braintree-ios@7.12.0`

- Serial compatibility/messaging dependency delta and Amex demo evidence; history preserved. Details [[braintree-log]] and [[changelog-github-braintree-ios]]. No commit or push.

## [2026-10-04] ingest | `braintree-ios@7.11.0`

- Serial risk-packaging delta and Carthage embedding guidance; history preserved. Details [[braintree-log]] and [[changelog-github-braintree-ios]]. No commit or push.

## [2026-10-04] ingest | `braintree-ios@7.10.0`

- Serial delta from 7.9.0: campaign context, recommendation expiry and Venmo vault identity. Historical baseline preserved; details [[braintree-log]] and [[changelog-github-braintree-ios]]. No commit or push.

## [2026-10-04] ingest | Braintree website C30

- Ten website sources independently reviewed and promoted through five shared rolling child slots; first pass 6/10, ten full plus four targeted reviews, no repeated full review. Catalog: 272 sources (255 website + 17 GitHub). Details and fixed query/close evidence: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-30/`. Raw unchanged; no commit or push.

## [2026-10-04] ingest | Checkout Components `5.0.436`

- Approved focused-reading delta for the conditional Canadian French Pay Later label; preserved later override precedence and all older version knowledge. Details: [[paypal-log]], [[source-github-paypal-checkout-components]], [[changelog-github-paypal-checkout-components]]. No build, browser/payment test, commit or push.

## [2026-10-02] ingest | Braintree website C29

- Ten website sources independently reviewed and promoted using five shared rolling child slots; first pass 8/10, ten full plus two targeted reviews, fixed query audit 20/20. Catalog: 262 sources (245 website + 17 GitHub). Details: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-29/`. Raw unchanged; no commit or push.

## [2026-10-02] ingest | Braintree website C28

- Ten card integration, Drop-in and Hosted Fields website sources independently reviewed and promoted; first pass 9/10, ten full plus one targeted review, fixed query audit 20/20. Catalog: 252 sources (235 website + 17 GitHub). Preserved source/version conflicts, native Drop-in routing and consequential configuration warnings. Details: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-28/`. No commit or push of C28.

## [2026-10-02] ingest | PayPal JS core `11.2.0` and React `10.5.2`

- Approved shared-SHA delta with full reading of all assigned files: bounded v6 loader retries, selected React configuration guards, retry-documentation contradiction and preserved history. Details: [[paypal-log]], [[source-github-paypal-js]], [[changelog-github-paypal-js]]. No browser/payment test, commit or push.

## [2026-10-02] ingest | Braintree v6 sample `06bc2de`

- Approved additive full ingest with focused reading: static View/Edit Saved Payment, server-side preferred-token context and nonce/token sale submission. Preserved earlier commit history; unchanged React example and unchecked captured-label/ownership limitations remain explicit. Details: [[paypal-log]], [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]], [[changelog-github-v6-web-sdk-with-braintree-sdk-sample-integration]]. No runtime/payment test, commit or push.

## [2026-10-02] ingest | Braintree website C27

- Ten mobile SDK/authorization and credit-card website sources independently reviewed and promoted; first pass 8/10, ten full plus two targeted reviews, fixed query audit 20/20. Catalog: 242 sources (225 website + 17 GitHub). Preserved cross-source PayPal replacement wording and Card Fields platform/version qualifications. Details: [[braintree-log]], [[braintree-index]] and `tracking/ingest/braintree/braintree-campaign-27/`. No commit or push of C27.

## [2026-10-02] ingest | Adyen Web `6.46.0`

- Approved additive full ingest with focused reading and seven exact-SHA supplements: shared disclaimer configuration, Card/status/type migration, preserved Drop-in action forwarding and PayPal JS dependency update. Older history retained; Japan/gift-card fixes announcement-qualified. Details: [[adyen-log]], [[source-github-adyen-web]], [[changelog-github-adyen-web]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.21.0`

- Approved additive full mode with focused reading: host-scoped callbacks, Embedded credential preview, Financial Connections consent contracts and experimental Onramp terms. Preserved older knowledge and retrospective changelog movements. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.20.0`

- Approved focused-reading delta: Bizum/next-action declarations, explicit internal Google Pay configuration and qualified Alipay redirect fix; earlier knowledge retained. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.19.0`

- Approved additive full mode with focused reading: revised returning-user Link visibility contract, qualified localization/race fix and resource-shrinking setting; older history preserved. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.18.0`

- Approved additive full mode with focused reading: six announced PaymentSheet methods/API additions, hosted autocomplete default, Onramp KYC declarations and restricted Identity configuration; earlier history retained. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.17.1`

- Approved full mode with focused reading: qualified Klarna/Wero/Link checkout fixes and generated-binding compatibility risk; older knowledge preserved. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.17.0`

- Approved full mode with focused reading: keyless-address migration, Identity branding/copy compatibility and module-scoped API 24 floors; older evidence retained. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.16.0`

- Approved additive full mode with focused reading: Link entry-point control, authenticated Onramp wallet deletion and qualified address-default announcements; older knowledge preserved. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.15.0`

- Approved serial focused-reading delta: optional Onramp Samsung Pay contracts and qualified Link/FPX announcements; older knowledge preserved. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] ingest | Stripe Android `23.14.0`

- Approved serial focused-reading delta: private-preview Link appearance/billing API declarations, Tempo and a later historical annotation; older evidence preserved. Details: [[stripe-log]], [[source-github-stripe-android]], [[changelog-github-stripe-android]]. No commit or push.

## [2026-10-02] maintenance | Delegated-ingest handoff clarification

- Clarified the existing `warnings` string-array requirement and default reciprocal concept descriptions to document type/version plus purpose. Material source warnings and necessary durable concept facts remain required. Guidance-only follow-up to Braintree C26; no schema coercion, new validation layer, historical-output changes, commit or push.

## [2026-10-02] ingest | Braintree website C26

- Ten Auth client-side/branding and client-SDK policy/migration sources independently reviewed; first pass 8/10, ten full plus two targeted reviews, fixed query audit 20/20. Braintree now catalogs 232 sources (215 website + 17 GitHub). Preserved historical/security/variant boundaries; details: [[braintree-log]] and [[braintree-index]], with stage observations under `tracking/ingest/braintree/braintree-campaign-26/`. No commit or push performed.

## [2026-10-02] maintenance | Website-ingest role and handoff simplification

- Added the authoritative 955-word delegated worker/reviewer entry `rules/ingest-roles.md`; coordinator retains general/provider governance reading and supplies concise scope notes. Mandatory complete raw reads, independent first review, per-source approval and reciprocal evidence routes remain intact. Updated reading routers and runtime preflight to remove stale provider instructions and the wrong handoff filename.
- Existing handoff accepts two narrow navigation-list formatting repairs before review, retaining submitted receipt and diff without another attempt. Code, quotes, metadata and raw remain untouched. Verified navigation labels need no separate quote for every label. No new scheduler, registry, reviewer layer or campaign was introduced.

## [2026-10-02] ingest | Braintree Auth website C25

- Ten core-guide sources were independently reviewed and added; fixed query audit passed 20/20. Braintree now catalogs 222 sources (205 website plus 17 GitHub). OAuth roles, permissions, testing and snapshot qualifications remain scoped to their evidence. Timing investigation: `tracking/ingest/braintree/braintree-campaign-25/retrospective.md`; details: [[braintree-log]], [[braintree-index]] and [[braintree-auth]]. No commit or push performed.


## [2026-10-02] ingest | Stripe iOS `26.12.1`

- Approved full additive ingest with focused reading and three supplemental files: Pix polling/redirect cancellation caveat, consent evidence/reuse, incompatible STP polling signature and scoped Checkout email change. Older knowledge and retrospective annotations preserved. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-10-02] ingest | Braintree recurring-billing website C24

- Ten article/response sources were independently reviewed and added to the Braintree capsule; fixed query audit passed 20/20. Article, Node guide and API-reference authority remain separate, and the Marketplace compatibility conflict remains unresolved. Details: [[braintree-log]], [[braintree-index]] and [[braintree-recurring-billing]]. No commit or push was authorized by C24 execution.

## [2026-10-02] ingest | Stripe iOS `26.12.0`

- Approved full additive ingest with focused reading: alpha partner terms, announced Image API removal, scoped confirmation cleanup and Identity styling. Older history and retrospective annotations preserved. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-10-02] ingest | Stripe iOS `26.11.0`

- Approved full additive ingest with focused reading and a current controller supplement: Checkout SPI confirmation changes and timeout warning, Scalapay, revised Link documentation and retrospective Kakao Pay annotation. Older history preserved. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-10-02] ingest | Stripe iOS `26.10.0`

- Approved bounded delta with focused reading: PaymentSheet announcements, PaymentIntent-only mandate inference and scoped branding/Identity/rendering changes. Older history and delegated implementation gaps preserved. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-10-02] ingest | Stripe iOS `26.9.0`

- Approved full additive ingest with focused reading and a controller/poller supplement: five payment-method API bindings and Checkout polling/SPI changes. Older history retained; completion is not settlement, and current delegated internals remain evidence gaps. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-09-30] ingest | Stripe iOS `26.8.0`

- Approved full additive ingest with focused reading and a two-file supplement: CheckoutController SPI confirmation, FPX additions, decline-text fix and preview options. Older history and Apple Pay evidence gaps preserved. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-09-30] ingest | Stripe iOS `26.7.0`

- Approved focused-reading delta: Lite embedding migration, Link button hiding, autocomplete flag changes and typed Vipps. Older history, retrospective annotations and current Checkout evidence gaps preserved. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-09-30] ingest | Braintree Marketplace website C23

- Ten article and developer-guide sources were independently reviewed and added to the Braintree capsule; the fixed query audit passed 20/20. The recurring-billing compatibility conflict remains explicitly unresolved. Details: [[braintree-log]], [[braintree-index]] and [[braintree-marketplace]]. Commit and push were approved separately after campaign close.

## [2026-09-30] ingest | Stripe iOS `26.6.0`

- Approved full additive ingest with focused reading: MB WAY/Bizum, preview Link errors, alpha wallet deletion, and explicit unfinished Checkout SPI limits. Older knowledge retained and collection-scope additions distinguished from new features. Details: [[stripe-log]], [[source-github-stripe-ios]], [[changelog-github-stripe-ios]]. No commit or push.

## [2026-09-30] ingest | Stripe iOS `26.5.0`

- Approved focused-reading delta: private-preview Link configuration, selection/presentation and internal Checkout changes; older knowledge and retrospective version-attribution limits preserved. Details: [[stripe-log]], [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]]. No commit or push.

## [2026-09-29] ingest | Braintree web SDK GitHub Actions `default-branch@e9c8ae9`

- Approved full baseline with root-log-only focused context: release-automation contracts, README contradictions, shell syntax failure and dry-run/delegated-runtime caveats. Details: [[braintree-log]], [[source-github-web-sdk-github-actions]] and [[changelog-github-web-sdk-github-actions]]. No commit or push.

## [2026-09-29] ingest | React Stripe.js `6.12.0`

- Approved serial delta: TreasuryDisclosure contract and static error/lifecycle caveats, with earlier history preserved. Details: [[stripe-log]] and [[changelog-github-react-stripe-js]].

## [2026-09-27] ingest | React Stripe.js `6.11.0`

- Approved serial delta: Checkout initialization errors, SDK/session context separation and memoization; prior history retained. Details: [[stripe-log]] and [[changelog-github-react-stripe-js]].

## [2026-09-27] ingest | Stripe.js `9.17.0`

- Approved full-reading delta for beta pre-collected Financial Connections consent declarations; preserved older history and runtime/mandate limits. Details: [[stripe-log]] and [[changelog-github-stripe-js]].

## [2026-09-27] analysis | PayPal v5/v6 returning-buyer frontend gap

- Filed approved [[analysis-paypal-v5-v6-returning-buyer-frontend-gap]]: PayPal-wallet-specific v5 customer-token rendering is documented; equivalent direct v6 UI remains unverified, distinct from saving, backend token reuse, and Braintree editing. Linked both indexes. No raw collection, source ingest, runtime testing, commit, or push.

## [2026-09-27] ingest | Braintree Web `3.146.0`

- Approved full additive ingest with focused reading and an exact-SHA helper supplement: v6 saved-payment editing, token/demo safety boundaries, presentation forwarding and model/frame hardening. Historical knowledge preserved. Details: [[braintree-log]] and [[changelog-github-braintree-web]].

## [2026-09-27] ingest | Checkout Components `5.0.435`

- Approved focused-reading delta: iframe-title regression coverage and generated scoped-style ID changes, with no authored runtime change. Earlier history preserved. Details: [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-09-26] ingest | PayPal JS `11.1.1` and React `10.5.1`

- Approved shared-SHA delta: loader option hardening, 11-method LPM field-forwarding changes, 54-file Storybook supplement, and Pix README mismatch. All older knowledge retained. Details: [[paypal-log]], [[source-github-paypal-js]], and [[changelog-github-paypal-js]].

## [2026-09-22] ingest | Adyen Web `6.45.2`

- Delta-ingested the payment-action rollback fix after completing 6.45.1; preserved its do-not-use warning and all older history. Details: [[adyen-log]], [[source-github-adyen-web]] and [[changelog-github-adyen-web]]. No runtime tests or commit/push.

## [2026-09-22] ingest | Adyen Web `6.45.1`

- Additive full ingest with approved focused reading; preserved the payment-action do-not-use warning and all older history. Details: [[adyen-log]] and [[changelog-github-adyen-web]].

## [2026-09-21] ingest | Stripe Node `22.6.2`

- Approved focused-reading delta: missing webhook secret guards and example configuration handling; older history preserved. Details: [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-09-21] ingest | Stripe Node `22.6.1`

- Approved focused-reading delta: upload/request hardening, GET/DELETE query coercion and enum documentation; preserved earlier history and unchanged API pin. Details: [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-09-21] ingest | Stripe Node `22.6.0`

- Full-additive ingest with approved focused reading and two exact-SHA supplements; preserved older releases and recorded handler context limits, transport/coercion, idempotency and generated API changes. Details: [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-09-21] ingest | Stripe Node `22.5.0`

- Delta-ingested with approved focused reading; retained prior versions and recorded trusted-event parsing, API-family metadata, runtime limits and entrypoint/documentation caveats. Details: [[stripe-log]] and [[changelog-github-stripe-node]].

## [2026-09-21] ingest | PayPal TypeScript Server SDK `2.5.0`

- Delta-ingested with approved focused reading; preserved prior versions and added subscription status, separate recurring-frequency models, dependency/build boundaries and TypeScript examples. Details: [[paypal-log]] and [[changelog-github-paypal-typescript-server-sdk]].

## [2026-09-20] ingest | Braintree Web Drop-in `1.48.0`

- Delta-ingested card-label hardening with complete assigned reading; preserved `1.47.0` history, pinned dependency boundaries, and conflicting lifecycle evidence. Details: [[braintree-log]] and [[changelog-github-braintree-web-drop-in]].


## [2026-09-20] ingest | Messaging Components `1.97.0`

- Full-additive ingest with approved focused reading and two immutable disclosure supplements: page-type migration, inline disclosures, ES/IT warning layouts and v2 defaults. Preserved older releases and source/runtime boundaries. Details: [[paypal-log]] and [[changelog-github-paypal-messaging-components]].

## [2026-09-20] ingest | Messaging Components `1.96.0`

- Delta-ingested accessibility semantics, Apple modal content and v2 development evidence with the approved focused-reading exception; preserved `1.95.1` history and availability/runtime boundaries. Details: [[paypal-log]] and [[changelog-github-paypal-messaging-components]].

## [2026-09-20] ingest | Checkout Components `5.0.434`

- Delta-ingested checkout-child window-name monitoring with approved focused reading; preserved historical releases and documented logging/privacy/runtime limitations. Details: [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-09-20] ingest | Checkout Components `5.0.433`

- Delta-ingested the iframe aria-label revert with the approved focused-reading exception; retained `5.0.432` as historical evidence and recorded the unknown rollback rationale. Details: [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-09-20] ingest | Checkout Components `5.0.432`

- Delta-ingested the version-specific iframe aria-label addition with an approved focused-reading exception; preserved earlier title-fix/revert history and recorded bundle/runtime limits. Details: [[paypal-log]] and [[changelog-github-paypal-checkout-components]].

## [2026-09-19] ingest | PayPal v6 sample `bb23e7c`

- Full additive ingest with approved focused reading: ACH Wallet, optional card name, 46 LPM presentation updates and explicit sample limitations; preserved prior commits. Details: [[paypal-log]] and [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-09-19] ingest | PayPal JS core 11.1.0 and React 10.5.0

- Full additive ingest with the approved focused-reading exception; preserved older versions and added funding-source data, React LPM examples, card name field, and Venmo sandbox findings. Details: [[paypal-log]] and [[changelog-github-paypal-js]].

## [2026-09-16] ingest | Braintree Web 3.145.0

- Delta-ingested PayPal v6 checkout-with-vault, Venmo desktop address/QR changes, and loading/popup recovery, preserving earlier versions. Updated existing concepts and provider navigation. Details and approved review exception: [[braintree-log]] and [[changelog-github-braintree-web]].

## [2026-09-15] ingest | React Stripe.js 6.10.0

- Delta-ingested beta Link Signup wrappers and the Stripe JS 9.16.0 peer floor, preserving previous versions. Provider restrictions and unverified hosted behavior are explicit. Details: [[stripe-log]] and [[changelog-github-react-stripe-js]].

## [2026-09-15] ingest | React Stripe.js 6.9.0

- Delta-ingested the Stripe JS peer-floor and tooling update, preserving earlier compatibility history. No retained React runtime change. Details: [[stripe-log]] and [[changelog-github-react-stripe-js]]. 6.10.0 remains queued.

## [2026-09-15] ingest | Stripe JS 9.16.0

- Delta-ingested 9.15.0 to 9.16.0, preserving earlier versions. Added beta Link Signup and Checkout tiered/package pricing declaration evidence with migration and runtime boundaries.
- Updated existing concepts, source/changelog, company and provider index. Details: [[stripe-log]] and [[changelog-github-stripe-js]].

## [2026-09-15] ingest | Adyen Web 6.45.0

- Full-ingested 6.45.0 additively with the approved 26-file supplement, preserving earlier release knowledge.
- Recorded review-page checkout, CSP/address/rendering changes and ADR discrepancies; added [[adyen-review-page-checkout]]. Details: [[adyen-log]] and [[changelog-github-adyen-web]].

## [2026-09-14] ingest | Adyen Web 6.44.0

- Delta-ingested 6.43.0 to 6.44.0 with its approved 40-file supplement; older knowledge remains intact.
- Recorded keyboard, CVC, null-input, country, accessibility, and dependency changes; updated co-badged-card keyboard evidence. Details: [[adyen-log]] and [[changelog-github-adyen-web]]. 6.45.0 remains queued.

## [2026-09-14] ingest | Adyen Web 6.43.0

- Delta-ingested 6.42.0 to 6.43.0 with the approved Select/Tag supplement, preserving older version history.
- Recorded presentation and click-handling changes plus the PayPal dependency update. Details: [[adyen-log]] and [[changelog-github-adyen-web]]. 6.44.0/6.45.0 remain queued.

## [2026-09-13] ingest | PayPal JS September patch releases

- Delta-ingested core `11.0.1` and React `10.4.1` at shared SHA `b304434`, preserving package-qualified history.
- Recorded validation, callback typing/documentation, and ESM packaging fixes, including the React `onApprove` contradiction. Details: [[paypal-log]] and [[changelog-github-paypal-js]].

## [2026-09-05] ingest | GitHub stripe/stripe-react-native - `@stripe/stripe-react-native@0.75.0`

- Delta-ingested `github-295368ae3c6235174ae0`, `0.74.0` to exact SHA `e0a845f40749703480146c9d70721b9007d0516d`.
- Added Android Onramp Samsung Pay configuration/readiness/collection, five wallet-verification error types, and native SDK pin updates. Preserved package history, Samsung runtime prerequisites, sample-amount caveats, and Android full-file evidence limits.

## [2026-09-01] ingest | GitHub stripe/stripe-react-native - `@stripe/stripe-react-native@0.74.0`

- Delta-ingested work item `github-8c278ff4d85ab465db92` at exact SHA `a628bc062f7018946d306e9e41b6ed5d75560cbc` after serial review of all 21 required evidence paths.
- Added iOS Apple Pay network restriction and native SDK updates while preserving the experimental, non-root-exported Connect notification-banner boundary.

## [2026-09-01] ingest | GitHub stripe/stripe-react-native - `@stripe/stripe-react-native@0.73.0`

- Delta-ingested work item `github-0d48eb279179bbd22a39` at exact SHA `8b1bc1370bd493baee8e692dbff54c973e311db2` after serial review of all 20 required evidence paths.
- Added private-preview Link billing/appearance configuration, Crypto Onramp Tempo typing, native SDK updates, and the nested iOS deferred-capture parsing correction while preserving old version history and runtime/eligibility boundaries.

## [2026-09-01] ingest | GitHub stripe/react-stripe-js - `@stripe/react-stripe-js@6.8.2`

- Delta-ingested work item `github-63d1c788da3330896fd0` at exact SHA `c48d6515c48da2fa5e2eefc9c8168b95e3026ef2` after serial review of all 11 required evidence paths.
- Added production-oriented Checkout Sessions readiness, submission, error, and server-response guidance while recording that runtime source and public APIs did not change.

## [2026-09-01] ingest | GitHub stripe/react-stripe-js - `@stripe/react-stripe-js@6.8.1`

- Delta-ingested work item `github-87a18c639834d62a679f` at exact SHA `e8146742ffe374ff54301cbdc6fb566e3218a220` after serial review of all 69 required evidence paths.
- Added Checkout Sessions-first React guidance and typed Storybook demos while preserving the Payment Intents path and recording that public-source edits were formatting-only, with no public API or peer-range change.

## [2026-08-31] ingest | GitHub stripe/stripe-terminal-android - `stripeterminal@5.8.0`

- Full-ingested work item `github-647016eaa69d9b32d93d` at exact SHA `b3de15b57201df0aa0e0235ccbe8e81bf9abaa8f` after serial review of all 88 required evidence paths.
- Added cumulative and package-qualified sources and updated [[stripe-terminal]] with Android API 26, permission, lifecycle, reader, payment, SetupIntent, refund, offline, Tap to Pay, and support boundaries.
- Preserved the proprietary-runtime, device and merchant eligibility, backend capture, settlement, and reconciliation limitations.

## [2026-08-31] ingest | GitHub stripe/stripe-terminal-ios - `StripeTerminal@5.8.0`

- Full-ingested work item `github-7b9dc5a5eae785348011` at exact SHA `c027d6dc2258c774412cb7933cbb959488c16b63` after serial review of all 196 required evidence paths.
- Added cumulative and package-qualified sources and updated the existing [[stripe-terminal]] concept with the iOS 15, backend-token, reader, payment, SetupIntent, offline, update, and support boundaries.
- Preserved preview, hardware, firmware, conditional USB, capture, reconciliation, and proprietary-runtime limitations.

## [2026-08-31] ingest | GitHub braintree/uuid - `@braintree/uuid@2.0.0`

- Full-ingested work item `github-eb6d76e762d6316a4a73` at exact SHA `d134a2ca93d12705a76ff036baeba568016f9b13` after serial full reading of all nine required evidence paths.
- Added cumulative and package-qualified sources and extended the Braintree Web and Drop-in concepts with secure UUID generation and exact dependency boundaries.
- Preserved payment and idempotency boundaries and recorded missing v1 implementation evidence, unavailable release notes, and conflicting MIT/ISC license metadata.

## [2026-08-30] ingest | GitHub paypal-examples/v6-web-sdk-sample-integration - `default-branch@de90a89`

- Delta-ingested eight retained changes from `b5f2df2` to exact SHA `de90a89c90b06421ca34241e7162236e2b04fd79` with no evidence gaps or unclassified changes.
- Added the Basic Apple Pay SDK-managed flow, preserved the recommended merchant-driven flow, and recorded the React `^10.4.0` plus native Apple Pay typing update. No source count changed.

## [2026-08-30] ingest | Metronome Campaign 30 five-source refresh

- Promoted five independently approved source refreshes covering invoice retrieval, customer-commit creation, Stripe invoice integration, customer controls, and billable-metric creation.
- Applied reviewed updates across nine existing Metronome concepts and retained source count 152; Campaign 30 completed with seven full reviews, two full retries, and no targeted review, rejection, or coordinator repair.

## [2026-08-30] analysis | PayPal React Apple Pay `10.3.0` to `10.4.0`

- Added [[analysis-paypal-react-apple-pay-10-3-to-10-4-migration]] with the package upgrade, corrected native-global capability check, React prebuilt-button example, unchanged payment lifecycle, and production boundaries.
- Updated the root and PayPal indexes; no source count changed.

## [2026-08-30] ingest | GitHub paypal/paypal-js - `@paypal/react-paypal-js@10.4.0`

- Delta-ingested work item `github-8de40f116989bb397efc` at the same exact SHA as core `11.0.0`, preserving separate package identities in one repository change set.
- Added Google Pay approval-after-3DS callback timing, failure routing, unmount protection, liability-shift typing, and the native Apple Pay global migration.
- Updated existing sources and concepts; no source count changed.

## [2026-08-30] ingest | GitHub paypal/paypal-js - `@paypal/paypal-js@11.0.0`

- Full-ingested work item `github-fc71679cce8b99ae9a10` at exact SHA `1246244faf376b5abe3ab35335d95b82426d74f5`, preserving the cumulative v8-v10 history.
- Added the Apple Pay TypeScript migration, Google Pay 3DS payer-action contract, and typed v6 Local Payment Method surface to the cumulative source, changelog, and existing concepts.
- Kept React `10.4.0` as a separate pending item; it was delta-ingested later the same day. No source count changed.

## [2026-08-30] ingest | GitHub braintree/restricted-input - `default-branch@8dcc6ea`

- Full-ingested work item `github-b52bdd6b17240e0c7792` at exact SHA `8dcc6ea9e6cea44eef2b02fbc3f7569a602fa089` from the complete current 24-file source capsule and the exact `79053ef` to `8dcc6ea` comparison.
- Added cumulative and commit-qualified sources plus [[payment-input-formatting]] for pattern filtering, separators, paste and autofill, selection preservation, and browser-specific strategies.
- Preserved validation and payment boundaries and recorded the unreliable tag identity, excluded generated package output, delegated browser detection, and contradictory legacy IE documentation.

## [2026-08-29] ingest | GitHub braintree/credit-card-type - `credit-card-type@10.3.0`

- Full-ingested work item `github-faa7694d8e76907c4f02` at exact SHA `fbd8ed80a411fa9b238055208c19a7323cd38e21` after serial full reading of all 17 required evidence paths.
- Added cumulative and package-qualified sources plus [[card-brand-detection]] for partial brand inference, ambiguity resolution, UI metadata, and mutable configuration.
- Preserved validation, merchant-acceptance, co-badged-network, tokenization, and payment-processing boundaries; recorded documentation/runtime edge-case differences and the Braintree Web `10.2.0` dependency boundary.

## [2026-08-29] ingest | GitHub adyen/adyen-3ds2-ios-swift - `adyen-3ds2-ios-swift@3.0.1`

- Full-ingested work item `github-a200548203865cde87a4` at exact SHA `1596f558f39d9e706030ab77ebcf8c01492d1ecd` after serial full reading of all 12 required evidence paths.
- Added cumulative and package-qualified sources and extended [[adyen-3ds2-ios-sdk]] with Swift concurrency, transaction and challenge APIs, lifecycle, security warnings, privacy, appearance, and deprecated legacy compatibility.
- Preserved the binary implementation and independent-repository boundaries; recorded the Apache-versus-MIT license conflict, incorrect Carthage repository reference, classic API-version caveat, and exact `3.0.1` Swift 6/iOS 26 release claims.

## [2026-08-29] ingest | GitHub paypal/paypal-messaging-components - `@paypal/messaging-components@1.95.1`

- Full-ingested work item `github-763f3bed066811458a49` at exact SHA `2bdaf940cdb0dcd29a8a3bc992eea975798d6d00` from the complete 667-file retained capsule and its 483 assigned evidence paths.
- Added cumulative and package-qualified sources and extended [[paypal-pay-later]] with browser message rendering, dynamic updates, PayPal-hosted modal behavior, responsive presentation, and exact `1.95.1` offer-filter/sort fixes.
- Preserved product boundaries: messaging is promotional rather than payment execution, implementation source does not establish eligibility, SDK Release `5.0.569` separately pins `1.94.0`, and v2 Venmo logo support is not Venmo checkout evidence.

## [2026-08-28] ingest | GitHub stripe/stripe-apps - `default-branch@9b14b71`

- Full-ingested work item `github-963480d18adba0763347` at exact SHA `9b14b71be496ca299401b3303b572856fd19baf4` from the complete 72-file retained capsule plus required Stripe context.
- Added cumulative and commit-qualified sources plus [[stripe-apps]] for app manifests, Dashboard UI extensions, distribution/API-access configuration, and the retained full-page example.
- Preserved the mock-only implementation boundary, independent UI SDK release history, and standard-schema versus example-manifest contradiction.

## [2026-08-28] ingest | GitHub adyen/release-automation-action - `default-branch@9675ced`

- Full-ingested work item `github-631f3be17d0207a5120c` at exact SHA `9675cedc9efe9d0b5563bd7dd0f8ef88f26ad03b` from the complete seven-file retained capsule plus required context.
- Added cumulative and commit-qualified sources and extended [[adyen-sdk-automation]] for semantic version selection, prerelease handling, release pull requests, optional auto-merge, and GitHub release creation.
- Preserved the non-payment boundary and recorded the bounded GraphQL comparison, label-normalization and version-input limitations, repository-permission prerequisites, and README version drift.

## [2026-08-27] ingest | GitHub braintree/mobile-sdk-tooling - `default-branch@a3b0ffe`

- Full-ingested work item `github-c10bd0ceb7090dd5898f` at exact SHA `a3b0ffe7931cde179f8b0dfdd5162979adf81683` after serial full reading of all seven required evidence and context paths.
- Added cumulative and commit-qualified sources for the GitHub App-authenticated, CODEOWNER-aware mobile SDK pull-request review digest and Slack routing.
- Preserved the engineering-operations boundary and recorded the 100-PR cap, manual time-zone maintenance, team-CODEOWNER gap, and GNU-runner dependencies.

## [2026-08-27] ingest | GitHub braintree/popup-bridge-android - `popup-bridge@5.3.0`

- Full-ingested work item `github-674c25ce833e37536ebc` at exact SHA `f30654168b997ea1dd95ebc61901582ae00bebb0` after serial full reading of all 44 required evidence paths.
- Added cumulative and package-qualified sources and extended [[braintree-popup-bridge]] with Android Browser Switch, deep-link return handling, WebViewClient wrapping, Venmo detection, and parity with iOS.
- Preserved payment and merchant-eligibility boundaries and recorded the stale SDK floor, lifecycle guide, version banner, and PayPal data-collector APIs.

## [2026-08-27] ingest | GitHub braintree/popup-bridge-ios - `PopupBridge@3.1.0`

- Full-ingested work item `github-5aefbb37c742b17a51ab` at exact SHA `00256b4b8c58367287fe35a442a33cd7c010a94f` after serial full reading of all 38 required evidence paths.
- Added cumulative and package-qualified sources plus [[braintree-popup-bridge]] for iOS WebView popup transport, Venmo app-switch return handling, PayPal/Braintree integration boundaries, and analytics behavior.
- Preserved merchant-eligibility and payment-processing boundaries and recorded the stale podspec/data-collector guidance, privacy-manifest mismatch, and unused message field.

## [2026-08-27] ingest | GitHub stripe/sync-engine - `default-branch@93321ab`
## [2026-11-30] ingest | GitHub stripe/stripe-apps - `default-branch@696d0d9`

- Focused delta from `9b14b71`: Pizzazz Loyalty tier query routing and example tooling changes. Updated the cumulative [[source-github-stripe-apps]] and [[changelog-github-stripe-apps]] without adding source pages or replacing the August history. See [[stripe-log]].


- Full-ingested work item `github-d7a121b45c762cec959d` at exact SHA `93321ab3644d5460213725abe0595247c403eb46` after serial full reading of all 105 required evidence and context paths.
- Added cumulative and commit-qualified sources for Stripe-to-Postgres discovery, backfill, live synchronization, destination/state handling, and Temporal orchestration.
- Preserved the experimental trusted-network boundary, unauthenticated internal query endpoint, active-fork separation, partial-stream failure behavior, and documentation drift.

## [2026-08-26] ingest | GitHub adyen/adyen-wechatpay-ios - `AdyenWeChatPayInternal@2.2.0`

- Full-ingested work item `github-3da269c833aa3c1fde17` at exact SHA `1127f793854d8624dbe6741d5c42be39dadd4f93` after serial full reading of all 14 required evidence paths.
- Added cumulative and package-qualified sources plus [[adyen-wechatpay-ios-wrapper]] for Tencent SDK `2.0.4` packaging, iOS 12, native app handoff, and public payment request/response interfaces.
- Preserved the binary, independently versioned Adyen iOS, merchant eligibility, and server-authoritative payment-status boundaries, plus the simulator contradiction requiring physical-device testing.

## [2026-08-25] ingest | GitHub adyen/adyen-magento2 - `adyen/module-payment@11.0.0`

- Full-ingested work item `github-f9bb5a2b85a6fd26d4e8` at exact SHA `4206983499d829ef695185ac78af06b9bdfe96c6` after serial full reading of all 206 required evidence and context paths.
- Added cumulative and package-qualified sources plus [[adyen-magento2]] for Adobe Commerce checkout, modifications, vault, webhooks, gift cards, POS Cloud, and Giving.
- Preserved exact compatibility and dependency boundaries and recorded two implementation caveats without claiming unverified production impact.

## [2026-08-25] ingest | GitHub adyen/adyen-sdk-automation - `default-branch@2f180b9`

- Full-ingested work item `github-8048e778dfc5ff78b746` at exact SHA `2f180b958babc6bbd6f0b6b73d7e4c6feefe256e` after serial full reading of all 49 required evidence and context paths.
- Added cumulative and commit-qualified sources plus [[adyen-sdk-automation]] for seven-language OpenAPI generation, service/version inventory, CI provenance, and validated release-note tooling.
- Preserved downstream package ownership and merchant-eligibility boundaries; retained four production workflow files as an exact-SHA supplement while excluding their tests.

## [2026-08-24] ingest | GitHub paypal/paypal-php-server-sdk - `paypal/paypal-server-sdk@2.4.0`

- Full-ingested work item `github-26220457423a12b6b561` at exact SHA `b6be767b759ac3e3ad1d32dde7143a0927f5892b` after serial review of all 64 required evidence paths and the complete 689-entry snapshot manifest.
- Replaced the unpinned `2.2.0` stub with cumulative and package-qualified `2.4.0` sources covering five controllers, OAuth, configuration, checkout, vault, reporting, and subscriptions.
- Preserved package eligibility boundaries, missing `2.4.0` release attribution, license metadata conflict, and PHP-specific evidence without overwriting historical findings.

## [2026-08-23] ingest | GitHub braintree/braintree_ruby - `braintree@4.40.0`

- Full-ingested work item `github-23d59ffe8258788624b8` at exact SHA `1217992763cc13f33dbd8b6c51ad2ae058ddd2a8` after serial full reading of all 204 required evidence paths.
- Added cumulative and package-qualified sources for the Ruby server SDK covering client tokens, vaulting, transactions and idempotency, PayPal/Venmo, 3DS, subscriptions, webhooks, runtime, and errors.
- Preserved checkout scope, exact-release security findings, experimental customer-recommendation boundaries, and the missing Ruby `preferredPaymentMethodToken` field versus retained Node and PHP baselines.

## [2026-08-21] ingest | GitHub paypal/paypal-sdk-release - `@paypal/sdk-release@5.0.569`

- Full-ingested work item `github-7afbbbad6ed794ece5d5` at exact SHA `71e5116c56355a60bc8af337720116047d4d6ab8` after serial full reading of all 14 required evidence paths.
- Added cumulative and package-qualified sources for the twelve-component browser SDK bill of materials, wrapper entry point, dependency upgrade controls, npm publication, production deployment, activation, and SDK-logo CDN gate.
- Preserved repository ownership and evidence boundaries: release composition is not merchant eligibility or component behavior, Checkout Components `5.0.428` is newer than the local `5.0.425` component snapshot, transitive lockfile/CDN artifacts require a supplement, and the documented activation command is absent from the package scripts.

## [2026-08-21] ingest | GitHub stripe/stripe-js — `@stripe/stripe-js@9.14.0`

- Delta-ingested work item `github-f4acbaae53defd3b2074` at exact SHA `8daa6fad5d318aa9e18aa0e1833e4249c08e4682` after serial full reading of all 15 required evidence paths.
- Added updateable wallet email and phone requirements, embedded Payment Element and beta Express Checkout Custom Payment Method typing, and dynamic custom-method availability keys.
- Recorded the Embedded Checkout dynamic-shipping deprecation, unfinished upstream release-note template, beta availability boundary, and unchanged source count while preserving all earlier release findings.

## [2026-08-21] ingest | GitHub stripe/stripe-js — `@stripe/stripe-js@9.13.0`

- Delta-ingested work item `github-db5e3553fa18c09a0d75` at exact SHA `1a6a2c6dc4fd25ccd0c52f42136ee98776f0c2f5` after serial full reading of all 12 required evidence paths.
- Preserved the cumulative v8.11.0 and v9.12.1 knowledge while adding Checkout Form `promotionCodeCollection` display control and the explicit Payment Element updateable-option subset.
- Recorded the server-side `allow_promotion_codes` prerequisite, the creation-only `wallets` boundary, and the Stripe-hosted runtime evidence limit; source count is unchanged.

## [2026-08-20] ingest | GitHub Adyen/adyen-php-api-library `30.0.2`

- Full-ingested work item `github-1ef004e332164a8359d6` at exact SHA `6ef96571834bc460201df8aea8c89882b2043cd8` after serial review of all 450 required evidence paths.
- Added cumulative and package-qualified sources plus [[adyen-php-api-library]] for Checkout API v71, classic Payments and Recurring APIs v68, tokenization webhooks, transport, and signature helpers.
- Preserved the checkout-focused evidence boundary, live-prefix requirement, and stale `SECURITY.md` support-table contradiction.

## [2026-08-19] ingest | GitHub Adyen/adyen-3ds2-ios `2.4.4`

- Full-ingested work item `github-b8f0d09e7fd89635c59f` at exact SHA `00862adbc079d0be943666a4ad2523deb31f9546` after serial review of all 32 required evidence paths.
- Added cumulative and package-qualified sources plus [[adyen-3ds2-ios-sdk]] for the delegated native transaction and challenge runtime.
- Preserved the binary implementation boundary, API-version caveat, selected framework-slice scope, privacy declarations, and upstream warning-class documentation defect.

## [2026-08-19] ingest | GitHub Adyen/adyen-3ds2-android `2.2.27`

- Full-ingested work item `github-ddb53c093685674310ef` at exact SHA `de845e67488b6aecb1ff57ea7908b662f5ee2d40` after serial review of all 69 required evidence paths.
- Added cumulative and package-qualified sources plus [[adyen-3ds2-android-sdk]] for the delegated native transaction and challenge runtime.
- Preserved the public-documentation boundary and explicit gaps for the missing Data Safety Guide, missing `2.2.27` compatibility row, and conflicting cleanup wording.

## [2026-08-17] ingest | GitHub paypal-examples/v6-web-sdk-with-braintree-sdk-sample-integration `main@f1c7123`

- Full-ingested work item `github-ff388d21d0a8282ef393` at exact SHA `f1c712374f674ce6f0b2683f105871dcb969d2d7` after serial review of all 74 required evidence and shared-context paths.
- Added cumulative and commit-qualified sources for Braintree Web/React/Node examples covering one-time payment, shipping updates, vaulting, billing agreements, Pay Later/Credit, and Messages.
- Preserved the sample-versus-production boundary: client-controlled amounts, per-request customer creation, sandbox-only server configuration, and no implemented Venmo payment session.

## [2026-08-16] ingest | GitHub paypal-examples/paypal-ios-sdk-demo-app `main@047a50e`

- Full-ingested work item `github-523453a8a9fad6afdf6f` from all 30 required evidence paths at exact SHA `047a50ec97d9881af84ca3fb03d1d23e859a86f4`.
- Added cumulative and commit-qualified sources for SwiftUI PayPal/card checkout and a separate hosted Payment Link path compatible with PayPal iOS SDK `>=2.0.0,<3.0.0`.
- Preserved the absent native Venmo flow, unresolved SDK patch, README/code gaps, sample defects, and return-URL-versus-settlement distinction.

## [2026-08-16] ingest | GitHub paypal-examples/paypal-android-sdk-demo-app `main@d1137d5`

- Full-ingested work item `github-71f4eb08ef220f23aba9` from all 44 required evidence paths at exact SHA `d1137d5daa3a3befdcf6c72e6a1e8144bf765ba2`.
- Added cumulative and commit-qualified sources for Jetpack Compose PayPal/card checkout and a separate hosted Payment Link path using PayPal Android SDK `2.3.0`.
- Preserved the absent native Venmo flow, incomplete 3DS branch, example server boundary, and return-URI-versus-settlement distinction.

## [2026-08-15] ingest | GitHub stripe/link-cli `@stripe/link-cli@0.13.0`

- Full-ingested work item `github-62b2da34c81f87c986c9` at exact SHA `d540389e030d0f475a6b85cd64ccaf978ff498ac` after serial full reading of all 110 required evidence paths.
- Added cumulative and package-qualified sources plus the [[stripe-link-cli]] concept for Link wallet authentication, approval-gated virtual cards, SPT/MPP, Link Pay Token, MCP, and financial insights.
- Preserved the consumer-wallet, US-account, private-SDK, disabled-command, one-time-token, security, and stale skill-version metadata boundaries; isolated the exact `0.13.0` release changes from the broader initial baseline.

## [2026-08-15] ingest | GitHub Metronome-Industries/ai `main@59193aa`

- Full-ingested work item `github-5b78ff7871557dec5f21` at exact SHA `59193aabd9c43cca32f320d6f68f5d63d04034d4` after serial full reading of the complete 44-path packet.
- Added cumulative and commit-qualified sources for Metronome integration, catalog, contract, PLG, CSM, and Stripe usage-billing migration agent workflows.
- Preserved the agent-instruction evidence boundary and explicit conflicts in numeric properties, rates, endpoint naming, and migration examples.

## [2026-08-15] ingest | GitHub stripe/stripe-php `stripe-php@21.2.0`

- Full-ingested work item `github-0ff215c1739732ae4751` at exact SHA `edf8118f0b96d69f06f372da9168d613d1aed072` after serial full reading of all 470 required evidence paths.
- Added cumulative and package-qualified sources plus the [[stripe-php-sdk]] concept for PHP client services, request encoding, retries/idempotency, webhooks, Checkout, billing, and Terminal.
- Preserved package/API version boundaries and restricted the v21.2.0 `WithoutVerification` helpers to previously verified or trusted event payloads.

## [2026-08-14] ingest | GitHub stripe/stripe-cli `stripe-cli@1.50.0`

- Full-ingested work item `github-feef8fcc377f52acf591` at exact SHA `a6f40658b99e4142fd63b2e4b560aa9c7ae337b1` from all 147 required evidence paths.
- Added cumulative and package-qualified sources plus the [[stripe-cli]] concept for API commands, fixtures, triggers, local webhook forwarding, authentication contexts, and telemetry.
- Kept fixture examples separate from canonical API guarantees and isolated the exact `1.50.0` change to agent-identity telemetry.

## [2026-08-13] ingest | GitHub stripe/ai `main@1953b6c`

- Full-ingested work item `github-39ab9debac014faec1c5` at exact SHA `1953b6cce7344d880a054c42b8dd21ca3e50ebd5` after serial full reading of all 212 required evidence paths.
- Added cumulative and package-qualified sources for Stripe LLM token billing, MCP, agent toolkits, agent skills/plugins, and integration benchmarks.
- Preserved private-preview, unsupported-tool-calling, fire-and-forget delivery, remote-service dependency, and repository contradiction boundaries.

## [2026-08-13] ingest | GitHub braintree/braintree-android-drop-in `drop-in@6.17.0`

- Full-ingested work item `github-64aa2131b6b057d2f41c` at exact SHA `da8a702bb37e3a4567e5ba4dd8cbc2257acc37c7` after serial review and hash audit of the complete 168-path retained packet.
- Added independently versioned cumulative and package-qualified sources for the prebuilt Android payment-selection UI, nonce handoff, cards, PayPal, Venmo, Google Pay, vaulting, 3DS, device data, and redirects.
- Preserved its Braintree Android `4.50.0` dependency boundary instead of attributing separately collected `braintree-android@5.30.0` modular behavior to Drop-in.

## [2026-08-13] ingest | GitHub braintree/braintree-ios-drop-in `BraintreeDropIn@9.14.0`

- Full-ingested work item `github-92242b9e450d596215e2` at exact SHA `d951d104ac960188824bda191be2f57c57351a31` after serial review and hash audit of the complete 203-file retained capsule.
- Added independently versioned cumulative and package-qualified sources for the prebuilt iOS payment-selection UI, nonce handoff, cards, PayPal, Venmo, Apple Pay, vaulting, 3DS, and device data.
- Preserved its `braintree_ios` 5.27.0 dependency boundary instead of attributing separately collected `braintree-ios@7.9.0` modular behavior to Drop-in.

## [2026-08-13] ingest | GitHub paypal/paypal-messages-android `develop@0424354`

- Delta-ingested work item `github-fed285eccd42cc9507d5` across exact SHAs `1d2238c` to `0424354`; only `README.md` changed.
- Added the Braintree-only documentation policy while keeping released `paypal-messages-android@1.3.0` SHA `f1aa138` as a separate evidence line.
- Updated the cumulative source, changelog, PayPal company/index/log, Android and Pay Later concepts, and the cross-platform analysis. No source count changed.

## [2026-08-13] ingest | GitHub paypal/paypal-messages-ios `develop@fdd1868`

- Delta-ingested work item `github-63997abe9a7d60c5179b` across exact SHAs `432d6b8` to `fdd1868` after confirming that only `README.md` changed.
- Added the untagged Braintree-only documentation policy: merchants need a Braintree account and Braintree SDK integration, and PPCP SDK integrations are unsupported.
- Kept `paypal-messages-ios@1.2.0` as released history; `fdd1868` is not represented as a semantic release or code-level compatibility change.
- Updated the cumulative source, changelog, PayPal company/index/log, and existing Pay Later and iOS SDK concepts. No source count changed.

## [2026-08-12] analysis | PayPal Messages iOS `1.2.0` vs Android `1.3.0`

- Compared the independently versioned exact-SHA mobile Messages baselines without merging their source histories.
- Established the shared promotional-only product boundary, platform integration differences, and version-aware query path through each source page and changelog.
- Recommended iOS as the stronger baseline and kept Android in sandbox/controlled-pilot scope because of its repository warning and exact-source callback, configuration, and shared-state risks.
- Corrected the iOS source: `setConfig` does not replace environment or partner identity fields at `1.2.0`.

## [2026-08-12] ingest | GitHub paypal/paypal-messages-android `paypal-messages-android@1.3.0`

- Full-ingested work item `github-39a4005f41fbb0234224` at exact SHA `f1aa138cc6822cc11d68ac4bfdee3cf183aedbc2` after serial review of all 126 required paths.
- Migrated the April source into the canonical PayPal/GitHub hierarchy and added a package-qualified changelog for native rendering, configuration, modal behavior, callbacks, caching, analytics, localization, and branding.
- Preserved the development/sandbox warning, non-working Jetpack guidance, callback/environment/shared-state risks, and release/build/license metadata conflicts instead of treating the stable tag as general-availability proof.
- Preserved the product boundary: Android Messages promotes financing but does not execute checkout payments. PayPal source count increased by one for the new changelog, not for a duplicate repository source.

## [2026-08-12] ingest | GitHub paypal/paypal-messages-ios `paypal-messages-ios@1.2.0`

- Full-ingested work item `github-b94b44c30164dfad8034` at exact SHA `432d6b832714b2615106c3f2a748ac61654d8bbd` after serial review of all 69 required paths.
- Migrated the April source for the same exact SHA into the canonical PayPal/GitHub hierarchy and added a package-qualified changelog for UIKit/SwiftUI rendering, configuration, merchant-profile caching, modal behavior, callbacks, analytics, localization, and accessibility.
- Preserved the legacy raw stub and increased PayPal's source count by one for the new changelog, not for a duplicate repository source.
- Preserved the product boundary: this SDK presents Pay Later and PayPal Credit promotions but does not execute checkout payments; public offer types do not prove merchant or buyer eligibility.

## [2026-08-12] ingest | GitHub Metronome-Industries/metronome-node `@metronome/sdk@3.10.0`

- Full-ingested work item `github-f8e02889b5caf0809fc7` at exact SHA `f8ac11210fbca9616a220e82ea82ac1d340ea2df` from the complete 103-path retained SDK capsule.
- Established the cumulative Node/TypeScript SDK source and package-qualified changelog for runtime support, transport, retries, pagination, generated API resources, usage ingestion, contracts, pricing, billing providers, and webhook verification.
- Added exact `3.10.0` field changes and preserved the stale `api.md` Payments listing as a conflict with the source tree and `3.7.0` removal history.

## [2026-08-12] ingest | GitHub paypal/postman-collections `default-branch@7f7240a`

- Full-ingested work item `github-28afa4b70001aa3c42da` at exact SHA `7f7240ab2d9417a55bf9c68355bf33bf64b1665c` after serial review of the complete 204-request Postman capsule and helper library.
- Migrated the April stub into the PayPal/GitHub hierarchy and added cumulative and commit-qualified sources for Checkout Flows, Public APIs, and Partner APIs.
- Added focused checkout, vault, subscription, and Payment Resources workflow evidence while preserving the workspace-backup, example-only, and limited-release boundaries.

## [2026-08-12] ingest | GitHub adyen/adyen-postman `default-branch@ecb2907`

- Full-ingested work item `github-ab2d0a488d97d9590b4c` at exact SHA `ecb2907c79a0aef2208aa2796a2bd0fc8ffd0cd7` after serial review of the complete Postman capsule.
- Added cumulative and commit-qualified sources for Checkout v72, Recurring v68, BIN Lookup v54, Test Card v1, and 82 Terminal API examples.
- Created the Adyen Terminal API concept, corrected the legacy recurring boundary, and updated the Adyen company, provider index, and provider log.

## [2026-08-11] ingest | GitHub braintree/graphql-api `default-branch@3a89f42`

- Full-ingested work item `github-d36f782cded039bfef90` at exact SHA `3a89f427466a0a978dbfcfd953913f4e76c3264a` after serial review of the complete schema, changelog, README, manifest, and Braintree context.
- Established an independent GraphQL API-contract source and commit-qualified changelog covering checkout, transaction lifecycle, vaulting, PayPal, Venmo, 3DS, and recurring billing.
- Preserved schema presence as contract evidence rather than merchant-enablement or SDK-support proof; updated the Braintree company, provider index, and provider log.

## [2026-08-11] ingest | GitHub paypal/paypal-rest-api-specifications `default-branch@90e8041`

- Full-ingested work item `github-b3918bc2b2c3efa5f7d5` at exact SHA `90e8041ffe02d80c452d2b476bedd59a8d219bdc` after serial review of all 21 required paths and 13 OpenAPI contracts.
- Migrated the legacy source into the PayPal/GitHub hierarchy, added a commit-qualified changelog, and preserved the April raw evidence; the SHA and specification bytes were unchanged.
- Added detailed checkout-contract coverage and corrected OpenAPI versions, Catalog/Subscriptions ownership, and the Orders `payment_type` versus Vault `usage_pattern` boundary.

## [2026-08-10] ingest | GitHub paypal/paypal-typescript-server-sdk `2.4.0`

- Delta-ingested work item `github-8cb8ce44195e817fa27b` at exact SHA `dbdbdd06f18a06d633c66bbc27d7d7a54283e1a3` against the preserved `2.3.0` baseline.
- Added typed `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` order processing and explicit default-base OAuth token requests.
- Kept generated authentication/response documentation, read-only markers, and normalized links separate from product-availability claims; corrected `2.3.0` attribution to its ESM/CommonJS build fix.

## [2026-08-10] ingest | GitHub paypal/paypal-typescript-server-sdk `2.3.0`

- Full-ingested work item `github-ef410a66e2c35433250d` at exact SHA `b37cec58f2cdeecf5b9b7a7c15131cc5f4fff712` after reading all 399 required paths.
- Migrated the legacy TypeScript Server SDK stub to the PayPal/GitHub hierarchy and added a package-qualified changelog.
- Added the five-controller surface, OAuth/configuration defaults, retry boundary, payment-source models, and complete typed subscription lifecycle; corrected the Vault method names.
- Kept `2.3.0` feature attribution unresolved because its release notes are unavailable and the retained upstream changelog stops at `2.2.0`.

## [2026-08-09] ingest | GitHub paypal/paypal-sdk-logos `default-branch@4c39c1e`

- Full-ingested work item `github-459cb24ea09ef7b97664` at exact SHA `4c39c1ec50b15dde3af99b524fb24ec8aa9fa11b` from a hash-verified 105-file public-source capsule.
- Preserved the exact `2.3.3` generated-SVG baseline, migrated the cumulative source into the PayPal/GitHub hierarchy, and added a separate changelog through package `2.3.7`.
- Added rendering, versioned CDN, color fallback, rebrand/badge, release-process, evidence-boundary, and trademark-license findings without changing payment concepts.

## [2026-08-09] ingest | GitHub braintree/braintree_node `3.39.0`

- Full-ingested `braintree@3.39.0` from work item `github-a3e31c47bd77ac327a7b` at exact SHA `7a9270aaf31eb87819add64a768652243f90007c` after reading and hash-verifying all 173 required paths.
- Established the cumulative Node.js server SDK source and package-qualified changelog for gateway transport, client tokens, vaulting, transaction lifecycle, PayPal/Venmo, 3DS, subscriptions, webhooks, and errors.
- Isolated exact `3.39.0` additions from the broader cumulative baseline and updated the Braintree company, provider index, and provider log.

## [2026-08-09] ingest | GitHub Adyen/adyen-web `6.42.0`

- Delta-ingested `@adyen/adyen-web@6.42.0` from work item `github-b307f27febbff4df8e80` at exact SHA `1e157f8bc62b9519d68becedd9c1267180810e77`.
- Added Drop-in payment-list analytics, partial US billing-address validation, and internal 3DS2 iframe permissions for WebAuthn and SPC while preserving both 6.41.x layers.
- Updated the cumulative source, package-qualified changelog, Adyen company summary, provider index, and provider log without changing source count.

## [2026-08-09] ingest | GitHub Adyen/adyen-web `6.41.1`

- Delta-ingested `@adyen/adyen-web@6.41.1` from work item `github-60b7545cc0ad3999d886` at exact SHA `c98ea8a7fe3c504075509755a0eda2264042d076`.
- Preserved the `6.41.0` baseline and added OpenInvoice focus isolation, Enter-key submission protection, IME address-input handling, internal BIN lookup typing, and dependency updates.
- Updated the cumulative source, package-qualified changelog, Adyen company summary, provider index, and provider log without changing source count.

## [2026-08-08] ingest | GitHub stripe/stripe-node `22.4.0`

- Full-ingested work item `github-e923ffd86b6fd634a620` at exact SHA `57626dcdfb94164fc9f112dfaa3c57aec5130e4f` and migrated the legacy root source into the Stripe/GitHub hierarchy.
- Preserved the validated `22.1.1` baseline, added a package-qualified changelog, and advanced the retained package/API baseline to `stripe@22.4.0` / `2026-07-29.dahlia`.
- Recorded checkout, future-usage, billing, refund, webhook, retry/idempotency, TypeScript-versioning, and evidence-boundary findings, including the README/source retry-default contradiction.
- Updated the Stripe Node concept, company page, provider index, and provider log; source count increased by one for the new changelog.

## [2026-08-08] ingest | GitHub paypal/paypal-js React `10.3.0`

- Delta-ingested `@paypal/react-paypal-js@10.3.0` from work item `github-9ce02cb999656064a1a6` at exact SHA `1ce6b30db4b7bcec8177a0c25aaf6408c6d523f2`.
- Added server eligibility merchant-origin request typing, the release-noted Google Pay payments-flow impact, and response-body error diagnostics while preserving all prior package history.
- Updated the cumulative source, changelog, PayPal Google Pay concept, company summary, provider index, and provider log without changing source counts.

## [2026-08-05] ingest | GitHub paypal-examples/paypal-sdk-server-side-integration - `default-branch@5409a3b`

- Full serial ingest of `github-849ba0a66c8ae04ad9da` from exact SHA `5409a3b9c0b6d0049fc3be9386092759fd6a1d5c` after reading and hash-verifying all 41 required paths.
- Established a cumulative historical source and separate commit-qualified changelog for the September 2023 JS SDK 5.1.x sample.
- Added server-side Orders, partner attribution, Hosted Fields, shipping, and subscription create/activate/revise evidence to existing PayPal concepts.
- Preserved material sample defects and kept current PayPal documentation plus the newer v6 sample authoritative.

## [2026-08-04] ingest | GitHub paypal-examples/v6-web-sdk-sample-integration - `default-branch@b5f2df2`

- Full serial ingest of `github-6403ae7181617adc4020` from exact SHA `b5f2df209b0bfd10b1a3cde600088ddf21e43523` after reading and hash-verifying all 262 required paths.
- Preserved the legacy `dd9ef8a` review, migrated the cumulative source to the PayPal/GitHub hierarchy, and created a separate commit-qualified changelog.
- Added current HTML, React, Node, Fastlane, wallet, vault, subscription, and expanded local-method sample evidence while retaining merchant eligibility as an external boundary.
- Recorded the contradiction between universal local-method auto-completion guidance and six explicit-capture implementations.

## [2026-08-02] ingest | GitHub Adyen/adyen-node-api-library - `@adyen/api-library@32.0.0`

- Full serial ingest of `github-2957d7d341f9f6cb5ecc` from exact SHA `99d1a0cf69c8660952baffd1437b00aae2fa4f23` after reading and hash-verifying all 548 packet paths plus the approved notification supplement.
- Established the cumulative Node.js server SDK source and package-qualified changelog for Checkout API v72 and Cloud Device API v1.
- Recorded client transport, idempotency, Checkout and recurring operations, payment notifications, webhook HMAC, Cloud Device migration, and encrypted Nexo handling.
- Isolated exact `32.0.0` breaking fields, new authorization-adjustment data, Cloud Device services, and security fixes from broader cumulative behavior.
- Created the Adyen Node.js API Library concept and updated the Adyen company and provider index.

## [2026-08-02] ingest | GitHub Adyen/adyen-react-native - `@adyen/react-native@2.12.0`

- Full serial ingest of `github-43baf5daaf3a92e79a79` from exact SHA `2912c913266b2d1df73882980303b563ea04ab63` after reading and hash-verifying all 304 required evidence files.
- Established the cumulative React Native wrapper source and package-qualified changelog from the complete 301-file capsule plus release and snapshot records.
- Recorded Drop-in, Components, Sessions and advanced server callbacks, embedded CardView, actions, wallets, platform setup, and native dependency boundaries.
- Isolated exact `2.12.0` PayByBank, Apple Pay capability, lifecycle-fix, and dependency changes from broader cumulative wrapper behavior.
- Created the Adyen React Native SDK concept and updated the Adyen company and provider index.

## [2026-08-01] ingest | GitHub Adyen/adyen-android - `adyen-android@5.20.0`

- Full serial ingest of `github-b241eb5a8bcbadf2be62` from exact SHA `5314fad1389a8def9d8e3377f27f7405e303faba`.
- Established the cumulative native Android source and package-qualified changelog from the complete 1,199-file capsule plus release and snapshot records.
- Recorded Drop-in, Sessions, View and Compose Components, cards and encryption, partial payments, actions, local payment methods, analytics, and delegated dependency boundaries.
- Isolated exact `5.20.0` scope to compile and target SDK 36; broader SDK architecture remains cumulative baseline knowledge.
- Created the Adyen Android SDK concept, added Android dual-brand evidence, and updated the Adyen company and provider index.

## [2026-08-01] ingest | GitHub Adyen/adyen-ios - `adyen-ios@5.25.1`

- Full serial ingest of `github-0f505b736a8fbe7628ca` from exact SHA `5f6779b31299e3067de3a5279a816f3b8d2fbdf3`.
- Established the cumulative native iOS source and package-qualified changelog from the complete 686-file capsule plus release and snapshot records.
- Recorded Drop-in and Components, Session and advanced server flows, cards and encryption, Apple Pay, stored and partial payments, actions, native app handoffs, analytics, privacy, and delegated dependency boundaries.
- Isolated exact `5.25.1` scope to the cross-platform Component form-layout fix; broader SDK architecture remains cumulative baseline knowledge.
- Created the Adyen iOS SDK concept and updated the Adyen company and provider index.

## [2026-08-01] ingest | GitHub braintree/braintree_ios - `braintree-ios@7.9.0`

- Full serial ingest of `github-2968099ae6a7549cd6a9` from exact SHA `4e987ca19f03b65a0d303b4c3ec95e0c723be971`.
- Established the cumulative iOS source and package-qualified changelog from the complete 285-file bounded capsule plus release and snapshot manifests.
- Recorded modular authorization/nonce architecture, PayPal checkout and vault, separate Venmo app/browser and multi-use vaulting, Apple Pay, cards, 3DS, Shopper Insights, UI components, and merchant-server boundaries.
- Isolated exact `7.9.0` scope to the BraintreeUIComponents iOS 16 target correction; broader v7 migration findings remain cumulative context.
- Created the Braintree iOS SDK concept and updated the Braintree company and provider index.

## [2026-08-01] ingest | GitHub braintree/braintree_android - `braintree-android@5.30.0`

- Full serial ingest of `github-8bf8fabdfdc1687790bd` from exact SHA `51f183a48557d0fd00eefa541712df0c4f21ee28`.
- Established the cumulative Android source and package-qualified changelog from the complete 388-file bounded capsule.
- Recorded native request/launcher/result and nonce architecture, cards, 3DS, PayPal checkout/vault, separate Venmo app/browser and multi-use vault behavior, Shopper Insights, and payment-method enablement boundaries.
- Isolated exact `5.30.0` changes: public suspend APIs, Visa Checkout removal and deprecation, Android API 37 build targets, and PayPal/Venmo button sizing.
- Created the Braintree Android SDK concept and updated the Braintree company and provider index.

## [2026-07-31] ingest | GitHub paypal/paypal-android - `paypal-android@2.3.0`

- Full serial ingest of `github-c2ebe224d536e16acded` from exact SHA `d69a2fad7a96155e71f2681dc7cbfa9957fff544`.
- Migrated the legacy listener-era source into the canonical PayPal/GitHub hierarchy and added a package-qualified changelog while preserving the older findings.
- Recorded the complete 242-file bounded capsule: v2 callback and finish APIs, card and PayPal checkout/vault flows, 3DS, process recovery, buttons, fraud data, demo server orchestration, build metadata, and resources.
- Isolated the exact `2.3.0` asynchronous checkout-start callback from broader v2 migration and cumulative `2.0.1`-`2.2.0` behavior.
- Confirmed that the retained source exposes no native Venmo integration and updated the PayPal company, Android SDK, Vault concept, and provider index without changing source count.

## [2026-07-31] ingest | GitHub paypal/paypal-ios - `paypal-ios@2.0.1`

- Full serial ingest of `github-5c8c7287ce91fe6f34c2` from exact SHA `2008a6de7c00a2ae53c669932d5fb19674c35b1e`.
- Migrated the legacy delegate-era source into the canonical PayPal/GitHub hierarchy and added a separate package-qualified changelog while preserving the older findings.
- Recorded the complete 145-file bounded capsule: v2 `Result` and async APIs, card and PayPal checkout/vault flows, 3DS, buttons, fraud data, privacy manifests, demos, and build metadata.
- Isolated the exact `2.0.1` deep-link cancellation fixes from the broader `2.0.0` delegate-to-Result migration.
- Confirmed that the native checkout and button funding-source enums do not expose Venmo, and updated the PayPal company, iOS SDK, Vault concept, and provider index without changing source count.

## [2026-07-31] ingest | GitHub stripe/stripe-ios - `stripe-ios@26.4.1`

- Full serial ingest of `github-7ecc6c2199897656ffe3` from exact SHA `d9252fd0a4a6d369fa45bb06f74c4e818c914f91`.
- Migrated the legacy v25.14.0 source into the canonical Stripe/GitHub hierarchy and added a separate package-qualified changelog while preserving prior findings.
- Recorded the bounded 259-file capsule: PaymentSheet, FlowController, Embedded Payment Element, CustomerSheet, Apple Pay, low-level Intent and 3DS APIs, Connect, Identity, Financial Connections, Issuing, Crypto Onramp, build metadata, and example flows.
- Isolated the exact v26.4.1 Alipay false-failure fix from the iOS 15 major-version boundary and broader v25.15-v26.4 context.
- Updated the Stripe company, iOS SDK concept, and provider index without changing repository-source count.

## [2026-07-31] ingest | GitHub stripe/stripe-android - `stripe-android@23.13.1`

- Full serial ingest of `github-d17bdc90cb232420fcbc` from exact SHA `dc874ce7c62dd433664ec4e312efeb9300c21795`.
- Migrated the legacy v23.8.0 source into the canonical Stripe/GitHub hierarchy and added a separate package-qualified changelog while preserving prior findings.
- Recorded the bounded 52-file capsule: PaymentSheet, FlowController, Embedded Payment Element, direct Intent and Google Pay APIs, Connect, Identity, Financial Connections, Crypto Onramp, BNPL messaging, card scanning, build metadata, and example flows.
- Isolated the exact v23.13.1 Alipay test-mode reconciliation fix from broader baseline and cumulative v23.9-v23.13 knowledge.
- Updated the Stripe company, Android SDK concept, and provider index without changing repository-source count.

## [2026-07-30] ingest | GitHub stripe/stripe-react-native — `@stripe/stripe-react-native@0.72.0`

- Full serial ingest of `github-a9880c38e9e3a0e271a3` from exact SHA `e752a71aec30a0ed88e605345cff3ad74053b623`.
- Migrated the legacy v0.65.1 source into the canonical Stripe/GitHub hierarchy and added a separate package-qualified changelog while preserving the old findings.
- Recorded the complete 250-file retained capsule: TypeScript API, Android and iOS bridges, PaymentSheet, Embedded Payment Element, CustomerSheet, Platform Pay, Connect embedded components, crypto onramp, examples, and stories.
- Isolated the exact v0.72.0 changes from broader baseline knowledge: native iOS/Android SDK upgrades and explicit private-preview Link SetupIntent confirmation after payment-method selection.
- Updated the Stripe company, React Native SDK concept, and provider index without changing source count.

## [2026-07-30] ingest | GitHub stripe/react-stripe-js — `@stripe/react-stripe-js@6.8.0`

- Full serial ingest of `github-d784ed22413ba025c631` from exact SHA `a742a105cdf297aa28f87bac5292c27a60defad3`.
- Preserved the legacy v6.3.0 manual capsule while establishing the canonical cumulative source and package-qualified changelog from the complete 49-file required-reading set.
- Separated the exact beta Terms Element release note from broader baseline findings: standard and Checkout providers, provider-specific hooks, Embedded Checkout, Issuing components, SSR behavior, lifecycle, and peer compatibility.
- Updated the Stripe company, Elements and Checkout concepts, and provider index; source count increased from 649 to 650.

## [2026-07-30] ingest | GitHub stripe/stripe-js — `@stripe/stripe-js@9.12.1`

- Full serial ingest of `github-82cea027945f7df14795` from exact SHA `43d35b1b0e324475ea9f9cb867ad2c4e7dabe3f8`.
- Preserved the v8.11.0 baseline and added the cumulative v8-to-v9 transition from the complete 79-file `dahlia` capsule.
- Separated the 9.12.1 Parcel dependency patch note from major-version findings: Checkout entrypoint reshaping, beta Form SDK, expanded Elements and Checkout state, removed typed Source helpers, and Shared Payment Token next-action typing.
- Updated the Stripe company, Elements and Checkout concepts, provider index, and dated Clover contradiction warning without changing source count.

## [2026-07-30] ingest | GitHub stripe/stripe-js — `@stripe/stripe-js@8.11.0`

- Full serial ingest of `github-cb3904e11eff1c98f76d` from exact SHA `d7bbb144b783287300ff7e63aec7c8133b52460e`.
- Established the cumulative Stripe JS source and package-qualified changelog from the complete 77-file `clover` capsule.
- Recorded the Stripe-hosted runtime boundary, standard and `/pure` loader behavior, server-null and retry semantics, Elements and Checkout contracts, and broad public TypeScript surface.
- Updated Stripe company, Elements and Checkout concepts, and provider index; source count increased from 647 to 649.

## [2026-07-28] ingest | GitHub braintree/braintree-web-drop-in - `1.47.0`

- Full serial ingest of `github-88d13a8f0c219387aab4` from exact SHA `ec1c7c533c2e878545f2b25505c56b7e22dc1c17`.
- Established the independent Drop-in cumulative source and package-qualified release ledger from the complete 86-file capsule.
- Recorded prebuilt payment views, vaulted methods, 3DS, fraud data, localization, output-sanitization changes, and the pinned `braintree-web@3.123.2` boundary.
- Added the scheduled deprecation/unsupported milestones and migration direction; updated the Braintree company, concept catalog, provider index, and provider log.

## [2026-07-28] ingest | GitHub braintree/braintree-web — `3.144.0`

- Full serial ingest of `github-236dd1f1ac8a3f30f537` from exact SHA `41460fba05c1ea1222e795b36a10765a6699b8e7`.
- Preserved the `3.143.0` cumulative baseline and added PayPal View/Edit Funding Instrument, expanded PayPal Checkout v6 session options, and resilient Venmo creation.
- Recorded the exact comparison boundary: 319 byte-identical files, 10 changed files, and one added Edit FI story.
- Updated the Braintree company, cumulative source, release ledger, two existing concepts, provider index, and provider log without changing source count.

## [2026-07-28] ingest | GitHub braintree/braintree-web — `3.143.0`

- Full serial ingest of `github-1ab2662d292502a53058` from exact SHA `bae582d791026c143abb91c3bdcada92b8c060f6`.
- Established the first Braintree cumulative source and package-qualified release ledger from the complete 329-file capsule.
- Recorded Hosted Fields, 3D Secure, PayPal Checkout v6, Venmo, wallets, local and bank methods, risk data, Payment Ready, and delegated runtime boundaries.
- Created the Braintree company, concept, provider index, and provider log; extended the PayPal/Braintree integration concept with independent Braintree Web evidence.

## [2026-07-26] ingest | GitHub Adyen/adyen-web — `6.41.0`

- Full serial ingest of `github-9f56dfbe62e4e84b03c7` from exact SHA `b19eec7054340a1526c87d450fd7dfff75794ed9`.
- Established the first Adyen cumulative source and package-qualified release ledger from the complete 219-file capsule.
- Recorded Drop-in and Components architecture, Sessions configuration authority, card funding-source behavior, 3DS2 validation, accessibility, analytics exclusions, and the PayPal Fastlane dependency boundary.
- Created the Adyen company, provider index, and provider log; updated the cross-provider co-badged-cards concept.

## [2026-07-23] ingest | GitHub paypal/paypal-checkout-components — `5.0.425`

- Full serial ingest of `github-f8c98215ba0bd54e6149` from exact SHA `e03bffc45b7a3c7f36346a514f34ebbd168dd403`.
- Preserved the `4.1.47` baseline while adding the accumulated v5 component architecture and exact `5.0.425` bfcache patch.
- Recorded Venmo desktop/QR history, experiment-gated vault-without-purchase behavior, and public Card Fields and Saved Payment Methods interfaces.
- Updated PayPal concepts, company, provider index, and provider log without changing source count.

## [2026-07-23] ingest | GitHub paypal/paypal-checkout-components — `4.1.47`

- Full serial ingest of `github-cba5dcae559e55e8182d` from exact SHA `289055a52c55911417d25082681ac626c4c9d160`.
- Established the independent checkout-components cumulative source and package-qualified release ledger from the complete 90-file capsule.
- Recorded Zoid presentation, merchant callback guards, funding eligibility and ordering, and historical mobile-only secondary Venmo behavior.
- Updated the PayPal Checkout concept, company page, provider index, and root log; source count increased from 159 to 160.

## [2026-07-23] ingest | GitHub paypal/paypal-js — core `10.0.3` and React `10.1.2`

- Full serial ingest of `github-92e87b7fea5fb1703585` from exact SHA `3caece5256428b6b5c713decbaec10ff7d785e9f`.
- Added v6 Venmo save-payment types, removed React's ineffective Apple Pay disabled prop, and added the Messages `TEXT` logo type.
- Updated PayPal vault, Apple Pay, and Pay Later concepts while preserving the unresolved Venmo product-documentation contradiction.
- Updated PayPal company, cumulative source, release ledger, provider index, and provider log without changing source count.

## [2026-07-23] ingest | GitHub paypal/paypal-js — core `10.0.2` and React `10.1.1`

- Full serial ingest of `github-986685252a62505561c4` from exact SHA `3d72ac928b059cffab3c004d83656bd964ff4a1b`.
- Added the core `/sdk-v6` default export condition and recorded the React v5 Storybook relocation to a separate Storybook 10 workspace.
- Preserved all earlier package history and the older immutable story evidence; no payment concept or source count changed.
- Updated PayPal company, cumulative source, release ledger, provider index, and provider log.

## [2026-07-23] ingest | GitHub paypal/paypal-js — core `10.0.1` and React `10.1.0`

- Full serial ingest of `github-ee6197518787f8152774` from exact SHA `59cb2ce64d158ac4f4cabecdd82f7b4191a8dff3`.
- Added core v6 DOM types, legacy Buttons setup-token types, and React Braintree Pay Later, cached eligibility, explicit server environment, Google Pay setup errors, and eligibility lifecycle fixes.
- Preserved v8, v9, and `10.0.0` history; recorded the checkout-with-vault option mismatch between release notes and exact source.
- Updated PayPal company, concepts, cumulative source, release ledger, provider index, and provider log without changing source count.

## [2026-07-23] ingest | GitHub paypal/paypal-js — coordinated `10.0.0` transition

- Full serial ingest of `github-bd7fe849961b5c6b9964` from exact SHA `4bd05aba2f3263f0ea4694140dc71dfe1dd5b429`.
- Ingested package-qualified releases `@paypal/paypal-js@10.0.0` and `@paypal/react-paypal-js@10.0.0` while preserving the v8 and v9 sections.
- Recorded the mandatory v6 `environment` option/prop, endpoint-selection behavior, runtime validation, and v9-to-v10 migration action.
- Updated the PayPal checkout concept, company page, cumulative source, release ledger, provider index, and provider log.

## [2026-07-23] ingest | GitHub paypal/paypal-js — v9 major transition

- Full serial ingest of `github-aa80084a50abf57e06d7` from exact SHA `31eb658ac885a490d38ef34e471c069b0c6e49cb`.
- Ingested package-qualified releases `@paypal/paypal-js@9.8.0` and `@paypal/react-paypal-js@9.3.0` while preserving both v8 baselines.
- Added v9 provider, eligibility, Card Fields 3DS data, Google Pay, and Braintree nonce-flow knowledge; created `wiki/concepts/paypal-braintree-integration.md`.
- Corrected the older v9 summary's automatic-eligibility claim and updated PayPal company, concepts, index, and provider log.

## [2026-07-23] ingest | GitHub paypal/paypal-js — `@paypal/react-paypal-js@8.9.2`

- Full serial ingest of `github-b11f1f62c66a78b84806` from exact SHA `77487d6cea80c2df694166e5d8f5c420cca41e7e`.
- Added the React v8 baseline and Card Fields stale-closure fix to the cumulative source and changelog.
- Updated `wiki/concepts/paypal-expanded-checkout.md`, `wiki/companies/paypal.md`, `wiki/paypal-index.md`, and `wiki/paypal-log.md`.
- The snapshot's `@paypal/paypal-js@9.0.0` is collateral dependency context and remains un-ingested.

## [2026-07-23] ingest | GitHub paypal/paypal-js — `@paypal/paypal-js@8.4.2`

- Full serial ingest of `github-8416828e1141b2d896ea` from exact SHA `702863f91b79d405c571cf75c3d742a82174b46e`.
- Canonical source moved to `wiki/sources/paypal/github/source-github-paypal-js.md`; separate release ledger created at `wiki/sources/paypal/github/changelog-github-paypal-js.md`.
- Updated `wiki/concepts/paypal-checkout.md`, `wiki/companies/paypal.md`, `wiki/paypal-index.md`, and `wiki/paypal-log.md`.
- `@paypal/react-paypal-js@8.9.1` remains collateral snapshot context, not an ingested React release.

## [2026-05-13] ingest | Stripe — Billing Benchmarking (docs.stripe.com/billing/subscriptions/benchmarking)

- Raw: `raw/stripe-billing-benchmarks-2026.md` (51 lines)
- Created: `wiki/sources/source-stripe-billing-benchmarks.md` (source #645)
- Updated: `wiki/concepts/stripe-billing-analytics.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 644→645

## [2026-05-13] ingest | Stripe — Billing Analytics (docs.stripe.com/billing/subscriptions/analytics)

- Raw: `raw/stripe-billing-analytics-2026.md` (212 lines)
- Created: `wiki/sources/source-stripe-billing-analytics.md` (source #644)
- Created: `wiki/concepts/stripe-billing-analytics.md` — MRR definition + 6 growth components, ARPU, LTV, trial conversion, subscriber churn rate, cohort retention, usage metrics, 3 CSV reports
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 643→644

## [2026-05-13] ingest | Stripe — Backdate Subscriptions (docs.stripe.com/billing/subscriptions/backdate)

- Raw: `raw/stripe-subscriptions-backdate-2026.md` (130 lines)
- Created: `wiki/sources/source-stripe-subscriptions-backdate.md` (source #643)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 642→643

## [2026-05-13] ingest | Stripe — Subscription Schedules (docs.stripe.com/billing/subscriptions/subscription-schedules)

- Raw: `raw/stripe-subscriptions-schedules-2026.md` (1170 lines)
- Created: `wiki/sources/source-stripe-subscriptions-schedules.md` (source #642)
- Created: `wiki/concepts/stripe-subscriptions-schedules.md` — phases, dual proration settings, metadata merge rules, direct update auto-split, 10+ use cases, installments, release vs cancel
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 641→642

## [2026-05-13] ingest | Stripe — Migrate to Stripe Tax (docs.stripe.com/billing/taxes/migration)

- Raw: `raw/stripe-billing-taxes-migration-2026.md` (405 lines)
- Created: `wiki/sources/source-stripe-billing-taxes-migration.md` (source #641)
- Updated: `wiki/concepts/stripe-tax.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 640→641

## [2026-05-13] ingest | Stripe — Customer Tax IDs (docs.stripe.com/billing/customer/tax-ids)

- Raw: `raw/stripe-billing-customer-tax-ids-2026.md` (253 lines, 1 CDN image URL preserved — download failed)
- Created: `wiki/sources/source-stripe-billing-customer-tax-ids.md` (source #640)
- Updated: `wiki/concepts/stripe-tax.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 639→640

## [2026-05-13] ingest | Stripe — Collect Taxes for Recurring Payments (docs.stripe.com/billing/taxes/collect-taxes)

- Raw: `raw/stripe-billing-taxes-collect-2026.md` (569 lines)
- Created: `wiki/sources/source-stripe-billing-taxes-collect.md` (source #639)
- Updated: `wiki/concepts/stripe-tax.md` — added source link for Billing tax guide
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 638→639

## [2026-05-13] ingest | Stripe — Integrate with Third-Party Payment Processors (docs.stripe.com/billing/subscriptions/third-party-payment-processing)

- Raw: `raw/stripe-subscriptions-third-party-2026.md` (1027 lines)
- Created: `wiki/sources/source-stripe-subscriptions-third-party.md` (source #638)
- Created: `wiki/concepts/stripe-billing-third-party.md` — own-processor (custom PMs+payment records, 23h window, retry/refund logic) vs out-of-band legacy, limitations, country restrictions
- Updated: `wiki/concepts/stripe-custom-payment-methods.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 637→638

## [2026-05-13] ingest | Stripe — Pause Payment Collection (docs.stripe.com/billing/subscriptions/pause-payment)

- Raw: `raw/stripe-subscriptions-pause-payment-2026.md` (118 lines)
- Created: `wiki/sources/source-stripe-subscriptions-pause-payment.md` (source #637)
- Updated: `wiki/concepts/stripe-subscriptions-pause.md` — added pause payment collection section with 3 behaviors, comparison table, unpausing notes
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 636→637

## [2026-05-13] ingest | Stripe — iDEAL + SEPA Direct Debit Subscription Setup (docs.stripe.com/billing/subscriptions/ideal)

- Raw: `raw/stripe-subscriptions-ideal-2026.md` (1015 lines, 1 image reused)
- Created: `wiki/sources/source-stripe-subscriptions-ideal.md` (source #636)
- Updated: `wiki/concepts/stripe-ideal.md` — added source link
- Updated: `wiki/concepts/stripe-sepa-debit.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 635→636

## [2026-05-13] ingest | Stripe — TWINT Subscription Setup (docs.stripe.com/billing/subscriptions/twint)

- Raw: `raw/stripe-subscriptions-twint-2026.md` (237 lines)
- Created: `wiki/sources/source-stripe-subscriptions-twint.md` (source #635)
- Updated: `wiki/concepts/stripe-twint.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 634→635

## [2026-05-13] ingest | Stripe — Stablecoin Subscription Setup (docs.stripe.com/billing/subscriptions/stablecoins)

- Raw: `raw/stripe-subscriptions-stablecoins-2026.md` (640 lines, 1 image reused)
- Created: `wiki/sources/source-stripe-subscriptions-stablecoins.md` (source #634)
- Updated: `wiki/concepts/stripe-stablecoin-payments.md` — added source link for subscription integration
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 633→634

## [2026-05-13] ingest | Stripe — SEPA Direct Debit Subscription Setup (docs.stripe.com/billing/subscriptions/sepa-debit)

- Raw: `raw/stripe-subscriptions-sepa-debit-2026.md` (1761 lines, 1 image reused)
- Created: `wiki/sources/source-stripe-subscriptions-sepa-debit.md` (source #633)
- Updated: `wiki/concepts/stripe-sepa-debit.md` — added SEPA Subscriptions section (Checkout + Payment Element, delayed notification)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 632→633

## [2026-05-13] ingest | Stripe — Canadian Pre-Authorized Debit (ACSS) Subscription Setup (docs.stripe.com/billing/subscriptions/acss-debit)

- Raw: `raw/stripe-subscriptions-acss-debit-2026.md` (442 lines)
- Created: `wiki/sources/source-stripe-subscriptions-acss-debit.md` (source #632)
- Updated: `wiki/concepts/stripe-acss-debit.md` — added ACSS Subscriptions section (Checkout not supported, no auto-retry, manual default PM, trial SetupIntent)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 631→632

## [2026-05-13] ingest | Stripe — Naver Pay Subscription Setup (docs.stripe.com/billing/subscriptions/naver-pay)

- Raw: `raw/stripe-subscriptions-naver-pay-2026.md` (216 lines)
- Created: `wiki/sources/source-stripe-subscriptions-naver-pay.md` (source #631)
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 630→631

## [2026-05-13] ingest | Stripe — Kakao Pay Subscription Setup (docs.stripe.com/billing/subscriptions/kakao-pay)

- Raw: `raw/stripe-subscriptions-kakao-pay-2026.md` (217 lines)
- Created: `wiki/sources/source-stripe-subscriptions-kakao-pay.md` (source #630)
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 629→630

## [2026-05-13] ingest | Stripe — South Korean Card (KR Card) Subscription Setup (docs.stripe.com/billing/subscriptions/kr-card)

- Raw: `raw/stripe-subscriptions-kr-card-2026.md` (214 lines)
- Created: `wiki/sources/source-stripe-subscriptions-kr-card.md` (source #629)
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added source link for subscription integration
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 628→629

## [2026-05-13] ingest | Stripe — Revolut Pay Subscription Setup (docs.stripe.com/billing/subscriptions/revolut-pay)

- Raw: `raw/stripe-subscriptions-revolut-pay-2026.md` (200 lines)
- Created: `wiki/sources/source-stripe-subscriptions-revolut-pay.md` (source #628)
- Created: `wiki/concepts/stripe-revolut-pay.md` — 3 paths (SetupIntents/Subscriptions API/Checkout), off_session+mandate_data required, structurally identical to Amazon Pay
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 627→628

## [2026-05-13] ingest | Stripe — Pix Subscription Setup (docs.stripe.com/billing/subscriptions/pix)

- Raw: `raw/stripe-subscriptions-pix-2026.md` (1059 lines)
- Created: `wiki/sources/source-stripe-subscriptions-pix.md` (source #627)
- Created: `wiki/concepts/stripe-pix.md` — Pix Automático, Brazil/BRL only, 3 paths, CPF/CNPJ required, mandate_options.amount tip, QR code display, 6 email test scenarios
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 626→627

## [2026-05-13] ingest | Stripe — PayPal Subscription Setup (docs.stripe.com/billing/subscriptions/paypal)

- Raw: `raw/stripe-subscriptions-paypal-2026.md` (994 lines, image reused)
- Created: `wiki/sources/source-stripe-subscriptions-paypal.md` (source #626)
- Created: `wiki/concepts/stripe-paypal.md` — Checkout + Direct API, off_session requirement, billing agreement ID, mandate.updated on revoke, detach cancels BAID
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 625→626

## [2026-05-13] ingest | Stripe — Klarna Subscription Setup (docs.stripe.com/billing/subscriptions/klarna)

- Raw: `raw/stripe-subscriptions-klarna-2026.md` (1038 lines, 23-country test data)
- Created: `wiki/sources/source-stripe-subscriptions-klarna.md` (source #625)
- Created: `wiki/concepts/stripe-klarna.md` — BNPL, 23 countries, Checkout+Payment Element, email-based approve/deny, cookie session tracking
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 624→625

## [2026-05-13] ingest | Stripe — Cash App Pay Subscription Setup (docs.stripe.com/billing/subscriptions/cash-app-pay)

- Raw: `raw/stripe-subscriptions-cash-app-pay-2026.md` (241 lines)
- Created: `wiki/sources/source-stripe-subscriptions-cash-app-pay.md` (source #624)
- Created: `wiki/concepts/stripe-cash-app-pay.md` — US-only, 3 subscription paths, QR code + redirect auth, mandate_data, vs Amazon Pay comparison
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 623→624

## [2026-05-13] ingest | Stripe — BECS Direct Debit Subscription Setup (docs.stripe.com/billing/subscriptions/au-becs-debit)

- Raw: `raw/stripe-subscriptions-becs-debit-2026.md` (843 lines)
- Created: `wiki/sources/source-stripe-subscriptions-becs-debit.md` (source #623)
- Updated: `wiki/concepts/stripe-au-becs-debit.md` — added Subscription integration section (no-retry rule, mandatory mandate sharing, SetupIntents flow)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 622→623

## [2026-05-13] ingest | Stripe — Bank Transfer Subscription Setup (docs.stripe.com/billing/subscriptions/bank-transfers)

- Raw: `raw/stripe-subscriptions-bank-transfers-2026.md` (127 lines)
- Created: `wiki/sources/source-stripe-subscriptions-bank-transfers.md` (source #622)
- Updated: `wiki/concepts/stripe-bank-transfers.md` — added Subscription integration section (send_invoice+customer_balance required, days_until_due, cash balance auto-pay, Accounts v2 path)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 621→622

## [2026-05-13] ingest | Stripe — Bacs Direct Debit Subscription Setup (docs.stripe.com/billing/subscriptions/bacs-debit)

- Raw: `raw/stripe-subscriptions-bacs-debit-2026.md` (692 lines, image reused from stripe-ach-checkout-success.png)
- Created: `wiki/sources/source-stripe-subscriptions-bacs-debit.md` (source #621)
- Updated: `wiki/concepts/stripe-bacs-direct-debit.md` — added Bacs Subscriptions section (Checkout-only, delayed notification, delayed test accounts, mandate behavior by failure type)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 620→621

## [2026-05-13] ingest | Stripe — Amazon Pay Subscription Setup (docs.stripe.com/billing/subscriptions/amazon-pay)

- Raw: `raw/stripe-subscriptions-amazon-pay-2026.md` (342 lines)
- Created: `wiki/sources/source-stripe-subscriptions-amazon-pay.md` (source #620)
- Created: `wiki/concepts/stripe-amazon-pay.md` — 3 integration paths (SetupIntents/PaymentIntents/Checkout), mandate_data, off_session, redirect flow
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 619→620

## [2026-05-13] ingest | Stripe — ACH Direct Debit Subscription Setup (docs.stripe.com/billing/subscriptions/ach-debit)

- Raw: `raw/stripe-subscriptions-ach-debit-2026.md` (1017 lines, 1 image downloaded: stripe-ach-checkout-success.png)
- Created: `wiki/sources/source-stripe-subscriptions-ach-debit.md` (source #619)
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` — added ACH Subscriptions section (10-day microdeposit window, default PM webhook, trial SetupIntent) and source link
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 618→619

## [2026-05-13] ingest | Stripe — Set Payment Methods Per-Subscription (docs.stripe.com/billing/subscriptions/payment-methods-setting)

- Raw: `raw/stripe-subscriptions-payment-methods-setting-2026.md` (74 lines)
- Created: `wiki/sources/source-stripe-subscriptions-payment-methods-setting.md` (source #618)
- Updated: `wiki/concepts/stripe-subscriptions-invoices.md` — added per-subscription PM settings section (payment_method_types pitfall, save_default_payment_method, payment update links)
- Updated: `wiki/companies/stripe.md` — source_count 617→618

## [2026-05-13] ingest | Stripe — Billing Collection Methods (docs.stripe.com/billing/collection-method)

- Raw: `raw/stripe-billing-collection-method-2026.md` (108 lines)
- Created: `wiki/sources/source-stripe-billing-collection-method.md` (source #617)
- Updated: `wiki/concepts/stripe-subscriptions-invoices.md` — added payment_behavior section (allow_incomplete/default_incomplete, 23h incomplete_expired rule), failed payment flows, unpaid draft behavior
- Updated: `wiki/companies/stripe.md` — source_count 616→617

## [2026-05-13] ingest | Stripe — Subscription Invoices (docs.stripe.com/billing/invoices/subscription)

- Raw: `raw/stripe-subscriptions-invoices-2026.md` (286 lines)
- Created: `wiki/sources/source-stripe-subscriptions-invoices.md` (source #616)
- Created: `wiki/concepts/stripe-subscriptions-invoices.md` — lifecycle, 4-level payment priority chain, draft window usage, charge_automatically workarounds, void rules, metadata propagation
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 615→616

## [2026-05-13] ingest | Stripe — Manage Subscriptions on iOS / BillingSDK for iOS (docs.stripe.com/billing/subscriptions/manage-subscriptions-ios)

- Raw: `raw/stripe-billing-ios-sdk-2026.md` (437 lines)
- Created: `wiki/sources/source-stripe-billing-ios-sdk.md` (source #615)
- Created: `wiki/concepts/stripe-billing-ios-sdk.md` — private preview higher-level SDK, Customer Sessions auth, buy buttons, hasEntitlement, getCustomerPortal, vs stripe-ios table
- Updated: `wiki/concepts/stripe-ios-sdk.md` — added source link
- Updated: `wiki/concepts/stripe-entitlements.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 614→615

## [2026-05-13] ingest | Stripe — Bill Customers in Advance / Prebilling (docs.stripe.com/billing/subscriptions/prebilling)

- Raw: `raw/stripe-subscriptions-prebilling-2026.md` (188 lines)
- Created: `wiki/sources/source-stripe-subscriptions-prebilling.md` (source #614)
- Created: `wiki/concepts/stripe-subscriptions-prebilling.md` — billing_schedules, bill_until types, applies_to scoping, end date constraints, 8 limitations, invoice timing
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 613→614

## [2026-05-13] ingest | Stripe — Pause Subscriptions (docs.stripe.com/billing/subscriptions/pause)

- Raw: `raw/stripe-subscriptions-pause-2026.md` (123 lines)
- Created: `wiki/sources/source-stripe-subscriptions-pause.md` (source #613)
- Created: `wiki/concepts/stripe-subscriptions-pause.md` — true pause vs pause-payment-collection comparison, bill_for, 6 blocking conditions, resume invoice 23h window, 4 webhook events
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 612→613

## [2026-05-13] ingest | stripe/stripe-postman (postman.com/stripedev/stripe-developers + github.com/stripe/stripe-postman)

- Commit: 82e7a809ecb4567ab6548fac552efb92814f6790
- Stub: `raw/github-stripe-postman.md` (includes 107-group endpoint index derived from StripeAPICollection.json)
- Files: 2 saved to `raw/github-stripe-postman/` (README.md, CHANGELOG.md)
- Created: `wiki/sources/source-github-stripe-postman.md` (source #612)
- No concept page — thin tooling/reference source; no new topic area warranted
- Updated: `wiki/companies/stripe.md` — source_count 611→612

## [2026-05-13] ingest | stripe/stripe-android (github.com/stripe/stripe-android)

- Commit: c7f4742a0d964f8616563a0fef7ce66eceeb4e02 (v23.8.0)
- Stub: `raw/github-stripe-android.md`
- Files: 10 saved to `raw/github-stripe-android/` (README, MIGRATING, PaymentSheet.kt, Stripe.kt, PaymentConfiguration.kt, CustomerSheet.kt, GooglePayLauncher.kt, PaymentMethod.kt, ConfirmPaymentIntentParams.kt, PaymentAuthConfig.kt)
- Created: `wiki/sources/source-github-stripe-android.md` (source #611)
- Created: `wiki/concepts/stripe-android-sdk.md` — PaymentSheet/FlowController/CustomerSheet, GooglePayLauncher, Stripe client API, 3DS2 config, Jetpack Compose, iOS comparison table
- Updated: `wiki/companies/stripe.md` — source_count 610→611

## [2026-05-13] ingest | stripe/stripe-ios (github.com/stripe/stripe-ios)

- Commit: 9f0729618c754def0d212065a11eaeb7e435dab0 (v25.14.0)
- Stub: `raw/github-stripe-ios.md`
- Files: 13 saved to `raw/github-stripe-ios/` (5 READMEs, PaymentSheet.swift, PaymentElementConfiguration.swift, EmbeddedPaymentElement.swift, CustomerSheet.swift, PaymentSheet+API.swift, STPApplePayContext.swift, STPAPIClient+Payments.swift, STPPaymentHandler.swift)
- Created: `wiki/sources/source-github-stripe-ios.md` (source #610)
- Created: `wiki/concepts/stripe-ios-sdk.md` — 9-module architecture, PaymentSheet/Embedded/CustomerSheet, STPAPIClient, STPPaymentHandler 3DS, Apple Pay, configuration, 40+ localizations
- Updated: `wiki/companies/stripe.md` — source_count 609→610

## [2026-05-13] ingest | stripe/stripe-react-native (github.com/stripe/stripe-react-native)

- Commit: f8ef10d7df0f98f051c92865c8b015dd653c6e44
- Stub: `raw/github-stripe-react-native.md`
- Files: 14 saved to `raw/github-stripe-react-native/` (README, MIGRATING, src/index.tsx, functions.ts, 3 hooks, 2 components, 5 types)
- Created: `wiki/sources/source-github-stripe-react-native.md` (source #609)
- Created: `wiki/concepts/stripe-react-native-sdk.md` — PaymentSheet, usePlatformPay, hooks/components API, platform requirements, IAP limitation, migration notes
- Updated: `wiki/companies/stripe.md` — source_count 608→609

## [2026-05-13] ingest | Stripe — Cancel Subscriptions (docs.stripe.com/billing/subscriptions/cancel)

- Raw: `raw/stripe-subscriptions-cancel-2026.md` (190 lines)
- Created: `wiki/sources/source-stripe-subscriptions-cancel.md` (source #608)
- Created: `wiki/concepts/stripe-subscriptions-cancel.md` — 4 cancel methods, custom date caveats, invoice item handling, dispute config, billing anchor behavior
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 607→608

## [2026-05-13] ingest | Stripe — Pending Updates (docs.stripe.com/billing/subscriptions/pending-updates)

- Raw: `raw/stripe-subscriptions-pending-updates-2026.md` (181 lines)
- Created: `wiki/sources/source-stripe-subscriptions-pending-updates.md` (source #607)
- Created: `wiki/concepts/stripe-subscriptions-pending-updates.md` — payment_behavior=pending_if_incomplete, 27 supported PMs, expiry logic, metered item edge cases, 3 webhook events
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 606→607

## [2026-05-13] ingest | Stripe — Prorations (docs.stripe.com/billing/subscriptions/prorations)

- Raw: `raw/stripe-subscriptions-prorations-2026.md` (749 lines)
- Created: `wiki/sources/source-stripe-subscriptions-prorations.md` (source #606)
- Created: `wiki/concepts/stripe-subscriptions-prorations.md` — 6 triggers, non-trigger table, proration_behavior options, classic vs flexible credit prorations, preview locking, unpaid invoice handling
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 605→606

## [2026-05-13] ingest | Stripe — Change Price of Existing Subscriptions (docs.stripe.com/billing/subscriptions/change-price)

- Raw: `raw/stripe-subscriptions-change-price-2026.md` (187 lines)
- Created: `wiki/sources/source-stripe-subscriptions-change-price.md` (source #605)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added price change section (item-ID pitfall, quantity reset, billing period rules, zero-amount edge cases) and source link
- Updated: `wiki/companies/stripe.md` — source_count 604→605

## [2026-05-13] ingest | Stripe — Modify Subscriptions (docs.stripe.com/billing/subscriptions/modify)

- Raw: `raw/stripe-subscriptions-modify-2026.md` (51 lines)
- Created: `wiki/sources/source-stripe-subscriptions-modify.md` (source #604)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added Modifying Subscriptions section and source link
- Updated: `wiki/companies/stripe.md` — source_count 603→604

## [2026-05-13] ingest | Stripe — Entitlements (docs.stripe.com/billing/entitlements)

- Raw: `raw/stripe-billing-entitlements-2026.md` (339 lines, 1 image downloaded)
- Created: `wiki/sources/source-stripe-billing-entitlements.md` (source #603)
- Created: `wiki/concepts/stripe-entitlements.md` — feature-to-product mapping, lookup_key, active_entitlement_summary.updated webhook, polling API, archive rules
- Updated: `wiki/companies/stripe.md` — source_count 602→603

## [2026-05-13] ingest | Stripe — Coupons and Promotion Codes (docs.stripe.com/billing/subscriptions/coupons)

- Raw: `raw/stripe-subscriptions-coupons-2026.md` (605 lines, 1 image downloaded)
- Created: `wiki/sources/source-stripe-subscriptions-coupons.md` (source #602)
- Created: `wiki/concepts/stripe-subscriptions-coupons.md` — duration behaviors, stackable discounts, promo code restrictions, update rules
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 601→602, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-13] ingest | Stripe — Mixed Interval Subscriptions (docs.stripe.com/billing/subscriptions/mixed-interval)

- Raw: `raw/stripe-subscriptions-mixed-interval-2026.md` (395 lines, Dashboard + API sections)
- Created: `wiki/sources/source-stripe-subscriptions-mixed-interval.md` (source #601)
- Created: `wiki/concepts/stripe-subscriptions-mixed-interval.md` — item-level periods, alignment rules, cancellation constraints
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 600→601, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-13] ingest | Stripe — Classic vs Flexible Billing Mode Comparison (docs.stripe.com/billing/subscriptions/billing-mode/compare)

- Raw: `raw/stripe-subscriptions-billing-mode-compare-2026.md` (218 lines)
- Created: `wiki/sources/source-stripe-subscriptions-billing-mode-compare.md` (source #600)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 599→600, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-13] ingest | Stripe — Flexible Billing Mode (docs.stripe.com/billing/subscriptions/billing-mode)

- Raw: `raw/stripe-subscriptions-billing-mode-2026.md` (966 lines, full API response examples)
- Created: `wiki/sources/source-stripe-subscriptions-billing-mode.md` (source #599)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 598→599, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Legacy Free Trials (docs.stripe.com/billing/subscriptions/trials/free-trials)

- Raw: `raw/stripe-subscriptions-free-trials-2026.md` (489 lines)
- Created: `wiki/sources/source-stripe-subscriptions-free-trials.md` (source #598)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 597→598, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Trial Compliance (docs.stripe.com/billing/subscriptions/trials/compliance)

- Raw: `raw/stripe-subscriptions-trial-compliance-2026.md` (52 lines)
- Created: `wiki/sources/source-stripe-subscriptions-trial-compliance.md` (source #597)
- Updated: `wiki/concepts/stripe-subscriptions-trial-offers.md` — added compliance source link
- Updated: `wiki/companies/stripe.md` — source_count 596→597, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Trial Offers (docs.stripe.com/billing/subscriptions/trial-offers)

- Raw: `raw/stripe-subscriptions-trial-offers-2026.md` (505 lines, 1 image downloaded)
- Created: `wiki/sources/source-stripe-subscriptions-trial-offers.md` (source #596)
- Created: `wiki/concepts/stripe-subscriptions-trial-offers.md` — preview API, 4 use cases, status/anchor behavior, opt-in pattern, limitations
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 595→596, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-12] ingest | Stripe — Subscription Billing Cycle (docs.stripe.com/billing/subscriptions/billing-cycle)

- Raw: `raw/stripe-subscriptions-billing-cycle-2026.md` (303 lines)
- Created: `wiki/sources/source-stripe-subscriptions-billing-cycle.md` (source #595)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 594→595, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Subscription Webhooks (docs.stripe.com/billing/subscriptions/webhooks)

- Raw: `raw/stripe-subscriptions-webhooks-2026.md` (201 lines)
- Created: `wiki/sources/source-stripe-subscriptions-webhooks.md` (source #594)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 593→594, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — API Subscription Migration (docs.stripe.com/billing/subscriptions/import-subscriptions)

- Raw: `raw/stripe-subscriptions-migration-api-2026.md` (160 lines)
- Created: `wiki/sources/source-stripe-subscriptions-migration-api.md` (source #593)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 592→593, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Billing Migration Toolkit (docs.stripe.com/billing/subscriptions/import-subscriptions-toolkit)

- Raw: `raw/stripe-subscriptions-migration-toolkit-2026.md` (459 lines)
- Created: `wiki/sources/source-stripe-subscriptions-migration-toolkit.md` (source #592)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 591→592, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Migrate Subscriptions to Stripe Billing (docs.stripe.com/billing/subscriptions/migrate-to-stripe)

- Raw: `raw/stripe-subscriptions-migration-2026.md` (50 lines)
- Created: `wiki/sources/source-stripe-subscriptions-migration.md` (source #591)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 590→591, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — SetupIntents for Zero-Payment Subscriptions (docs.stripe.com/billing/subscriptions/setup-intents)

- Raw: `raw/stripe-subscriptions-setup-intents-2026.md` (82 lines, 2 SVG diagrams downloaded)
- Created: `wiki/sources/source-stripe-subscriptions-setup-intents.md` (source #590)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 589→590, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Pricing Table (docs.stripe.com/payments/checkout/pricing-table)

- Raw: `raw/stripe-pricing-table-2026.md` (342 lines)
- Created: `wiki/sources/source-stripe-pricing-table.md` (source #589)
- Created: `wiki/concepts/stripe-pricing-table.md` — no-code embed, CustomerSession, custom CTA, local currency, limitations
- Updated: `wiki/companies/stripe.md` — source_count 588→589, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-12] ingest | Stripe — Tiered Pricing (docs.stripe.com/subscriptions/pricing-models/tiered-pricing)

- Raw: `raw/stripe-tiered-pricing-2026.md` (186 lines)
- Created: `wiki/sources/source-stripe-tiered-pricing.md` (source #588)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 587→588, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Usage-Based Pricing (docs.stripe.com/subscriptions/pricing-models/usage-based-pricing)

- Raw: `raw/stripe-usage-based-pricing-2026.md` (250 lines)
- Created: `wiki/sources/source-stripe-usage-based-pricing.md` (source #587)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 586→587, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Per-Seat Pricing (docs.stripe.com/subscriptions/pricing-models/per-seat-pricing)

- Raw: `raw/stripe-per-seat-pricing-2026.md` (87 lines, 1 image — local path updated)
- Created: `wiki/sources/source-stripe-per-seat-pricing.md` (source #586)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 585→586, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Flat Rate Pricing (docs.stripe.com/subscriptions/pricing-models/flat-rate-pricing)

- Raw: `raw/stripe-flat-rate-pricing-2026.md` (106 lines, 1 image — local path updated)
- Created: `wiki/sources/source-stripe-flat-rate-pricing.md` (source #585)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 584→585, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Recurring Pricing Models (docs.stripe.com/products-prices/pricing-models)

- Raw: `raw/stripe-recurring-pricing-models-2026.md` (21 lines)
- Created: `wiki/sources/source-stripe-recurring-pricing-models.md` (source #584)
- No concept page update (thin content; facts already in stripe-subscriptions concept)
- Updated: `wiki/companies/stripe.md` — source_count 583→584, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-12] ingest | Stripe — Build a Subscriptions Integration (docs.stripe.com/billing/subscriptions/build-subscriptions)

- Raw: `raw/stripe-build-subscriptions-2026.md` (10,049 lines, 3 integration paths, 10 CDN images not downloaded)
- Created: `wiki/sources/source-stripe-build-subscriptions.md` (source #583)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added source link (billing_mode/provision pattern already covered)
- Updated: `wiki/companies/stripe.md` — source_count 582→583, added source link
- Updated: `wiki/index.md` — added source entry
- Note: 2 of 9 design integration CDN images downloaded to raw/assets/; raw file updated with local paths

## [2026-05-12] ingest | Stripe — Subscriptions Design Guide (docs.stripe.com/billing/subscriptions/design-an-integration)

- Raw: `raw/stripe-subscriptions-design-integration-2026.md` (167 lines; 9 CDN images not downloaded — network restriction)
- Created: `wiki/sources/source-stripe-subscriptions-design-integration.md` (source #582)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added design decision framework (4 pricing models, 7 checkout interfaces, 3 billing timing models)
- Updated: `wiki/companies/stripe.md` — source_count 581→582, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Checkout Subscriptions Quickstart (docs.stripe.com/billing/quickstart)

- Raw: `raw/stripe-checkout-subscriptions-quickstart-2026.md` (formatted from quickstart UI)
- Created: `wiki/sources/source-stripe-checkout-subscriptions-quickstart.md` (source #581)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added quickstart source link
- Updated: `wiki/companies/stripe.md` — source_count 580→581, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — How Subscriptions Work (docs.stripe.com/billing/subscriptions/overview)

- Raw: `raw/stripe-subscriptions-overview-2026.md` (180 lines)
- Created: `wiki/sources/source-stripe-subscriptions-overview.md` (source #580)
- Updated: `wiki/concepts/stripe-subscriptions.md` — 8 statuses, payment behavior options, 23h window, async PM behavior, payment status matrix
- Updated: `wiki/companies/stripe.md` — source_count 579→580, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Billing APIs Overview (docs.stripe.com/billing/billing-apis)

- Raw: `raw/stripe-billing-apis-2026.md` (61 lines)
- Created: `wiki/sources/source-stripe-billing-apis.md` (source #579)
- Updated: `wiki/concepts/stripe-subscriptions.md` — added billing object chain (Subscription→Invoice→PaymentIntent), 11 objects summary
- Updated: `wiki/companies/stripe.md` — source_count 578→579, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Agentic Commerce Protocol (docs.stripe.com/agentic-commerce/acp)

- Raw: `raw/stripe-acp-2026.md` (25 lines)
- Created: `wiki/sources/source-stripe-acp.md` (source #578)
- Created: `wiki/concepts/acp.md` — industry standard: co-built by Stripe/OpenAI/Meta, 5 capabilities, UCP comparison
- Updated: `wiki/concepts/agentic-commerce.md` — corrected ACP attribution (Stripe+OpenAI+Meta, not just OpenAI), linked [[acp]]
- Updated: `wiki/companies/stripe.md` — source_count 577→578, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found (corrected prior misattribution of ACP to OpenAI only)

## [2026-05-12] ingest | Stripe — Universal Commerce Protocol (docs.stripe.com/agentic-commerce/ucp)

- Raw: `raw/stripe-ucp-2026.md` (27 lines)
- Created: `wiki/sources/source-stripe-ucp.md` (source #577)
- Created: `wiki/concepts/ucp.md` — industry standard: 4 capabilities, Stripe Tech Council role, ACP/MPP/x402 context
- Updated: `wiki/concepts/agentic-commerce.md` — added open standards section (UCP, ACP, MPP, x402)
- Updated: `wiki/companies/stripe.md` — source_count 576→577, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-12] ingest | Stripe — ACS SFTP Catalog Ingestion (docs.stripe.com/agentic-commerce/product-feed/sftp-catalog-ingestion)

- Raw: `raw/stripe-agentic-commerce-sftp-catalog-2026.md` (215 lines)
- Created: `wiki/sources/source-stripe-agentic-commerce-sftp-catalog.md` (source #576)
- Updated: `wiki/concepts/stripe-agentic-commerce-product-feed.md` — added SFTP ingestion section (directory structure, manifest, deletion rules, idempotency)
- Updated: `wiki/companies/stripe.md` — source_count 575→576, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — ACS Catalog Feed (docs.stripe.com/agentic-commerce/product-feed)

- Raw: `raw/stripe-agentic-commerce-product-feed-2026.md` (366 lines)
- Created: `wiki/sources/source-stripe-agentic-commerce-product-feed.md` (source #575)
- Created: `wiki/concepts/stripe-agentic-commerce-product-feed.md` — 4 feed types, field formats, upsert/replace, discovery-only
- Updated: `wiki/companies/stripe.md` — source_count 574→575, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-12] ingest | Stripe — Shared Payment Tokens (docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens)

- Raw: `raw/stripe-shared-payment-tokens-2026.md` (431 lines, seller + agent perspectives)
- Created: `wiki/sources/source-stripe-shared-payment-tokens.md` (source #574)
- Created: `wiki/concepts/stripe-shared-payment-tokens.md` — SPT concept, seller/agent flows, usage limits, next actions, webhooks
- Updated: `wiki/companies/stripe.md` — source_count 573→574, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-12] ingest | Stripe — x402 Payments Integration (docs.stripe.com/payments/machine/x402)

- Raw: `raw/stripe-machine-payments-x402-2026.md` (231 lines)
- Created: `wiki/sources/source-stripe-machine-payments-x402.md` (source #573)
- Updated: `wiki/concepts/stripe-machine-payments.md` — USDC contract addresses (Tempo/Base/Solana), CDP mainnet facilitator
- Updated: `wiki/companies/stripe.md` — source_count 572→573, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — x402 Payment Endpoint Builder Quickstart

- Raw: `raw/stripe-machine-payments-x402-quickstart-2026.md` (formatted from quickstart UI)
- Created: `wiki/sources/source-stripe-machine-payments-x402-quickstart.md` (source #572)
- Updated: `wiki/concepts/stripe-machine-payments.md` — added x402 details (facilitator, Base Sepolia, @x402 packages, purl CLI)
- Updated: `wiki/companies/stripe.md` — source_count 571→572, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — MPP Payment Endpoint Builder Quickstart

- Raw: `raw/stripe-machine-payments-mpp-quickstart-2026.md` (formatted from quickstart UI)
- Created: `wiki/sources/source-stripe-machine-payments-mpp-quickstart.md` (source #571)
- Updated: `wiki/concepts/stripe-machine-payments.md` — added quickstart source link
- Updated: `wiki/companies/stripe.md` — source_count 570→571, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — MPP Payments Integration (docs.stripe.com/payments/machine/mpp)

- Raw: `raw/stripe-machine-payments-mpp-2026.md` (441 lines)
- Created: `wiki/sources/source-stripe-machine-payments-mpp.md` (source #570)
- Updated: `wiki/concepts/stripe-machine-payments.md` — MPP implementation section (mppx library, crypto + SPT flows, testing)
- Updated: `wiki/companies/stripe.md` — source_count 569→570, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Machine Payments (docs.stripe.com/payments/agentic-commerce/machine-payments)

- Raw: `raw/stripe-machine-payments-2026.md` (formatted from structured UI text)
- Created: `wiki/sources/source-stripe-machine-payments.md` (source #569)
- Created: `wiki/concepts/stripe-machine-payments.md` — Frontier product, MPP + x402, Base/Solana/Tempo, fiat settlement, geo restrictions
- Updated: `wiki/companies/stripe.md` — source_count 568→569, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-12] ingest | Stripe — ACS For Agents (docs.stripe.com/agentic-commerce/for-agents)

- Raw: `raw/stripe-agentic-commerce-for-agents-2026.md` (826 lines, Embedded + Redirect modes)
- Created: `wiki/sources/source-stripe-agentic-commerce-for-agents.md` (source #568)
- Updated: `wiki/concepts/stripe-agentic-commerce.md` — agent-side integration section (OCA, SFTP, RequestedSession, payment methods, next actions, MPF warning)
- Updated: `wiki/companies/stripe.md` — source_count 567→568, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — MCP Accept Payment (docs.stripe.com/agentic-commerce/apps/accept-payment)

- Raw: `raw/stripe-mcp-accept-payment-2026.md` (614 lines, 2 variants)
- Created: `wiki/sources/source-stripe-mcp-accept-payment.md` (source #567)
- Updated: `wiki/concepts/stripe-agentic-commerce.md` — MCP integration details (Redirect flow, Instant Checkout SPT flow, testing)
- Updated: `wiki/companies/stripe.md` — source_count 566→567, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — MCP App Monetization (docs.stripe.com/agentic-commerce/apps/accept-payment)

- Raw: `raw/stripe-mcp-monetize-2026.md` (31 lines)
- Created: `wiki/sources/source-stripe-mcp-monetize.md` (source #566)
- Updated: `wiki/concepts/stripe-agentic-commerce.md` — added MCP monetization section (Redirect vs Instant Checkout)
- Updated: `wiki/companies/stripe.md` — source_count 565→566, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — ACS Custom Integration (docs.stripe.com/agentic-commerce/for-sellers/custom)

- Raw: `raw/stripe-agentic-commerce-custom-integration-2026.md` (640 lines)
- Created: `wiki/sources/source-stripe-agentic-commerce-custom-integration.md` (source #565)
- Updated: `wiki/concepts/stripe-agentic-commerce.md` — custom integration mode, reverse API hooks, SPT resolve, payment recording
- Updated: `wiki/companies/stripe.md` — source_count 564→565, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-12] ingest | Stripe — Agentic Commerce Suite: Sell Through Agents (docs.stripe.com/agentic-commerce/for-sellers)

- Raw: `raw/stripe-agentic-commerce-for-sellers-2026.md` (680 lines)
- Created: `wiki/sources/source-stripe-agentic-commerce-for-sellers.md` (source #564)
- Created: `wiki/concepts/stripe-agentic-commerce.md` — v2 catalog feed, order fulfillment, approval/customization hooks
- Updated: `wiki/concepts/agentic-commerce.md` — added Stripe ACS section and source link
- Updated: `wiki/companies/stripe.md` — source_count 563→564, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: KYC Tier Integration (docs.stripe.com/crypto/onramp/kyc-integration-guide)

- Raw: `raw/stripe-crypto-onramp-kyc-integration-2026.md` (142 lines)
- Created: `wiki/sources/source-stripe-crypto-onramp-kyc-integration.md` (source #563)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — KYC tier system (L0/L1/L2), verification statuses, session error codes
- Updated: `wiki/companies/stripe.md` — source_count 562→563, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: Embedded Components Integration Guide (docs.stripe.com/crypto/onramp/embedded-components-integration-guide)

- Raw: `raw/stripe-crypto-onramp-embedded-components-integration-2026.md` (3,189 lines, Web + React Native + Android)
- Created: `wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md` (source #562)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — geo restriction (US excl. NY), 13 networks, last_error codes, access token TTL
- Updated: `wiki/companies/stripe.md` — source_count 561→562, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: Embedded Components Quickstart (docs.stripe.com/crypto/onramp/embedded-components)

- Raw: `raw/stripe-crypto-onramp-embedded-components-2026.md` (markdown-formatted from raw UI text)
- Created: `wiki/sources/source-stripe-crypto-onramp-embedded-components.md` (source #561)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — added Embedded Components (headless) mode section with Link OAuth flow, state machine, key SDK methods
- Updated: `wiki/companies/stripe.md` — source_count 560→561, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: Embedded Setup (docs.stripe.com/crypto/onramp/embedded)

- Raw: `raw/stripe-crypto-onramp-embedded-setup-2026.md` (1,081 lines, 1 downloaded image)
- Created: `wiki/sources/source-stripe-crypto-onramp-embedded-setup.md` (source #560)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — session states, Quotes API, sandbox test values
- Updated: `wiki/companies/stripe.md` — source_count 559→560, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: Embedded Quickstart (docs.stripe.com/crypto/onramp/embedded-quickstart)

- Raw: `raw/stripe-crypto-onramp-embedded-quickstart-2026.md`
- Created: `wiki/sources/source-stripe-crypto-onramp-embedded-quickstart.md` (source #559)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — added embedded integration code patterns (server/client), events, sandbox test values
- Updated: `wiki/companies/stripe.md` — source_count 558→559, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: Embedded (docs.stripe.com/crypto/onramp/embedded)

- Raw: `raw/stripe-crypto-onramp-embedded-2026.md` (48 lines)
- Created: `wiki/sources/source-stripe-crypto-onramp-embedded.md` (source #558)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — added payment methods, instant delivery, Link, webhook per status change
- Updated: `wiki/companies/stripe.md` — source_count 557→558, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Crypto Onramp: Stripe-Hosted (docs.stripe.com/crypto/onramp/stripe-hosted)

- Raw: `raw/stripe-crypto-onramp-stripe-hosted-2026.md` (136 lines)
- Created: `wiki/sources/source-stripe-crypto-onramp-stripe-hosted.md` (source #557)
- Updated: `wiki/concepts/stripe-crypto-onramp.md` — added currencies/geo restrictions, Stripe-hosted customization paths, session API
- Updated: `wiki/companies/stripe.md` — source_count 556→557, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Fiat-to-Crypto Onramp (docs.stripe.com/crypto/onramp)

- Raw: `raw/stripe-crypto-onramp-2026.md` (45 lines, 3 downloaded images)
- Images: `raw/assets/stripe-onramp-stripe-hosted.png`, `stripe-onramp-embedded.png`, `stripe-onramp-embedded-components.png`
- Created: `wiki/sources/source-stripe-crypto-onramp.md` (source #556)
- Created: `wiki/concepts/stripe-crypto-onramp.md` — merchant of record, 3 integration modes, KYC handled, onramp vs stablecoin payments distinction
- Updated: `wiki/companies/stripe.md` — source_count 555→556, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Orchestration: Wallet Payments (docs.stripe.com/payments/orchestration/wallet-payments)

- Raw: `raw/stripe-orchestration-wallet-payments-2026.md` (21 lines)
- Created: `wiki/sources/source-stripe-orchestration-wallet-payments.md` (source #555)
- Updated: `wiki/concepts/stripe-orchestration.md` — added Wallet Payments section (off_session=true requirement, re-prompt rule)
- Updated: `wiki/companies/stripe.md` — source_count 554→555, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Orchestration: Supported Features (docs.stripe.com/payments/orchestration/feature-support)

- Raw: `raw/stripe-orchestration-feature-support-2026.md` (43 lines)
- Created: `wiki/sources/source-stripe-orchestration-feature-support.md` (source #554)
- Updated: `wiki/concepts/stripe-orchestration.md` — added processor feature matrix (Adyen/Braintree/Worldpay WPG), orchestration_unsupported error code, key exceptions
- Updated: `wiki/companies/stripe.md` — source_count 553→554, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Orchestration: Cross-Processor Retries (docs.stripe.com/payments/orchestration/retries)

- Raw: `raw/stripe-orchestration-retries-2026.md` (40 lines)
- Created: `wiki/sources/source-stripe-orchestration-retries.md` (source #553)
- Updated: `wiki/concepts/stripe-orchestration.md` — added retry edge cases table (3DS, ineligible features, Radar blocks, Adaptive Acceptance)
- Updated: `wiki/companies/stripe.md` — source_count 552→553, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Orchestration: Manage Rules (docs.stripe.com/payments/orchestration/rules)

- Raw: `raw/stripe-orchestration-rules-2026.md` (58 lines)
- Created: `wiki/sources/source-stripe-orchestration-rules.md` (source #552)
- Updated: `wiki/concepts/stripe-orchestration.md` — added 7 rule conditions, execution order, rule lifecycle
- Updated: `wiki/companies/stripe.md` — source_count 551→552, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Orchestration: Route Payments (docs.stripe.com/payments/orchestration/route-payments)

- Raw: `raw/stripe-orchestration-route-payments-2026.md` (175 lines)
- Created: `wiki/sources/source-stripe-orchestration-route-payments.md` (source #551)
- Updated: `wiki/concepts/stripe-orchestration.md` — added API params, Payment Record objects, reporting/webhook breaking changes, error prevention, integration limitations
- Updated: `wiki/companies/stripe.md` — source_count 550→551, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Orchestration (docs.stripe.com/payments/orchestration)

- Raw: `raw/stripe-orchestration-2026.md` (39 lines)
- Created: `wiki/sources/source-stripe-orchestration.md` (source #550)
- Created: `wiki/concepts/stripe-orchestration.md` — rule-based multi-processor routing, retry rules, processor-of-record rule, not-supported list
- Updated: `wiki/concepts/stripe-off-session-payments.md` — added orchestration cross-reference
- Updated: `wiki/companies/stripe.md` — source_count 549→550, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Off-Session Payments API (docs.stripe.com/payments/off-session-payments)

- Raw: `raw/stripe-off-session-payments-api-2026.md` (63 lines)
- Created: `wiki/sources/source-stripe-off-session-payments-api.md` (source #549)
- Created: `wiki/concepts/stripe-off-session-payments.md` — v2 API, AI smart retries, multi-processor routing
- Updated: `wiki/companies/stripe.md` — source_count 548→549, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Flexible Payment Features Migration (docs.stripe.com/payments/flexible-features-migration)

- Raw: `raw/stripe-flexible-features-migration-2026.md` (549 lines)
- Created: `wiki/sources/source-stripe-flexible-features-migration.md` (source #548)
- No new concept page (thin migration guide)
- Updated: `wiki/concepts/stripe-multicapture.md` — added 400 error for final_capture:false on full remaining amount
- Updated: `wiki/companies/stripe.md` — source_count 547→548, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found (GA behavior changes are documented in existing concept pages)

## [2026-05-11] ingest | Stripe — Partial Authorization (docs.stripe.com/payments/partial-authorization)

- Raw: `raw/stripe-partial-authorization-2026.md` (296 lines)
- Created: `wiki/sources/source-stripe-partial-authorization.md` (source #547)
- Created: `wiki/concepts/stripe-partial-authorization.md` — debit/prepaid partial approval, AmEx/Visa restrictions, overcapture excluded, partial+incremental combo
- Updated: `wiki/concepts/stripe-incremental-authorization.md` — added partial auth cross-reference
- Updated: `wiki/companies/stripe.md` — source_count 546→547, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Incremental Authorization Online (docs.stripe.com/payments/incremental-authorization)

- Raw: `raw/stripe-incremental-authorization-2026.md` (771 lines, 3 UI variants)
- Created: `wiki/sources/source-stripe-incremental-authorization.md` (source #546)
- Created: `wiki/concepts/stripe-incremental-authorization.md` — 10-increment limit, per-increment cap, SCA MIT handling, no auth window extension
- Updated: `wiki/concepts/stripe-terminal-incremental-authorizations.md` — added online variant cross-reference
- Updated: `wiki/companies/stripe.md` — source_count 545→546, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Extended Authorization Online (docs.stripe.com/payments/extended-authorization)

- Raw: `raw/stripe-extended-authorization-2026.md` (605 lines, 3 UI variants)
- Created: `wiki/sources/source-stripe-extended-authorization.md` (source #545)
- Created: `wiki/concepts/stripe-extended-authorization.md` — 30-day window by network/category, capture_before, AmEx/Visa constraints, 2023 changes
- Updated: `wiki/concepts/stripe-terminal-extended-authorizations.md` — added cross-reference to online variant
- Updated: `wiki/companies/stripe.md` — source_count 544→545, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Overcapture (docs.stripe.com/payments/overcapture)

- Raw: `raw/stripe-overcapture-2026.md` (751 lines, 3 UI variants)
- Created: `wiki/sources/source-stripe-overcapture.md` (source #544)
- Created: `wiki/concepts/stripe-overcapture.md` — percent limits by network/category, SCA constraint, API flow
- Updated: `wiki/concepts/stripe-multicapture.md` — added overcapture cross-reference
- Updated: `wiki/companies/stripe.md` — source_count 543→544, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Multicapture (docs.stripe.com/payments/multicapture)

- Raw: `raw/stripe-multicapture-2026.md` (1,033 lines, 3 UI variants)
- Created: `wiki/sources/source-stripe-multicapture.md` (source #543)
- Created: `wiki/concepts/stripe-multicapture.md` — IC+ feature, 50-capture limit, final_capture, Connect/refund rules
- Updated: `wiki/companies/stripe.md` — source_count 542→543, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Industry Metadata (docs.stripe.com/industry-metadata)

- Raw: `raw/stripe-industry-metadata-2026.md` (1,055 lines)
- Created: `wiki/sources/source-stripe-industry-metadata.md` (source #542)
- Created: `wiki/concepts/stripe-industry-metadata.md` — T&E vertical data, MCC eligibility, card vs Klarna field split, Klarna-exclusive verticals
- Updated: `wiki/concepts/stripe-payment-line-items.md` — added mutual exclusivity note with industry metadata
- Updated: `wiki/companies/stripe.md` — source_count 541→542, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found (mutual exclusivity with payment line items confirmed consistent)

## [2026-05-11] ingest | Stripe — Payment Line Items for Flexible Payments (docs.stripe.com/payments/payment-line-items/flexible-payment-scenarios)

- Raw: `raw/stripe-payment-line-items-flexible-2026.md` (1,359 lines)
- Created: `wiki/sources/source-stripe-payment-line-items-flexible.md` (source #541)
- Updated: `wiki/concepts/stripe-payment-line-items.md` — added Flexible Payment Scenarios section (multicapture/overcapture/incremental auth/partial auth/surcharge rules)
- Updated: `wiki/companies/stripe.md` — source_count 540→541, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Payment Line Items (docs.stripe.com/payments/payment-line-items)

- Raw: `raw/stripe-payment-line-items-2026.md` (826 lines)
- Created: `wiki/sources/source-stripe-payment-line-items.md` (source #540)
- Created: `wiki/concepts/stripe-payment-line-items.md` — L2/L3 interchange, field requirements, Klarna/PayPal auth rates, arithmetic validation
- Updated: `wiki/companies/stripe.md` — source_count 539→540, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Forward Card Details to Own Token Vault (docs.stripe.com/payments/forwarding-token-vault)

- Raw: `raw/stripe-forwarding-token-vault-2026.md`
- Created: `wiki/sources/source-stripe-forwarding-token-vault.md` (source #539)
- Updated: `wiki/concepts/stripe-vault-and-forward.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 537→539, added source links
- Updated: `wiki/index.md` — added source entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Payment Element Across Multiple Processors (docs.stripe.com/payments/forwarding-third-party-processors)

- Raw: `raw/stripe-forwarding-third-party-2026.md`
- Created: `wiki/sources/source-stripe-forwarding-third-party.md` (source #538)
- Updated: `wiki/concepts/stripe-vault-and-forward.md` — added source link
- No contradictions found

## [2026-05-11] ingest | Stripe — Vault and Forward API (docs.stripe.com/payments/vault-and-forward)

- Raw: `raw/stripe-vault-and-forward-2026.md` (762 lines)
- Created: `wiki/sources/source-stripe-vault-and-forward.md` (source #537)
- Created: `wiki/concepts/stripe-vault-and-forward.md` — ForwardingRequest, replacement fields, wallet support, processor list
- Updated: `wiki/companies/stripe.md` — source_count 536→537, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Migrate Basic Card Integration (docs.stripe.com/payments/payment-intents/upgrade-to-handle-actions)

- Raw: `raw/stripe-migrate-basic-card-integration-2026.md` (171 lines, 1 screenshot)
- Created: `wiki/sources/source-stripe-migrate-basic-card-integration.md` (source #536)
- Updated: `wiki/concepts/stripe-payment-intents.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 535→536, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Save Card Without Bank Authentication (docs.stripe.com/payments/save-card-without-authentication)

- Raw: `raw/stripe-save-card-without-auth-2026.md` (260 lines)
- Created: `wiki/sources/source-stripe-save-card-without-auth.md` (source #535)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 534→535, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Card Payments Without Bank Authentication (docs.stripe.com/payments/without-card-authentication)

- Raw: `raw/stripe-payments-without-auth-2026.md` (418 lines)
- Created: `wiki/sources/source-stripe-payments-without-auth.md` (source #534)
- Updated: `wiki/concepts/stripe-payment-intents.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 533→534, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — MOTO (docs.stripe.com/payments/moto)

- Raw: `raw/stripe-moto-2026.md`
- Created: `wiki/sources/source-stripe-moto.md` (source #533)
- Updated: `wiki/concepts/stripe-3d-secure.md` — added source link (SCA out-of-scope exemption)
- Updated: `wiki/companies/stripe.md` — source_count 532→533, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Finalize Payments on the Server (docs.stripe.com/payments/finalize-payments-on-the-server)

- Raw: `raw/stripe-finalize-payments-server-2026.md` (2541 lines, 4 screenshots reused)
- Created: `wiki/sources/source-stripe-finalize-payments-server.md` (source #532)
- Updated: `wiki/concepts/stripe-payment-intents.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 531→532, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Deferred Intent (docs.stripe.com/payments/accept-a-payment-deferred)

- Raw: `raw/stripe-accept-payment-deferred-2026.md` (2490 lines, 4 screenshots reused from two-step guide)
- Created: `wiki/sources/source-stripe-accept-payment-deferred.md` (source #531)
- Updated: `wiki/concepts/stripe-payment-intents.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 530→531, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Collect Surcharges (docs.stripe.com/payments/cards/surcharge)

- Raw: `raw/stripe-surcharge-2026.md` (272 lines)
- Created: `wiki/sources/source-stripe-surcharge.md` (source #530)
- Created: `wiki/concepts/stripe-surcharge.md` — availability, enforce_validation, compliance, refund proration, compatibility
- Updated: `wiki/companies/stripe.md` — source_count 529→530, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Build Two-Step Confirmation (docs.stripe.com/payments/build-a-two-step-confirmation)

- Raw: `raw/stripe-two-step-confirmation-2026.md` (906 lines, 4 screenshots)
- Created: `wiki/sources/source-stripe-two-step-confirmation.md` (source #529)
- Updated: `wiki/concepts/stripe-payment-intents.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 528→529, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Payments for Existing Customers (docs.stripe.com/payments/existing-customers)

- Raw: `raw/stripe-payments-existing-customers-2026.md` (1616 lines, 2 screenshots)
- Created: `wiki/sources/source-stripe-payments-existing-customers.md` (source #528)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 527→528, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Refund and Cancel Payments (docs.stripe.com/refunds)

- Raw: `raw/stripe-refunds-2026.md` (295 lines)
- Created: `wiki/sources/source-stripe-refunds.md` (source #527)
- Created: `wiki/concepts/stripe-refunds.md` — cancel vs refund, reversal, ARN, failed reasons, Connect, events
- Updated: `wiki/companies/stripe.md` — source_count 526→527, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Receipts and Paid Invoices (docs.stripe.com/receipts)

- Raw: `raw/stripe-receipts-2026.md`
- Created: `wiki/sources/source-stripe-receipts.md` (source #526)
- No new concept page (thin content)
- Updated: `wiki/companies/stripe.md` — source_count 525→526, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Minimum Balances for Automatic Payouts (docs.stripe.com/payouts/minimum-balances-for-automatic-payouts)

- Raw: `raw/stripe-payouts-minimum-balance-2026.md` (370 lines, 1 screenshot)
- Created: `wiki/sources/source-stripe-payouts-minimum-balance.md` (source #525)
- Updated: `wiki/concepts/stripe-payouts.md` — added minimum balance section (recommended amount, Connect API, exclusions)
- Updated: `wiki/companies/stripe.md` — source_count 524→525, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Customized Start of Day (docs.stripe.com/payouts/customized-start-of-day)

- Raw: `raw/stripe-payouts-start-of-day-2026.md` (2 screenshots)
- Created: `wiki/sources/source-stripe-payouts-start-of-day.md` (source #524)
- Updated: `wiki/concepts/stripe-payouts.md` — added start of day section (APAC only, not retroactive)
- Updated: `wiki/companies/stripe.md` — source_count 523→524, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Instant Payouts Advance Funding (docs.stripe.com/payouts/instant-payouts-advance-funding)

- Raw: `raw/stripe-payouts-instant-advance-funding-2026.md`
- Appended to: `wiki/sources/source-stripe-payouts-instant.md` — added raw_files entry + raw sources note
- Updated: `wiki/concepts/stripe-payouts.md` — added advance funding mechanics to Instant Payouts section
- No new source page (appended to related source)
- No contradictions found

## [2026-05-11] ingest | Stripe — Instant Payouts Institution Support (docs.stripe.com/payouts/instant-payouts-banks)

- Raw: `raw/stripe-payouts-instant-banks-2026.md` (8,721 lines — US institution lookup table)
- Appended to: `wiki/sources/source-stripe-payouts-instant.md` — added raw_files entry + raw sources note
- No new source page (pure reference table, no actionable wiki content)
- No contradictions found

## [2026-05-11] ingest | Stripe — Instant Payouts (docs.stripe.com/payouts/instant-payouts)

- Raw: `raw/stripe-payouts-instant-2026.md` (223 lines)
- Created: `wiki/sources/source-stripe-payouts-instant.md` (source #523)
- Updated: `wiki/concepts/stripe-payouts.md` — added Instant Payouts section (37 countries, fees, daily limits, funds eligibility)
- Updated: `wiki/companies/stripe.md` — source_count 522→523, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Next-Day Settlement (docs.stripe.com/payouts/next-day-settlement)

- Raw: `raw/stripe-payouts-next-day-2026.md`
- Created: `wiki/sources/source-stripe-payouts-next-day.md` (source #522)
- Updated: `wiki/concepts/stripe-payouts.md` — added next-day settlement section (US only, 0.6% fee, vs Instant Payouts)
- Updated: `wiki/companies/stripe.md` — source_count 521→522, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Multi-Currency Settlement (docs.stripe.com/payouts/multicurrency-settlement)

- Raw: `raw/stripe-payouts-multicurrency-2026.md`
- Created: `wiki/sources/source-stripe-payouts-multicurrency.md` (source #521)
- Updated: `wiki/concepts/stripe-payouts.md` — added multi-currency settlement detail (availability, setup, no FX fees)
- Updated: `wiki/companies/stripe.md` — source_count 520→521, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Payout Statement Descriptors (docs.stripe.com/payouts/statement-descriptors)

- Raw: `raw/stripe-payouts-statement-descriptors-2026.md` (3 SVG diagrams)
- Created: `wiki/sources/source-stripe-payouts-statement-descriptors.md` (source #520)
- Updated: `wiki/concepts/stripe-payouts.md` — added statement descriptors section (2 levels, precedence, bank caveat)
- Updated: `wiki/companies/stripe.md` — source_count 519→520, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Payout Trace IDs (docs.stripe.com/payouts/trace-ids)

- Raw: `raw/stripe-payouts-trace-ids-2026.md`
- Created: `wiki/sources/source-stripe-payouts-trace-ids.md` (source #519)
- Updated: `wiki/concepts/stripe-payouts.md` — added trace IDs section (statuses, unsupported countries)
- Updated: `wiki/companies/stripe.md` — source_count 518→519, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Payout Reconciliation (docs.stripe.com/payouts/reconciliation)

- Raw: `raw/stripe-payouts-reconciliation-2026.md`
- Created: `wiki/sources/source-stripe-payouts-reconciliation.md` (source #518)
- Updated: `wiki/concepts/stripe-payouts.md` — added reconciliation section (API flow, types, manual caveat)
- Updated: `wiki/companies/stripe.md` — source_count 517→518, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-11] ingest | Stripe — Receive Payouts (docs.stripe.com/payouts)

- Raw: `raw/stripe-payouts-2026.md` (1634 lines)
- Created: `wiki/sources/source-stripe-payouts.md` (source #517)
- Created: `wiki/concepts/stripe-payouts.md` — payout schedule, multi-currency, country coverage, account types
- Updated: `wiki/companies/stripe.md` — source_count 516→517, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-11] ingest | Stripe — Customer Abuse (docs.stripe.com/disputes/prevention/customer-abuse)

- Raw: `raw/stripe-disputes-customer-abuse-2026.md`
- Created: `wiki/sources/source-stripe-disputes-customer-abuse.md` (source #516)
- Updated: `wiki/concepts/disputes.md` — added customer abuse section (refund/resale/trial)
- Updated: `wiki/companies/stripe.md` — source_count 515→516, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Advanced Fraud Detection (docs.stripe.com/disputes/prevention/advanced-fraud-detection)

- Raw: `raw/stripe-disputes-advanced-fraud-detection-2026.md`
- Created: `wiki/sources/source-stripe-disputes-advanced-fraud-detection.md` (source #515)
- Updated: `wiki/concepts/stripe-radar.md` — added advanced fraud detection section (device+activity factors, hCaptcha, disable options)
- Updated: `wiki/companies/stripe.md` — source_count 514→515, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Best Practices for Preventing Fraud (docs.stripe.com/disputes/prevention/best-practices)

- Raw: `raw/stripe-disputes-prevention-best-practices-2026.md`
- Created: `wiki/sources/source-stripe-disputes-prevention-best-practices.md` (source #514)
- Updated: `wiki/concepts/disputes.md` — added 3-tier best practices summary (ToS full text rule, auth+capture, CE 3.0)
- Updated: `wiki/companies/stripe.md` — source_count 513→514, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Card Verification Checks (docs.stripe.com/disputes/prevention/verification)

- Raw: `raw/stripe-disputes-verification-2026.md`
- Created: `wiki/sources/source-stripe-disputes-verification.md` (source #513)
- Updated: `wiki/concepts/disputes.md` — added CVC/AVS verification note
- Updated: `wiki/companies/stripe.md` — source_count 512→513, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Identifying Potential Fraud (docs.stripe.com/disputes/prevention/identifying-fraud)

- Raw: `raw/stripe-disputes-identifying-fraud-2026.md`
- Created: `wiki/sources/source-stripe-disputes-identifying-fraud.md` (source #512)
- Updated: `wiki/concepts/disputes.md` — added fraud identification indicators note
- Updated: `wiki/companies/stripe.md` — source_count 511→512, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Card Testing Prevention (docs.stripe.com/disputes/prevention/card-testing)

- Raw: `raw/stripe-disputes-card-testing-2026.md`
- Created: `wiki/sources/source-stripe-disputes-card-testing.md` (source #511)
- Updated: `wiki/concepts/disputes.md` — added card testing note (symptoms, prevention strategies)
- Updated: `wiki/companies/stripe.md` — source_count 510→511, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Common Types of Online Fraud (docs.stripe.com/disputes/prevention/fraud-types)

- Raw: `raw/stripe-disputes-fraud-types-2026.md`
- Created: `wiki/sources/source-stripe-disputes-fraud-types.md` (source #510)
- Updated: `wiki/concepts/disputes.md` — added 7 fraud types table + partial refund rule
- Updated: `wiki/companies/stripe.md` — source_count 509→510, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Understand Fraud Overview (docs.stripe.com/disputes/prevention)

- Raw: `raw/stripe-disputes-prevention-overview-2026.md`
- Created: `wiki/sources/source-stripe-disputes-prevention-overview.md` (source #509)
- Thin content (nav landing page) — no concept page created
- Updated: `wiki/companies/stripe.md` — source_count 508→509, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-10] ingest | Stripe — Fraudulent Website Signal (docs.stripe.com/radar/fraudulent-website)

- Raw: `raw/stripe-radar-fraudulent-website-signal-2026.md`
- Appended to: `wiki/sources/source-stripe-radar-account-risk-signals.md` — added raw_files entry + on-demand API, LLM details, unknown risk level, webhook
- No new source page (thin content, appended to signals source)
- No contradictions found

## [2026-05-10] ingest | Stripe — Merchant Delinquency Risk Signal (docs.stripe.com/radar/merchant-delinquency-risk)

- Raw: `raw/stripe-radar-merchant-delinquency-signal-2026.md`
- Appended to: `wiki/sources/source-stripe-radar-account-risk-signals.md` — added raw_files entry + 16 indicators + webhook event
- No new source page (thin content, appended to related source)
- No contradictions found

## [2026-05-10] ingest | Stripe — Fraudulent Merchant Signal (docs.stripe.com/radar/fraudulent-merchant)

- Raw: `raw/stripe-radar-fraudulent-merchant-signal-2026.md`
- Appended to: `wiki/sources/source-stripe-radar-account-risk-signals.md` — added raw_files entry + signal detail (risk levels, 9 indicators, webhook event)
- No new source page (thin content, appended to related source)
- No contradictions found

## [2026-05-10] ingest | Stripe — Account Risk Signals (docs.stripe.com/radar/account-risk-signals)

- Raw: `raw/stripe-radar-account-risk-signals-2026.md`
- Created: `wiki/sources/source-stripe-radar-account-risk-signals.md` (source #508)
- Updated: `wiki/concepts/stripe-radar.md` — added Account Signals API reference in Platforms section
- Updated: `wiki/companies/stripe.md` — source_count 507→508, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar for Platforms (docs.stripe.com/radar/radar-for-platforms)

- Raw: `raw/stripe-radar-for-platforms-2026.md`
- Created: `wiki/sources/source-stripe-radar-for-platforms.md` (source #507)
- Updated: `wiki/concepts/stripe-radar.md` — added Radar for Platforms section (account risk scores, investigation, actions, API signals)
- Updated: `wiki/companies/stripe.md` — source_count 506→507, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Fraud Insights (docs.stripe.com/radar/analytics/fraud-insights)

- Raw: `raw/stripe-radar-fraud-insights-2026.md`
- Created: `wiki/sources/source-stripe-radar-fraud-insights.md` (source #506)
- Updated: `wiki/concepts/stripe-radar.md` — added fraud insights section (default filters, pivot chart, actions)
- Updated: `wiki/companies/stripe.md` — source_count 505→506, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Fraud Alerts (docs.stripe.com/radar/fraud-alerts)

- Raw: `raw/stripe-radar-fraud-alerts-2026.md`
- Created: `wiki/sources/source-stripe-radar-fraud-alerts.md` (source #505)
- Updated: `wiki/concepts/stripe-radar.md` — added fraud alerts section
- Updated: `wiki/companies/stripe.md` — source_count 504→505, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Analytics Center (docs.stripe.com/radar/analytics)

- Raw: `raw/stripe-radar-analytics-2026.md` (299 lines, 8 screenshots in `raw/assets/`)
- Created: `wiki/sources/source-stripe-radar-analytics.md` (source #504)
- Updated: `wiki/concepts/stripe-radar.md` — added analytics center section (rate charts, benchmarks, rule matches, legacy view)
- Updated: `wiki/companies/stripe.md` — source_count 503→504, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Dispute Resolution Rules (docs.stripe.com/radar/rules/disputes)

- Raw: `raw/stripe-radar-rules-disputes-2026.md`
- Created: `wiki/sources/source-stripe-radar-rules-disputes.md` (source #503)
- Updated: `wiki/concepts/stripe-radar.md` — added dispute resolution rules section
- Updated: `wiki/companies/stripe.md` — source_count 502→503, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Testing Stripe Radar (docs.stripe.com/radar/testing)

- Raw: `raw/stripe-radar-testing-2026.md` (1 screenshot)
- Created: `wiki/sources/source-stripe-radar-testing.md` (source #502)
- Updated: `wiki/concepts/stripe-radar.md` — added test cards table + backtesting note
- Updated: `wiki/companies/stripe.md` — source_count 501→502, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Supported Attributes (docs.stripe.com/radar/rules/supported-attributes)

- Raw: `raw/stripe-radar-rules-supported-attributes-2026.md` (827 lines)
- Created: `wiki/sources/source-stripe-radar-rules-supported-attributes.md` (source #501)
- Updated: `wiki/concepts/stripe-radar.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 500→501, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Rules Reference (docs.stripe.com/radar/rules/reference)

- Raw: `raw/stripe-radar-rules-reference-2026.md` (408 lines)
- Created: `wiki/sources/source-stripe-radar-rules-reference.md` (source #500)
- Updated: `wiki/concepts/stripe-radar.md` — added reference details (missing attributes, velocity buckets, metadata scopes)
- Updated: `wiki/companies/stripe.md` — source_count 499→500, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Rules (docs.stripe.com/radar/rules)

- Raw: `raw/stripe-radar-rules-2026.md` (454 lines, 5 screenshots in `raw/assets/`)
- Created: `wiki/sources/source-stripe-radar-rules.md` (source #499)
- Updated: `wiki/concepts/stripe-radar.md` — added rules section (4 actions, syntax, 3DS attributes, Radar Assistant, EU note)
- Updated: `wiki/companies/stripe.md` — source_count 498→499, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Lists (docs.stripe.com/radar/lists)

- Raw: `raw/stripe-radar-lists-2026.md`
- Created: `wiki/sources/source-stripe-radar-lists.md` (source #498)
- Updated: `wiki/concepts/stripe-radar.md` — added block/allow lists section (default lists, custom types, 30-day limit, auto-population)
- Updated: `wiki/companies/stripe.md` — source_count 497→498, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Review Uncaptured Payments (docs.stripe.com/radar/reviews/auth-and-capture)

- Raw: `raw/stripe-radar-reviews-auth-capture-2026.md` (1 screenshot)
- Created: `wiki/sources/source-stripe-radar-reviews-auth-capture.md` (source #497)
- Updated: `wiki/concepts/stripe-radar.md` — added auth-capture review note (approve ≠ capture, auto-capture webhook pattern)
- Updated: `wiki/companies/stripe.md` — source_count 496→497, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Risk Insights (docs.stripe.com/radar/reviews/risk-insights)

- Raw: `raw/stripe-radar-risk-insights-2026.md` (5 screenshots in `raw/assets/`)
- Created: `wiki/sources/source-stripe-radar-risk-insights.md` (source #496)
- Updated: `wiki/concepts/stripe-radar.md` — added risk insights section (fraud factors, related payments, constraints)
- Updated: `wiki/companies/stripe.md` — source_count 495→496, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Review Payments (docs.stripe.com/radar/reviews)

- Raw: `raw/stripe-radar-reviews-2026.md` (3 screenshots in `raw/assets/`)
- Created: `wiki/sources/source-stripe-radar-reviews.md` (source #495)
- Updated: `wiki/concepts/stripe-radar.md` — added review queue section (Smart Refunds, actions, webhooks)
- Updated: `wiki/companies/stripe.md` — source_count 494→495, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Supported Payment Methods with Radar (docs.stripe.com/radar/supported-payment-methods)

- Raw: `raw/stripe-radar-supported-payment-methods-2026.md`
- Created: `wiki/sources/source-stripe-radar-supported-payment-methods.md` (source #494)
- Updated: `wiki/concepts/stripe-radar.md` — updated payment methods section with full/preview coverage table
- Updated: `wiki/companies/stripe.md` — source_count 493→494, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Risk Settings and Controls (docs.stripe.com/radar/risk-settings)

- Raw: `raw/stripe-radar-risk-settings-2026.md`
- Created: `wiki/sources/source-stripe-radar-risk-settings.md` (source #493)
- Updated: `wiki/concepts/stripe-radar.md` — added risk settings/controls section + 5 Radar scores table
- Updated: `wiki/companies/stripe.md` — source_count 492→493, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar for Issuing (docs.stripe.com/radar/issuing)

- Raw: `raw/stripe-radar-issuing-2026.md`
- Created: `wiki/sources/source-stripe-radar-issuing.md` (source #492)
- Updated: `wiki/concepts/stripe-radar.md` — added Radar for Issuing section
- Updated: `wiki/companies/stripe.md` — source_count 491→492, added source link
- Updated: `wiki/index.md` — added source entry
- No Issuing concept page created (thin content — 12 lines overview only)
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Multiprocessor (docs.stripe.com/radar/multiprocessor)

- Raw: `raw/stripe-radar-multiprocessor-2026.md`
- Created: `wiki/sources/source-stripe-radar-multiprocessor.md` (source #491)
- Updated: `wiki/concepts/stripe-radar.md` — added multiprocessor section (3 signals, prerequisites, Payment Evaluation API)
- Updated: `wiki/companies/stripe.md` — source_count 490→491, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Bot Abuse Prevention (docs.stripe.com/radar/bot-abuse-prevention)

- Raw: `raw/stripe-radar-bot-abuse-2026.md`
- Created: `wiki/sources/source-stripe-radar-bot-abuse.md` (source #490)
- Updated: `wiki/concepts/stripe-radar.md` — added bot abuse section (score 0-99, Checkout only, :bot_score: rules)
- Updated: `wiki/companies/stripe.md` — source_count 489→490, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — PAYG Abuse Evaluation (docs.stripe.com/radar/pay-as-you-go-abuse)

- Raw: `raw/stripe-radar-payg-abuse-2026.md`
- Created: `wiki/sources/source-stripe-radar-payg-abuse.md` (source #489)
- Updated: `wiki/concepts/stripe-radar.md` — added PAYG abuse evaluation section
- Updated: `wiki/companies/stripe.md` — source_count 488→489, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Free Trial Abuse Prevention (docs.stripe.com/radar/free-trial-abuse-prevention)

- Raw: `raw/stripe-radar-free-trial-abuse-2026.md`
- Created: `wiki/sources/source-stripe-radar-free-trial-abuse.md` (source #488)
- Updated: `wiki/concepts/stripe-radar.md` — added free trial abuse section
- Updated: `wiki/companies/stripe.md` — source_count 487→488, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Customer Evaluation API (docs.stripe.com/radar/multi-account-and-account-sharing-abuse)

- Raw: `raw/stripe-radar-customer-evaluation-2026.md`
- Created: `wiki/sources/source-stripe-radar-customer-evaluation.md` (source #487)
- Updated: `wiki/concepts/stripe-radar.md` — added Customer Evaluation API section (multi_accounting, account_sharing, lifecycle, Customer ID constraint)
- Updated: `wiki/companies/stripe.md` — source_count 486→487, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Custom Fraud Models (docs.stripe.com/radar/custom-fraud-models)

- Raw: `raw/stripe-radar-custom-fraud-models-2026.md`
- Created: `wiki/sources/source-stripe-radar-custom-fraud-models.md` (source #486)
- Updated: `wiki/concepts/stripe-radar.md` — added custom fraud models section
- Updated: `wiki/companies/stripe.md` — source_count 485→486, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Risk Evaluations (docs.stripe.com/radar/risk-evaluation)

- Raw: `raw/stripe-radar-risk-evaluation-2026.md`
- Created: `wiki/sources/source-stripe-radar-risk-evaluation.md` (source #485)
- Updated: `wiki/concepts/stripe-radar.md` — added risk levels table, score thresholds, object support, feedback loop, network coverage
- Updated: `wiki/companies/stripe.md` — source_count 484→485, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Radar Sessions (docs.stripe.com/radar/radar-session)

- Raw: `raw/stripe-radar-sessions-2026.md`
- Created: `wiki/sources/source-stripe-radar-sessions.md` (source #484)
- Updated: `wiki/concepts/stripe-radar.md` — added Radar Sessions section (when to use, flow, on/off-session strategy)
- Updated: `wiki/companies/stripe.md` — source_count 483→484, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Optimize Radar Risk Factors (docs.stripe.com/radar/optimize-risk-factors)

- Raw: `raw/stripe-radar-optimize-risk-factors-2026.md`
- Created: `wiki/sources/source-stripe-radar-optimize-risk-factors.md` (source #483)
- Updated: `wiki/concepts/stripe-radar.md` — added risk factor impact table, integration ranking, best practices
- Updated: `wiki/companies/stripe.md` — source_count 482→483, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — How Radar Works (docs.stripe.com/radar/how-radar-works)

- Raw: `raw/stripe-radar-how-it-works-2026.md`
- Created: `wiki/sources/source-stripe-radar-how-it-works.md` (source #482)
- Created: `wiki/concepts/stripe-radar.md` — 3 tiers, pricing, payment methods, 6 features, dispute integration
- Updated: `wiki/companies/stripe.md` — source_count 481→482, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-10] ingest | Stripe — Smart Disputes Auto-Respond (docs.stripe.com/disputes/smart-disputes-auto-respond)

- Raw: `raw/stripe-disputes-smart-disputes-auto-respond-2026.md`
- Created: `wiki/sources/source-stripe-smart-disputes-auto-respond.md` (source #481)
- Updated: `wiki/concepts/disputes.md` — added auto-respond config (toggle, Connect platform API, preference field)
- Updated: `wiki/companies/stripe.md` — source_count 480→481, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Set Up Smart Disputes (docs.stripe.com/disputes/set-up-smart-disputes)

- Raw: `raw/stripe-disputes-smart-disputes-setup-2026.md`
- Created: `wiki/sources/source-stripe-smart-disputes-setup.md` (source #480)
- Updated: `wiki/concepts/disputes.md` — added Smart Disputes API fields (intended_submission_method, status lifecycle)
- Updated: `wiki/companies/stripe.md` — source_count 479→480, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Smart Disputes (docs.stripe.com/disputes/smart-disputes)

- Raw: `raw/stripe-disputes-smart-disputes-2026.md` (4 images in `raw/assets/`)
- Created: `wiki/sources/source-stripe-smart-disputes.md` (source #479)
- Updated: `wiki/concepts/disputes.md` — added win-only fee note to Smart Disputes table
- Updated: `wiki/companies/stripe.md` — source_count 478→479, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — How Dispute Prevention Works (docs.stripe.com/disputes/get-started/prevention)

- Raw: `raw/stripe-disputes-prevention-how-it-works-2026.md`
- Created: `wiki/sources/source-stripe-disputes-prevention-how-it-works.md` (source #478)
- Updated: `wiki/concepts/disputes.md` — added RDR limitation, CE 3.0 pre-dispute block criteria
- Updated: `wiki/companies/stripe.md` — source_count 477→478, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Dispute Prevention (docs.stripe.com/disputes/prevention)

- Raw: `raw/stripe-disputes-prevention-2026.md` (5 diagram images in `raw/assets/`)
- Created: `wiki/sources/source-stripe-disputes-prevention.md` (source #477)
- Updated: `wiki/concepts/disputes.md` — added prevention tools table (resolution/deflection/Smart Disputes)
- Updated: `wiki/companies/stripe.md` — source_count 476→477, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Dispute and Fraud Monitoring Programs (docs.stripe.com/disputes/monitoring-programs)

- Raw: `raw/stripe-disputes-monitoring-programs-2026.md` (325 lines)
- Created: `wiki/sources/source-stripe-disputes-monitoring-programs.md` (source #476)
- Created: `wiki/concepts/stripe-dispute-monitoring-programs.md` — VAMP/VSEFP, ECM/HECM/EFM, AusPayNet FMP thresholds and fine schedules
- Updated: `wiki/companies/stripe.md` — source_count 475→476, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-10] ingest | Stripe — Measuring Disputes (docs.stripe.com/disputes/measuring)

- Raw: `raw/stripe-disputes-measuring-2026.md` (3 chart images in `raw/assets/`)
- Created: `wiki/sources/source-stripe-disputes-measuring.md` (source #475)
- Updated: `wiki/concepts/disputes.md` — added measuring metrics table (activity vs rate, 0.75% threshold, EFW/VAMP)
- Updated: `wiki/companies/stripe.md` — source_count 474→475, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — High Risk Merchant Lists (docs.stripe.com/disputes/monitoring-programs)

- Raw: `raw/stripe-disputes-high-risk-lists-2026.md`
- Created: `wiki/sources/source-stripe-disputes-high-risk-lists.md` (source #474)
- Created: `wiki/concepts/stripe-high-risk-merchant-lists.md` — MATCH/VMSS criteria, thresholds, removal rules
- Updated: `wiki/companies/stripe.md` — source_count 473→474, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-10] ingest | Stripe — Dispute Withdrawals (docs.stripe.com/disputes/withdrawing)

- Raw: `raw/stripe-disputes-withdrawals-2026.md`
- Created: `wiki/sources/source-stripe-disputes-withdrawals.md` (source #473)
- Updated: `wiki/concepts/disputes.md` — added withdrawal section (withdrawn ≠ won, evidence still required, late withdrawals)
- Updated: `wiki/companies/stripe.md` — source_count 472→473, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-10] ingest | Stripe — Visa Compliance Disputes (docs.stripe.com/disputes/api/visa-compliance)

- Raw: `raw/stripe-disputes-visa-compliance-2026.md`
- Created: `wiki/sources/source-stripe-disputes-visa-compliance.md` (source #472)
- Updated: `wiki/concepts/disputes.md` — added Visa compliance section (identify, close vs respond, fee_acknowledged requirement)
- Updated: `wiki/companies/stripe.md` — source_count 471→472, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Visa CE 3.0 Disputes API (docs.stripe.com/disputes/api/visa-ce3)

- Raw: `raw/stripe-disputes-visa-ce3-2026.md`
- Created: `wiki/sources/source-stripe-disputes-visa-ce3.md` (source #471)
- Updated: `wiki/concepts/disputes.md` — added CE 3.0 API details (qualifying criteria, status values, test card, fallback rule)
- Updated: `wiki/companies/stripe.md` — source_count 470→471, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Disputes API (docs.stripe.com/disputes/api)

- Raw: `raw/stripe-disputes-api-2026.md`
- Created: `wiki/sources/source-stripe-disputes-api.md` (source #470)
- Updated: `wiki/concepts/disputes.md` — added Stripe Disputes API section (retrieve/update/list, evidence types, deadline field)
- Updated: `wiki/companies/stripe.md` — source_count 469→470, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Dispute Evidence Best Practices (docs.stripe.com/disputes/best-practices)

- Raw: `raw/stripe-disputes-best-practices-2026.md` (image: `raw/assets/stripe-disputes-best-practice-file-length.png`)
- Created: `wiki/sources/source-stripe-disputes-best-practices.md` (source #469)
- Updated: `wiki/concepts/disputes.md` — added best practices section (win likelihood, file limits, partial refund, acceptance rules)
- Updated: `wiki/companies/stripe.md` — source_count 468→469, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Dispute Sample Evidence Packets (docs.stripe.com/disputes/visual-evidence)

- Raw: `raw/stripe-disputes-visual-evidence-2026.md` (62 images → `raw/assets/stripe-disputes-evidence-*.png`)
- Created: `wiki/sources/source-stripe-disputes-visual-evidence.md` (source #468)
- Updated: `wiki/concepts/disputes.md` — added visual evidence reference
- Updated: `wiki/companies/stripe.md` — source_count 467→468, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Dispute Reason Codes (docs.stripe.com/disputes/reason-codes-defense-requirements)

- Raw: `raw/stripe-disputes-reason-codes-2026.md` (461 lines)
- Created: `wiki/sources/source-stripe-disputes-reason-codes.md` (source #467)
- Updated: `wiki/concepts/disputes.md` — added customer pre-dispute obligation rule + CP/CNP fraud evidence patterns
- Updated: `wiki/companies/stripe.md` — source_count 466→467, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Dispute Reason Code Categories (docs.stripe.com/disputes/categories)

- Raw: `raw/stripe-disputes-categories-2026.md` (1009 lines)
- Created: `wiki/sources/source-stripe-disputes-categories.md` (source #466)
- Updated: `wiki/concepts/disputes.md` — added 8-category framework table + product-type evidence summary
- Updated: `wiki/companies/stripe.md` — source_count 465→466, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — Respond to Disputes (docs.stripe.com/disputes/responding)

- Raw: `raw/stripe-disputes-responding-2026.md`
- Created: `wiki/sources/source-stripe-disputes-responding.md` (source #465)
- Updated: `wiki/concepts/disputes.md` — added responding section (deadline, Visa CE 3.0, compliance disputes, inquiry accept ≠ resolve, evidence rules)
- Updated: `wiki/companies/stripe.md` — source_count 464→465, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe — How Disputes Work (docs.stripe.com/disputes/how-disputes-work)

- Raw: `raw/stripe-disputes-how-disputes-work-2026.md` (image: `raw/assets/stripe-disputes-lifecycle.png`)
- Created: `wiki/sources/source-stripe-disputes-how-disputes-work.md` (source #464)
- Updated: `wiki/concepts/disputes.md` — added full Stripe section (EFWs, inquiries, lifecycle, fees, unchallengeable disputes, Stripe vs PayPal comparison); resolved open question on Stripe dispute API
- Updated: `wiki/companies/stripe.md` — source_count 463→464, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe Network Decline Codes (docs.stripe.com/declines/network-codes)

- Raw: `raw/stripe-network-decline-codes-2026.md`
- Created: `wiki/sources/source-stripe-network-decline-codes.md` (source #463)
- Updated: `wiki/concepts/stripe-declines.md` — added network codes section (7 payment methods, common patterns)
- Updated: `wiki/companies/stripe.md` — source_count 462→463, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe Decline Codes (docs.stripe.com/declines/codes)

- Raw: `raw/stripe-decline-codes-2026.md`
- Created: `wiki/sources/source-stripe-decline-codes.md` (source #462)
- Updated: `wiki/concepts/stripe-declines.md` — added decline codes reference section (50 card + 19 LPM codes, masking rules, deprecated codes)
- Updated: `wiki/companies/stripe.md` — source_count 461→462, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe Card Declines (docs.stripe.com/declines/card)

- Raw: `raw/stripe-card-declines-2026.md` (image: `raw/assets/stripe-card-declined-payment-dashboard.png`)
- Created: `wiki/sources/source-stripe-card-declines.md` (source #461)
- Updated: `wiki/concepts/stripe-declines.md` — added network codes, advice_code table, retry limit, programmatic handling, on/off-session, card restrictions
- Updated: `wiki/companies/stripe.md` — source_count 460→461, added source link
- Updated: `wiki/index.md` — added source entry
- No contradictions found

## [2026-05-09] ingest | Stripe Declines Overview (docs.stripe.com/declines)

- Raw: `raw/stripe-declines-2026.md`
- Created: `wiki/sources/source-stripe-declines-overview.md` (source #460)
- Created: `wiki/concepts/stripe-declines.md` — 3 failure types, outcome object fields, Radar block reasons, Adaptive Acceptance blocking, allow list
- Updated: `wiki/companies/stripe.md` — source_count 459→460, added source link
- Updated: `wiki/index.md` — added source + concept entries
- No contradictions found

## [2026-05-07] analysis | PayPal JS SDK v5 vs v6: multi-country switching comparison

- Created: `wiki/analyses/analysis-paypal-sdk-v5-vs-v6-multi-country.md`
- Covers: runtime config vs load-time config, React v8.x (PayPalScriptProvider) vs v9.x (PayPalProvider), Pay Later messaging cross-border, performance patterns (caching, parallelism, pre-warming), SSR support, browser caching advantage
- Sources: 7 wiki source pages referenced
- Updated: `wiki/index.md` — added analysis entry

## [2026-05-08] ingest | GitHub repo: stripe/react-stripe-js (github.com/stripe/react-stripe-js)

- Cloned at commit 58e7e27bfc6560db3636791496958e5c6ccda9ee (@stripe/react-stripe-js v6.3.0)
- Stub file: `raw/github-react-stripe-js.md`
- Saved 12 key files to `raw/github-react-stripe-js/`:
  - Core: README.md, src/index.ts, src/types/index.ts
  - Components: src/components/Elements.tsx, createElementComponent.tsx, EmbeddedCheckoutProvider.tsx, EmbeddedCheckout.tsx
  - Checkout path: src/checkout/index.ts, src/checkout/components/CheckoutElementsProvider.tsx, src/checkout/types/index.ts
  - Examples: examples/hooks/9-Payment-Element.js, examples/hooks/11-Custom-Checkout.js
- Created: `wiki/sources/source-github-react-stripe-js.md` — source #459
- Updated: `wiki/concepts/stripe-elements.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 458 → 459, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | GitHub repo: stripe/stripe-node (github.com/stripe/stripe-node)

- Cloned at commit 1899375db06ae1e102a93637e193f8c9cb1de831 (SDK v22.1.1, OpenAPI spec v2252)
- Stub file: `raw/github-stripe-node.md` — navigation guide + file table
- Saved 14 key files to `raw/github-stripe-node/`:
  - Core: README.md, src/stripe.core.ts, src/Error.ts, src/Webhooks.ts, src/autoPagination.ts
  - Infrastructure: src/StripeResource.ts, src/RequestSender.ts, src/ResourceNamespace.ts, src/Types.ts, src/shared.ts
  - Resources: src/resources/PaymentIntents.ts (14,995 lines), src/resources/Checkout/Sessions.ts (7,618 lines)
  - Examples: examples/webhook-signing/README.md, examples/webhook-signing/express/main.ts
- Created: `wiki/concepts/stripe-node-sdk.md` — new concept page
- Created: `wiki/sources/source-github-stripe-node.md` — source #458
- Updated: `wiki/companies/stripe.md` — source_count 457 → 458, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: React Stripe.js reference (docs.stripe.com/sdks/stripejs-react)

- Raw file: `raw/stripe-react-stripejs-2025.md` (673 lines); no CDN assets; prop tables reformatted by linter
- Created: `wiki/sources/source-stripe-react-stripejs.md` — source #457
- Updated: `wiki/concepts/stripe-elements.md` — added React Stripe.js API section (both paths, key rules) + source link
- Updated: `wiki/companies/stripe.md` — source_count 456 → 457, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Supported currencies (docs.stripe.com/currencies)

- Raw file: `raw/stripe-currencies-2025.md` (191 lines); no CDN assets; verbatim
- Created: `wiki/concepts/stripe-currencies.md` — new concept page (first source on Stripe currencies)
- Created: `wiki/sources/source-stripe-currencies.md` — source #456
- Updated: `wiki/companies/stripe.md` — source_count 455 → 456, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Strong Customer Authentication readiness (docs.stripe.com/strong-customer-authentication)

- Raw file: `raw/stripe-sca-readiness-2025.md` (175 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-sca-readiness.md` — source #455
- Updated: `wiki/concepts/stripe-3d-secure.md` — added SCA Readiness section (grandfathering, off-session checklist, MIT mandate) + source link; fixed linter warning
- Updated: `wiki/companies/stripe.md` — source_count 454 → 455, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Querying authentication conversion (docs.stripe.com/payments/3d-secure/3ds-sigma-query)

- Raw file: `raw/stripe-3ds-sigma-query-2025.md` (109 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-3ds-sigma-query.md` — source #454
- Updated: `wiki/concepts/stripe-3d-secure.md` — added Sigma Analytics section + source link
- Updated: `wiki/companies/stripe.md` — source_count 453 → 454, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Import 3D Secure results (docs.stripe.com/payments/payment-intents/three-d-secure-import)

- Raw file: `raw/stripe-3ds-import-2025.md` (354 lines); no CDN assets; standard linter reformatting
- Created: `wiki/sources/source-stripe-3ds-import.md` — source #453
- Updated: `wiki/concepts/stripe-3d-secure.md` — added Import 3DS Results section + source link
- Updated: `wiki/companies/stripe.md` — source_count 452 → 453, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Standalone 3DS (docs.stripe.com/payments/3d-secure/standalone-3d-secure)

- Raw file: `raw/stripe-standalone-3ds-2025.md` (24 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-standalone-3ds.md` — source #452
- Updated: `wiki/concepts/stripe-3d-secure.md` — added Standalone 3DS section + source link
- Updated: `wiki/companies/stripe.md` — source_count 451 → 452, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: SCA exemptions (docs.stripe.com/payments/3d-secure/strong-customer-authentication-exemptions)

- Raw file: `raw/stripe-sca-exemptions-2025.md` (44 lines); no CDN assets; SCA table reformatted by linter
- Created: `wiki/sources/source-stripe-sca-exemptions.md` — source #451
- Updated: `wiki/concepts/stripe-3d-secure.md` — added SCA Exemptions section + source link; fixed linter warning
- Updated: `wiki/companies/stripe.md` — source_count 450 → 451, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Authenticate with 3D Secure (docs.stripe.com/payments/3d-secure/authentication-flow)

- Raw file: `raw/stripe-3d-secure-authentication-flow-2025.md` (566 lines); 10 CDN images downloaded; linter reformatting (quotes, res.json); deprecation notice bullets moved outside blockquote
- Created: `wiki/concepts/stripe-3d-secure.md` — new concept page (first source on Stripe 3DS)
- Created: `wiki/sources/source-stripe-3d-secure-authentication-flow.md` — source #450
- Updated: `wiki/companies/stripe.md` — source_count 449 → 450, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Recommendations (docs.stripe.com/payments/analytics/recommendations)

- Raw file: `raw/stripe-payments-recommendations-2025.md` (90 lines); no CDN assets; impact table reformatted by linter
- Created: `wiki/sources/source-stripe-payments-recommendations.md` — source #449
- Updated: `wiki/concepts/stripe-authorization-boost.md` — added General Recommendations section + source link
- Updated: `wiki/companies/stripe.md` — source_count 448 → 449, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Set up an A/B test for Authorization Boost (docs.stripe.com/payments/analytics/authorization-boost)

- Raw file: `raw/stripe-authorization-boost-ab-test-2025.md` (98 lines); no CDN assets; verbatim ("Request early access" section is a stub)
- Created: `wiki/sources/source-stripe-authorization-boost-ab-test.md` — source #448
- Updated: `wiki/concepts/stripe-authorization-boost.md` — added A/B test section + source link; fixed linter warnings
- Updated: `wiki/companies/stripe.md` — source_count 447 → 448, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Payments optimization (docs.stripe.com/payments/analytics/optimization)

- Raw file: `raw/stripe-payments-optimization-2025.md` (136 lines); 2 CDN images downloaded; Adaptive Acceptance table reformatted by linter
- Created: `wiki/concepts/stripe-authorization-boost.md` — new concept page (first source on Authorization Boost)
- Created: `wiki/sources/source-stripe-payments-optimization.md` — source #447
- Updated: `wiki/companies/stripe.md` — source_count 446 → 447, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Set up future payments using Elements and Link (docs.stripe.com/payments/link/save-and-reuse)

- Raw file: `raw/stripe-link-save-and-reuse-2025.md` (1,263 lines); 7 CDN images reused from previous guide; linter reformatting
- Created: `wiki/sources/source-stripe-link-save-and-reuse.md` — source #446
- Updated: `wiki/concepts/stripe-link.md` — added SetupIntent save-and-reuse reference to Custom Checkout section + source link; fixed linter warning (blank line before list)
- Updated: `wiki/companies/stripe.md` — source_count 445 → 446, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Build a custom checkout page that includes Link (docs.stripe.com/payments/link/add-link-elements-integration)

- Raw file: `raw/stripe-add-link-elements-integration-2025.md` (1,424 lines); 8 new CDN images downloaded + 1 reused; linter reformatting
- Created: `wiki/sources/source-stripe-add-link-elements-integration.md` — source #445
- Updated: `wiki/concepts/stripe-link.md` — added Custom Checkout Page section (3 strategies, same-page update, 7-day capture, submit) + source link
- Updated: `wiki/companies/stripe.md` — source_count 444 → 445, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link in different payment integrations (docs.stripe.com/payments/link/link-payment-integrations)

- Raw file: `raw/stripe-link-payment-integrations-2025.md` (87 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-link-payment-integrations.md` — source #444
- Updated: `wiki/concepts/stripe-link.md` — added key rules to Integration Paths (IC+ caveat, backup PM, fixed values, passing-link gotcha) + source link
- Updated: `wiki/companies/stripe.md` — source_count 443 → 444, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link with Invoicing (docs.stripe.com/payments/link/invoicing)

- Raw file: `raw/stripe-invoicing-link-2025.md` (24 lines); 1 CDN image downloaded (`stripe-link-in-hosted-invoice.png`); verbatim
- Created: `wiki/sources/source-stripe-invoicing-link.md` — source #443
- Updated: `wiki/concepts/stripe-link.md` — added Invoicing section + source link
- Updated: `wiki/companies/stripe.md` — source_count 442 → 443, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link in the Mobile Payment Element (docs.stripe.com/payments/link/mobile-payment-element-link)

- Raw file: `raw/stripe-mobile-payment-element-link-2025.md` (77 lines); 1 CDN image downloaded (`stripe-link-in-ios.png`, 248 KB); verbatim
- Created: `wiki/sources/source-stripe-mobile-payment-element-link.md` — source #442
- Updated: `wiki/concepts/stripe-link.md` — added Mobile Payment Element section (iOS/Android/RN prefill syntax, sandbox OTP 000000) + source link
- Updated: `wiki/companies/stripe.md` — source_count 441 → 442, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link in the Card Element (docs.stripe.com/payments/link/card-element-link)

- Raw file: `raw/stripe-card-element-link-2025.md` (134 lines); 3 CDN images downloaded (`stripe-link-card-element-*.png`, 98–161 KB); verbatim
- Created: `wiki/sources/source-stripe-card-element-link.md` — source #441
- Updated: `wiki/concepts/stripe-link.md` — added deprecated Card Element section (display requirements, Connect eligibility) + source link
- Updated: `wiki/companies/stripe.md` — source_count 440 → 441, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link in the Payment Request Button (docs.stripe.com/payments/link/payment-request-button-link)

- Raw file: `raw/stripe-payment-request-button-link-2025.md` (31 lines); 1 CDN image downloaded (`stripe-link-payment-request-button.png`, 145 KB); verbatim
- Created: `wiki/sources/source-stripe-payment-request-button-link.md` — source #440
- Updated: `wiki/concepts/stripe-link.md` — added deprecated Payment Request Button section + source link
- Updated: `wiki/companies/stripe.md` — source_count 439 → 440, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link in the Payment Element (docs.stripe.com/payments/link/payment-element-link)

- Raw file: `raw/stripe-payment-element-link-2025.md` (116 lines); 1 CDN image downloaded (`stripe-link-in-payment-element.png`, 430 KB); linter reformatting (quotes, table)
- Created: `wiki/sources/source-stripe-payment-element-link.md` — source #439
- Updated: `wiki/concepts/stripe-link.md` — added Payment Element Integration section (pass-email vs collect-email, prefill tool, accelerated sign-up) + source link
- Updated: `wiki/companies/stripe.md` — source_count 438 → 439, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link in the Express Checkout Element (docs.stripe.com/payments/link/express-checkout-element-link)

- Raw file: `raw/stripe-express-checkout-link-2025.md` (44 lines); 1 CDN image downloaded (`stripe-link-express-checkout-element.png`, 181 KB); linter reformatting
- Created: `wiki/sources/source-stripe-express-checkout-link.md` — source #438
- Updated: `wiki/concepts/stripe-link.md` — added Express Checkout Element section + source link
- Updated: `wiki/companies/stripe.md` — source_count 437 → 438, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Explore the Link Authentication Element (docs.stripe.com/payments/link/elements-link)

- Raw file: `raw/stripe-elements-link-2025.md` (134 lines); 1 CDN image downloaded (`stripe-link-authentication-element.png`, 639 KB); linter reformatting (quotes)
- Created: `wiki/sources/source-stripe-elements-link.md` — source #437
- Updated: `wiki/concepts/stripe-link.md` — added page order / multi-page / signup PMs to Auth Element section + source link
- Updated: `wiki/companies/stripe.md` — source_count 436 → 437, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Link with Checkout (docs.stripe.com/payments/link/checkout-link)

- Raw file: `raw/stripe-checkout-link-2025.md` (128 lines); 2 CDN images downloaded; linter reformatted manual session code block
- Created: `wiki/sources/source-stripe-checkout-link.md` — source #436
- Updated: `wiki/concepts/stripe-link.md` — added Checkout Integration section (dynamic vs manual, OTP codes, disable) + source link
- Updated: `wiki/companies/stripe.md` — source_count 435 → 436, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: UPI on Link (docs.stripe.com/payments/link/upi)

- Raw file: `raw/stripe-upi-on-link-2025.md` (61 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-upi-on-link.md` — source #435
- Updated: `wiki/concepts/stripe-link.md` — added UPI on Link section (QR/app redirect, 60-day refunds, uncontestable disputes) + source link
- Updated: `wiki/companies/stripe.md` — source_count 434 → 435, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Stablecoins on Link (docs.stripe.com/payments/link/stablecoins)

- Raw file: `raw/stripe-stablecoins-on-link-2025.md` (62 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-stablecoins-on-link.md` — source #434
- Updated: `wiki/concepts/stripe-link.md` — added Stablecoins on Link section + source link
- Updated: `wiki/companies/stripe.md` — source_count 433 → 434, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Pix on Link (docs.stripe.com/payments/link/pix)

- Raw file: `raw/stripe-pix-on-link-2025.md` (67 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-pix-on-link.md` — source #433
- Updated: `wiki/concepts/stripe-link.md` — added Pix on Link section (Ebanx, IOF tax, limits) + source link
- Updated: `wiki/companies/stripe.md` — source_count 432 → 433, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Klarna on Link (docs.stripe.com/payments/link/klarna)

- Raw file: `raw/stripe-klarna-on-link-2025.md` (64 lines); 7 CDN images downloaded to `raw/assets/stripe-klarna-link-*.png`
- Created: `wiki/sources/source-stripe-klarna-on-link.md` — source #432
- Updated: `wiki/concepts/stripe-link.md` — added Klarna on Link section + source link
- Updated: `wiki/companies/stripe.md` — source_count 431 → 432, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Instant Bank Payments (docs.stripe.com/payments/link/instant-bank-payments)

- Raw file: `raw/stripe-instant-bank-payments-2025.md` (185 lines); 9 CDN images downloaded to `raw/assets/stripe-ibp-*.png`
- Created: `wiki/concepts/stripe-instant-bank-payments.md` — new concept page (first source on IBP)
- Created: `wiki/sources/source-stripe-instant-bank-payments.md` — source #431
- Updated: `wiki/concepts/stripe-link.md` — linked IBP in Funding Methods section
- Updated: `wiki/companies/stripe.md` — source_count 430 → 431, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] create | Stripe Link concept page

- Created: `wiki/concepts/stripe-link.md` — consolidates 3 Link sources (link, link-payment-methods, link-authentication-element)
- Updated: `wiki/concepts/stripe-wallets.md` — trimmed Link Details to summary + cross-reference
- Updated: `wiki/sources/source-stripe-link.md` and `source-stripe-link-payment-methods.md` — added concept page link
- Updated: `wiki/index.md` — added concept page entry

## [2026-05-08] ingest | Stripe: Link payment methods (docs.stripe.com/payments/wallets/link)

- Raw file: `raw/stripe-link-payment-methods-2025.md` (62 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-link-payment-methods.md` — source #430
- Updated: `wiki/concepts/stripe-wallets.md` — added Link payment methods section to Link Details, added source link
- Updated: `wiki/companies/stripe.md` — source_count 429 → 430, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Payment method configurations (docs.stripe.com/payments/payment-method-configurations)

- Raw file: `raw/stripe-payment-method-configurations-2025.md` (194 lines); 1 CDN image downloaded to `raw/assets/stripe-payment-method-configurations.png` (168 KB)
- Created: `wiki/concepts/stripe-payment-method-configurations.md` — new concept page (first source on PM configs)
- Created: `wiki/sources/source-stripe-payment-method-configurations.md` — source #429
- Updated: `wiki/concepts/stripe-dynamic-payment-methods.md` — linked PM configurations row to new concept page
- Updated: `wiki/companies/stripe.md` — source_count 428 → 429, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Payment method rules (docs.stripe.com/payments/payment-method-rules)

- Raw file: `raw/stripe-payment-method-rules-2025.md` (78 lines); 2 CDN images downloaded to `raw/assets/stripe-pm-rules-*.png`
- Created: `wiki/concepts/stripe-payment-method-rules.md` — new concept page (first source on PM rules)
- Created: `wiki/sources/source-stripe-payment-method-rules.md` — source #428
- Updated: `wiki/concepts/stripe-dynamic-payment-methods.md` — linked PM rules row to new concept page
- Updated: `wiki/companies/stripe.md` — source_count 427 → 428, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: A/B testing a payment method (docs.stripe.com/payments/a-b-testing)

- Raw file: `raw/stripe-a-b-testing-payment-methods-2025.md` (174 lines); 5 CDN images downloaded to `raw/assets/stripe-ab-test-*.png`
- Created: `wiki/concepts/stripe-ab-testing-payment-methods.md` — new concept page (first source on A/B testing PMs)
- Created: `wiki/sources/source-stripe-a-b-testing-payment-methods.md` — source #427
- Updated: `wiki/concepts/stripe-dynamic-payment-methods.md` — linked A/B testing to new concept page
- Updated: `wiki/companies/stripe.md` — source_count 426 → 427, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Dynamic payment methods (docs.stripe.com/payments/payment-methods/dynamic-payment-methods)

- Raw file: `raw/stripe-dynamic-payment-methods-2025.md` (156 lines); no CDN assets; linter joined bash continuation lines
- Created: `wiki/concepts/stripe-dynamic-payment-methods.md` — new concept page (first source on dynamic PMs)
- Created: `wiki/sources/source-stripe-dynamic-payment-methods.md` — source #426
- Updated: `wiki/concepts/stripe-payment-methods.md` — added cross-reference to new concept page
- Updated: `wiki/companies/stripe.md` — source_count 425 → 426, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Register domains for payment methods (docs.stripe.com/payments/payment-methods/pmd-registration)

- Raw file: `raw/stripe-pmd-registration-2025.md` (132 lines); no CDN assets; standard linter reformatting
- Created: `wiki/sources/source-stripe-pmd-registration.md` — source #425
- Updated: `wiki/concepts/stripe-wallets.md` — added source link
- Updated: `wiki/companies/stripe.md` — source_count 424 → 425, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Payment method support for platforms and marketplaces (docs.stripe.com/payments/payment-methods/payment-method-connect-support)

- Raw file: `raw/stripe-payment-method-connect-support-2025.md` (518 lines); no CDN assets; no code blocks
- Created: `wiki/sources/source-stripe-payment-method-connect-support.md` — source #424
- Updated: `wiki/concepts/stripe-payment-methods.md` — added source link with key Connect restrictions summary
- Updated: `wiki/companies/stripe.md` — source_count 423 → 424, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Payment method support (docs.stripe.com/payments/payment-methods/payment-method-support)

- Raw file: `raw/stripe-payment-method-support-2025.md` (344 lines); no CDN assets; large reference tables
- Created: `wiki/sources/source-stripe-payment-method-support.md` — source #423
- Updated: `wiki/concepts/stripe-payment-methods.md` — added source link noting comprehensive integration matrices
- Updated: `wiki/companies/stripe.md` — source_count 422 → 423, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: PayPal custom payment method (docs.stripe.com/payments/payment-methods/paypal-custom-payment-method)

- Raw file: `raw/stripe-paypal-custom-payment-method-2025.md` (10 lines); no CDN assets; verbatim
- Created: `wiki/sources/source-stripe-paypal-custom-payment-method.md` — source #422
- Updated: `wiki/concepts/stripe-custom-payment-methods.md` — added PayPal CPM use case + decision rule, added source link
- Updated: `wiki/companies/stripe.md` — source_count 421 → 422, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Custom payment methods (docs.stripe.com/payments/payment-methods/custom-payment-methods)

- Raw file: `raw/stripe-custom-payment-methods-2025.md` (149 lines); no CDN assets; standard linter reformatting
- Created: `wiki/sources/source-stripe-custom-payment-methods.md` — source #421
- Updated: `wiki/concepts/stripe-custom-payment-methods.md` — added PM API type, integration matrix, marks/compliance section, source link
- Updated: `wiki/companies/stripe.md` — source_count 420 → 421, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a payment using PAYCO in South Korea (docs.stripe.com/payments/payco/accept-a-payment)

- Raw file: `raw/stripe-payco-accept-payment-2025.md` (298 lines); no CDN assets; standard linter reformatting
- Created: `wiki/sources/source-stripe-payco-accept-payment.md` — source #420
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added PAYCO integration section (payment only, no recurring), added source link
- Updated: `wiki/companies/stripe.md` — source_count 419 → 420, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Set up future payments with Naver Pay (docs.stripe.com/payments/naver-pay/set-up-future-payments)

- Raw file: `raw/stripe-naver-pay-set-up-future-payments-2025.md` (572 lines); no CDN assets; standard linter reformatting; source bug: currency 'ngn' in setup_future_usage examples
- Created: `wiki/sources/source-stripe-naver-pay-set-up-future-payments.md` — source #419
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added Naver Pay Save/Recurring section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 418 → 419, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a payment using Naver Pay in South Korea (docs.stripe.com/payments/naver-pay/accept-a-payment)

- Raw file: `raw/stripe-naver-pay-accept-payment-2025.md` (313 lines); no CDN assets; standard linter reformatting
- Created: `wiki/sources/source-stripe-naver-pay-accept-payment.md` — source #418
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added Naver Pay integration section (funding source card/points, 28 countries incl. SG, branding requirement), added source link
- Updated: `wiki/companies/stripe.md` — source_count 417 → 418, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Set up future payments with Kakao Pay (docs.stripe.com/payments/kakao-pay/set-up-future-payments)

- Raw file: `raw/stripe-kakao-pay-set-up-future-payments-2025.md` (578 lines); no CDN assets; standard linter reformatting; source bug: currency 'ngn' in setup_future_usage examples; placeholder inconsistency PAYMENTMETHOD_ID vs PAYMENT_METHOD_ID
- Created: `wiki/sources/source-stripe-kakao-pay-set-up-future-payments.md` — source #417
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added Kakao Pay Save/Recurring section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 416 → 417, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a payment using Kakao Pay in South Korea (docs.stripe.com/payments/kakao-pay/accept-a-payment)

- Raw file: `raw/stripe-kakao-pay-accept-payment-2025.md` (310 lines); no CDN assets; standard linter reformatting
- Created: `wiki/sources/source-stripe-kakao-pay-accept-payment.md` — source #416
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added Kakao Pay integration section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 415 → 416, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Set up future payments with South Korean cards (docs.stripe.com/payments/kr-card/set-up-future-payments)

- Raw file: `raw/stripe-kr-card-set-up-future-payments-2025.md` (575 lines); no CDN assets; linter reformatting (quotes, res.json, if-condition); source bug: `currency: 'ngn'` in kr_card PaymentIntent examples (preserved verbatim)
- Created: `wiki/sources/source-stripe-kr-card-set-up-future-payments.md` — source #415
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added KR Card Save/Recurring section (Accounts v2, confirmKrCardSetup, automatic-only recurring), added source link
- Updated: `wiki/companies/stripe.md` — source_count 414 → 415, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a payment using local cards in South Korea (docs.stripe.com/payments/kr-card/accept-a-payment)

- Raw file: `raw/stripe-kr-card-accept-payment-2025.md` (300 lines); 1 CDN video downloaded to `raw/assets/stripe-kr-card-payment-flow.mov` (4.8 MB); linter reformatting (quotes, res.json indentation)
- Created: `wiki/sources/source-stripe-kr-card-accept-payment.md` — source #414
- Updated: `wiki/concepts/stripe-korea-payment-methods.md` — added KR Card integration section (incl. NICEPAY disclosure requirement), added source link
- Updated: `wiki/companies/stripe.md` — source_count 413 → 414, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: South Korean payment methods (docs.stripe.com/payments/countries/korea)

- Raw file: `raw/stripe-korea-payment-methods-2025.md` (203 lines); 1 CDN video downloaded to `raw/assets/stripe-korea-payment-flow.mp4` (6.5 MB)
- Created: `wiki/concepts/stripe-korea-payment-methods.md` — new concept page (first source on South Korea)
- Created: `wiki/sources/source-stripe-korea-payment-methods.md` — source #413
- Updated: `wiki/companies/stripe.md` — source_count 412 → 413, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Set up future payments with Naira card (docs.stripe.com/payments/ng-card/set-up-future-payments)

- Raw file: `raw/stripe-ng-card-set-up-future-payments-2025.md` (~397 lines); no CDN assets; linter reformatting (quotes, confirmNgCardSetup indentation, if-condition line split)
- Created: `wiki/sources/source-stripe-ng-card-set-up-future-payments.md` — source #412
- Updated: `wiki/concepts/stripe-nigeria-payment-methods.md` — added Naira Card Save/Recurring section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 411 → 412, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a payment using local cards in Nigeria (docs.stripe.com/payments/ng-card/accept-a-payment)

- Raw file: `raw/stripe-ng-card-accept-payment-2025.md` (~295 lines); no CDN assets; same linter reformatting as other Nigerian guides
- Created: `wiki/sources/source-stripe-ng-card-accept-payment.md` — source #411
- Updated: `wiki/concepts/stripe-nigeria-payment-methods.md` — added Naira Card integration section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 410 → 411, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a payment through local bank transfers in Nigeria (docs.stripe.com/payments/ng-bank-transfer/accept-a-payment)

- Raw file: `raw/stripe-ng-bank-transfer-accept-payment-2025.md` (294 lines); no CDN assets; linter reformatted node code blocks (single→double quotes, res.json indentation)
- Created: `wiki/sources/source-stripe-ng-bank-transfer-accept-payment.md` — source #410
- Updated: `wiki/concepts/stripe-nigeria-payment-methods.md` — added Naira Bank Transfer integration section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 409 → 410, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Nigerian payment methods (docs.stripe.com/payments/countries/nigeria)

- Raw file: `raw/stripe-nigeria-payment-methods-2025.md` (114 lines); no CDN assets; PDF URL reformatted to angle-bracket autolink (linter artifact)
- Created: `wiki/concepts/stripe-nigeria-payment-methods.md` — new concept page (first source on Nigeria)
- Created: `wiki/sources/source-stripe-nigeria-payment-methods.md` — source #409
- Updated: `wiki/companies/stripe.md` — source_count 408 → 409, added source link
- Updated: `wiki/index.md` — added source entry + concept page entry

## [2026-05-08] ingest | Stripe: Enable local payment methods by country (docs.stripe.com/payments/countries)

- Raw file: `raw/stripe-local-payment-methods-by-country-2025.md` (14 lines); no CDN assets
- Created: `wiki/sources/source-stripe-local-payment-methods-by-country.md` — source #408
- No concept page created — thin hub page; detail in country-specific subpages (not yet ingested)
- Updated: `wiki/companies/stripe.md` — source_count 407 → 408, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a WeChat Pay payment (docs.stripe.com/payments/wechat-pay/accept-a-payment)

- Raw file: `raw/stripe-wechat-pay-accept-payment-2025.md` (319 lines); no CDN assets; code reformatting artifact in SPA snippet (linter)
- Created: `wiki/sources/source-stripe-wechat-pay-accept-payment.md` — source #407
- Updated: `wiki/concepts/stripe-wallets.md` — added integration details to WeChat Pay Details section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 406 → 407, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: WeChat Pay payments (docs.stripe.com/payments/wechat-pay)

- Raw file: `raw/stripe-wechat-pay-2025.md` (161 lines); 1 italic fix; no CDN assets
- Created: `wiki/sources/source-stripe-wechat-pay.md` — source #406
- Updated: `wiki/concepts/stripe-wallets.md` — added WeChat Pay Details section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 405 → 406, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a Payment with Vipps (docs.stripe.com/payments/vipps/accept-a-payment)

- Raw file: `raw/stripe-vipps-accept-payment-2025.md` (1,123 lines); 7 italic fixes
- Created: `wiki/sources/source-stripe-vipps-accept-payment.md` — source #405
- Updated: `wiki/concepts/stripe-wallets.md` — added integration details to Vipps Details section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 404 → 405, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Vipps Payments (docs.stripe.com/payments/vipps)

- Raw file: `raw/stripe-vipps-2025.md` (171 lines); 1 CDN video downloaded (`raw/assets/stripe-vipps-flow.mp4`, 2.1 MB)
- Created: `wiki/sources/source-stripe-vipps.md` — source #404
- Updated: `wiki/concepts/stripe-wallets.md` — added Vipps Details section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 403 → 404, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Secure Remote Commerce Program Guide (docs.stripe.com/secure-remote-commerce)

- Raw file: `raw/stripe-secure-remote-commerce-2025.md` (137 lines); 1 italic fix
- Created: `wiki/sources/source-stripe-secure-remote-commerce.md` — source #403
- No concept page created (thin content — legacy integration being re-enabled)
- Updated: `wiki/concepts/stripe-payment-methods.md` — added source link (SRC already mentioned in wallets category)
- Updated: `wiki/companies/stripe.md` — source_count 402 → 403, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Accept a Payment with Satispay (docs.stripe.com/payments/satispay/accept-a-payment)

- Raw file: `raw/stripe-satispay-accept-payment-2025.md` (1,887 lines); 16 italic fixes, 1 CDN image downloaded (`raw/assets/stripe-satispay-checkout-visible.png`, 57 KB)
- Created: `wiki/sources/source-stripe-satispay-accept-payment.md` — source #402
- Updated: `wiki/concepts/stripe-wallets.md` — added integration details to Satispay Details section, added source link
- Updated: `wiki/companies/stripe.md` — source_count 401 → 402, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-08] ingest | Stripe: Satispay Payments (docs.stripe.com/payments/satispay)

- Raw file: `raw/stripe-satispay-2025.md` (185 lines); 1 CDN video downloaded (`raw/assets/stripe-satispay-flow.mp4`, 7.0 MB)
- Created: `wiki/sources/source-stripe-satispay.md` — source #401
- Updated: `wiki/concepts/stripe-wallets.md` — added Satispay Details section, fixed redirect column (— → Yes)
- Updated: `wiki/companies/stripe.md` — source_count 400 → 401, added source link
- Updated: `wiki/index.md` — added source entry

## [2026-05-07] ingest | Stripe: Set Up Future Revolut Pay Payments (docs.stripe.com/payments/revolut-pay/set-up-future-payments)

- Raw file: `raw/stripe-revolut-pay-set-up-future-payments-2025.md` (1,110 lines); 8 italic fixes (_off-session_ ×3, _subscription_ ×2, _client secret_ ×2, _confirm_ ×1)
- Source page: `wiki/sources/source-stripe-revolut-pay-set-up-future-payments.md` (source #400)
- Updated: `wiki/concepts/stripe-wallets.md` (Revolut Pay save/recurring details added: on-session always redirects, confirmRevolutPaySetup(), authorization text, detach triggers mandate.updated+payment_method.detached; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 399 → 400)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Payment with Revolut Pay (docs.stripe.com/payments/revolut-pay/accept-a-payment)

- Raw file: `raw/stripe-revolut-pay-accept-payment-2025.md` (1,869 lines); 15 italic fixes; 1 CDN PNG downloaded (stripe-revolut-pay-checkout-visible.png)
- Source page: `wiki/sources/source-stripe-revolut-pay-accept-payment.md` (source #399)
- Updated: `wiki/concepts/stripe-wallets.md` (Revolut Pay integration details added: 6 platforms, mobile redirect + desktop QR 20× refresh, 7-day manual capture, live mode auto-approves; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 398 → 399)
- Index updated

## [2026-05-07] ingest | Stripe: Revolut Pay Payments (docs.stripe.com/payments/revolut-pay)

- Raw file: `raw/stripe-revolut-pay-2025.md` (154 lines); 1 italic fix (_webhook_); .mp4 video downloaded to assets/stripe-revolut-pay-flow.mp4
- Source page: `wiki/sources/source-stripe-revolut-pay.md` (source #398)
- Updated: `wiki/concepts/stripe-wallets.md` (Revolut Pay Details section added: UK/EU, 6 currencies, full feature set, 120-day disputes, 35-day decision; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 397 → 398)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Payment with PayPay (docs.stripe.com/payments/paypay/accept-a-payment)

- Raw file: `raw/stripe-paypay-accept-payment-2025.md` (1,838 lines); 16 italic fixes (_Prices_ ×2, _client secret_ ×6, _webhook_ ×2, _PaymentIntent_ ×4, _sandbox_ ×2)
- Source page: `wiki/sources/source-stripe-paypay-accept-payment.md` (source #397)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPay integration details added: 6 platforms, payment mode only, redirect, live-mode no approve/decline, 5 error codes; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 396 → 397)
- Index updated

## [2026-05-07] ingest | Stripe: PayPay Payments (docs.stripe.com/payments/paypay)

- Raw file: `raw/stripe-paypay-2025.md` (109 lines); 1 italic fix (_webhook_)
- Source page: `wiki/sources/source-stripe-paypay.md` (source #396)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPay Details section added: Japan/JPY only, no recurring/Connect/disputes, 365-day instant refunds, 50–1M JPY limits; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 395 → 396)
- Index updated

## [2026-05-07] ingest | Stripe: Import Saved PayPal Payment Methods (docs.stripe.com/payments/paypal/import-saved-payment-methods)

- Raw file: `raw/stripe-paypal-import-2025.md` (65 lines); no fixes needed
- Source page: `wiki/sources/source-stripe-paypal-import.md` (source #395)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal import details added: billing_agreement_id on SetupIntent, offline mandate, no cancellation webhooks for imported BAIDs; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 394 → 395)
- Index updated

## [2026-05-07] ingest | Stripe: PayPal Payout Reconciliation (docs.stripe.com/payments/paypal/payout-reconciliation)

- Raw file: `raw/stripe-paypal-reconciliation-2025.md` (117 lines); 1 italic fix (_settle_)
- Source page: `wiki/sources/source-stripe-paypal-reconciliation.md` (source #394)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal reconciliation details added: reference field vs transaction_id, Invoice ID vs Transaction ID in settlement report, sFTP access; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 393 → 394)
- Index updated

## [2026-05-07] ingest | Stripe: Disputed PayPal Payments (docs.stripe.com/payments/paypal/disputed-payments)

- Raw file: `raw/stripe-paypal-disputes-2025.md` (102 lines); no fixes needed
- Source page: `wiki/sources/source-stripe-paypal-disputes.md` (source #393)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal dispute details expanded: 180-day window, evidence timeline, no Stripe appeals, multiple disputes per payment, 7 test patterns; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 392 → 393)
- Index updated

## [2026-05-07] ingest | Stripe: PayPal Settlement Preference (docs.stripe.com/payments/paypal/choose-settlement-preference)

- Raw file: `raw/stripe-paypal-settlement-2025.md` (59 lines); 2 italic fixes (_presentment currency_, _settlement currency_)
- Source page: `wiki/sources/source-stripe-paypal-settlement.md` (source #392)
- Updated: `wiki/concepts/stripe-wallets.md` (settlement details added: Connect always Stripe, Dashboard reporting differences, reconciliation, support ticket to change; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 391 → 392)
- Index updated

## [2026-05-07] ingest | Stripe: Set Up Future PayPal Payments (docs.stripe.com/payments/paypal/set-up-future-payments)

- Raw file: `raw/stripe-paypal-set-up-future-payments-2025.md` (1,124 lines); 18 italic fixes (_Customer_ ×6, _PaymentMethod_ ×6, _webhook_ ×4, _off-session payment_ ×4, _webhooks_ ×1, _confirm_ ×1)
- Source page: `wiki/sources/source-stripe-paypal-set-up-future-payments.md` (source #391)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal save/recurring details added: enablement flow, Checkout setup mode, confirmPayPalSetup(), Fraudnet risk_correlation_id, mandate BAID, on-session return_url rules, Accounts v2; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 390 → 391)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a PayPal Payment (docs.stripe.com/payments/paypal/accept-a-payment)

- Raw file: `raw/stripe-paypal-accept-payment-2025.md` (1,609 lines); 14 italic fixes (_Prices_, _client secret_ ×6, _webhook_ ×4, _confirm_, _honor period_)
- Source page: `wiki/sources/source-stripe-paypal-accept-payment.md` (source #390)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal integration details added: 5 platforms, auth windows by settlement type, preferred locale, statement descriptor, payer fields; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 389 → 390)
- Index updated (also added missing paypal-activate entry)

## [2026-05-07] ingest | Stripe: Activate PayPal Payments (docs.stripe.com/payments/paypal/activate)

- Raw file: `raw/stripe-paypal-activate-2025.md` (59 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-paypal-activate.md` (source #389)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal activation details added: EU ex Hungary, settlement preference, Connect manual onboarding with PayPal rep, account switch disables recurring; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 388 → 389)
- Index updated

## [2026-05-07] ingest | Stripe: PayPal Button (docs.stripe.com/payments/paypal/paypal-button)

- Raw file: `raw/stripe-paypal-button-2025.md` (90 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-paypal-button.md` (source #388)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal button details added: ECE + Checkout blockers, PayPal must not be sole PM type; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 387 → 388)
- Index updated

## [2026-05-07] ingest | Stripe: PayPal Payments (docs.stripe.com/payments/paypal)

- Raw file: `raw/stripe-paypal-2025.md` (160 lines); fixed `*Customer*` ×1 (line-start); 5 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-paypal.md` (source #387)
- Updated: `wiki/concepts/stripe-wallets.md` (PayPal via Stripe Details section added: EU merchants, marketplace Connect only, 180-day refunds, fees not in Stripe tax invoice, Seller Protection; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 386 → 387)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a MobilePay Payment (docs.stripe.com/payments/mobilepay/accept-a-payment)

- Raw file: `raw/stripe-mobilepay-accept-payment-2025.md` (1,888 lines); fixed `*Prices*` ×1, `*webhook*` ×4, `*client secret*` ×4, `*confirm*` ×3, `*PaymentMethod*` ×2, `*require*` ×1
- Source page: `wiki/sources/source-stripe-mobilepay-accept-payment.md` (source #386)
- Updated: `wiki/concepts/stripe-wallets.md` (MobilePay integration details added: 5-min auth window, manual capture full only, redirect_to_url, iOS/Android; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 385 → 386)
- Index updated

## [2026-05-07] ingest | Stripe: MobilePay Payments (docs.stripe.com/payments/mobilepay)

- Raw file: `raw/stripe-mobilepay-2025.md` (217 lines); fixed `*card authentication*` ×1, `*3D Secure challenge*` ×1, `*3D Secure authentication*` ×1; 1 PNG downloaded, 2 CloudFront .mp4 not downloaded
- Source page: `wiki/sources/source-stripe-mobilepay.md` (source #385)
- Updated: `wiki/concepts/stripe-wallets.md` (MobilePay Details section added: DK/FI card wallet, 3DS invisible, Dankort→Visa/MC, 35 DKK/month Denmark fee, liability shift only with 3DS; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 384 → 385)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a MB WAY Payment (docs.stripe.com/payments/mb-way/accept-a-payment)

- Raw file: `raw/stripe-mb-way-accept-payment-2025.md` (732 lines); fixed `*sandbox*` ×1, `*Prices*` ×1, `*client secret*` ×2, `*webhook*` ×2
- Source page: `wiki/sources/source-stripe-mb-way-accept-payment.md` (source #384)
- Updated: `wiki/concepts/stripe-wallets.md` (MB WAY integration details added: Elements beta flag, confirmMbWayPayment(), phone in billing details, 5 test phone numbers; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 383 → 384)
- Index updated

## [2026-05-07] ingest | Stripe: MB WAY Payments (docs.stripe.com/payments/mb-way)

- Raw file: `raw/stripe-mb-way-2025.md` (177 lines); fixed `*sandbox*` ×1; 1 stripecdn .mp4 video not downloaded
- Source page: `wiki/sources/source-stripe-mb-way.md` (source #383)
- Updated: `wiki/concepts/stripe-wallets.md` (MB WAY Details section added: phone-number wallet, limits, 365-day refunds, 7-day disputes, Stripe Inc descriptor; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 382 → 383)
- Index updated

## [2026-05-07] ingest | Stripe: Link (docs.stripe.com/payments/wallets/link)

- Raw file: `raw/stripe-link-2025.md` (109 lines); fixed `*Link*` ×1 (line-start pattern); fixed MD032 lint warning
- Source page: `wiki/sources/source-stripe-link.md` (source #382)
- Updated: `wiki/concepts/stripe-wallets.md` (Link Details section added: two PM type paths, Instant Bank Payments exclusive, Thailand/Brazil caveat; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 381 → 382)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a GrabPay Payment (docs.stripe.com/payments/grabpay/accept-a-payment)

- Raw file: `raw/stripe-grabpay-accept-payment-2025.md` (1,134 lines); fixed `*Subscriptions*` ×1, `*Prices*` ×1, `*subscription*` ×1, `*client secret*` ×2, `*webhook*` ×4, `*require*` ×1
- Source page: `wiki/sources/source-stripe-grabpay-accept-payment.md` (source #381)
- Updated: `wiki/concepts/stripe-wallets.md` (GrabPay integration details added: no minimum charge, 4 paths + mobile, confirmGrabPayPayment(), Android billing name; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 380 → 381)
- Index updated

## [2026-05-07] ingest | Stripe: GrabPay Payments (docs.stripe.com/payments/grabpay)

- Raw file: `raw/stripe-grabpay-2025.md` (106 lines); fixed `*webhook*` ×1; 1 .mp4 + 1 .pdf + 1 .zip not downloaded
- Source page: `wiki/sources/source-stripe-grabpay.md` (source #380)
- Updated: `wiki/concepts/stripe-wallets.md` (GrabPay Details section added: SG/MY only, OTP redirect, no disputes/recurring, mandatory branding guidelines; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 379 → 380)
- Index updated

## [2026-05-07] ingest | Stripe: Google Pay (docs.stripe.com/google-pay)

- Raw file: `raw/stripe-google-pay-2025.md` (716 lines); fixed `*subscriptions*` ×1, `*client secret*` ×2, `*live mode*` ×2, `*Connect*` ×1; fixed MD032 lint warning
- Source page: `wiki/sources/source-stripe-google-pay.md` (source #379)
- Updated: `wiki/concepts/stripe-wallets.md` (Google Pay Details section added: Android/RN/Web, DPAN/FPAN/e-commerce token liability shift, domain registration, Sigma card_token_type; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 378 → 379)
- Index updated

## [2026-05-07] ingest | Stripe: Set Up Future Cash App Pay Payments (docs.stripe.com/payments/cash-app-pay/set-up-payment)

- Raw file: `raw/stripe-cash-app-pay-set-up-payment-2025.md` (850 lines); fixed `*Customer*` ×3, `*off-session*` ×3, `*subscription*` ×2, `*client secret*` ×3
- Source page: `wiki/sources/source-stripe-cash-app-pay-set-up-payment.md` (source #378)
- Updated: `wiki/concepts/stripe-wallets.md` (Cash App Pay save/recurring details added: confirmCashappSetup(), mobile_auth_url 30-sec expiry, 10-min session, authorization text, revocation; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 377 → 378)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Cash App Pay Payment (docs.stripe.com/payments/cash-app-pay/accept-a-payment)

- Raw file: `raw/stripe-cash-app-pay-accept-payment-2025.md` (2,541 lines); fixed `*Prices*` ×2, `*client secret*` ×5, `*webhook*` ×4, `*PaymentMethod*` ×1, `*confirm*` ×2, `*sandbox*` ×1, `*require*` ×1
- Source page: `wiki/sources/source-stripe-cash-app-pay-accept-payment.md` (source #377)
- Updated: `wiki/concepts/stripe-wallets.md` (Cash App Pay integration details added: 60-min auth window, 20× QR refresh, manual capture 7-day, Checkout setup/subscription mode, live auto-approves; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 376 → 377)
- Index updated

## [2026-05-07] ingest | Stripe: Cash App Pay Payments (docs.stripe.com/payments/cash-app-pay)

- Raw file: `raw/stripe-cash-app-pay-2025.md` (197 lines); fixed `*webhook*` ×1, `*off-session*` ×1; 1 CloudFront .mp4 video not downloaded; fixed MD032 lint warning
- Source page: `wiki/sources/source-stripe-cash-app-pay.md` (source #376)
- Updated: `wiki/concepts/stripe-wallets.md` (Cash App Pay Details section added: US-only, two-tier dispute liability, no PM cloning in Connect, manual capture, prohibited categories; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 375 → 376)
- Index updated

## [2026-05-07] ingest | Stripe: Apple Pay Liability Shift, Disputes, and Refunds (docs.stripe.com/apple-pay/disputes-refunds)

- Raw file: `raw/stripe-apple-pay-disputes-refunds-2025.md` (20 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-apple-pay-disputes-refunds.md` (source #375)
- Updated: `wiki/concepts/stripe-wallets.md` (Apple Pay liability shift nuance added: Visa iOS 16.2+ global, Europe below 16.2; disputes/refunds same as card; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 374 → 375)
- Index updated

## [2026-05-07] ingest | Stripe: Apple Pay Merchant Tokens (docs.stripe.com/apple-pay/merchant-tokens)

- Raw file: `raw/stripe-apple-pay-merchant-tokens-2025.md` (191 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-apple-pay-merchant-tokens.md` (source #374)
- Updated: `wiki/concepts/stripe-wallets.md` (MPAN request types added: recurring/auto-reload/deferred, Element config, fallback to DPAN, Sigma card_token_type field; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 373 → 374)
- Index updated

## [2026-05-07] ingest | Stripe: Manage Recurring Payments on Apple Pay (docs.stripe.com/apple-pay/apple-pay-recurring)

- Raw file: `raw/stripe-apple-pay-recurring-2025.md` (91 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-apple-pay-recurring.md` (source #373)
- Updated: `wiki/concepts/stripe-wallets.md` (Apple Pay recurring mechanics added: DPAN/MPAN, cryptogram expiry, immediate SetupIntent CIT required, on_session forbidden, Tokens API deprecated; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 372 → 373)
- Index updated

## [2026-05-07] ingest | Stripe: Cartes Bancaires with Apple Pay (docs.stripe.com/apple-pay/cartes-bancaires)

- Raw file: `raw/stripe-apple-pay-cartes-bancaires-2025.md` (77 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-apple-pay-cartes-bancaires.md` (source #372)
- Updated: `wiki/concepts/stripe-wallets.md` (Cartes Bancaires Apple Pay note added: EUR only, iOS one-line config, web automatic; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 371 → 372)
- Index updated

## [2026-05-07] ingest | Stripe: Apple Pay Best Practices (docs.stripe.com/apple-pay/best-practices)

- Raw file: `raw/stripe-apple-pay-best-practices-2025.md` (87 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-apple-pay-best-practices.md` (source #371)
- Updated: `wiki/concepts/stripe-wallets.md` (Apple Pay cert renewal details added: 25 mo, new CSR required, dual cert transition; conversion best practices; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 370 → 371)
- Index updated

## [2026-05-07] ingest | Stripe: Apple Pay (docs.stripe.com/apple-pay)

- Raw file: `raw/stripe-apple-pay-2025.md` (906 lines); fixed `*or*` ×1, `*Connect*` ×1; 1 GIF animation + 1 PNG screenshot downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-apple-pay.md` (source #370)
- Updated: `wiki/concepts/stripe-wallets.md` (Apple Pay Details section added: setup flow, web domain registration, merchant tokens iOS 16+, App Clips, in-app purchase eligibility, real card test limitation; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 369 → 370)
- Index updated

## [2026-05-07] ingest | Stripe: Set Up Future Amazon Pay Payments (docs.stripe.com/payments/amazon-pay/set-up-future-payments)

- Raw file: `raw/stripe-amazon-pay-set-up-future-payments-2025.md` (1,143 lines); fixed `*off-session*` ×3, `*subscription*` ×2, `*client secret*` ×2, `*confirm*` ×1
- Source page: `wiki/sources/source-stripe-amazon-pay-set-up-future-payments.md` (source #369)
- Updated: `wiki/concepts/stripe-wallets.md` (Amazon Pay save/recurring details added: confirmAmazonPaySetup(), redirect_to_url, authorization text, iOS/Android; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 368 → 369)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Payment with Amazon Pay (docs.stripe.com/payments/amazon-pay/accept-a-payment)

- Raw file: `raw/stripe-amazon-pay-accept-payment-2025.md` (1,381 lines); fixed `*Prices*` ×1, `*client secret*` ×4, `*webhook*` ×4; 1 PNG screenshot downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-amazon-pay-accept-payment.md` (source #368)
- Updated: `wiki/concepts/stripe-wallets.md` (Amazon Pay integration details added: 10-min auth window, 7-day manual capture, confirmPayment() with payment_method_data; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 367 → 368)
- Index updated

## [2026-05-07] ingest | Stripe: Amazon Pay Payments (docs.stripe.com/payments/amazon-pay)

- Raw file: `raw/stripe-amazon-pay-2025.md` (151 lines); fixed `*webhook*` ×1; 1 CloudFront .mp4 video not downloaded
- Source page: `wiki/sources/source-stripe-amazon-pay.md` (source #367)
- Updated: `wiki/concepts/stripe-wallets.md` (Amazon Pay Details section added: 240-day disputes, manual capture, 14-day non-card refund, SEPA+installments via Amazon; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 366 → 367)
- Index updated

## [2026-05-07] ingest | Stripe: Accept an Alipay Payment (docs.stripe.com/payments/alipay/accept-a-payment)

- Raw file: `raw/stripe-alipay-accept-payment-2025.md` (1,139 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*webhook*` ×4, `*require*` ×1, `*client secret*` ×1; 1 PNG screenshot downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-alipay-accept-payment.md` (source #366)
- Updated: `wiki/concepts/stripe-wallets.md` (Alipay integration details added: 5 paths, safepay/ URL scheme, Android SDK live-mode only, confirmAlipayPayment(); source linked)
- Updated: `wiki/companies/stripe.md` (source_count 365 → 366)
- Index updated

## [2026-05-07] ingest | Stripe: Alipay Payments (docs.stripe.com/payments/alipay)

- Raw file: `raw/stripe-alipay-2025.md` (170 lines); fixed `*webhook*` ×1
- Source page: `wiki/sources/source-stripe-alipay.md` (source #365)
- Updated: `wiki/concepts/stripe-wallets.md` (Alipay Details section added: CNY+10 currencies, 39 countries, 90-day refunds, invite-only recurring, Connect partial/private preview, dual prohibited list; source linked; fixed MD032 lint warning)
- Updated: `wiki/companies/stripe.md` (source_count 364 → 365)
- Index updated

## [2026-05-07] ingest | Stripe: Wallets Overview (docs.stripe.com/payments/wallets)

- Raw file: `raw/stripe-wallets-2025.md` (113 lines); fixed `*subscriptions*` ×1, `*confirm*` ×1; 6 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-wallets.md` (source #364)
- New concept page: `wiki/concepts/stripe-wallets.md` (17 wallets with API enums, SetupIntents support, Samsung Pay Terminal-only, subscription caveats, MoMo/GCash waitlist)
- Updated: `wiki/companies/stripe.md` (source_count 363 → 364)
- Index updated

## [2026-05-07] ingest | Stripe: Accept an OXXO Payment (docs.stripe.com/payments/oxxo/accept-a-payment)

- Raw file: `raw/stripe-oxxo-accept-payment-2025.md` (2,513 lines); fixed `*Customers*` ×2, `*Prices*` ×1, `*subscription*` ×1, `*webhooks*` ×1, `*fulfillment*` ×1, `*sandbox*` ×2, `*PaymentIntent*` ×2, `*client secret*` ×4, `*webhook*` ×1, `*Legacy*` ×1
- Source page: `wiki/sources/source-stripe-oxxo-accept-payment.md` (source #363)
- Updated: `wiki/concepts/stripe-vouchers.md` (OXXO integration details added: 4 paths + mobile, confirmOxxoPayment(), expires_after field name, 1–7 day expiry; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 362 → 363)
- Index updated

## [2026-05-07] ingest | Stripe: OXXO Payments (docs.stripe.com/payments/oxxo)

- Raw file: `raw/stripe-oxxo-2025.md` (117 lines); no italic fixes; 4 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-oxxo.md` (source #362)
- New concept section: `wiki/concepts/stripe-vouchers.md` (OXXO Details: Mexico-only, next-biz-day, 10–10k MXN, no refunds/subscriptions, 4 prohibited categories; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 361 → 362)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Multibanco Payment (docs.stripe.com/payments/multibanco/accept-a-payment)

- Raw file: `raw/stripe-multibanco-accept-payment-2025.md` (1,166 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*webhooks*` ×1, `*fulfillment*` ×1, `*client secret*` ×3, `*PaymentMethod*` ×1, `*webhook*` ×3, `*sandbox*` ×2, `*confirm*` ×2
- Source page: `wiki/sources/source-stripe-multibanco-accept-payment.md` (source #361)
- Updated: `wiki/concepts/stripe-vouchers.md` (Multibanco integration details added: 7-day expiry + 4-day buffer, confirmMultibancoPayment(), entity+reference, auto-refund on late arrival; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 360 → 361)
- Index updated

## [2026-05-07] ingest | Stripe: Multibanco Payments (docs.stripe.com/payments/multibanco)

- Raw file: `raw/stripe-multibanco-2025.md` (199 lines); fixed `*invoices*` ×1, `*subscriptions*` ×1; 7 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-multibanco.md` (source #360)
- New concept section: `wiki/concepts/stripe-vouchers.md` (Multibanco Details: 2 flows, delayed confirmation, 365-day refunds, send_invoice only; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 359 → 360)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Konbini Payment (docs.stripe.com/payments/konbini/accept-a-payment)

- Raw file: `raw/stripe-konbini-accept-payment-2025.md` (892 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*webhooks*` ×1, `*fulfillment*` ×1, `*initiate*` ×1, `*complete*` ×1, `*client secret*` ×1, `*unset*` ×2, `*placeholder*` ×1, `*PaymentMethod*` ×1, `*webhook*` ×1
- Source page: `wiki/sources/source-stripe-konbini-accept-payment.md` (source #359)
- Updated: `wiki/concepts/stripe-vouchers.md` (Konbini integration details added: Checkout + Direct API, confirmKonbiniPayment(), confirmation_number, product_description, expiration buffer, refund bank input; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 358 → 359)
- Index updated

## [2026-05-07] ingest | Stripe: Konbini Payments (docs.stripe.com/payments/konbini)

- Raw file: `raw/stripe-konbini-2025.md` (156 lines); fixed `*payout*` ×1, `*subscriptions*` ×1, `*invoices*` ×1; 4 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-konbini.md` (source #358)
- New concept section: `wiki/concepts/stripe-vouchers.md` (Konbini Details: instant confirmation, T+4 payout, 120–300k JPY, send_invoice only, 19+ prohibited categories; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 357 → 358)
- Index updated

## [2026-05-07] ingest | Stripe: Use Boleto with Invoices (docs.stripe.com/payments/boleto/set-up-invoices)

- Raw file: `raw/stripe-boleto-invoices-2025.md` (396 lines); fixed `*payment method*` ×1, `*Customers*` ×1, `*subscriptions*` ×2, `*Products*` ×1, `*Prices*` ×1, `*invoices*` ×1, `*sandbox*` ×2; 1 CloudFront .mp4 video URL not downloaded
- Source page: `wiki/sources/source-stripe-boleto-invoices.md` (source #357)
- Updated: `wiki/concepts/stripe-vouchers.md` (Boleto invoicing nuance added: charge_automatically not true auto-debit — customer must still pay voucher; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 356 → 357)
- Index updated

## [2026-05-07] ingest | Stripe: Use Boleto with Subscriptions (docs.stripe.com/payments/boleto/set-up-subscription)

- Raw file: `raw/stripe-boleto-subscription-2025.md` (417 lines); fixed `*payment method*` ×1, `*Customers*` ×1, `*subscriptions*` ×2, `*Products*` ×1, `*Prices*` ×1, `*invoices*` ×1, `*sandbox*` ×1
- Source page: `wiki/sources/source-stripe-boleto-subscription.md` (source #356)
- Updated: `wiki/concepts/stripe-vouchers.md` (Boleto subscription details added: both collection methods, charge_automatically setup flow, send_invoice behavior; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 355 → 356)
- Index updated

## [2026-05-07] ingest | Stripe: Accept a Boleto Payment (docs.stripe.com/payments/boleto/accept-a-payment)

- Raw file: `raw/stripe-boleto-accept-payment-2025.md` (1,625 lines); fixed `*Customers*` ×2, `*Prices*` ×1, `*webhook*` ×3, `*fulfillment*` ×1, `*sandbox*` ×3, `*PaymentIntent*` ×2, `*client secret*` ×3, `*confirm*` ×1
- Source page: `wiki/sources/source-stripe-boleto-accept-payment.md` (source #355)
- Updated: `wiki/concepts/stripe-vouchers.md` (Boleto integration details added: hosted_voucher_url, 3 async webhook events, expires_after_days, confirmBoletoPayment(), next-biz-day webhook timing; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 354 → 355)
- Index updated

## [2026-05-07] ingest | Stripe: Boleto Payments (docs.stripe.com/payments/boleto)

- Raw file: `raw/stripe-boleto-2025.md` (116 lines); no italic fixes; 4 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-boleto.md` (source #354)
- Updated: `wiki/concepts/stripe-vouchers.md` (Boleto Details section added: no refunds, T+2 payout, 5–49,999.99 BRL, full subscriptions/SetupIntents support; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 353 → 354)
- Index updated

## [2026-05-07] ingest | Stripe: Vouchers Overview (docs.stripe.com/payments/vouchers)

- Raw file: `raw/stripe-vouchers-2025.md` (49 lines); no italic fixes; 1 SVG flow diagram downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-vouchers.md` (source #353)
- New concept page: `wiki/concepts/stripe-vouchers.md` (Cash Vouchers: Boleto/Konbini/Multibanco/OXXO, payment flow, use cases, Connect notes)
- Updated: `wiki/companies/stripe.md` (source_count 352 → 353)
- Index updated

## [2026-05-06] ingest | Stripe: Recurring Payments / UPI AutoPay (docs.stripe.com/payments/upi/upi-autopay)

- Raw file: `raw/stripe-upi-autopay-2025.md` (49 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-upi-autopay.md` (source #352)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (UPI AutoPay details added: RBI AFA + 24-hour pre-debit notification, mandate defaults, Adaptive Pricing caveat; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 351 → 352)
- Index updated

## [2026-05-06] ingest | Stripe: Set Up Future UPI Payments (docs.stripe.com/payments/upi/set-up-future-payments)

- Raw file: `raw/stripe-upi-set-up-future-payments-2025.md` (571 lines); fixed `*subscription*` ×2, `*client secret*` ×2, `*confirm*` ×1
- Source page: `wiki/sources/source-stripe-upi-set-up-future-payments.md` (source #351)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (UPI save/recurring details added: confirmUpiSetup(), full address required, next_action QR structure, on-session redirect behavior, detach events; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 350 → 351)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a UPI Payment (docs.stripe.com/payments/upi/accept-a-payment)

- Raw file: `raw/stripe-upi-accept-payment-2025.md` (1,081 lines); fixed `*prices*` ×1, `*subscriptions*` ×1, `*client secret*` ×1
- Source page: `wiki/sources/source-stripe-upi-accept-payment.md` (source #350)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (UPI integration details added: 4 paths, Checkout setup/subscription mode, 5-min QR expiry, delayed off-session notifications; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 349 → 350)
- Index updated

## [2026-05-06] ingest | Stripe: UPI Payments (docs.stripe.com/payments/upi)

- Raw file: `raw/stripe-upi-2025.md` (123 lines); fixed `*webhook*` ×1
- Source page: `wiki/sources/source-stripe-upi.md` (source #349)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (UPI added to table; "in beta" note removed from Definition; UPI Details section added: QR/redirect, 60-day refunds, 15k INR recurring limit, non-contestable disputes, UPI AutoPay; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 348 → 349)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Swish Payment (docs.stripe.com/payments/swish/accept-a-payment)

- Raw file: `raw/stripe-swish-accept-payment-2025.md` (1,797 lines); fixed `*Prices*` ×1, `*webhook*` ×7, `*client secret*` ×5, `*fulfillment*` ×1, `*confirm*` ×4, `*PaymentMethod*` ×4, `*require*` ×1
- Source page: `wiki/sources/source-stripe-swish-accept-payment.md` (source #348)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Swish integration details added: 3 paths + mobile SDK, required legal notice, next_action QR data structure, 20 QR refreshes, cancelation; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 347 → 348)
- Index updated

## [2026-05-06] ingest | Stripe: Swish Payments (docs.stripe.com/payments/swish)

- Raw file: `raw/stripe-swish-2025.md` (164 lines); no italic fixes; 2 PNG flow diagrams downloaded from CloudFront to `raw/assets/`
- Source page: `wiki/sources/source-stripe-swish.md` (source #347)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Swish Details section added: mobile redirect + desktop QR, Stripe as MoR, 365-day refunds, no billing, prohibited categories; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 346 → 347)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a PromptPay Payment (docs.stripe.com/payments/promptpay/accept-a-payment)

- Raw file: `raw/stripe-promptpay-accept-payment-2025.md` (318 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*client secret*` ×1, `*fulfillment*` ×1, `*webhook*` ×1, `*Sandboxes*` ×1
- Source page: `wiki/sources/source-stripe-promptpay-accept-payment.md` (source #346)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (PromptPay integration details added: Checkout + Direct API, confirmPromptPayPayment(), email-only billing field, inline QR modal; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 345 → 346)
- Index updated

## [2026-05-06] ingest | Stripe: PromptPay Payments (docs.stripe.com/payments/promptpay)

- Raw file: `raw/stripe-promptpay-2025.md` (118 lines); no italic fixes; 4 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-promptpay.md` (source #345)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (PromptPay Details section added: TH-only, refund via customer bank input, duplicate QR risk, send_invoice only, iOS Mobile Element; source linked)
- Updated: `wiki/companies/stripe.md` (source_count 344 → 345)
- Index updated

## [2026-05-06] ingest | Stripe: Pix Automático (docs.stripe.com/payments/pix/pix-automatico)

- Raw file: `raw/stripe-pix-automatico-2025.md` (79 lines); no italic fixes needed
- Source page: `wiki/sources/source-stripe-pix-automatico.md` (source #344)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Pix Automático mechanics added: 3-day pre-debit, retry logic, mandate defaults, daily schedule prohibition; Subscriptions/Invoicing claim updated — Pix confirmed to support charge_automatically via Pix Automático; 18th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 343 → 344)
- Index updated

## [2026-05-06] ingest | Stripe: Save Payment Details with Pix (docs.stripe.com/payments/pix/save-payment-details)

- Raw file: `raw/stripe-pix-save-payment-details-2025.md` (870 lines); fixed `*webhook*` ×14, `*subscription*` ×1, `*client secret*` ×2
- Source page: `wiki/sources/source-stripe-pix-save-payment-details.md` (source #343)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Pix save/recurring details added: confirmPixSetup/Payment, next_action.pix_display_qr_code fields, mandate revocation; 16th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 342 → 343)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Pix One-Time Payment (docs.stripe.com/payments/pix/accept-a-payment)

- Raw file: `raw/stripe-pix-accept-payment-2025.md` (1,179 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*webhook*` ×4, `*PaymentIntent*` ×2, `*client secret*` ×4
- Source page: `wiki/sources/source-stripe-pix-accept-payment.md` (source #342)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Pix integration details added: 3 paths, Checkout setup/subscription mode unique among real-time, expires_after_seconds, CPF/CNPJ required; 14th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 341 → 342)
- Index updated

## [2026-05-06] ingest | Stripe: Pix Payments (docs.stripe.com/payments/pix)

- Raw file: `raw/stripe-pix-2025.md` (243 lines); fixed `*Connect*` ×1; 4 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-pix.md` (source #341)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Pix added to table; hub page Brazil/pay_by_bank error corrected; Pix Details section added: IOF tax, Ebanx partner, Pix Automático, non-challengeable disputes; correction note added to Definition; 12th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 340 → 341)
- Index updated

## [2026-05-06] ingest | Stripe: PayTo Payments (docs.stripe.com/payments/payto)

- Raw file: `raw/stripe-payto-2025.md` (180 lines); fixed `*merchant category code (MCC)*` ×1, `*webhook*` ×1
- Source page: `wiki/sources/source-stripe-payto.md` (source #340)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (PayTo Details section added: mandate fields, bank limits, disputes final/non-appealable, 44 banks; Evolving callout added re: PayTo billing collection method vs send_invoice claim; 10th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 339 → 340)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a PayNow Payment (docs.stripe.com/payments/paynow/accept-a-payment)

- Raw file: `raw/stripe-paynow-accept-payment-2025.md` (289 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*client secret*` ×1, `*fulfillment*` ×1, `*webhook*` ×1
- Source page: `wiki/sources/source-stripe-paynow-accept-payment.md` (source #339)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (PayNow integration details added: Checkout + Direct API, confirmPayNowPayment(), inline QR no redirect; 8th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 338 → 339)
- Index updated

## [2026-05-06] ingest | Stripe: PayNow Payments (docs.stripe.com/payments/paynow)

- Raw file: `raw/stripe-paynow-2025.md` (160 lines); fixed `*webhook*` ×1, `*subscriptions*` ×1, `*invoices*` ×1, `*Connect*` ×1
- Source page: `wiki/sources/source-stripe-paynow.md` (source #338)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (PayNow Details section added: QR code, 1.3% pricing, T+1 payout, 90-day refunds, no statement descriptor, prohibited categories; 6th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 337 → 338)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Pay by Bank Payment (docs.stripe.com/payments/pay-by-bank/accept-a-payment)

- Raw file: `raw/stripe-pay-by-bank-accept-payment-2025.md` (640 lines); fixed `*Prices*` ×1, `*subscription*` ×1, `*client secret*` ×1
- Source page: `wiki/sources/source-stripe-pay-by-bank-accept-payment.md` (source #337)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (contradiction resolved — `pay_by_bank` confirmed as UK/Europe enum; integration details added: Checkout + Elements, statement_descriptor required, DE/GB Checkout only; 5th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 336 → 337)
- Index updated

## [2026-05-06] ingest | Stripe: Pay by Bank Payments (docs.stripe.com/payments/pay-by-bank)

- Raw file: `raw/stripe-pay-by-bank-2025.md` (166 lines); fixed `*webhook*` ×1; 6 SVG flow diagrams downloaded to `raw/assets/`
- Source page: `wiki/sources/source-stripe-pay-by-bank.md` (source #336)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Pay by Bank UK/Europe section added; contradiction callout re: hub page Brazil attribution; 4th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 335 → 336)
- Contradiction flagged: real-time payments hub page listed Pay by Bank as Brazil method; this source shows UK/Europe only (Finland, France, Germany, Ireland, UK)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Bizum (docs.stripe.com/payments/bizum/accept-a-payment)

- Raw file: `raw/stripe-bizum-accept-payment-2025.md` (1,858 lines); fixed `*Prices*` ×2, `*PaymentIntent*` ×2, `*client secret*` ×6, `*webhook*` ×4
- Source page: `wiki/sources/source-stripe-bizum-accept-payment.md` (source #335)
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Bizum integration details: 4 paths, Direct API phone collection, iOS/Android SDK; 3rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 334 → 335)
- Index updated

## [2026-05-06] ingest | Stripe: Bizum Payments (docs.stripe.com/payments/bizum)

- Raw file: `raw/stripe-bizum-2025.md` (197 lines); fixed `_before_` + `_webhook_` → `*italic*`
- Source page: `wiki/sources/source-stripe-bizum.md`
- Updated: `wiki/concepts/stripe-real-time-payments.md` (Bizum Details added: Spain-only phone auth, 395-day refunds, 40-day evidence, onboarding; 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 333 → 334)
- Index updated

## [2026-05-06] ingest | Stripe: Real-Time Payments Overview (docs.stripe.com/payments/real-time-payments)

- Raw file: `raw/stripe-real-time-payments-2025.md` (44 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-real-time-payments.md`
- Created: `wiki/concepts/stripe-real-time-payments.md` (new concept — first source on this topic)
- Updated: `wiki/companies/stripe.md` (source_count 332 → 333)
- Index updated (source + concept)

## [2026-05-06] ingest | Stripe: Accept a Zip Payment (docs.stripe.com/payments/zip/accept-a-payment)

- Raw file: `raw/stripe-zip-accept-payment-2025.md` (385 lines); fixed `_Prices_`, `_Legacy_`, `_client secret_`, `_PaymentMethod_`, `_webhook_` → `*italic*`
- Source page: `wiki/sources/source-stripe-zip-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Zip integration notes: return_url required, Direct API deprecated; 31st source linked)
- Updated: `wiki/companies/stripe.md` (source_count 331 → 332)
- Index updated

## [2026-05-06] ingest | Stripe: Zip Payments (docs.stripe.com/payments/zip)

- Raw file: `raw/stripe-zip-2025.md` (185 lines); MP4 video URL left as-is; no italic fixes needed
- Source page: `wiki/sources/source-stripe-zip.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Zip Details section added: 3 products, 14-day direct resolution, delivery/retention requirements; 30th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 330 → 331)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Sunbit (docs.stripe.com/payments/sunbit/accept-a-payment)

- Raw file: `raw/stripe-sunbit-accept-payment-2025.md` (1839 lines); fixed `_Prices_` (×2), `_sandbox_` (×2), `_PaymentIntent_` (×2), `_client secret_` (×4), `_webhook_` (×3); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-sunbit-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Sunbit integration notes added: return_url required, no manual capture, $60-$20k; 29th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 329 → 330)
- Index updated

## [2026-05-06] ingest | Stripe: Sunbit Payments (docs.stripe.com/payments/sunbit)

- Raw file: `raw/stripe-sunbit-2025.md` (381 lines); fixed `_webhook_` + `_Connect_` → `*italic*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-sunbit.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Sunbit Details section added: US-only, 3/6/12/18-month, Connect, no manual capture; 28th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 328 → 329)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with SeQura (docs.stripe.com/payments/sequra/accept-a-payment)

- Raw file: `raw/stripe-sequra-accept-payment-2025.md` (1390 lines); fixed `_Prices_` (×2), `_sandbox_` (×2), `_PaymentIntent_` (×2), `_client secret_` (×2), `_webhook_` (×2); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-sequra-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (SeQura integration notes: 7-120 day flexible terms, 7-day capture; 27th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 327 → 328)
- Index updated

## [2026-05-06] ingest | Stripe: SeQura Payments (docs.stripe.com/payments/sequra)

- Raw file: `raw/stripe-sequra-2025.md` (329 lines); fixed `_webhook_` → `*webhook*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-sequra.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (SeQura Details section added: Spain-only, Pay in 3/12, ~160+ prohibited categories; 26th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 326 → 327)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Scalapay (docs.stripe.com/payments/scalapay/accept-a-payment)

- Raw file: `raw/stripe-scalapay-accept-payment-2025.md` (1403 lines); fixed `_Prices_` (×2), `_sandbox_` (×2), `_PaymentIntent_` (×2), `_client secret_` (×2), `_webhook_` (×2); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-scalapay-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Scalapay integration notes added: Checkout restricted to 8 EU countries, 7-day capture; 25th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 325 → 326)
- Index updated

## [2026-05-06] ingest | Stripe: Scalapay Payments (docs.stripe.com/payments/scalapay)

- Raw file: `raw/stripe-scalapay-2025.md` (170 lines); fixed `_webhook_` → `*webhook*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-scalapay.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Scalapay Details section added: EUR-only 28 countries, 90-day refunds, approval-based categories; 24th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 324 → 325)
- Index updated

## [2026-05-06] ingest | Stripe: Payment on Invoice (docs.stripe.com/payments/payment-on-invoice)

- Raw file: `raw/stripe-payment-on-invoice-2025.md` (62 lines, hub/intro page)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-payment-on-invoice.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Payment on Invoice Details section added; 23rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 323 → 324)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Mondu (docs.stripe.com/payments/mondu/accept-a-payment)

- Raw file: `raw/stripe-mondu-accept-payment-2025.md` (1392 lines); fixed `_Prices_` (×2), `_sandbox_` (×2), `_PaymentIntent_` (×2), `_client secret_` (×2), `_webhook_` (×2); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-mondu-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Mondu integration notes added: return_url required, 7-day capture; 22nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 322 → 323)
- Index updated

## [2026-05-06] ingest | Stripe: Mondu Payments (docs.stripe.com/payments/mondu)

- Raw file: `raw/stripe-mondu-2025.md` (261 lines); fixed `_webhook_` → `*webhook*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-mondu.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Mondu Details section added: B2B Pay-in-30, ~90 prohibited categories; 21st source linked)
- Updated: `wiki/companies/stripe.md` (source_count 321 → 322)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Kriya (docs.stripe.com/payments/kriya/accept-a-payment)

- Raw file: `raw/stripe-kriya-accept-payment-2025.md` (1390 lines); fixed `_Prices_` (×2), `_sandbox_` (×2), `_PaymentIntent_` (×2), `_client secret_` (×2), `_webhook_` (×2); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-kriya-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Kriya integration notes added: return_url required, 7-day capture; 20th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 320 → 321)
- Index updated

## [2026-05-06] ingest | Stripe: Kriya Payments (docs.stripe.com/payments/kriya)

- Raw file: `raw/stripe-kriya-2025.md` (171 lines); fixed `_webhook_` → `*webhook*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-kriya.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Kriya Details section added: B2B UK-only, no Connect, ~36 prohibited categories; 19th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 319 → 320)
- Index updated

## [2026-05-06] ingest | Stripe: Klarna Supplementary Purchase Data (docs.stripe.com/payments/klarna/supplementary-purchase-data)

- Raw file: `raw/stripe-klarna-supplementary-data-2025.md` (705 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-klarna-supplementary-data.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna supplementary data note added; 18th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 318 → 319)
- Index updated

## [2026-05-06] ingest | Stripe: Respond to Klarna Disputes (docs.stripe.com/payments/klarna/disputes)

- Raw file: `raw/stripe-klarna-disputes-2025.md` (601 lines); fixed `_Unlike cards..._` → `*italic*`
- Source page: `wiki/sources/source-stripe-klarna-disputes.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna Disputes section added: 180-day window, inquiry→chargeback, fee model, 5-day fraud evidence; 17th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 317 → 318)
- Index updated

## [2026-05-06] ingest | Stripe: Comply with Klarna Rules (docs.stripe.com/payments/klarna/compliance)

- Raw file: `raw/stripe-klarna-compliance-2025.md` (50 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-klarna-compliance.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna compliance: UK FCA criminal risk, termination, AU DDO; 16th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 316 → 317)
- Index updated

## [2026-05-06] ingest | Stripe: Optimize Klarna Conversion (docs.stripe.com/payments/klarna/best-practices)

- Raw file: `raw/stripe-klarna-best-practices-2025.md` (32 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-klarna-best-practices.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna conversion tips added; 15th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 315 → 316)
- Index updated

## [2026-05-06] ingest | Stripe: Set Up Future Klarna Payments (docs.stripe.com/payments/klarna/set-up-future-payments)

- Raw file: `raw/stripe-klarna-set-up-future-payments-2025.md` (3751 lines); fixed 34 `_italic_` across 7 term types
- Source page: `wiki/sources/source-stripe-klarna-set-up-future-payments.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna recurring notes added: reference consistency, on_demand metadata, mandate revocation; 14th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 314 → 315)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Klarna Payment (docs.stripe.com/payments/klarna/accept-a-payment)

- Raw file: `raw/stripe-klarna-accept-payment-2025.md` (3657 lines); fixed `_confirm_` (4×), `_client secret_` (4×), `_webhook_` (4×); downloaded CDN image → `raw/assets/stripe-klarna-kpp-prefilled-customized.png`
- Source page: `wiki/sources/source-stripe-klarna-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna integration notes added: billing prefill, manual capture, test tip; 13th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 313 → 314)
- Index updated

## [2026-05-06] ingest | Stripe: Klarna Payments (docs.stripe.com/payments/klarna)

- Raw file: `raw/stripe-klarna-2025.md` (318 lines); fixed `_European Economic Area (EEA)_` → `*EEA*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-klarna.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Klarna Details section expanded: 4 payment options, cross-border rules, loss liability, refunds, Connect; 12th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 312 → 313)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Billie (docs.stripe.com/payments/billie/accept-a-payment)

- Raw file: `raw/stripe-billie-accept-payment-2025.md` (1914 lines); fixed `_Prices_` (2×), `_sandbox_` (2×), `_PaymentIntent_` (2×), `_client secret_` (4×), `_webhook_` (4×); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-billie-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Billie integration notes added: 7-120 day terms, return_url required, 7-day capture; 11th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 311 → 312)
- Index updated

## [2026-05-06] ingest | Stripe: Billie Payments (docs.stripe.com/payments/billie)

- Raw file: `raw/stripe-billie-2025.md` (187 lines); fixed `_webhook_` + `_Connect_` → `*italic*`; MP4 video URL left as-is
- Source page: `wiki/sources/source-stripe-billie.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Billie Details section added: B2B Pay-in-30, multi-currency, 12-day dispute, billie_payments capability; 10th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 310 → 311)
- Index updated

## [2026-05-06] ingest | Stripe: Accept a Payment with Alma (docs.stripe.com/payments/alma/accept-a-payment)

- Raw file: `raw/stripe-alma-accept-payment-2025.md` (1437 lines); fixed `_Prices_`, `_client secret_` (4×), `_webhook_` (4×); downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-alma-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Alma integration notes added: 1-hour expiry, QR code desktop auth, return_url required, 7-day capture; 9th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 309 → 310)
- Index updated

## [2026-05-06] ingest | Stripe: Alma Payments (docs.stripe.com/payments/alma)

- Raw file: `raw/stripe-alma-2025.md` (170 lines); fixed `_webhook_` → `*webhook*`; MP4 video CDN URL left as-is
- Source page: `wiki/sources/source-stripe-alma.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Alma Details section added: T+3 payout, marketplace-only Connect, 25-day dispute, required terms; 8th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 308 → 309)
- Index updated

## [2026-05-06] ingest | Stripe: Display Afterpay or Clearpay Messaging (docs.stripe.com/payments/afterpay-clearpay/site-messaging)

- Raw file: `raw/stripe-afterpay-clearpay-messaging-2025.md` (135 lines); fixed `_Legacy_` → `*Legacy*`
- Source page: `wiki/sources/source-stripe-afterpay-clearpay-messaging.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (source link added; 7th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 307 → 308)
- Index updated

## [2026-05-06] ingest | Stripe: Accept an Afterpay or Clearpay Payment (docs.stripe.com/payments/afterpay-clearpay/accept-a-payment)

- Raw file: `raw/stripe-afterpay-clearpay-accept-payment-2025.md` (2871 lines); fixed 20+ `_italic_` → `*italic*` across 7 term types
- Source page: `wiki/sources/source-stripe-afterpay-clearpay-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Afterpay integration notes added: 3-hour expiry, billing_details required; 6th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 306 → 307)
- Index updated

## [2026-05-06] ingest | Stripe: Afterpay and Clearpay Payments (docs.stripe.com/payments/afterpay-clearpay)

- Raw file: `raw/stripe-afterpay-clearpay-2025.md` (196 lines); fixed `_Connect_` → `*Connect*`; MP4 video CDN URL left as-is
- Source page: `wiki/sources/source-stripe-afterpay-clearpay.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Afterpay/Clearpay Details section added; 5th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 305 → 306)
- Index updated

## [2026-05-06] ingest | Stripe: Display Affirm Messaging (docs.stripe.com/payments/affirm/affirm-messaging)

- Raw file: `raw/stripe-affirm-messaging-2025.md` (94 lines); fixed `_Legacy_` → `*Legacy*`
- Source page: `wiki/sources/source-stripe-affirm-messaging.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Integration section updated: PMME recommended, legacy affirmMessage deprecated noted; 4th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 304 → 305)
- Index updated

## [2026-05-06] ingest | Stripe: Accept an Affirm Payment (docs.stripe.com/payments/affirm/accept-a-payment)

- Raw file: `raw/stripe-affirm-accept-payment-2025.md` (1723 lines); fixed 13× `_italic_` → `*italic*` across 8 term types
- Source page: `wiki/sources/source-stripe-affirm-accept-payment.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Affirm integration notes added: 12-hour expiry, error codes, shipping tip; 3rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 303 → 304)
- Index updated

## [2026-05-06] ingest | Stripe: Affirm Payments (docs.stripe.com/payments/affirm)

- Raw file: `raw/stripe-affirm-2025.md` (242 lines); fixed 3× `_italic_` → `*italic*`; MP4 video CDN URL left as-is
- Source page: `wiki/sources/source-stripe-affirm.md`
- Updated: `wiki/concepts/stripe-bnpl.md` (Affirm Details section added: financing packages, refunds, disputes, prohibited, Connect; 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 302 → 303)
- Index updated

## [2026-05-06] ingest | Stripe: Buy Now, Pay Later Overview (docs.stripe.com/payments/buy-now-pay-later)

- Raw file: `raw/stripe-bnpl-overview-2025.md` (95 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-bnpl-overview.md`
- Created: `wiki/concepts/stripe-bnpl.md` (new concept — first source on this topic)
- Updated: `wiki/companies/stripe.md` (source_count 301 → 302)
- Index updated (source + concept)

## [2026-05-05] ingest | Stripe: Set Up a Restaurant for Titres-Restaurant Payments (docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/set-up-restaurant)

- Raw file: `raw/stripe-fr-meal-vouchers-setup-restaurant-2025.md` (91 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-fr-meal-vouchers-setup-restaurant.md`
- Updated: `wiki/concepts/stripe-fr-meal-vouchers.md` (SIRET provisioning step expanded with Dashboard flow, postal code matching, immutability, Connect path; 6th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 300 → 301)
- Index updated

## [2026-05-05] ingest | Stripe: Save a French Meal Voucher Payment Method (docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/saving-payment-details)

- Raw file: `raw/stripe-fr-meal-vouchers-save-payment-2025.md` (92 lines); fixed `_on-session_` → `*on-session*`
- Source page: `wiki/sources/source-stripe-fr-meal-vouchers-save-payment.md`
- Updated: `wiki/concepts/stripe-fr-meal-vouchers.md` (SetupIntent API, 0.30 EUR temp auth charge detail added; 5th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 299 → 300)
- Index updated

## [2026-05-05] ingest | Stripe: Check French Meal Vouchers Balances (docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/checking-a-card-balance)

- Raw file: `raw/stripe-fr-meal-vouchers-check-balance-2025.md` (89 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-fr-meal-vouchers-check-balance.md`
- Updated: `wiki/concepts/stripe-fr-meal-vouchers.md` (balance check bullet expanded with API endpoint, response shape, test card, split tender order; 4th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 298 → 299)
- Index updated

## [2026-05-05] ingest | Stripe: Accept Titres-Restaurant Payments with Connect (docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-with-connect)

- Raw file: `raw/stripe-fr-meal-vouchers-connect-2025.md` (218 lines); fixed 3× `_italic_` → `*italic*`
- Source page: `wiki/sources/source-stripe-fr-meal-vouchers-connect.md`
- Updated: `wiki/concepts/stripe-fr-meal-vouchers.md` (Connect section added: supported charge types, fee collection flow; 3rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 297 → 298)
- Index updated

## [2026-05-05] ingest | Stripe: Accept Titres-Restaurant Payments (docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-a-payment)

- Raw file: `raw/stripe-fr-meal-vouchers-accept-payment-2025.md` (70 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-fr-meal-vouchers-accept-payment.md`
- Updated: `wiki/concepts/stripe-fr-meal-vouchers.md` (test data + CVC save requirement added; 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 296 → 297)
- Index updated

## [2026-05-05] ingest | Stripe: France Titres-Restaurant (docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers)

- Raw file: `raw/stripe-fr-meal-vouchers-2025.md` (147 lines); fixed `_split tender_` → `*split tender*`
- Source page: `wiki/sources/source-stripe-fr-meal-vouchers.md`
- Created: `wiki/concepts/stripe-fr-meal-vouchers.md` (new concept — first source on this topic)
- Updated: `wiki/companies/stripe.md` (source_count 295 → 296)
- Index updated (source + concept)

## [2026-05-05] ingest | Stripe: Refund Bank Transfer Payments (docs.stripe.com/payments/customer-balance/refunding)

- Raw file: `raw/stripe-bank-transfers-refunds-2025.md` (270 lines); downloaded 5 CDN images to `raw/assets/`
- Verbatim fixes: CDN image references updated; no `_italic_` patterns
- Source page: `wiki/sources/source-stripe-bank-transfers-refunds.md`
- Updated: `wiki/concepts/stripe-bank-transfers.md` (Refunds section added: 4 flows, status lifecycle, 45/180-day constraints, SWIFT limitation; 4th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 294 → 295)
- Index updated

## [2026-05-05] ingest | Stripe: Virtual Bank Account Numbers (docs.stripe.com/payments/bank-transfers/virtual-bank-account-numbers)

- Raw file: `raw/stripe-bank-transfers-vban-2025.md` (36 lines)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-bank-transfers-vban.md`
- Updated: `wiki/concepts/stripe-bank-transfers.md` (VBANs section added: permanence, allocation triggers, best practices, per-region limits table; 3rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 293 → 294)
- Index updated

## [2026-05-05] ingest | Stripe: Customer Balance Funding Instructions (docs.stripe.com/payments/customer-balance/funding-instructions)

- Raw file: `raw/stripe-customer-balance-funding-instructions-2025.md` (363 lines); fixed `_live mode_` → `*live mode*`; downloaded 1 CDN image to `raw/assets/`
- Source page: `wiki/sources/source-stripe-customer-balance-funding-instructions.md`
- Updated: `wiki/concepts/stripe-customer-balance.md` (Funding Instructions section added: createFundingInstructions API, per-region schemas, EU VBAN limit, ownership letter; 3rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 292 → 293)
- Index updated

## [2026-05-05] ingest | Stripe: Customer Balance Reconciliation (docs.stripe.com/payments/customer-balance/reconciliation)

- Raw file: `raw/stripe-customer-balance-reconciliation-2025.md` (311 lines); fixed 7× `_italic_` → `*italic*`; downloaded 4 CDN images to `raw/assets/`
- Source page: `wiki/sources/source-stripe-customer-balance-reconciliation.md`
- Updated: `wiki/concepts/stripe-customer-balance.md` (Reconciliation section added: automatic priority order, manual API, webhook, 75/90-day rules; 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 291 → 292)
- Index updated

## [2026-05-05] ingest | Stripe: Customer Balance (docs.stripe.com/payments/customer-balance)

- Raw file: `raw/stripe-customer-balance-2025.md` (186 lines); fixed `_invoice balance_` + `_Invoices_` → `*italic*`
- Source page: `wiki/sources/source-stripe-customer-balance.md`
- Created: `wiki/concepts/stripe-customer-balance.md` (new concept — first source on this topic)
- Updated: `wiki/companies/stripe.md` (source_count 290 → 291)
- Index updated (source + concept)

## [2026-05-05] ingest | Stripe: Accept a Bank Transfer (docs.stripe.com/payments/bank-transfers/accept-a-payment)

- Raw file: `raw/stripe-bank-transfers-accept-payment-2025.md` (2180 lines); fixed 12× `_italic_` → `*italic*`; downloaded 3 CDN SVG diagrams to `raw/assets/`
- Source page: `wiki/sources/source-stripe-bank-transfers-accept-payment.md`
- Updated: `wiki/concepts/stripe-bank-transfers.md` (Integration — PaymentIntents section added: per-region PI creation, status lifecycle, reconciliation mode, testing; Checkout Constraints section added; 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 289 → 290)
- Index updated

## [2026-05-05] ingest | Stripe: Bank Transfer Payments (docs.stripe.com/payments/bank-transfers)

- Raw file: `raw/stripe-bank-transfers-2025.md` (409 lines); fixed `_Connect_` → `*Connect*`
- Source page: `wiki/sources/source-stripe-bank-transfers.md`
- Created: `wiki/concepts/stripe-bank-transfers.md` (new concept — first source on this topic)
- Updated: `wiki/companies/stripe.md` (source_count 288 → 289)
- Index updated (source + concept)

## [2026-05-05] ingest | Stripe: Manage Your Usage-Based Billing Setup (docs.stripe.com/billing/subscriptions/usage-based/manage-billing)

- Raw file: `raw/stripe-usage-based-billing-manage-setup-2025.md` (138 lines)
- Verbatim fixes: quote style normalisation — waved; no other issues
- Source page: `wiki/sources/source-stripe-usage-based-billing-manage-setup.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Subscription Management section added: transform_quantity, mid-cycle updates, backdated subscriptions, cancellation; 17th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 287 → 288)
- Index updated

## [2026-05-05] ingest | Stripe: Set Up Thresholds (docs.stripe.com/billing/subscriptions/usage-based/thresholds)

- Raw file: `raw/stripe-usage-based-billing-thresholds-setup-2025.md` (112 lines)
- Verbatim fixes: 4× `_italic_` → `*italic*` (invoice, all, drops, owed)
- Source page: `wiki/sources/source-stripe-usage-based-billing-thresholds-setup.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Monitoring section expanded with monetary + usage threshold APIs, reset_billing_cycle_anchor, tiers behavior, volume tiers negative line item edge case; 16th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 286 → 287)
- Index updated

## [2026-05-05] ingest | Stripe: Set Up Usage-Based Alerts (docs.stripe.com/billing/subscriptions/usage-based/alerts)

- Raw file: `raw/stripe-usage-based-billing-alerts-setup-2025.md` (129 lines)
- Verbatim fixes: `_webhooks_` → `*webhooks*` (line 61); quote style normalisation — waved
- Source page: `wiki/sources/source-stripe-usage-based-billing-alerts-setup.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Monitoring section expanded with alert API, one-time type, billing.alert.triggered webhook, test clock limitation; 15th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 285 → 286)
- Index updated

## [2026-05-05] ingest | Stripe: Monitor Usage with Alerts (docs.stripe.com/billing/subscriptions/usage-based/monitor-usage)

- Raw file: `raw/stripe-usage-based-billing-monitor-usage-alerts-2025.md` (38 lines, hub page)
- Verbatim fixes: none
- Source page: `wiki/sources/source-stripe-usage-based-billing-monitor-usage-alerts.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Monitoring and Alerts section added; 14th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 284 → 285)
- Index updated

## [2026-05-05] ingest | Stripe: Set Up Billing Credits (docs.stripe.com/billing/subscriptions/usage-based/set-up-billing-credits)

- Raw file: `raw/stripe-usage-based-billing-credits-setup-2025.md` (193 lines)
- Verbatim fixes: quote style normalisation in code — waved; no other issues
- Source page: `wiki/sources/source-stripe-usage-based-billing-credits-setup.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Credit Grant API note expanded with billable_items price-level scoping; 13th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 283 → 284)
- Index updated

## [2026-05-05] ingest | Stripe: Billing Credits Overview (docs.stripe.com/billing/subscriptions/usage-based/billing-credits)

- Raw file: `raw/stripe-usage-based-billing-credits-overview-2025.md` (reformatted from plain-text paste at user request; all content preserved)
- Source page: `wiki/sources/source-stripe-usage-based-billing-credits-overview.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Credit Grants section expanded with 5 states, eligibility rules, priority ordering, ledger vs available balance, 100-grant limit, void/credit note behavior; 12th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 282 → 283)
- Index updated

## [2026-05-05] ingest | Stripe: Configure an Invoice Finalization Grace Period (docs.stripe.com/billing/subscriptions/usage-based/configure-grace-period)

- Raw file: `raw/stripe-usage-based-billing-configure-grace-period-2025.md` (54 lines)
- Verbatim fixes: table indentation + column padding stripped (rendering artifact) — acceptable; no other issues
- Source page: `wiki/sources/source-stripe-usage-based-billing-configure-grace-period.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Invoice Finalization Grace Period section added; 11th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 281 → 282)
- Index updated

## [2026-05-05] ingest | Stripe: Record Usage for Billing Using Amazon S3 (docs.stripe.com/billing/subscriptions/usage-based/recording-usage-in-bulk)

- Raw file: `raw/stripe-usage-based-billing-recording-usage-s3-2025.md` (353 lines); CDN image downloaded to `raw/assets/stripe-ubb-csv-format.png`
- Verbatim fixes: CDN image URL → local asset path; quote style normalisation in code — waved; table garbling (HTML rendering artifact) — acceptable
- Source page: `wiki/sources/source-stripe-usage-based-billing-recording-usage-s3.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Amazon S3 bullet expanded with connector setup, polling, rate limits, two-tier error handling; 10th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 280 → 281)
- Index updated

## [2026-05-05] ingest | Stripe: Record Usage in the Dashboard (docs.stripe.com/billing/subscriptions/usage-based/recording-usage-in-bulk-dashboard)

- Raw file: `raw/stripe-usage-based-billing-recording-usage-dashboard-2025.md` (59 lines)
- Verbatim fixes: table formatting garbled (HTML rendering artifact) — acceptable; no other issues
- Source page: `wiki/sources/source-stripe-usage-based-billing-recording-usage-dashboard.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Dashboard ingestion bullet expanded with CSV field schema + error workflow; 9th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 279 → 280)
- Index updated

## [2026-05-05] ingest | Stripe: Record Usage for Billing with the API (docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api)

- Raw file: `raw/stripe-usage-based-billing-recording-usage-api-2025.md` (290 lines)
- Verbatim fixes: quote style normalisation in code blocks (single → double quotes) — waved
- Source page: `wiki/sources/source-stripe-usage-based-billing-recording-usage-api.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Meter event section expanded with timestamp rules, rate limits, API v2 streams; Meter Event Error Handling section added; 8th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 278 → 279)
- Index updated

## [2026-05-05] ingest | Stripe: Create and Configure a Meter (docs.stripe.com/billing/subscriptions/usage-based/meters/configure)

- Raw file: `raw/stripe-usage-based-billing-meters-configure-2025.md` (93 lines)
- Verbatim fixes: 3× `_italic_` → `*italic*` (sum the values, number, last value)
- Source page: `wiki/sources/source-stripe-usage-based-billing-meters-configure.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Meter section expanded with config attributes table + ingestion modes; Meter Event Adjustment added; 7th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 277 → 278)
- Index updated

## [2026-05-05] ingest | Stripe: Record Usage for Billing (docs.stripe.com/billing/subscriptions/usage-based/recording-usage)

- Raw file: `raw/stripe-usage-based-billing-recording-usage-2025.md` (20 lines, index of 3 ingestion paths)
- No verbatim fixes needed
- Source page: `wiki/sources/source-stripe-usage-based-billing-recording-usage.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Ingestion Methods section added, 6th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 276 → 277)
- Index updated

## [2026-05-05] ingest | Stripe: Set Up a Credit-Based Pricing Model (docs.stripe.com/billing/subscriptions/usage-based/use-cases/credits-based-pricing-model)

- Raw file: `raw/stripe-usage-based-billing-credits-2025.md` (502 lines, two-meter end-to-end + credit grant/balance APIs)
- Verbatim fixes: `_sum the values_`, `_number_`, `_last value_`, `_customer_` → asterisks
- Source page: `wiki/sources/source-stripe-usage-based-billing-credits.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Credit Grants section added, 5th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 275 → 276)
- Index updated

## [2026-05-05] ingest | Stripe: Set Up a Flat Fee and Overages Pricing Model (docs.stripe.com/billing/subscriptions/usage-based-v1/use-cases/flat-fee-and-overages)

- Raw file: `raw/stripe-usage-based-billing-flat-fee-overages-2025.md` (351 lines, two-product end-to-end guide)
- Verbatim fixes: `_sum the values_`, `_number_`, `_last value_`, `\*_Recurring_`, `_100 USD_`, `_customer_` → asterisks
- Source page: `wiki/sources/source-stripe-usage-based-billing-flat-fee-overages.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Pricing Models callout updated, 4th source linked)
- Updated: `wiki/companies/stripe.md` (source_count 274 → 275)
- Index updated

## [2026-05-05] ingest | Stripe: Set Up a Pay-As-You-Go Pricing Model (docs.stripe.com/billing/subscriptions/usage-based/implementation-guide)

- Raw file: `raw/stripe-usage-based-billing-payg-2025.md` (276 lines, end-to-end guide with Dashboard + API)
- Verbatim fixes: `_sum the values_`, `_number_`, `_last value_`, `_customer_` → asterisks
- Source page: `wiki/sources/source-stripe-usage-based-billing-payg.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Core Objects expanded with API shapes, billing_mode, 3rd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 273 → 274)
- Index updated

## [2026-05-05] ingest | Stripe: Usage-Based Billing Use Cases (docs.stripe.com/billing/subscriptions/usage-based/use-cases)

- Raw file: `raw/stripe-usage-based-billing-use-cases-2025.md` (14 lines, 3-model index table)
- Source page: `wiki/sources/source-stripe-usage-based-billing-use-cases.md`
- Updated: `wiki/concepts/stripe-usage-based-billing.md` (Pricing Models section added + 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 272 → 273)
- Index updated

## [2026-05-05] ingest | Stripe: How Usage-Based Billing Works (docs.stripe.com/billing/subscriptions/usage-based/how-it-works)

- Raw file: `raw/stripe-usage-based-billing-how-it-works-2025.md` (42 lines, lifecycle overview + concept table)
- Note: table structure garbled by multi-line cell rendering — rendering artifact, content present
- Source page: `wiki/sources/source-stripe-usage-based-billing-how-it-works.md`
- Created: `wiki/concepts/stripe-usage-based-billing.md` (new concept — Meter API lifecycle, core objects)
- Updated: `wiki/companies/stripe.md` (source_count 271 → 272)
- Index updated

## [2026-05-05] ingest | Stripe: Accept a Payment with Wero (docs.stripe.com/payments/wero/accept-a-payment)

- Raw file: `raw/stripe-wero-accept-payment-2025.md` (899 lines, Checkout + Elements + Direct API + error codes)
- No CDN images
- Source page: `wiki/sources/source-stripe-wero-accept-payment.md`
- Updated: `wiki/concepts/stripe-wero.md` (Integration section added, 2nd source linked)
- Updated: `wiki/companies/stripe.md` (source_count 270 → 271)
- Index updated

## [2026-05-05] ingest | Stripe: Wero Payments (docs.stripe.com/payments/wero)

- Raw file: `raw/stripe-wero-2025.md` (125 lines, overview + payment flow + refunds + limits)
- No CDN images
- Source page: `wiki/sources/source-stripe-wero.md`
- Created: `wiki/concepts/stripe-wero.md` (new concept — Wero as standalone German PM, distinct from iDEAL|Wero)
- Updated: `wiki/concepts/stripe-ideal.md` (cross-link to stripe-wero added)
- Updated: `wiki/companies/stripe.md` (source_count 269 → 270)
- Index updated

## [2026-05-03] ingest | Stripe: Set Up Future TWINT Payments (docs.stripe.com/payments/twint/set-up-future-payments)

- Raw file: `raw/stripe-twint-set-up-future-payments-2025.md` (1199 lines, Checkout + Elements + Direct API)
- No CDN images
- Source page: `wiki/sources/source-stripe-twint-set-up-future-payments.md`
- Updated: `wiki/concepts/stripe-twint.md` (4th source added, Integration section expanded)
- Updated: `wiki/companies/stripe.md` (source_count 268 → 269; also added missing source links for sources #266–268)
- Index updated

## [2026-05-03] ingest | Stripe: Save Payment Details During a TWINT Payment (docs.stripe.com/payments/twint/save-during-payment)

- Raw file: `raw/stripe-twint-save-during-payment-2025.md` (1222 lines, Checkout + Elements + Direct API)
- No CDN images
- Source page: `wiki/sources/source-stripe-twint-save-during-payment.md`
- Updated: `wiki/concepts/stripe-twint.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 267 → 268)
- Index updated

## [2026-05-03] ingest | Stripe: Accept a TWINT Payment (docs.stripe.com/payments/twint/accept-a-payment)

- Raw file: `raw/stripe-twint-accept-payment-2025.md` (369 lines, Checkout + Direct API legacy)
- No CDN images
- Source page: `wiki/sources/source-stripe-twint-accept-payment.md`
- Updated: `wiki/concepts/stripe-twint.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 266 → 267)
- Index updated

## [2026-05-03] ingest | Stripe: TWINT Payments (docs.stripe.com/payments/twint)

- Raw file: `raw/stripe-twint-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-twint.md`
- Created: `wiki/concepts/stripe-twint.md` (new concept page — mobile+QR flows, recurring, onboarding requirements, termination rights)
- Updated: `wiki/companies/stripe.md` (source_count 265 → 266)
- Index updated

## [2026-05-03] ingest | Stripe: Accept a Przelewy24 Payment (docs.stripe.com/payments/p24/accept-a-payment)

- Raw file: `raw/stripe-p24-accept-payment-2025.md` (1587 lines, Checkout + iOS + Android + React Native + Elements legacy)
- No CDN images
- Source page: `wiki/sources/source-stripe-p24-accept-payment.md`
- Updated: `wiki/concepts/stripe-p24.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 264 → 265)
- Index updated

## [2026-05-03] ingest | Stripe: Przelewy24 Payments (docs.stripe.com/payments/p24)

- Raw file: `raw/stripe-p24-2025.md`
- CDN images: 6 SVGs all reused from existing `raw/assets/`
- Source page: `wiki/sources/source-stripe-p24.md`
- Created: `wiki/concepts/stripe-p24.md` (new concept page — includes P24 vs BLIK comparison, prohibited categories, website requirements)
- Updated: `wiki/companies/stripe.md` (source_count 263 → 264)
- Index updated

## [2026-05-03] ingest | Stripe: Use iDEAL | Wero to Set Up Future SEPA Direct Debit Payments (docs.stripe.com/payments/ideal/set-up-payment)

- Raw file: `raw/stripe-ideal-set-up-payment-2025.md` (1777 lines, Checkout + Elements + iOS + Android + React Native)
- No CDN images
- Source page: `wiki/sources/source-stripe-ideal-set-up-payment.md`
- Updated: `wiki/concepts/stripe-ideal.md` (source link added — now 4 sources)
- Updated: `wiki/companies/stripe.md` (source_count 262 → 263)
- Index updated

## [2026-05-03] ingest | Stripe: Save Bank Details During an iDEAL | Wero Payment (docs.stripe.com/payments/ideal/save-during-payment)

- Raw file: `raw/stripe-ideal-save-during-payment-2025.md` (1877 lines, Elements + iOS + Android + React Native)
- No CDN images
- Source page: `wiki/sources/source-stripe-ideal-save-during-payment.md`
- Updated: `wiki/concepts/stripe-ideal.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 261 → 262)
- Index updated

## [2026-05-03] ingest | Stripe: Accept an iDEAL | Wero Payment (docs.stripe.com/payments/ideal/accept-a-payment)

- Raw file: `raw/stripe-ideal-accept-payment-2025.md` (1497 lines, Checkout + iOS + Android + React Native + Elements)
- No CDN images
- Source page: `wiki/sources/source-stripe-ideal-accept-payment.md`
- Updated: `wiki/concepts/stripe-ideal.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 260 → 261)
- Index updated

## [2026-05-03] ingest | Stripe: iDEAL | Wero Payments (docs.stripe.com/payments/ideal)

- Raw file: `raw/stripe-ideal-2025.md`
- No CDN images (MP4 demo video kept as external URL)
- Source page: `wiki/sources/source-stripe-ideal.md`
- Created: `wiki/concepts/stripe-ideal.md` (new concept page — migration notice, KVK requirement, Connect rules)
- Updated: `wiki/companies/stripe.md` (source_count 259 → 260)
- Index updated

## [2026-05-03] ingest | Stripe: Accept an FPX Payment (docs.stripe.com/payments/fpx/accept-a-payment)

- Raw file: `raw/stripe-fpx-accept-payment-2025.md` (529 lines, Checkout + Elements legacy + Mobile)
- No CDN images
- Source page: `wiki/sources/source-stripe-fpx-accept-payment.md`
- Updated: `wiki/concepts/stripe-fpx.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 258 → 259)
- Index updated

## [2026-05-03] ingest | Stripe: FPX Payments (docs.stripe.com/payments/fpx)

- Raw file: `raw/stripe-fpx-2025.md`
- CDN images: 6 SVGs all reused from existing `raw/assets/`; video URL kept as external reference
- Source page: `wiki/sources/source-stripe-fpx.md`
- Created: `wiki/concepts/stripe-fpx.md` (new concept page — includes FPX vs EPS comparison, BRN requirement, async refunds)
- Updated: `wiki/companies/stripe.md` (source_count 257 → 258)
- Index updated

## [2026-05-03] ingest | Stripe: Accept an EPS Payment (docs.stripe.com/payments/eps/accept-a-payment)

- Raw file: `raw/stripe-eps-accept-payment-2025.md` (1623 lines, Checkout + iOS + Android + React Native + Elements legacy)
- No CDN images
- Source page: `wiki/sources/source-stripe-eps-accept-payment.md`
- Updated: `wiki/concepts/stripe-eps.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 256 → 257)
- Index updated

## [2026-05-03] ingest | Stripe: EPS Payments (docs.stripe.com/payments/eps)

- Raw file: `raw/stripe-eps-2025.md`
- CDN images: 2 new SVGs downloaded (select-bank, pincode-sms); 4 reused existing
- Source page: `wiki/sources/source-stripe-eps.md`
- Created: `wiki/concepts/stripe-eps.md` (new concept page — 6-step flow, no disputes, no recurring)
- Updated: `wiki/companies/stripe.md` (source_count 255 → 256)
- Index updated

## [2026-05-03] ingest | Stripe: Set Up Future BLIK Recurring Payments (docs.stripe.com/payments/blik/set-up-payment)

- Raw file: `raw/stripe-blik-set-up-payment-2025.md` (697 lines, Checkout + Elements + Direct API)
- No CDN images
- Source page: `wiki/sources/source-stripe-blik-set-up-payment.md`
- Updated: `wiki/concepts/stripe-blik.md` (source link added — now 4 sources)
- Updated: `wiki/companies/stripe.md` (source_count 254 → 255)
- Index updated

## [2026-05-03] ingest | Stripe: Save BLIK Details During a Payment (docs.stripe.com/payments/blik/save-during-payment)

- Raw file: `raw/stripe-blik-save-during-payment-2025.md` (886 lines, Checkout + Elements + Direct API)
- No CDN images
- Source page: `wiki/sources/source-stripe-blik-save-during-payment.md`
- Updated: `wiki/concepts/stripe-blik.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 253 → 254)
- Index updated

## [2026-05-03] ingest | Stripe: Accept a BLIK Payment (docs.stripe.com/payments/blik/accept-a-payment)

- Raw file: `raw/stripe-blik-accept-payment-2025.md` (1190 lines, Checkout + Direct API + iOS + Android)
- No CDN images
- Source page: `wiki/sources/source-stripe-blik-accept-payment.md`
- Updated: `wiki/concepts/stripe-blik.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 252 → 253)
- Index updated

## [2026-05-03] ingest | Stripe: BLIK Payments (docs.stripe.com/payments/blik)

- Raw file: `raw/stripe-blik-2025.md`
- CDN images: 4 flow diagram SVGs downloaded to `raw/assets/stripe-blik-flow-*.svg`
- Source page: `wiki/sources/source-stripe-blik.md`
- Created: `wiki/concepts/stripe-blik.md` (new concept page — no redirect, 6-digit code, 12-day disputes)
- Updated: `wiki/companies/stripe.md` (source_count 251 → 252)
- Index updated

## [2026-05-03] ingest | Stripe: Use Bancontact to Set Up Future SEPA Direct Debit Payments (docs.stripe.com/payments/bancontact/set-up-payment)

- Raw file: `raw/stripe-bancontact-set-up-payment-2025.md` (1679 lines, Checkout + Direct API + iOS + Android + React Native)
- No CDN images
- Source page: `wiki/sources/source-stripe-bancontact-set-up-payment.md`
- Updated: `wiki/concepts/stripe-bancontact.md` (source link added — now 4 sources)
- Updated: `wiki/companies/stripe.md` (source_count 250 → 251)
- Index updated

## [2026-05-03] ingest | Stripe: Save Bank Details During a Bancontact Payment (docs.stripe.com/payments/bancontact/save-during-payment)

- Raw file: `raw/stripe-bancontact-save-during-payment-2025.md` (1864 lines, Direct API + iOS + Android + React Native)
- No CDN images
- Source page: `wiki/sources/source-stripe-bancontact-save-during-payment.md`
- Updated: `wiki/concepts/stripe-bancontact.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 249 → 250)
- Index updated

## [2026-05-03] ingest | Stripe: Accept a Bancontact Payment (docs.stripe.com/payments/bancontact/accept-a-payment)

- Raw file: `raw/stripe-bancontact-accept-payment-2025.md` (1425 lines, Checkout + Direct API + iOS + Android + React Native)
- No CDN images
- Source page: `wiki/sources/source-stripe-bancontact-accept-payment.md`
- Updated: `wiki/concepts/stripe-bancontact.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 248 → 249)
- Index updated

## [2026-05-03] ingest | Stripe: Bancontact Payments (docs.stripe.com/payments/bancontact)

- Raw file: `raw/stripe-bancontact-2025.md`
- CDN images: 5 new SVGs downloaded to `raw/assets/` (redirect, redirect-success, qr-redirect, mobile-pincode, mobile-redirect); 2 reused existing
- Source page: `wiki/sources/source-stripe-bancontact.md`
- Created: `wiki/concepts/stripe-bancontact.md` (new concept page — first Bancontact source)
- Updated: `wiki/companies/stripe.md` (source_count 247 → 248)
- Index updated

## [2026-05-03] ingest | Stripe: Bank Redirects Overview (docs.stripe.com/payments/bank-redirects)

- Raw file: `raw/stripe-bank-redirects-2025.md`
- CDN image: `raw/assets/stripe-bank-redirect-payment-flow.svg`
- Source page: `wiki/sources/source-stripe-bank-redirects.md`
- Created: `wiki/concepts/stripe-bank-redirects.md` (new concept page — 8 methods, product/API matrices)
- Updated: `wiki/companies/stripe.md` (source_count 246 → 247)
- Index updated

## [2026-05-03] ingest | Stripe: Save SEPA Direct Debit Details for Future Payments (docs.stripe.com/payments/sepa-debit/set-up-payment)

- Raw file: `raw/stripe-sepa-set-up-payment-2025.md` (1578 lines, Checkout + Elements + iOS + Android sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-sepa-set-up-payment.md`
- Updated: `wiki/concepts/stripe-sepa-debit.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 245 → 246)
- Index updated

## [2026-05-03] ingest | Stripe: Accept a SEPA Direct Debit Payment (docs.stripe.com/payments/sepa-debit/accept-a-payment)

- Raw file: `raw/stripe-sepa-accept-payment-2025.md` (1678 lines, Checkout + Elements + iOS + Android sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-sepa-accept-payment.md`
- Updated: `wiki/concepts/stripe-sepa-debit.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 244 → 245)
- Index updated

## [2026-05-03] ingest | Stripe: SEPA Direct Debit Payments (docs.stripe.com/payments/sepa-debit)

- Raw file: `raw/stripe-sepa-debit-2025.md` (332 lines)
- CDN images: reused 3 existing SVGs from `raw/assets/stripe-acss-debit-*.svg`
- Source page: `wiki/sources/source-stripe-sepa-debit.md`
- Created: `wiki/concepts/stripe-sepa-debit.md` (new concept page — includes 12 failure codes, Creditor ID hierarchy, 5-day refusal window detail)
- Updated: `wiki/companies/stripe.md` (source_count 243 → 244)
- Index updated

## [2026-05-03] ingest | Stripe: Migrate NZ BECS Bank Accounts from Another Processor (docs.stripe.com/payments/nz-bank-account/migrate-from-another-processor)

- Raw file: `raw/stripe-nz-becs-migrate-from-processor-2025.md` (103 lines)
- No CDN images
- Source page: `wiki/sources/source-stripe-nz-becs-migrate-from-processor.md`
- Updated: `wiki/concepts/stripe-nz-becs-debit.md` (source link added — now 4 sources)
- Updated: `wiki/companies/stripe.md` (source_count 242 → 243)
- Index updated

## [2026-05-03] ingest | Stripe: Save NZ BECS Direct Debit Details for Future Payments (docs.stripe.com/payments/nz-bank-account/set-up-payment)

- Raw file: `raw/stripe-nz-becs-set-up-payment-2025.md` (308 lines)
- CDN image: reused `raw/assets/stripe-elements-appearance-example.png`
- Source page: `wiki/sources/source-stripe-nz-becs-set-up-payment.md`
- Updated: `wiki/concepts/stripe-nz-becs-debit.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 241 → 242)
- Index updated

## [2026-05-03] ingest | Stripe: Accept a New Zealand BECS Direct Debit Payment (docs.stripe.com/payments/nz-bank-account/accept-a-payment)

- Raw file: `raw/stripe-nz-becs-accept-payment-2025.md` (382 lines)
- CDN image: appearance screenshot downloaded to `raw/assets/stripe-elements-appearance-example.png`
- Source page: `wiki/sources/source-stripe-nz-becs-accept-payment.md`
- Updated: `wiki/concepts/stripe-nz-becs-debit.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 240 → 241)
- Index updated

## [2026-05-03] ingest | Stripe: New Zealand BECS Direct Debit Payments (docs.stripe.com/payments/nz-bank-account)

- Raw file: `raw/stripe-nz-becs-debit-2025.md`
- CDN images: reused 3 existing SVGs from `raw/assets/stripe-acss-debit-*.svg`
- Source page: `wiki/sources/source-stripe-nz-becs-debit.md`
- Created: `wiki/concepts/stripe-nz-becs-debit.md` (new concept page — includes AU vs NZ BECS comparison table)
- Updated: `wiki/companies/stripe.md` (source_count 239 → 240)
- Index updated

## [2026-05-02] ingest | Stripe: Save AU BECS Direct Debit Details for Future Payments (docs.stripe.com/payments/au-becs-debit/set-up-payment)

- Raw file: `raw/stripe-au-becs-set-up-payment-2025.md` (1765 lines, Elements + iOS + Android sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-au-becs-set-up-payment.md`
- Updated: `wiki/concepts/stripe-au-becs-debit.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 238 → 239)
- Index updated

## [2026-05-02] ingest | Stripe: Accept an Australia BECS Direct Debit Payment (docs.stripe.com/payments/au-becs-debit/accept-a-payment)

- Raw file: `raw/stripe-au-becs-accept-payment-2025.md` (2374 lines, Checkout + Elements + iOS + Android sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-au-becs-accept-payment.md`
- Updated: `wiki/concepts/stripe-au-becs-debit.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 237 → 238)
- Index updated

## [2026-05-02] ingest | Stripe: Australia BECS Direct Debit Payments (docs.stripe.com/payments/au-becs-debit)

- Raw file: `raw/stripe-au-becs-debit-2025.md`
- CDN images: reused 3 existing SVGs from `raw/assets/stripe-acss-debit-*.svg` (same generic Stripe flow diagrams)
- Source page: `wiki/sources/source-stripe-au-becs-debit.md`
- Created: `wiki/concepts/stripe-au-becs-debit.md` (new concept page — first AU BECS source)
- Updated: `wiki/companies/stripe.md` (source_count 236 → 237)
- Index updated

## [2026-05-02] ingest | Stripe: Custom Canadian PAD Mandate Agreements (docs.stripe.com/payments/acss-debit/custom-pad-agreement)

- Raw file: `raw/stripe-acss-custom-pad-agreement-2025.md` (sample mandate section not included in paste)
- No CDN images
- Source page: `wiki/sources/source-stripe-acss-custom-pad-agreement.md`
- Updated: `wiki/concepts/stripe-acss-debit.md` (source link added — now 4 sources)
- Updated: `wiki/companies/stripe.md` (source_count 235 → 236)
- Index updated

## [2026-05-02] ingest | Stripe: Save ACSS/PAD Details for Future Payments (docs.stripe.com/payments/acss-debit/set-up-payment)

- Raw file: `raw/stripe-acss-set-up-payment-2025.md` (830 lines, Checkout + Direct API sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-acss-set-up-payment.md`
- Updated: `wiki/concepts/stripe-acss-debit.md` (source link added — now 3 sources)
- Updated: `wiki/companies/stripe.md` (source_count 234 → 235)
- Index updated

## [2026-05-02] ingest | Stripe: Accept a Canadian Pre-Authorized Debit Payment (docs.stripe.com/payments/acss-debit/accept-a-payment)

- Raw file: `raw/stripe-acss-accept-payment-2025.md` (940 lines, Checkout + Direct API sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-acss-accept-payment.md`
- Updated: `wiki/concepts/stripe-acss-debit.md` (Integration section added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 233 → 234)
- Index updated

## [2026-05-02] ingest | Stripe: Pre-Authorized Debit Payments in Canada / ACSS (docs.stripe.com/payments/acss-debit)

- Raw file: `raw/stripe-acss-debit-2025.md`
- CDN images: 3 SVGs downloaded to `raw/assets/` (checkout-flow, account-info, success)
- Source page: `wiki/sources/source-stripe-acss-debit.md`
- Created: `wiki/concepts/stripe-acss-debit.md` (new concept page — first ACSS source)
- Updated: `wiki/companies/stripe.md` (source_count 232 → 233)
- Index updated

## [2026-05-02] ingest | Stripe: Accept Bacs Direct Debit Payments (docs.stripe.com/payments/bacs-debit/accept-a-payment)

- Raw file: `raw/stripe-bacs-accept-payment-2025.md` (1060 lines, Checkout + Elements sections)
- No CDN images
- Source page: `wiki/sources/source-stripe-bacs-accept-payment.md`
- Updated: `wiki/concepts/stripe-bacs-direct-debit.md` (Integration + Failure Codes sections added + source link — now 2 sources)
- Updated: `wiki/companies/stripe.md` (source_count 231 → 232)
- Index updated

## [2026-05-02] ingest | Stripe: Bacs Direct Debit Payments in the UK (docs.stripe.com/payments/bacs-debit)

- Raw file: `raw/stripe-bacs-direct-debit-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-bacs-direct-debit.md`
- Created: `wiki/concepts/stripe-bacs-direct-debit.md` (new concept page — first Bacs source)
- Updated: `wiki/companies/stripe.md` (source_count 230 → 231)
- Index updated

## [2026-05-02] ingest | Stripe: Nacha Compliance for Online Consumer Purchases (docs.stripe.com/payments/ach-direct-debit/nacha-compliance)

- Raw file: `raw/stripe-ach-nacha-compliance-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-nacha-compliance.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (Nacha Compliance section added + source link — now 8 sources)
- Updated: `wiki/companies/stripe.md` (source_count 229 → 230)
- Index updated

## [2026-05-02] ingest | Stripe: ACH SEC Codes Overview (docs.stripe.com/payments/ach-direct-debit/sec-codes)

- Raw file: `raw/stripe-ach-sec-codes-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-sec-codes.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (SEC Codes section added + source link — now 7 sources)
- Updated: `wiki/companies/stripe.md` (source_count 228 → 229)
- Index updated

## [2026-05-02] ingest | Stripe: Migrate ACH Bank Accounts from Another Processor (docs.stripe.com/payments/ach-direct-debit/migrating-bank-accounts)

- Raw file: `raw/stripe-ach-migrate-from-processor-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-migrate-from-processor.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (source link added — now 6 sources)
- Updated: `wiki/companies/stripe.md` (source_count 227 → 228)
- Index updated

## [2026-05-02] ingest | Stripe: Migrate Existing Bank Accounts (docs.stripe.com/payments/ach-direct-debit/migrating-from-charges)

- Raw file: `raw/stripe-ach-migrate-bank-accounts-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-migrate-bank-accounts.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (source link added — now 5 sources)
- Updated: `wiki/companies/stripe.md` (source_count 226 → 227)
- Index updated

## [2026-05-02] ingest | Stripe: Migrating to New ACH Direct Debit APIs (docs.stripe.com/payments/ach-direct-debit/migrating-to-new-apis)

- Raw file: `raw/stripe-ach-migration-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-migration.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (migration source link added)
- Updated: `wiki/companies/stripe.md` (source_count 225 → 226)
- Index updated

## [2026-05-02] ingest | Stripe: Save ACH Direct Debit for Future Payments (docs.stripe.com/payments/ach-direct-debit/set-up-payment)

- Raw file: `raw/stripe-ach-set-up-payment-2025.md` (2809 lines)
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-set-up-payment.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 224 → 225)
- Index updated

## [2026-05-02] ingest | Stripe: Accept ACH Direct Debit Payment (docs.stripe.com/payments/ach-direct-debit/accept-a-payment)

- Raw file: `raw/stripe-ach-accept-payment-2025.md` (6569 lines)
- No CDN images
- Source page: `wiki/sources/source-stripe-ach-accept-payment.md`
- Updated: `wiki/concepts/stripe-ach-direct-debit.md` (integration guide source link added)
- Updated: `wiki/companies/stripe.md` (source_count 223 → 224)
- Index updated

## [2026-05-02] ingest | Stripe: ACH Direct Debit (docs.stripe.com/payments/ach-direct-debit)

- Raw file: `raw/stripe-ach-direct-debit-2025.md`
- CDN images downloaded: 5 SVGs (checkout flow + settlement timing diagram)
- Source page: `wiki/sources/source-stripe-ach-direct-debit.md`
- New concept page: `wiki/concepts/stripe-ach-direct-debit.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 222 → 223)
- Index updated

## [2026-05-02] ingest | Stripe: Bank Debits (docs.stripe.com/payments/bank-debits)

- Raw file: `raw/stripe-bank-debits-2025.md`
- SVG downloaded: `raw/assets/stripe-bank-debits-flow.svg`
- Source page: `wiki/sources/source-stripe-bank-debits.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 221 → 222)
- Index updated

## [2026-05-01] ingest | Stripe: Deposit Mode Stablecoin Payments (docs.stripe.com/payments/crypto-deposit-mode)

- Raw file: `raw/stripe-crypto-deposit-mode-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-crypto-deposit-mode.md`
- Updated: `wiki/concepts/stripe-stablecoin-payments.md` (deposit mode source link added)
- Updated: `wiki/companies/stripe.md` (source_count 220 → 221)
- Index updated

## [2026-05-01] ingest | Stripe: Accept Stablecoin Payments (docs.stripe.com/payments/accept-stablecoin-payments)

- Raw file: `raw/stripe-accept-stablecoin-payments-2025.md` (2259 lines)
- No CDN images
- Source page: `wiki/sources/source-stripe-accept-stablecoin-payments.md`
- Updated: `wiki/concepts/stripe-stablecoin-payments.md` (integration guide source link added)
- Updated: `wiki/companies/stripe.md` (source_count 219 → 220)
- Index updated

## [2026-05-01] ingest | Stripe: Stablecoin Payments (docs.stripe.com/payments/stablecoin-payments)

- Raw file: `raw/stripe-stablecoin-payments-2025.md`
- CDN images downloaded: 4 SVG payment flow diagrams
- Source page: `wiki/sources/source-stripe-stablecoin-payments.md`
- New concept page: `wiki/concepts/stripe-stablecoin-payments.md`
- Updated: `wiki/companies/stripe.md` (source_count 218 → 219)
- Index updated

## [2026-05-01] ingest | Stripe: Pay with Stripe Balance (docs.stripe.com/payments/stripe-balance)

- Raw file: `raw/stripe-balance-pay-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-balance-pay.md`
- New concept page: `wiki/concepts/stripe-balance-pay.md`
- Updated: `wiki/companies/stripe.md` (source_count 217 → 218)
- Index updated

## [2026-05-01] ingest | Stripe: Accept Meses Sin Intereses Card Payments (docs.stripe.com/payments/meses-sin-intereses/accept-a-payment)

- Raw file: `raw/stripe-mx-installments-accept-payment-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-mx-installments-accept-payment.md`
- Updated: `wiki/concepts/stripe-installments.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 216 → 217)
- Index updated

## [2026-05-01] ingest | Stripe: Mexico Installments / Meses Sin Intereses (docs.stripe.com/payments/mx-installments)

- Raw file: `raw/stripe-mx-installments-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-mx-installments.md`
- Updated: `wiki/concepts/stripe-installments.md` (Mexico section expanded, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 215 → 216)
- Index updated

## [2026-05-01] ingest | Stripe: Mastercard Installments (docs.stripe.com/payments/mastercard-installments)

- Raw file: `raw/stripe-mastercard-installments-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-mastercard-installments.md`
- Updated: `wiki/concepts/stripe-installments.md` (Mastercard section expanded, source links updated)
- Updated: `wiki/companies/stripe.md` (source_count 214 → 215)
- Index updated

## [2026-05-01] ingest | Stripe: Accept Japan Installment Card Payments (docs.stripe.com/payments/jp-installments/accept-a-payment)

- Raw file: `raw/stripe-jp-installments-accept-payment-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-jp-installments-accept-payment.md`
- Updated: `wiki/concepts/stripe-jp-installments.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 213 → 214)
- Index updated

## [2026-05-01] create | Stripe Installments concept page

- New concept page: `wiki/concepts/stripe-installments.md` — covers all 3 products
- Links source-stripe-installments and source-stripe-jp-installments
- Updated both source pages with concept page link
- Index updated

## [2026-05-01] ingest | Stripe: Japan Card Installments (docs.stripe.com/payments/jp-installments)

- Raw file: `raw/stripe-jp-installments-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-jp-installments.md`
- New concept page: `wiki/concepts/stripe-jp-installments.md`
- Updated: `wiki/companies/stripe.md` (source_count 212 → 213)
- Index updated

## [2026-05-01] ingest | Stripe: Installments Overview (docs.stripe.com/payments/installments)

- Raw file: `raw/stripe-installments-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-installments.md`
- No concept page (thin index content)
- Updated: `wiki/companies/stripe.md` (source_count 211 → 212)
- Index updated

## [2026-05-01] ingest | Stripe: Co-badged Cards Compliance (docs.stripe.com/co-badged-cards-compliance)

- Raw file: `raw/stripe-co-badged-cards-compliance-2025.md`
- CDN images downloaded: 7 images (checkout, payment-element, card-element, popup×2, mobile×4, wisepad, s700)
- Source page: `wiki/sources/source-stripe-co-badged-cards-compliance.md`
- New concept page: `wiki/concepts/co-badged-cards.md`
- Updated: `wiki/companies/stripe.md` (source_count 210 → 211)
- Index updated

## [2026-05-01] ingest | Stripe: eftpos Australia (docs.stripe.com/payments/eftpos-australia)

- Raw file: `raw/stripe-eftpos-australia-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-eftpos-australia.md`
- New concept page: `wiki/concepts/eftpos-australia.md`
- Updated: `wiki/companies/stripe.md` (source_count 209 → 210)
- Index updated

## [2026-05-01] ingest | Stripe: Mastercard Transaction Link ID (docs.stripe.com/payments/mastercard-tlid)

- Raw file: `raw/stripe-mastercard-tlid-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-mastercard-tlid.md`
- Updated: `wiki/concepts/cit-mit.md` (Mastercard TLID section added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 208 → 209)
- Index updated

## [2026-05-01] ingest | Stripe: Cartes Bancaires (docs.stripe.com/payments/cartes-bancaires)

- Raw file: `raw/stripe-cartes-bancaires-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-cartes-bancaires.md`
- New concept page: `wiki/concepts/cartes-bancaires.md`
- Updated: `wiki/companies/stripe.md` (source_count 207 → 208)
- Index updated

## [2026-05-01] ingest | Stripe: Card Product Codes (docs.stripe.com/payments/cards/product-codes)

- Raw file: `raw/stripe-card-product-codes-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-card-product-codes.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 206 → 207)
- Index updated

## [2026-05-01] ingest | Stripe: How Cards Work (docs.stripe.com/payments/cards/overview)

- Raw file: `raw/stripe-how-cards-work-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-how-cards-work.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 205 → 206)
- Index updated

## [2026-05-01] ingest | Stripe: CIT and MIT (docs.stripe.com/payments/cit-mit)

- Raw file: `raw/stripe-cit-mit-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-cit-mit.md`
- New concept page: `wiki/concepts/cit-mit.md`
- Updated: `wiki/companies/stripe.md` (source_count 204 → 205)
- Index updated

## [2026-05-01] ingest | Stripe: Cards (docs.stripe.com/payments/cards)

- Raw file: `raw/stripe-cards-2025.md`
- SVG downloaded: `raw/assets/stripe-cards-payment-flow.svg`
- Source page: `wiki/sources/source-stripe-cards.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 203 → 204)
- Index updated

## [2026-05-01] ingest | Stripe: Manage Default Payment Methods in Dashboard (docs.stripe.com/payments/payment-methods/upgrading-to-automatic-payment-methods)

- Raw file: `raw/stripe-automatic-payment-methods-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-automatic-payment-methods.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 202 → 203)
- Index updated

## [2026-05-01] ingest | Stripe: Payment Method Integration Options (docs.stripe.com/payments/payment-methods/integration-options)

- Raw file: `raw/stripe-payment-method-integration-options-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-payment-method-integration-options.md`
- Updated: `wiki/concepts/stripe-payment-methods.md` (Integration Options section added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 201 → 202)
- Index updated

## [2026-05-01] ingest | Stripe: Supported Payment Methods Overview (docs.stripe.com/payments/payment-methods/overview)

- Raw file: `raw/stripe-payment-methods-overview-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-payment-methods-overview.md`
- New concept page: `wiki/concepts/stripe-payment-methods.md`
- Updated: `wiki/companies/stripe.md` (source_count 200 → 201)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Reader Product Sheets (docs.stripe.com/terminal/reader-product-sheets)

- Raw file: `raw/stripe-terminal-reader-product-sheets-2025.md`
- No CDN images (PDF links only)
- Source page: `wiki/sources/source-stripe-terminal-reader-product-sheets.md`
- No concept page update needed (thin reference index)
- Updated: `wiki/companies/stripe.md` (source_count 199 → 200)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Deployment Checklist (docs.stripe.com/terminal/deployment-checklist)

- Raw file: `raw/stripe-terminal-deployment-checklist-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-deployment-checklist.md`
- No concept page update needed (cross-cutting reference document)
- Updated: `wiki/companies/stripe.md` (source_count 198 → 199)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: SDK Migration Guide v3.0.0 (docs.stripe.com/terminal/references/sdk-v3-migration-guide)

- Raw file: `raw/stripe-terminal-sdk-v3-migration-guide-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-sdk-v3-migration-guide.md`
- Updated: `wiki/concepts/stripe-terminal.md` (SDK v3 migration guide source link added)
- Updated: `wiki/companies/stripe.md` (source_count 197 → 198)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: SDK Migration Guide v4.0.0 (docs.stripe.com/terminal/references/sdk-v4-migration-guide)

- Raw file: `raw/stripe-terminal-sdk-v4-migration-guide-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-sdk-v4-migration-guide.md`
- Updated: `wiki/concepts/stripe-terminal.md` (SDK v4 migration guide source link added)
- Updated: `wiki/companies/stripe.md` (source_count 196 → 197)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: SDK Migration Guide v5.0.0 (docs.stripe.com/terminal/references/sdk-migration-guide)

- Raw file: `raw/stripe-terminal-sdk-migration-guide-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-sdk-migration-guide.md`
- Updated: `wiki/concepts/stripe-terminal.md` (SDK migration guide source link added)
- Updated: `wiki/companies/stripe.md` (source_count 195 → 196)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Tap to Pay Readers Overview (docs.stripe.com/terminal/tap-to-pay-readers)

- Raw file: `raw/stripe-terminal-tap-to-pay-readers-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-tap-to-pay-readers.md`
- No concept page update needed (Tap to Pay already covered in stripe-terminal.md)
- Updated: `wiki/companies/stripe.md` (source_count 194 → 195)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: BBPOS WisePOS E (docs.stripe.com/terminal/readers/bbpos-wisepos-e)

- Raw file: `raw/stripe-terminal-bbpos-wisepos-e-2025.md`
- CDN image downloaded: `raw/assets/stripe-terminal-wisepos-e.png`
- Source page: `wiki/sources/source-stripe-terminal-bbpos-wisepos-e.md`
- Updated: `wiki/concepts/stripe-terminal.md` (WisePOS E firmware reference source link added)
- Updated: `wiki/companies/stripe.md` (source_count 193 → 194)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Stripe Reader S700/S710 (docs.stripe.com/terminal/readers/stripe-reader-s700-s710)

- Raw file: `raw/stripe-terminal-s700-s710-2025.md`
- CDN image downloaded: `raw/assets/stripe-terminal-s700.png`
- Source page: `wiki/sources/source-stripe-terminal-s700-s710.md`
- Updated: `wiki/concepts/stripe-terminal.md` (S700/S710 firmware reference source link added)
- Updated: `wiki/companies/stripe.md` (source_count 192 → 193)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Smart Readers Overview (docs.stripe.com/terminal/smart-readers)

- Raw file: `raw/stripe-terminal-smart-readers-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-smart-readers.md`
- No concept page update needed (availability data already in stripe-terminal.md)
- Updated: `wiki/companies/stripe.md` (source_count 191 → 192)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Stripe Reader M2 (docs.stripe.com/terminal/readers/stripe-m2)

- Raw file: `raw/stripe-terminal-stripe-m2-2025.md`
- CDN image downloaded: `raw/assets/stripe-terminal-m2.png`
- Source page: `wiki/sources/source-stripe-terminal-stripe-m2.md`
- Updated: `wiki/concepts/stripe-terminal.md` (M2 firmware reference source link added)
- Updated: `wiki/companies/stripe.md` (source_count 190 → 191)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: BBPOS WisePad 3 (docs.stripe.com/terminal/readers/bbpos-wisepad3)

- Raw file: `raw/stripe-terminal-bbpos-wisepad3-2025.md`
- CDN image downloaded: `raw/assets/stripe-terminal-wisepad3.png`
- Source page: `wiki/sources/source-stripe-terminal-bbpos-wisepad3.md`
- Updated: `wiki/concepts/stripe-terminal.md` (WisePad 3 firmware reference source link added)
- Updated: `wiki/companies/stripe.md` (source_count 189 → 190)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Mobile Readers Overview (docs.stripe.com/terminal/mobile-readers)

- Raw file: `raw/stripe-terminal-mobile-readers-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-mobile-readers.md`
- No concept page update needed (content already covered in stripe-terminal.md)
- Updated: `wiki/companies/stripe.md` (source_count 188 → 189)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: JavaScript SDK API Reference (docs.stripe.com/terminal/references/api/js-sdk)

- Raw file: `raw/stripe-terminal-js-sdk-reference-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-js-sdk-reference.md`
- Updated: `wiki/concepts/stripe-terminal.md` (JS SDK reference source link added to Sources section)
- Updated: `wiki/companies/stripe.md` (source_count 187 → 188)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Monitor Readers (docs.stripe.com/terminal/fleet/monitor)

- Raw file: `raw/stripe-terminal-monitor-readers-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-monitor-readers.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 186 → 187)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure Cellular Network (docs.stripe.com/terminal/fleet/cellular)

- Raw file: `raw/stripe-terminal-cellular-config-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-cellular-config.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 185 → 186)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure WiFi Network (docs.stripe.com/terminal/fleet/wifi)

- Raw file: `raw/stripe-terminal-wifi-config-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-wifi-config.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 184 → 185)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure On-Reader Tips (docs.stripe.com/terminal/fleet/tipping)

- Raw file: `raw/stripe-terminal-tipping-config-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-tipping-config.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added)
- Updated: `wiki/concepts/stripe-terminal-tipping.md` (Fleet Configuration section added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 183 → 184)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure Reboot Time Window (docs.stripe.com/terminal/fleet/reboot-time)

- Raw file: `raw/stripe-terminal-reboot-time-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-reboot-time.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 182 → 183)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure Offline Mode (docs.stripe.com/terminal/fleet/offline-mode)

- Raw file: `raw/stripe-terminal-offline-mode-config-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-offline-mode-config.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 181 → 182)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure Custom Splash Screen (docs.stripe.com/terminal/fleet/splash-screen)

- Raw file: `raw/stripe-terminal-splash-screen-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-splash-screen.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (source link added to Configurations section)
- Updated: `wiki/companies/stripe.md` (source_count 180 → 181)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configure Admin Menu Passcode (docs.stripe.com/terminal/fleet/admin-menu-passcode)

- Raw file: `raw/stripe-terminal-admin-menu-passcode-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-admin-menu-passcode.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (admin passcode note added to Configurations section, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 179 → 180)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Configurations Overview (docs.stripe.com/terminal/fleet/configurations-overview)

- Raw file: `raw/stripe-terminal-configurations-2025.md`
- CDN image downloaded: `raw/assets/stripe-terminal-configuration-hierarchy.png`
- Source page: `wiki/sources/source-stripe-terminal-configurations.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (Configurations section added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 178 → 179)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Manage Locations and Zones (docs.stripe.com/terminal/fleet/locations-and-zones)

- Raw file: `raw/stripe-terminal-locations-and-zones-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-locations-and-zones.md`
- Updated: `wiki/concepts/stripe-terminal.md` (Locations section expanded with address tiers, zones, token scoping, Connect patterns)
- Updated: `wiki/companies/stripe.md` (source_count 177 → 178)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Register Readers (docs.stripe.com/terminal/fleet/register-readers)

- Raw file: `raw/stripe-terminal-register-readers-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-register-readers.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (Reader Registration section added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 176 → 177)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Submit a Warranty Claim (docs.stripe.com/terminal/fleet/warranty-claims)

- Raw file: `raw/stripe-terminal-warranty-claims-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-warranty-claims.md`
- Updated: `wiki/concepts/stripe-terminal-hardware-orders.md` (Warranty section added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 175 → 176)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Place Hardware Orders (docs.stripe.com/terminal/fleet/order-and-return-readers)

- Raw file: `raw/stripe-terminal-order-and-return-readers-2025.md`
- CDN images downloaded: `raw/assets/stripe-terminal-returns-step1.png` through `step5.png` (4 images)
- Source page: `wiki/sources/source-stripe-terminal-order-and-return-readers.md`
- New concept page: `wiki/concepts/stripe-terminal-hardware-orders.md`
- Updated: `wiki/concepts/stripe-terminal.md` (Fleet Management section expanded, hardware orders link added)
- Updated: `wiki/companies/stripe.md` (source_count 174 → 175)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Troubleshooting (docs.stripe.com/terminal/features/apps-on-devices/troubleshooting)

- Raw file: `raw/stripe-terminal-apps-on-devices-troubleshooting-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-troubleshooting.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 173 → 174)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Monitor Deployment (docs.stripe.com/terminal/features/apps-on-devices/monitor)

- Raw file: `raw/stripe-terminal-apps-on-devices-monitor-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-monitor.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 172 → 173)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Deploy via API (docs.stripe.com/terminal/features/apps-on-devices/deploy-with-API)

- Raw file: `raw/stripe-terminal-apps-on-devices-deploy-api-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-deploy-api.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 171 → 172)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Deploy in Dashboard (docs.stripe.com/terminal/features/apps-on-devices/deploy-in-Dashboard)

- Raw file: `raw/stripe-terminal-apps-on-devices-deploy-dashboard-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-deploy-dashboard.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (deploy flow, progressive deployments, Alpha/Beta/General best practice added)
- Updated: `wiki/companies/stripe.md` (source_count 170 → 171)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Submit Your App (docs.stripe.com/terminal/features/apps-on-devices/submit)

- Raw file: `raw/stripe-terminal-apps-on-devices-submit-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-submit.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (submit flow + webhook events added to App Review section, source added)
- Updated: `wiki/companies/stripe.md` (source_count 169 → 170)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Prepare for App Review (docs.stripe.com/terminal/features/apps-on-devices/app-review)

- Raw file: `raw/stripe-terminal-apps-on-devices-app-review-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-app-review.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (App Review section added, Sources section expanded)
- Updated: `wiki/companies/stripe.md` (source_count 168 → 169)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices — Build and Test (docs.stripe.com/terminal/features/apps-on-devices/build)

- Raw file: `raw/stripe-terminal-apps-on-devices-build-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices-build.md`
- Updated: `wiki/concepts/stripe-terminal-apps-on-devices.md` (SDK setup, DevKit, transition animations, device notes sections added)
- Updated: `wiki/companies/stripe.md` (source_count 167 → 168)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Apps on Devices (docs.stripe.com/terminal/features/apps-on-devices/overview)

- Raw file: `raw/stripe-terminal-apps-on-devices-2025.md`
- CDN images downloaded: `raw/assets/stripe-terminal-apps-on-devices-pos-on-spos.png`, `stripe-terminal-apps-on-devices-app-on-cfd.png`
- Source page: `wiki/sources/source-stripe-terminal-apps-on-devices.md`
- New concept page: `wiki/concepts/stripe-terminal-apps-on-devices.md`
- Updated: `wiki/concepts/stripe-terminal.md` (Apps on Devices feature added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 166 → 167)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Collect NFC Tapped Data (docs.stripe.com/terminal/features/collect-nfc-data)

- Raw file: `raw/stripe-terminal-collect-nfc-data-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-collect-nfc-data.md`
- No new concept page (private preview, thin content, companion to collect-data)
- Updated: `wiki/concepts/stripe-terminal.md` (NFC collect feature added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 165 → 166)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Collect Swiped Data (docs.stripe.com/terminal/features/collect-data)

- Raw file: `raw/stripe-terminal-collect-data-2025.md`
- No CDN images
- Source page: `wiki/sources/source-stripe-terminal-collect-data.md`
- No new concept page (private preview, thin content)
- Updated: `wiki/concepts/stripe-terminal.md` (collect swiped data feature added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 164 → 165)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Collect On-Screen Inputs (docs.stripe.com/terminal/features/collect-inputs)

- Raw file: `raw/stripe-terminal-collect-inputs-2025.md`
- CDN images downloaded: `raw/assets/stripe-terminal-collect-inputs-form-types.png`, `stripe-terminal-collect-inputs-toggle.png`, `stripe-terminal-collect-inputs-choice-style.png`
- Source page: `wiki/sources/source-stripe-terminal-collect-inputs.md`
- New concept page: `wiki/concepts/stripe-terminal-collect-inputs.md`
- Updated: `wiki/concepts/stripe-terminal.md` (collect inputs feature added, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 163 → 164)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Display Cart Details (docs.stripe.com/terminal/features/display)

- Raw file: `raw/stripe-terminal-display-cart-2025.md`
- CDN images downloaded: `raw/assets/stripe-terminal-display-cart-details.png`, `raw/assets/stripe-terminal-display-no-predip.png`
- Source page: `wiki/sources/source-stripe-terminal-display-cart.md`
- Updated: `wiki/concepts/stripe-terminal.md` (display cart feature expanded with detail, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 162 → 163)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Provide Receipts (docs.stripe.com/terminal/features/receipts)

- Raw file: `raw/stripe-terminal-receipts-2025.md`
- CDN image downloaded: `raw/assets/stripe-terminal-prebuilt-receipt.png`
- Source page: `wiki/sources/source-stripe-terminal-receipts.md`
- Updated: `wiki/concepts/stripe-terminal.md` (receipts feature expanded with detail, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 161 → 162)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Refund Transactions (docs.stripe.com/terminal/features/refunds)

- Raw file: `raw/stripe-terminal-refunds-2025.md`
- Source page: `wiki/sources/source-stripe-terminal-refunds.md`
- New concept page: `wiki/concepts/stripe-terminal-refunds.md`
- Updated: `wiki/concepts/stripe-terminal.md` (cancel/refund feature updated with detail, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 160 → 161)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Extended Authorizations (docs.stripe.com/terminal/features/extended-authorizations)

- Raw file: `raw/stripe-terminal-extended-authorizations-2025.md`
- Source page: `wiki/sources/source-stripe-terminal-extended-authorizations.md`
- New concept page: `wiki/concepts/stripe-terminal-extended-authorizations.md`
- Updated: `wiki/concepts/stripe-terminal.md` (extended auth added to In-Person Fundamentals, source link added)
- Updated: `wiki/concepts/stripe-terminal-incremental-authorizations.md` (cross-link to extended auth added)
- Updated: `wiki/companies/stripe.md` (source_count 159 → 160)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Incremental Authorizations (docs.stripe.com/terminal/features/incremental-authorizations)

- Raw file: `raw/stripe-terminal-incremental-authorizations-2025.md`
- Source page: `wiki/sources/source-stripe-terminal-incremental-authorizations.md`
- New concept page: `wiki/concepts/stripe-terminal-incremental-authorizations.md`
- Updated: `wiki/concepts/stripe-terminal.md` (incremental auth feature added to In-Person Fundamentals, source link added)
- Updated: `wiki/concepts/stripe-terminal-tipping.md` (fallback link updated to wikilink)
- Updated: `wiki/companies/stripe.md` (source_count 158 → 159)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Save Payment Details After Payment (docs.stripe.com/terminal/features/saving-payment-details/save-after-payment)

- Raw file: `raw/stripe-terminal-save-after-payment-2025.md` (686 lines, 5 SDK platforms)
- Source page: `wiki/sources/source-stripe-terminal-save-after-payment.md`
- Updated: `wiki/concepts/stripe-terminal-save-payment-details.md` (Save After Payment section added: setup_future_usage, allow_redisplay at collect, generated_card retrieval, SDK minimums, fallback options)
- Updated: `wiki/concepts/stripe-terminal.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 157 → 158)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Save Directly Without Charging (docs.stripe.com/terminal/features/saving-payment-details/save-directly)

- Raw file: `raw/stripe-terminal-save-directly-2025.md` (969 lines, 5 SDK platforms)
- Source page: `wiki/sources/source-stripe-terminal-save-directly.md`
- Updated: `wiki/concepts/stripe-terminal-save-payment-details.md` (SetupIntent flow detail: CNP caveat, card networks, allow_redisplay, SDK compatibility table, mobile wallet caveats)
- Updated: `wiki/concepts/stripe-terminal.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 156 → 157)
- Index updated

## [2026-05-01] ingest | Stripe Terminal: Collect and Save Payment Details (docs.stripe.com/terminal/features/saving-payment-details)

- Raw file: `raw/stripe-terminal-save-payment-details-2025.md`
- Source page: `wiki/sources/source-stripe-terminal-save-payment-details.md`
- New concept page: `wiki/concepts/stripe-terminal-save-payment-details.md`
- Updated: `wiki/concepts/stripe-terminal.md` (save cards feature updated, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 155 → 156)
- Index updated

## [2026-04-27] ingest | Stripe Terminal: Collect On-Reader Tips (docs.stripe.com/terminal/features/collecting-tips/on-reader)

- Raw file: `raw/stripe-terminal-on-reader-tipping-2025.md` (5 screenshots downloaded to `raw/assets/`)
- Source page: `wiki/sources/source-stripe-terminal-on-reader-tipping.md`
- Updated: `wiki/concepts/stripe-terminal-tipping.md` (on-reader section expanded: Configuration API, tip lifecycle, skip tipping, tip-eligible amounts, full country list)
- Updated: `wiki/concepts/stripe-terminal.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 154 → 155)
- Index updated

## [2026-04-27] ingest | Stripe Terminal: Collect On-Receipt Tips (docs.stripe.com/terminal/features/collecting-tips/on-receipt)

- Raw file: `raw/stripe-terminal-on-receipt-tipping-2025.md`
- Source page: `wiki/sources/source-stripe-terminal-on-receipt-tipping.md`
- Updated: `wiki/concepts/stripe-terminal-tipping.md` (overcapture mechanism, limits, eligible MCCs, fallback options)
- Updated: `wiki/concepts/stripe-terminal.md` (source link added)
- Updated: `wiki/companies/stripe.md` (source_count 153 → 154)
- Index updated

## [2026-04-27] ingest | Stripe Terminal: Collect Tips (docs.stripe.com/terminal/features/collecting-tips)

- Raw file: `raw/stripe-terminal-collect-tips-2025.md`
- Source page: `wiki/sources/source-stripe-terminal-collect-tips.md`
- New concept page: `wiki/concepts/stripe-terminal-tipping.md`
- Updated: `wiki/concepts/stripe-terminal.md` (tipping row clarified, source link added)
- Updated: `wiki/companies/stripe.md` (source_count 152 → 153, Terminal section)
- Index updated

## [2026-04-24] ingest | Stripe Terminal: Collect Card Payments While Offline (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-offline-collect-card-payments-2025.md` (3434 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-offline-collect-card-payments.md` (source #148)
- Updated: `wiki/concepts/stripe-terminal.md` (offline payments bullet expanded with SDK minimums, 30-day prereq, 10K USD max, null stripeId, offlineBehavior options, cache-clearing risk; source link)
- Updated: `wiki/companies/stripe.md` (source_count 147 → 148)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Regional Considerations — 29 Countries (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-regional-2025.md` (2615 lines)
- Assets: 3 regional payment UI screenshots downloaded
- Created: `wiki/sources/source-stripe-terminal-regional.md` (source #152)
- Updated: `wiki/concepts/stripe-terminal.md` (added Regional Integration Rules section: same-country rule, CA Interac mandatory in-person refund + capture rules, AU eftpos SDK minimums, DE/JP reader restrictions, EEA SCA two-charge pattern; source link)
- Updated: `wiki/companies/stripe.md` (source_count 151 → 152)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Save a Card with MOTO — All SDKs (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-moto-save-card-2025.md` (517 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-moto-save-card.md` (source #151)
- Updated: `wiki/concepts/stripe-terminal.md` (MOTO section expanded with save-card flow: SetupIntent, allow_redisplay, written consent requirement; source link)
- Updated: `wiki/companies/stripe.md` (source_count 150 → 151)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Process MOTO Payments — All SDKs (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-moto-payments-2025.md` (347 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-moto-payments.md` (source #150)
- Updated: `wiki/concepts/stripe-terminal.md` (MOTO section expanded with payment_method_types=['card'], SDK-specific flags, CVC mandatory, cart display reset; source link added)
- Updated: `wiki/companies/stripe.md` (source_count 149 → 150)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: MOTO Payments (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-moto-2025.md` (37 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-moto.md` (source #149)
- Updated: `wiki/concepts/stripe-terminal.md` (added MOTO section: S700/S710+WisePOS E only, CNP pricing, no liability shift, not in Malaysia, compliance requirements; source link)
- Updated: `wiki/companies/stripe.md` (source_count 148 → 149)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Accept Offline Payments (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-offline-payments-2025.md` (85 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-offline-payments.md` (source #147)
- Updated: `wiki/concepts/stripe-terminal.md` (expanded "Offline payments" Key Feature bullet with unsupported methods, EEA requirement, no server-driven, auto-forward on reconnect; source link)
- Updated: `wiki/companies/stripe.md` (source_count 146 → 147)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Additional Payment Methods — QR Code (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-additional-payment-methods-2025.md` (921 lines)
- Assets: 4 new images downloaded; 1 reused
- Created: `wiki/sources/source-stripe-terminal-additional-payment-methods.md` (source #146)
- Updated: `wiki/concepts/stripe-terminal.md` (added QR payment notes after PayNow row: no simulated reader, no offline, wechat_pay/paynow = automatic only, Affirm return_url, WeChat Pay not in Japan; source link)
- Updated: `wiki/companies/stripe.md` (source_count 145 → 146)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Collect Card Payments — All Platforms (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-collect-card-payment-2025.md` (2304 lines)
- Assets: 3 images downloaded to `raw/assets/`
- Created: `wiki/sources/source-stripe-terminal-collect-card-payment.md` (source #145)
- Updated: `wiki/concepts/stripe-terminal.md` (expanded Key Integration Rules: 2-day capture window, 30s collect-to-authorize, reuse PI on decline, JS client-side confirm, reader offline 2min; source link)
- Updated: `wiki/companies/stripe.md` (source_count 144 → 145)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Network Requirements (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-network-requirements-2025.md` (135 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-network-requirements.md` (source #144)
- Updated: `wiki/concepts/stripe-terminal.md` (added Network Requirements section: IPv4 only, no WiFi 6, no WiFi+Ethernet, DHCP workday retention, DNS test, Verifone P400 WiFi restriction; source link)
- Updated: `wiki/companies/stripe.md` (source_count 143 → 144)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Connect to a Reader — All Platforms (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-connect-reader-2025.md` (3792 lines)
- Asset: `raw/assets/stripe-terminal-ttpoi-account-linking-steps.png`
- Created: `wiki/sources/source-stripe-terminal-connect-reader.md` (source #143)
- Updated: `wiki/concepts/stripe-terminal.md` (operational rules expanded: battery >50% for updates, simulated codes, mobile reader locationId, standby mode, reboot API, USB=Android only, auto-reconnect startup; added WisePad 3 BT pairing section; source link)
- Updated: `wiki/companies/stripe.md` (source_count 142 → 143)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Use Terminal with Connect (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-connect-2025.md` (570 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-connect.md` (source #142)
- Updated: `wiki/concepts/stripe-terminal.md` (added Terminal + Connect section: 3 charge type comparison table, on_behalf_of, source_transaction, platform-owned readers preview; updated Relationship section reference; source link)
- Updated: `wiki/companies/stripe.md` (source_count 141 → 142)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Your Integration — All SDKs (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-integration-2025.md` (1157 lines)
- Assets: 2 new Android settings screenshots; 1 reused
- Created: `wiki/sources/source-stripe-terminal-setup-integration.md` (source #141)
- Updated: `wiki/concepts/stripe-terminal.md` (SDK table expanded with versions + notes; added server-driven limitations note; location required note; source link)
- Updated: `wiki/companies/stripe.md` (source_count 140 → 141)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Test Stripe Terminal (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-testing-2025.md` (213 lines, no images)
- Created: `wiki/sources/source-stripe-terminal-testing.md` (source #140)
- Updated: `wiki/concepts/stripe-terminal.md` (added Testing section: mobile wallets can't be tested, 30-min config persistence, physical test card amount codes table, regional test cards; source link)
- Updated: `wiki/companies/stripe.md` (source_count 139 → 140)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Example Applications (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-example-applications-2025.md`
- Assets: 9 example app screenshots downloaded to `raw/assets/`
- Created: `wiki/sources/source-stripe-terminal-example-applications.md` (source #139)
- Updated: `wiki/concepts/stripe-terminal.md` (added Example Apps and Repos section with GitHub repos; source link)
- Updated: `wiki/companies/stripe.md` (source_count 138 → 139)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Accept In-Person Payments — JS SDK + Node.js (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-accept-inperson-js-nodejs-2025.md` (user-generated; complete code sample)
- Created: `wiki/sources/source-stripe-terminal-accept-inperson-js-nodejs.md` (source #138)
- Updated: `wiki/concepts/stripe-terminal.md` (added Key Integration Rules section: card_present PaymentIntent, ConnectionToken rules, JS SDK must not be bundled, setSimulatorConfiguration testing; source link)
- Updated: `wiki/companies/stripe.md` (source_count 137 → 138)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Design a Custom POS Integration (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-design-custom-pos-2025.md` (2004 lines)
- Assets: 6 new architecture diagrams downloaded to `raw/assets/`; 4 reused
- Created: `wiki/sources/source-stripe-terminal-design-custom-pos.md` (source #137)
- Updated: `wiki/concepts/stripe-terminal.md` (added Integration Architecture by Reader Type table, Locations requirement section, Development Workflow section; source link)
- Updated: `wiki/companies/stripe.md` (source_count 136 → 137)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Verifone Accessories (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-verifone-accessories-2025.md`
- Assets: all 4 images reused from prior sources (no new downloads)
- Created: `wiki/sources/source-stripe-terminal-verifone-accessories.md` (source #136)
- Updated: `wiki/concepts/stripe-terminal.md`:
  - P630 row: clarified "D0 Orange Dongle (2M, included in box)"
  - M425 row: clarified "D0 Orange Dongle (1M, included in box)"
  - V660p row: clarified "Full Feature Base (optional, request separately)"
  - Added source link
- Updated: `wiki/companies/stripe.md` (source_count 135 → 136)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Verifone M425 (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-m425-2025.md`
- Assets: 2 new images (m425-power, m425-accessories); rest reused
- Created: `wiki/sources/source-stripe-terminal-setup-m425.md` (source #135)
- Updated: `wiki/concepts/stripe-terminal.md` (M425 row updated with US/CA only confirmation, back-left power button, USB-C via dongle, Orange Dongle for Ethernet; source link)
- Noted: Stripe source doc copy-paste error — M425 UI section says "P630 reader"; preserved verbatim, noted in source page
- Updated: `wiki/companies/stripe.md` (source_count 134 → 135)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Verifone P630 (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-p630-2025.md`
- Assets: 2 new images (p630-power, p630-orange-dongle); rest reused
- Created: `wiki/sources/source-stripe-terminal-setup-p630.md` (source #134)
- Updated: `wiki/concepts/stripe-terminal.md` (P630 row updated with WiFi-first priority, Orange Dongle, wall-mount, power detail; source link)
- Flagged: P630 source mentions "cellular data" but spec table shows cellular = "–"; marked uncertain in source page
- Updated: `wiki/companies/stripe.md` (source_count 133 → 134)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Verifone UX700 (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-ux700-2025.md`
- Assets: 2 new images (ux700-power, ux700-ethernet); 11 reused from prior sources
- Created: `wiki/sources/source-stripe-terminal-setup-ux700.md` (source #133)
- Updated: `wiki/concepts/stripe-terminal.md` (UX700 row clarified "no SG", "4-pin into 6-pin", "built-in Ethernet no accessory"; source link)
- Updated: `wiki/companies/stripe.md` (source_count 132 → 133)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Verifone V660p (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-v660p-2025.md`
- Assets: 2 new images (v660p-power, v660p-accessories); 11 reused from prior sources
- Created: `wiki/sources/source-stripe-terminal-setup-v660p.md` (source #132)
- Updated: `wiki/concepts/stripe-terminal.md` (V660p row corrected to 10h active battery and added 11W, 8h initial charge, Full Feature Base; source link)
- Contradiction fixed: V660p battery was listed as 12h in overview source — corrected to ~10h in both concept page and source-stripe-terminal-setup-verifone.md
- Updated: `wiki/companies/stripe.md` (source_count 131 → 132)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Verifone Readers (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-verifone-2025.md`
- Created: `wiki/sources/source-stripe-terminal-setup-verifone.md` (source #131)
- Updated: `wiki/concepts/stripe-terminal.md` (expanded single Verifone row into 4 model-specific rows with preview status, specs, connectivity; added shared-spec note; source link)
- Updated: `wiki/companies/stripe.md` (source_count 130 → 131)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Tap to Pay — iPhone + Android (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-tap-to-pay-2025.md`
- Assets: 3 PNG images + 4 MP4 videos downloaded to `raw/assets/`
- Created: `wiki/sources/source-stripe-terminal-tap-to-pay.md` (source #130)
- Updated: `wiki/concepts/stripe-terminal.md` (expanded Tap to Pay iPhone/Android rows; added Tap to Pay: iPhone vs Android subsection with country splits, entitlement req, Android device req, PIN, CVM gotchas; source link added)
- Updated: `wiki/companies/stripe.md` (source_count 129 → 130)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up BBPOS WisePad 3 (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-wisepad3-2025.md`
- Asset: `raw/assets/stripe-terminal-wisepad3-floating.png`
- Created: `wiki/sources/source-stripe-terminal-setup-wisepad3.md` (source #129)
- Updated: `wiki/concepts/stripe-terminal.md` (WisePad 3 row expanded with 25 countries, PIN pad, auto-off 5min, tx capacity, language; source link added)
- Updated: `wiki/companies/stripe.md` (source_count 128 → 129)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up Stripe Reader M2 (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-reader-m2-2025.md`
- Asset: `raw/assets/stripe-terminal-m2-reader.png`
- Created: `wiki/sources/source-stripe-terminal-setup-reader-m2.md` (source #128)
- Updated: `wiki/concepts/stripe-terminal.md` (M2 reader row expanded with US+PR, auto-off 10h, reset 14s, dock+mount accessories; source link added)
- Updated: `wiki/companies/stripe.md` (source_count 127 → 128)
- Updated: `wiki/index.md`

## [2026-04-24] ingest | Stripe Terminal: Set Up BBPOS WisePOS E (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-wisepos-e-2025.md`
- Assets: 14 new images downloaded to `raw/assets/` (2 reused from prior sources)
- Created: `wiki/sources/source-stripe-terminal-setup-wisepos-e.md` (source #127)
- Updated: `wiki/concepts/stripe-terminal.md`:
  - Fixed error: WisePOS E cellular was incorrectly listed as "4G/LTE" — corrected to "–" in reader table and features matrix
  - Fixed same error in `source-stripe-terminal-select-reader.md` features table
  - Added WisePOS E country count (24, no JP), battery (~8h), dark theme default
  - Added source link
- Updated: `wiki/companies/stripe.md` (source_count 126 → 127)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Terminal: S700/S710 Accessories (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-s700-s710-accessories-2025.md`
- Assets: 20 accessory images downloaded to `raw/assets/`
- Created: `wiki/sources/source-stripe-terminal-s700-s710-accessories.md` (source #126)
- Updated: `wiki/concepts/stripe-terminal.md` (added S700/S710 Accessories section with Case/Hub/Dock/adapter table + source link)
- Updated: `wiki/companies/stripe.md` (source_count 125 → 126)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Terminal: Set Up Stripe Reader S700/S710 (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-setup-reader-s700-s710-2025.md`
- Assets: 16 setup/UI images downloaded to `raw/assets/`
- Created: `wiki/sources/source-stripe-terminal-setup-reader-s700-s710.md` (source #125)
- Updated: `wiki/concepts/stripe-terminal.md` (S700 vs S710 country notes + SDK minimums in reader table; added Smart Reader Network Architecture subsection)
- Updated: `wiki/companies/stripe.md` (source_count 124 → 125)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Terminal: Select Your Reader (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-select-reader-2025.md`
- Assets: 6 reader thumbnail images downloaded to `raw/assets/` (S700/S710, WisePOS E, M2, WisePad 3, Tap to Pay, Verifone)
- Created: `wiki/sources/source-stripe-terminal-select-reader.md` (source #124)
- Updated: `wiki/concepts/stripe-terminal.md` (expanded Reader Hardware with device categories, SDK/payment/feature matrices, specs, operational rules + source link)
- Updated: `wiki/companies/stripe.md` (source_count 123 → 124)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Terminal: Global Availability (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-global-availability-2025.md`
- Created: `wiki/sources/source-stripe-terminal-global-availability.md` (source #123)
- Updated: `wiki/concepts/stripe-terminal.md` (added Global Availability, Reader Hardware, Payment Method Availability sections + source link)
- Updated: `wiki/companies/stripe.md` (source_count 122 → 123)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Terminal: How It Works (docs.stripe.com/terminal)

- Raw file: `raw/stripe-terminal-how-it-works-2025.md`
- Asset: `raw/assets/stripe-terminal-ecosystem-diagram.png` (downloaded from Stripe CDN)
- Created: `wiki/sources/source-stripe-terminal-how-it-works.md` (source #122)
- Updated: `wiki/concepts/stripe-terminal.md` (added Architecture, Reader Requirements, Connection Types, Encryption Tiers, Fleet Management sections + source link)
- Updated: `wiki/companies/stripe.md` (source_count 121 → 122)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Terminal Overview (stripe.com/docs/terminal)

- Raw file: `raw/stripe-terminal-overview-2025.md`
- Asset: `raw/assets/stripe-terminal-hero.png` (1425×837, downloaded from Stripe CDN)
- Created: `wiki/sources/source-stripe-terminal-overview.md` (source #121)
- Created: `wiki/concepts/stripe-terminal.md` (new topic — first Terminal source)
- Updated: `wiki/companies/stripe.md` (source_count 120 → 121, added source link)
- Updated: `wiki/index.md`

## [2026-04-23] ingest | Stripe Recurring Payments Overview (docs.stripe.com)

- Raw file: `raw/stripe-recurring-payments-overview-2025.md` (~1500+ lines)
- Assets: none
- Created: `wiki/sources/source-stripe-recurring-payments-overview.md` (source #120)
- Updated: `wiki/concepts/recurring-payments.md` (added ## Sources section with new source)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 119 → 120, added source link)
- Updated: `wiki/index.md`
- Key: flexible billing_mode type; Accounts v2 uses customer_account instead of customer; expand latest_invoice.confirmation_secret (not payment_intent); installments prohibited in some markets via subscription schedules

## [2026-04-23] ingest | Use Payment Links with Managed Payments (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-payment-links-2025.md` (~221 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-managed-payments-payment-links.md` (source #119)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-payment-links.md` (added MoR cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 118 → 119, added source link)
- Updated: `wiki/index.md`
- Key: immutable MoR state (can't change after creation); iOS Stripe app can't create these; variable pricing via custom_unit_amount; submit_type=donate/book not supported; custom_text not supported

## [2026-04-23] ingest | iOS Digital Products with Managed Payments as MoR (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-mobile-2025.md` (~581 lines)
- Assets: 2 images downloaded (`stripe-managed-payments-mobile-one-time.png` 848KB, `stripe-managed-payments-mobile-recurring.png` 742KB)
- Created: `wiki/sources/source-stripe-managed-payments-mobile.md` (source #118)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 117 → 118, added source link)
- Updated: `wiki/index.md`
- Key: requires BOTH managed_payments.enabled AND origin_context=mobile_app; MoR alternative to source-stripe-inapp-digital-goods-checkout; Managed Payments handles tax/fraud/disputes

## [2026-04-23] ingest | Update a Checkout Integration to Use Managed Payments (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-update-checkout-2025.md` (~280 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-managed-payments-update-checkout.md` (source #117)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 116 → 117, added source link)
- Updated: `wiki/index.md`
- Key: existing subscriptions NOT eligible for Managed Payments (new only); 20+ unsupported params must be removed; inline tax_code via price_data.product_data.tax_code

## [2026-04-23] ingest | Build a Checkout Integration with Managed Payments (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-setup-2025.md` (~531 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-managed-payments-setup.md` (source #116)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-checkout.md` (added Managed Payments + Checkout cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 115 → 116, added source link)
- Updated: `wiki/index.md`
- Key: managed_payments.enabled param; API version 2025-03-31.basil required; all products in cart must be eligible; subscription PM only authorized for Managed Payments; Link test passcode 000000

## [2026-04-23] ingest | Managed Payments Changelog (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-changelog-2026.md` (~138 lines)
- Assets: 1 image downloaded (`stripe-managed-payments-sales-tax-refund.png` 232KB)
- Created: `wiki/sources/source-stripe-managed-payments-changelog.md` (source #115)
- Updated: `wiki/concepts/stripe-managed-payments.md` (fixed ~38 → 39 countries; added changelog source link)
- Updated: `wiki/companies/stripe.md` (source_count 114 → 115, added source link)
- Updated: `wiki/index.md`
- Contradiction fixed: concept page said ~38 countries; changelog confirms 39 as of 2026-04-22 (Australia added)
- Key milestones: one-time payments Sep 2025; Link account no longer required Sep 2025; Radar support Aug 2025; subscription schedules + free trials without PM Feb 2026

## [2026-04-23] ingest | How Managed Payments Works (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-how-it-works-2025.md` (~133 lines)
- Assets: 1 image downloaded (`stripe-managed-payments-checkout.png` 767KB)
- Created: `wiki/sources/source-stripe-managed-payments-how-it-works.md` (source #114)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added Link MoR, 48h rule, refund tax, renewal schedule, payment methods)
- Updated: `wiki/companies/stripe.md` (source_count 113 → 114, added source link)
- Updated: `wiki/index.md`
- Key: customers see "Sold through Link" not seller; 48h non-response → Stripe may refund; Klarna one-time only; data deletion wipes all linked Stripe objects

## [2026-04-23] ingest | Tax Compliance with Managed Payments (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-tax-compliance-2025.md` (157 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-managed-payments-tax-compliance.md` (source #113)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added Japan/Singapore exceptions, Stripe Tax compatibility rule)
- Updated: `wiki/companies/stripe.md` (source_count 112 → 113, added source link)
- Updated: `wiki/index.md`
- Key: Japan = ALL domestic seller-responsible; Singapore = B2B domestic only seller-responsible; Stripe Tax = ONLY compatible solution, free on Managed Payments transactions; Serbia cross-border only for non-VAT-registered sellers

## [2026-04-23] ingest | Managed Payments Eligibility (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-eligibility-2025.md` (212 lines, complete)
- Assets: none
- Created: `wiki/sources/source-stripe-managed-payments-eligibility.md` (source #112)
- Updated: `wiki/concepts/stripe-managed-payments.md` (added supported countries, 60+ tax codes, buyer restrictions, fully-automated rule, ongoing requirements)
- Updated: `wiki/companies/stripe.md` (source_count 111 → 112, added source link)
- Updated: `wiki/index.md`
- Key: fully-automated-only rule (live coaching disqualifies); 9 restricted buyer countries incl. China, Russia; Stripe can issue refunds within 60 days; business/personal use on tax codes only relevant for US sales

## [2026-04-23] ingest | Managed Payments — Overview (docs.stripe.com)

- Raw file: `raw/stripe-managed-payments-overview-2025.md` (written directly from pasted content)
- Assets: none
- Created: `wiki/sources/source-stripe-managed-payments-overview.md` (source #111)
- Created: `wiki/concepts/stripe-managed-payments.md` — NEW concept page (first Managed Payments source)
- Updated: `wiki/companies/stripe.md` (source_count 110 → 111, added source link)
- Updated: `wiki/index.md` (new source + new concept entries)
- Key distinction: Managed Payments = Stripe as MoR (not your business); handles tax in 80+ countries; no Connect/Elements support; Stripe Tax = your business is MoR

## [2026-04-23] ingest | Migrate Basic Card Integration to Handle Authentication — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-upgrade-to-handle-actions-2025.md` (~563 lines)
- Assets: 1 image downloaded (`stripe-inapp-failed-payment-dashboard.png` 149KB, replaced 3 URLs)
- Created: `wiki/sources/source-stripe-inapp-upgrade-to-handle-actions.md` (source #110)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 109 → 110, added source link)
- Updated: `wiki/index.md`
- Key: remove error_on_requires_action; add confirmation_method=manual + use_stripe_sdk; server returns requiresAction+clientSecret; client calls handleNextActionForPayment/handleCardAction; server re-confirms within 1 hour

## [2026-04-23] ingest | Save a Card Without Bank Authentication — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-save-card-without-auth-2025.md` (~929 lines)
- Assets: 2 video assets reused (already downloaded in previous ingest)
- Created: `wiki/sources/source-stripe-inapp-save-card-without-auth.md` (source #109)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` (added cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 108 → 109, added source link)
- Updated: `wiki/index.md`
- Key: non-compliant in India; setup_future_usage=on_session for save+charge; CVC re-collection patterns differ per platform; Radar rules needed to enforce CVC failures

## [2026-04-23] ingest | Card Payments Without Bank Authentication — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-without-card-auth-2025.md` (~930 lines)
- Assets: 2 video assets downloaded (`stripe-inapp-ios-card-field.mp4` 67KB, `stripe-inapp-android-card-input.mp4` 47KB); 2 iOS + 1 Android URLs replaced
- Created: `wiki/sources/source-stripe-inapp-without-card-auth.md` (source #108)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 107 → 108, added source link)
- Updated: `wiki/index.md`
- Legacy integration: error_on_requires_action=true; US/Canada only; STPPaymentCardTextField (iOS)/CardInputWidget (Android)/CardField (RN); synchronous decline — no webhooks needed

## [2026-04-23] ingest | Migrate to Confirmation Tokens — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-migrate-confirmation-tokens-2025.md` (~280 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-inapp-migrate-confirmation-tokens.md` (source #107)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 106 → 107, added source link)
- Updated: `wiki/index.md`
- Key: ConfirmationToken auto-handles shipping/mandate_data/return_url; uniquely enables server-side CVC recollection; client confirmation = exclude PM params; server confirmation = confirm:true + confirmation_token; RN renames confirmHandler → confirmationTokenConfirmHandler

## [2026-04-22] ingest | Payment Method Settings Sheet (CustomerSheet) — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-customer-sheet-2025.md` (~1213 lines)
- Assets: 1 image downloaded (`stripe-inapp-customer-sheet-landing.png`, 72KB, replaced 3 URLs)
- Created: `wiki/sources/source-stripe-inapp-customer-sheet.md` (source #106)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` (added cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 105 → 106, added source link)
- Updated: `wiki/index.md`
- Key: CustomerSheet = settings page only (not checkout); requires 2 server endpoints (CustomerSession + SetupIntent); iOS supports SEPA Debit, Android/RN do not; Android needs @OptIn(ExperimentalCustomerSheetApi::class)

## [2026-04-22] ingest | iOS Subscription Management with Customer Portal (docs.stripe.com)

- Raw file: `raw/stripe-inapp-digital-goods-customer-portal-2025.md` (~348 lines)
- Assets: 1 image downloaded (`stripe-inapp-digital-goods-subscriptions-hero.png`, 710KB)
- Created: `wiki/sources/source-stripe-inapp-digital-goods-customer-portal.md` (source #105)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 104 → 105, added source link)
- Updated: `wiki/index.md`
- Key: billingPortal.sessions.create (not Checkout); customer.subscription.* webhooks (not checkout.session.completed); Connect = configure for platform not connected account

## [2026-04-22] ingest | Accept iOS Digital Goods Payments with Custom Checkout (Elements) (docs.stripe.com)

- Raw file: `raw/stripe-inapp-digital-goods-custom-checkout-2025.md` (~402 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-inapp-digital-goods-custom-checkout.md` (source #104)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added mobile subscription cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 103 → 104, added source link)
- Updated: `wiki/index.md`
- Key: payment_behavior=default_incomplete + expand latest_invoice.payment_intent for subscription creation; invoice.payment_succeeded (not checkout.session.completed) for webhooks; must store subscription.id for lifecycle management

## [2026-04-22] ingest | Accept iOS Digital Goods Payments with Payment Links (docs.stripe.com)

- Raw file: `raw/stripe-inapp-digital-goods-payment-links-2025.md` (~166 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-inapp-digital-goods-payment-links.md` (source #103)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-payment-links.md` (added mobile cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 102 → 103, added source link)
- Updated: `wiki/index.md`
- Key: no server needed (vs Checkout); Apple Pay only US+EEA for digital goods; client_reference_id URL param for reconciliation; success URL set in Dashboard not API

## [2026-04-22] ingest | Accept iOS Digital Goods Payments with Stripe Checkout (docs.stripe.com)

- Raw file: `raw/stripe-inapp-digital-goods-checkout-2025.md` (~566 lines)
- Assets: 2 images downloaded (`stripe-inapp-digital-goods-one-time-payment.png`, `stripe-inapp-digital-goods-recurring-payment.png`)
- Created: `wiki/sources/source-stripe-inapp-digital-goods-checkout.md` (source #102)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-checkout.md` (added cross-link — Checkout used as redirect target)
- Updated: `wiki/companies/stripe.md` (source_count 101 → 102, added source link)
- Updated: `wiki/index.md`
- Key params: origin_context=mobile_app on Checkout Session; Universal Links for redirect back; SKPaymentQueue.canMakePayments() gate; Checkout opens in Safari (not web view)

## [2026-04-22] ingest | Accept In-App Purchases on iOS and Android (docs.stripe.com)

- Raw file: `raw/stripe-inapp-ios-android-purchases-2025.md` (26 lines)
- Assets: none
- Created: `wiki/sources/source-stripe-inapp-ios-android-purchases.md` (source #101)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 100 → 101, added source link)
- Updated: `wiki/index.md`
- Key policy: iOS digital goods/subscriptions must redirect to Stripe Checkout (iOS App Store rules); Android can go fully in-app; already noted in concept page Key Facts

## [2026-04-22] ingest | Display BNPL Messaging — Mobile Integration Guide (docs.stripe.com)

- Raw file: `raw/stripe-inapp-display-bnpl-messaging-2025.md` (~599 lines)
- Assets: none (no CDN images)
- Created: `wiki/sources/source-stripe-inapp-display-bnpl-messaging.md` (source #100)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-payment-method-messaging-element.md` (added mobile integration source cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 99 → 100, added source link)
- Updated: `wiki/index.md`
- Beta feature on all platforms; Android uses separate `payment-method-messaging` dependency (not main stripe-android); iOS UIKit returns .success/.noContent/.failed enum; SwiftUI supports phase builder and MVVM viewData path

## [2026-04-22] ingest | Payment Method Messaging Element — Mobile Overview (docs.stripe.com)

- Raw file: `raw/stripe-inapp-payment-method-messaging-element-2025.md` (28 lines)
- Assets: 1 image downloaded (`stripe-inapp-payment-method-messaging-element.png`, used twice)
- Created: `wiki/sources/source-stripe-inapp-payment-method-messaging-element.md` (source #99)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-payment-method-messaging-element.md` (added mobile source cross-link)
- Updated: `wiki/companies/stripe.md` (source_count 98 → 99, added source link)
- Updated: `wiki/index.md`
- Thin overview page (iOS + Android only, no React Native); implementation guide (`display-bnpl-messaging`) not yet ingested

## [2026-04-22] ingest | Collect Physical Addresses and Phone Numbers — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-collect-addresses-2025.md` (~768 lines)
- Assets: 2 CDN images reused (ios-overview + android-overview, already in raw/assets/)
- Created: `wiki/sources/source-stripe-inapp-collect-addresses.md` (source #98)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/concepts/stripe-address-element.md` (added mobile source link — web concept page, cross-linked to mobile variant)
- Updated: `wiki/companies/stripe.md` (source_count 97 → 98, added source link)
- Updated: `wiki/index.md`
- Key notes: Android AddressLauncher MUST be instantiated in onCreate; Android/RN autocomplete requires Google Places SDK + API key; RN must manually set visible=false in onSubmit and onError

## [2026-04-22] ingest | Address Element — Mobile Overview (docs.stripe.com)

- Raw file: `raw/stripe-inapp-address-element-2025.md` (66 lines)
- Assets: 2 images downloaded (`stripe-inapp-address-element-ios-overview.png`, `stripe-inapp-address-element-android-overview.png`)
- Created: `wiki/sources/source-stripe-inapp-address-element.md` (source #97)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 96 → 97, added source link)
- Updated: `wiki/index.md`
- Thin overview page; implementation detail is in the "Collect addresses" guide (not yet ingested)

## [2026-04-22] ingest | Filter Card Brands — EmbeddedPaymentElement (docs.stripe.com)

- Raw file: `raw/stripe-inapp-embedded-filter-card-brands-2025.md` (196 lines)
- Assets: 1 image reused (`stripe-inapp-custom-payment-methods-test-ui.png`, already in raw/assets/)
- Created: `wiki/sources/source-stripe-inapp-embedded-filter-card-brands.md` (source #96)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 95 → 96, added source link)
- Updated: `wiki/index.md`
- No contradictions; iOS enum namespace differs from PaymentSheet variant (`EmbeddedPaymentElement.Configuration.CardBrandAcceptance.BrandCategory` vs `PaymentSheet.CardBrandAcceptance.BrandCategory`); Android/RN use same enum types

## [2026-04-22] ingest | Add Custom Payment Methods to the EmbeddedPaymentElement (docs.stripe.com)

- Raw file: `raw/stripe-inapp-embedded-custom-payment-methods-2025.md` (573 lines)
- Assets: 1 image downloaded (`stripe-inapp-custom-payment-methods-test-ui.png`, 451K)
- Created: `wiki/sources/source-stripe-inapp-embedded-custom-payment-methods.md` (source #95)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added 2 source links — this one + previously missed `source-stripe-inapp-custom-payment-methods`)
- Updated: `wiki/companies/stripe.md` (source_count 94 → 95, added source link)
- Updated: `wiki/index.md`
- No contradictions; EmbeddedPaymentElement CPM handlers use `EmbeddedPaymentElementResult` (not `PaymentSheetResult`) — distinct from the PaymentSheet CPM source

## [2026-04-22] ingest | Customize Appearance — Embedded Mobile Payment Element (docs.stripe.com)

- Raw file: `raw/stripe-inapp-embedded-appearance-api-2025.md` (670 lines)
- Assets: 16 images downloaded (iOS/Android/RN embedded appearance examples, 4 row styles each)
- Created: `wiki/sources/source-stripe-inapp-embedded-appearance-api.md` (source #94)
- Updated: `wiki/companies/stripe.md` (source_count 93 → 94, added source link)
- Updated: `wiki/index.md`
- No contradictions; selectedBorderWidth and row style customization were new to the embedded element

## [2026-04-22] ingest | Accept In-App Payments with the Embedded Payment Element (docs.stripe.com)

- Raw file: `raw/stripe-inapp-accept-payment-embedded-2025.md` (9657 lines)
- Assets: `raw/assets/stripe-inapp-ios-embedded.png` (714K), `raw/assets/stripe-inapp-android-embedded.png` (281K), `raw/assets/stripe-inapp-embedded-pay-immediate.png` (230K) + xcode reused
- Created: `wiki/sources/source-stripe-inapp-accept-payment-embedded.md` (source #93)
- Updated: `wiki/companies/stripe.md` (source_count 92 → 93, added source link)
- Updated: `wiki/index.md`
- No contradictions; EmbeddedPaymentElement-specific patterns (height delegate, formSheetAction, mandateText, clearPaymentOption) were genuinely new

## [2026-04-22] ingest | Payment Element — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-payment-element-2025.md` (92 lines)
- Assets: 7 new (payment-element-example, pe-layout, pe-appearance, pe-payment-methods, pe-wallets, pe-saved-payment-methods, pe-address-collection) + 1 reused (appstore_qr)
- Created: `wiki/sources/source-stripe-inapp-payment-element.md` (source #92)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added layout options + inline wallets detail to Payment Element description)
- Updated: `wiki/companies/stripe.md` (source_count 91 → 92, added source link)
- Updated: `wiki/index.md`
- No contradictions; 3 layout options (radio/checkmark/floating) were new detail

## [2026-04-22] ingest | Filter Card Brands — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-filter-card-brands-2025.md` (180 lines)
- Assets: `raw/assets/stripe-inapp-filter-card-brands-ios.png` (451K), `raw/assets/stripe-inapp-filter-card-brands-android.png` (421K)
- Created: `wiki/sources/source-stripe-inapp-filter-card-brands.md` (source #91)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added card brand filtering source link)
- Updated: `wiki/companies/stripe.md` (source_count 90 → 91, added source link)
- Updated: `wiki/index.md`
- No contradictions; discover=Global Network scope (JCB/UnionPay/Elo) was a new detail

## [2026-04-22] ingest | Set Up Future Payments — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-set-up-future-payments-2025.md` (2521 lines)
- Assets: 8 CDN images — all reused from prior ingestions
- Created: `wiki/sources/source-stripe-inapp-set-up-future-payments.md` (source #90)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` (added SetupIntent mobile PM list; source link)
- Updated: `wiki/companies/stripe.md` (source_count 89 → 90, added source link)
- Updated: `wiki/index.md`
- No contradictions; mobile SetupIntent PM list (card/Bancontact/iDEAL/Link/SEPA/Sofort/US bank) was new

## [2026-04-22] comparison | Stripe Link vs PayPal Fastlane: Checkout Acceleration

- Created: `wiki/comparisons/stripe-vs-paypal-checkout-acceleration.md`
- Covers: UX architecture (enhancement vs orchestrator), token lifecycle, subscription two-step flow with verified sandbox API logs, customization constraints, integration fit by scenario
- Findings from sandbox verification (PayPal sandbox, Orders API):
  - Step 1: `single_use_token` + `store_in_vault: ON_SUCCESS` → `vault_id: 0jt88057hw1618155`, `status: VAULTED`, $1.00 captured
  - Step 2: `vault_id` + `stored_credential` (no browser, no Fastlane SDK) → $9.99 captured
  - Correction: `payment_type: "RECURRING"` is required in Orders API `stored_credential`; `usage_pattern` belongs to the Payment Method Tokens v3 API, not Orders API
- Updated: `wiki/concepts/paypal-vault.md` — noted `stored_credential` schema correction
- Updated: `wiki/index.md` (added Comparisons section with first entry)

## [2026-04-22] ingest | Save Payment Details During an In-App Payment (docs.stripe.com)

- Raw file: `raw/stripe-inapp-save-during-payment-2025.md` (2918 lines)
- Assets: 5 reused + 1 new (react-native-multi-step, same hash as android-multi-step)
- Created: `wiki/sources/source-stripe-inapp-save-during-payment.md` (source #89)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` (added mobile limitation: setup_future_usage card+US bank only; source link)
- Updated: `wiki/companies/stripe.md` (source_count 88 → 89, added source link)
- Updated: `wiki/index.md`
- No contradictions; mobile setup_future_usage limitation and allowsDelayedPaymentMethods were genuinely new

## [2026-04-22] ingest | Finalize Payments on the Server — Mobile (docs.stripe.com)

- Raw file: `raw/stripe-inapp-finalize-payments-server-2025.md` (6106 lines)
- 7 CDN images — all reused from prior ingestions (ios-overview, ios-multi-step, ios-mpe-payment-method-layouts, android-overview, android-multi-step, android-mpe-payment-method-layouts, xcode)
- Created: `wiki/sources/source-stripe-inapp-finalize-payments-server.md` (source #88)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 87 → 88, added source link)
- Updated: `wiki/index.md`
- No contradictions; ConfirmationToken pattern, FlowController update() retry requirement, Apple Pay setup, mobile_payment_element CustomerSession were new

## [2026-04-22] ingest | Customize Appearance — Mobile Appearance API (docs.stripe.com)

- Raw file: `raw/stripe-inapp-appearance-api-2025.md` (242 lines)
- Assets: 7 images (iOS 3, Android 3, RN 1) downloaded; 2 iOS images reused for React Native section
- Created: `wiki/sources/source-stripe-inapp-appearance-api.md` (source #87)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added Appearance API source link)
- Updated: `wiki/companies/stripe.md` (source_count 86 → 87, added source link)
- Updated: `wiki/index.md`
- No contradictions

## [2026-04-22] ingest | Add Custom Payment Methods to Mobile Payment Element (docs.stripe.com)

- Raw file: `raw/stripe-inapp-custom-payment-methods-2025.md` (638 lines, no CDN images)
- Created: `wiki/sources/source-stripe-inapp-custom-payment-methods.md` (source #86)
- Updated: `wiki/concepts/stripe-custom-payment-methods.md` (added mobile integration section; fixed MD022/MD032 lint warnings)
- Updated: `wiki/companies/stripe.md` (source_count 85 → 86, added source link)
- Updated: `wiki/index.md`
- No contradictions; mobile handler patterns (iOS/Android/RN) were genuinely new

## [2026-04-22] ingest | Payment Sheet (docs.stripe.com)

- Raw file: `raw/stripe-inapp-payment-sheet-2025.md` (92 lines)
- Assets: 6 new + 2 reused (stripe-inapp-payment-sheet-example.png 595K, ps-layout.png 467K, ps-appearance.png 591K, ps-payment-methods.png 633K, ps-wallets.png 636K, ps-address-collection.png 570K)
- Created: `wiki/sources/source-stripe-inapp-payment-sheet.md` (source #85)
- Updated: `wiki/concepts/stripe-inapp-payments.md` (added Payment Sheet detail section; fixed MD040/MD032 lint warnings)
- Updated: `wiki/companies/stripe.md` (source_count 84 → 85, added source link)
- Updated: `wiki/index.md`
- No contradictions; supplementary detail to in-app payments overview

## [2026-04-22] ingest | Build an In-App Payments Integration (docs.stripe.com)

- Raw file: `raw/stripe-inapp-payments-overview-2025.md` (written directly from message content)
- Assets: `raw/assets/stripe-inapp-payment-sheet-overview.png` (722K), `raw/assets/stripe-inapp-appstore-qr.svg` (2.4K), `raw/assets/stripe-inapp-saved-payment-methods.png` (556K)
- Created: `wiki/sources/source-stripe-inapp-payments-overview.md` (source #84)
- Created: `wiki/concepts/stripe-inapp-payments.md` (new concept page)
- Updated: `wiki/companies/stripe.md` (source_count 83 → 84, added source link)
- Updated: `wiki/index.md`
- No contradictions; no existing Stripe mobile payments concept page

## [2026-04-22] ingest | Elements with Checkout Sessions API Beta Changelog (docs.stripe.com)

- Raw file: `raw/stripe-checkout-elements-beta-changelog-2025.md` (290 lines)
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-elements-beta-changelog.md` (source #83)
- Updated: `wiki/companies/stripe.md` (source_count 82 → 83, added source link)
- Updated: `wiki/index.md`
- No contradictions; wiki already uses Clover-style APIs (loadActions, react-stripe-js/checkout)

## [2026-04-22] ingest | Place a Hold on a Payment Method (docs.stripe.com)

- Raw file: `raw/stripe-auth-and-capture-2025.md` (248 lines)
- No CDN images
- Created: `wiki/sources/source-stripe-auth-and-capture.md` (source #82)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added auth+capture source link)
- Updated: `wiki/companies/stripe.md` (source_count 81 → 82, added source link)
- Updated: `wiki/index.md`
- No contradictions; Visa MIT=5d window change, Japan 30-day window, per-PM windows, automatic_delayed were all new

## [2026-04-22] ingest | Manually Approve Payments on Your Server (docs.stripe.com)

- Raw file: `raw/stripe-checkout-manual-approval-2025.md` (stub — 22 lines)
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-manual-approval.md` (source #81)
- Updated: `wiki/concepts/stripe-checkout.md` (added manual approval note)
- Updated: `wiki/companies/stripe.md` (source_count 80 → 81, added source link)
- Updated: `wiki/index.md`
- No contradictions

## [2026-04-22] ingest | Email Receipts (docs.stripe.com)

- Raw file: `raw/stripe-email-receipts-2025.md` (203 lines)
- Assets: `raw/assets/stripe-invoice-pdf-example.png` (51K), `raw/assets/stripe-invoice-receipt-example.png` (52K), `raw/assets/stripe-invoice-summary-email.png` (20K)
- Created: `wiki/sources/source-stripe-email-receipts.md` (source #80)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added receipts source link)
- Updated: `wiki/companies/stripe.md` (source_count 79 → 80, added source link)
- Updated: `wiki/index.md`
- No contradictions; PI path facts (receipt_email is additional, no invoices, no browser locale) were genuinely new

## [2026-04-21] ingest | Save a Payment Method Without Making a Payment (docs.stripe.com)

- Raw file: `raw/stripe-save-and-reuse-elements-2025.md` (1312 lines)
- Assets: `raw/assets/stripe-payment-element-link-in-pe.png` (430K new), `raw/assets/stripe-payment-element-layout-example.png` (50K new); spm images reused from prior session
- Created: `wiki/sources/source-stripe-save-and-reuse-elements.md` (source #79)
- Updated: `wiki/concepts/stripe-saved-payment-methods.md` (added Setup Intents path + CS mode=setup patterns; Radar note; Apple Pay MPANs; fixed MD031/MD032 lint warnings)
- Updated: `wiki/companies/stripe.md` (source_count 78 → 79, added source link)
- Updated: `wiki/index.md`
- No contradictions; Setup Intents path and Radar note were genuinely new

## [2026-04-21] concept | Create stripe-saved-payment-methods concept page

- Created: `wiki/concepts/stripe-saved-payment-methods.md` (new concept page — fills gap from 3+ source pages on same topic)
- Updated: `wiki/sources/source-stripe-save-during-payment-elements.md` (added concept link; fixed MD022/MD031 lint warnings)
- Updated: `wiki/sources/source-stripe-payment-element-saved-pms.md` (added concept link)
- Updated: `wiki/sources/source-stripe-checkout-save-during-payment.md` (added concept link)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Save a Customer's Payment Method During Payment (docs.stripe.com)

- Raw file: `raw/stripe-save-during-payment-elements-2025.md` (963 lines)
- Assets: `raw/assets/stripe-payment-element-spm-save-checkbox.png` (88K), `raw/assets/stripe-payment-element-spm-saved-selected.png` (56K)
- Created: `wiki/sources/source-stripe-save-during-payment-elements.md` (source #78)
- Updated: `wiki/sources/source-stripe-payment-element-saved-pms.md` (added CustomerSession PI path pattern + mutually exclusive warning)
- Updated: `wiki/companies/stripe.md` (source_count 77 → 78, added source link)
- Updated: `wiki/index.md`
- No contradictions; Bancontact→SEPA conversion and enableSave/enableRedisplay options were genuinely new

## [2026-04-21] ingest | Save and Retrieve Customer Payment Methods (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-saved-payment-methods-2025.md` (68 lines)
- Assets: `raw/assets/stripe-payment-element-spm-with-link.png` (156K), `raw/assets/stripe-payment-element-spm-saved.png` (71K)
- Created: `wiki/sources/source-stripe-payment-element-saved-pms.md` (source #77)
- Updated: `wiki/sources/source-stripe-payment-element.md` (added saved PMs source link; fixed MD040 lint warning on fenced code block)
- Updated: `wiki/companies/stripe.md` (source_count 76 → 77, added source link)
- Updated: `wiki/index.md`
- No contradictions; allow_redisplay semantics consistent with source-stripe-checkout-save-during-payment

## [2026-04-21] ingest | Manual Currency Prices (docs.stripe.com)

- Raw file: `raw/stripe-manual-currency-prices-2025.md` (166 lines)
- No CDN images
- Created: `wiki/sources/source-stripe-manual-currency-prices.md` (source #76)
- Updated: `wiki/sources/source-stripe-checkout-local-currency.md` (all 3 approaches now documented; gap sections updated)
- Updated: `wiki/companies/stripe.md` (source_count 75 → 76, added source link)
- Updated: `wiki/index.md`
- No contradictions; fills last gap from local-currency hub page

## [2026-04-21] ingest | FX Quotes API (docs.stripe.com)

- Raw file: `raw/stripe-fx-quotes-api-2025.md` (229 lines)
- No CDN images
- Created: `wiki/sources/source-stripe-fx-quotes-api.md` (source #75)
- Created: `wiki/concepts/stripe-fx-quotes-api.md` (new concept page — fills gap flagged in local-currency hub)
- Updated: `wiki/sources/source-stripe-checkout-local-currency.md` (FX Quotes now documented; fixed MD032 warning)
- Updated: `wiki/companies/stripe.md` (source_count 74 → 75, added source link)
- Updated: `wiki/index.md`
- No contradictions; entirely new feature filling previously identified gap

## [2026-04-21] ingest | Adaptive Pricing — Elements Integration Guide (docs.stripe.com)

- Raw file: `raw/stripe-adaptive-pricing-elements-2025.md` (426 lines)
- Asset: `raw/assets/stripe-adaptive-pricing-currency-selector-placement.png` (74K, downloaded from CDN)
- Created: `wiki/sources/source-stripe-adaptive-pricing-elements.md` (source #74)
- Updated: `wiki/concepts/stripe-adaptive-pricing.md` (enriched Enablement section with adaptivePricing.allowed flag; added source link)
- Updated: `wiki/companies/stripe.md` (source_count 73 → 74, added source link)
- Updated: `wiki/index.md`
- No contradictions; adaptivePricing.allowed flag was consistent with existing quickstart source

## [2026-04-21] ingest | Let Customers Pay in Their Local Currency (hub page) (docs.stripe.com)

- Raw file: `raw/stripe-checkout-local-currency-2025.md` (hub page — 12 lines, 3 links)
- Created: `wiki/sources/source-stripe-checkout-local-currency.md` (source #73)
- Updated: `wiki/companies/stripe.md` (source_count 72 → 73, added source link)
- Updated: `wiki/index.md`
- No contradictions
- Gaps identified: FX Quotes API and Manual currency prices not yet ingested

## [2026-04-21] ingest | Redeem Credits (docs.stripe.com)

- Raw file: `raw/stripe-checkout-redeem-credits-2025.md` (gated feature — only 14 lines of public content)
- Created: `wiki/sources/source-stripe-checkout-redeem-credits.md` (source #72)
- Updated: `wiki/concepts/stripe-checkout.md` (added Credits feature note)
- Updated: `wiki/companies/stripe.md` (source_count 71 → 72, added source link)
- Updated: `wiki/index.md`
- No contradictions

## [2026-04-21] ingest | Collect Taxes (Checkout Sessions + Payment Intents) (docs.stripe.com)

- Raw file: `raw/stripe-checkout-collect-taxes-2025.md` (2599 lines)
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-collect-taxes.md` (source #71)
- Updated: `wiki/concepts/stripe-tax.md` (added PI Tax API section: calculate/record/reverse; added CS tax display amounts taxExclusive/taxInclusive)
- Updated: `wiki/companies/stripe.md` (source_count 70 → 71, added source link)
- Updated: `wiki/index.md`
- No contradictions; Tax API PI path + real-time tax ID verification were genuinely new

## [2026-04-21] ingest | Add Discounts — Checkout Sessions Elements (docs.stripe.com)

- Raw file: `raw/stripe-checkout-add-discounts-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-add-discounts.md` (source #70)
- Updated: `wiki/concepts/stripe-checkout.md` (enriched discounts note with client API: applyPromotionCode, removePromotionCode removes ALL, permanent inactivation rule)
- Updated: `wiki/companies/stripe.md` (source_count 69 → 70, added source link)
- Updated: `wiki/index.md`
- No contradictions; client API was new; inactivation rule confirmed consistent with source-stripe-checkout-discounts

## [2026-04-21] ingest | Update the Customer During Checkout (docs.stripe.com)

- Raw file: `raw/stripe-checkout-update-customer-2025.md` (stub — overview paragraph only, no code samples in source)
- Created: `wiki/sources/source-stripe-checkout-update-customer.md` (source #69)
- Updated: `wiki/concepts/stripe-checkout.md` (added mid-checkout customer attachment note)
- Updated: `wiki/companies/stripe.md` (source_count 68 → 69, added source link)
- Updated: `wiki/index.md`
- No contradictions

## [2026-04-21] ingest | Make Line Item Quantities Adjustable (docs.stripe.com)

- Raw file: `raw/stripe-checkout-adjustable-quantities-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-adjustable-quantities.md` (source #68)
- Updated: `wiki/concepts/stripe-checkout.md` (enriched adjustable quantities note with updateLineItemQuantity client API, metadata reconciliation tip, and quantity-only limitation)
- Updated: `wiki/companies/stripe.md` (source_count 67 → 68, added source link)
- Updated: `wiki/index.md`
- No contradictions; added new client API detail not previously documented

## [2026-04-21] ingest | Dynamically Update Payment Amounts (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dynamic-amounts-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-dynamic-amounts.md` (source #67)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added dynamic amounts source link)
- Updated: `wiki/companies/stripe.md` (source_count 66 → 67, added source link)
- Updated: `wiki/index.md`
- No contradictions; consistent with existing feature matrix (CS = dynamic, PI = manual)

## [2026-04-21] ingest | Dynamically Update Discounts (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dynamic-discounts-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-dynamic-discounts.md` (source #66)
- Updated: `wiki/concepts/stripe-checkout.md` (added dynamic discounts note with coupon_data inline and removal via [])
- Updated: `wiki/companies/stripe.md` (source_count 65 → 66, added source link)
- Updated: `wiki/index.md`
- No contradictions; private preview feature not previously documented

## [2026-04-21] ingest | Dynamically Update Trial Durations (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dynamic-trials-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-dynamic-trials.md` (source #65)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added dynamic trial updates note with mutual exclusion and same-field removal rules)
- Updated: `wiki/companies/stripe.md` (source_count 64 → 65, added source link)
- Updated: `wiki/index.md`
- No contradictions; private preview feature not previously documented

## [2026-04-21] ingest | Dynamically Update Line Items (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dynamic-line-items-2025.md` (previously orphan raw file; now linked)
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-dynamic-line-items.md` (source #64)
- Updated: `wiki/concepts/stripe-checkout.md` (fixed contradiction — dynamic line items ARE supported in Elements path via beta; updated note with correct info + source link)
- Updated: `wiki/sources/source-stripe-checkout-custom-shipping-options.md` (updated stale wikilink to proper source page)
- Updated: `wiki/companies/stripe.md` (source_count 63 → 64, added source link)
- Updated: `wiki/index.md`
- **Contradiction fixed**: stripe-checkout.md said dynamic line items "not supported" — they ARE supported in Elements path via beta runServerUpdate

## [2026-04-21] ingest | Dynamically Customize Shipping Options (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dynamic-shipping-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-dynamic-shipping.md` (source #63)
- Updated: `wiki/sources/source-stripe-charge-shipping.md` (added dynamic shipping reference link; fixed MD032 lint warning)
- Updated: `wiki/companies/stripe.md` (source_count 62 → 63, added source link)
- Updated: `wiki/index.md`
- No contradictions; entirely new beta feature not previously documented

## [2026-04-21] ingest | Build a Subscriptions Integration with Elements (docs.stripe.com)

- Raw file: `raw/stripe-build-subscriptions-elements-2025.md` (3003 lines)
- Asset: `raw/assets/stripe-subscriptions-cancel-interface.png` (18K, same CDN image appeared twice)
- Created: `wiki/sources/source-stripe-build-subscriptions-elements.md` (source #62)
- Updated: `wiki/concepts/stripe-subscriptions.md` (enriched Entitlements, added Plan Change + proration preview, Cancellation rule, Customer Models, Checkout Sessions subscription flow)
- Updated: `wiki/companies/stripe.md` (source_count 61 → 62, added source link)
- Updated: `wiki/index.md`
- No contradictions; cancel-cannot-reactivate and entitlement auto-creation were genuinely new

## [2026-04-21] ingest | Charge for Shipping (docs.stripe.com)

- Raw file: `raw/stripe-charge-shipping-2025.md`
- Asset: `raw/assets/stripe-shipping-rate-dashboard.png` (39K, downloaded from CDN)
- Created: `wiki/sources/source-stripe-charge-shipping.md` (source #61)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added Limitations section: no native shipping, tax, discounts, or session expiration)
- Updated: `wiki/companies/stripe.md` (source_count 60 → 61, added source link)
- Updated: `wiki/index.md`
- No contradictions; PI shipping limitation is consistent with Checkout Sessions vs Payment Intents feature matrix

## [2026-04-21] ingest | Control Billing Details Collection (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-billing-details-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-payment-element-billing-details.md` (source #60)
- Updated: `wiki/sources/source-stripe-payment-element.md` (enriched `fields` option row with auto/never/if_required detail; added new raw source link)
- Updated: `wiki/companies/stripe.md` (source_count 59 → 60, added source link)
- Updated: `wiki/index.md`
- No contradictions; billing details modes were not previously documented

## [2026-04-21] ingest | Collect Physical Addresses and Phone Numbers (docs.stripe.com)

- Raw file: `raw/stripe-collect-addresses-2025.md`
- Asset: reused `raw/assets/stripe-elements-appearance-example.png` (CDN URL → local path, appeared twice)
- Created: `wiki/sources/source-stripe-collect-addresses.md` (source #59)
- Updated: `wiki/concepts/stripe-address-element.md` (added API path differences table, syncAddressCheckbox, programmatic prefill, getValue(), multi-page flow, blockPoBox, allowedCountries, validation detail, CSP note for own Maps key)
- Updated: `wiki/companies/stripe.md` (source_count 58 → 59, added source link)
- Updated: `wiki/index.md`
- No contradictions; autocomplete detail (own Maps key + CSP) and `blockPoBox` option were genuinely new

## [2026-04-21] ingest | Migrate Payment Methods to the Dashboard (docs.stripe.com)

- Raw file: `raw/stripe-migrate-payment-methods-dashboard-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-migrate-payment-methods-dashboard.md` (source #58)
- Updated: `wiki/concepts/stripe-payment-intents.md` (enriched Webhook Events section with delayed notification PM list + delay-fulfillment guidance; added source link)
- Updated: `wiki/companies/stripe.md` (source_count 57 → 58, added source link)
- Updated: `wiki/index.md`
- No contradictions; Google Pay disabled by default is consistent with existing source-stripe-checkout-dashboard-payment-methods.md

## [2026-04-21] ingest | Customize Payment Methods in the Payment Element (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-customize-payment-methods-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-payment-element-customize-payment-methods.md` (source #57)
- Updated: `wiki/sources/source-stripe-payment-element.md` (enriched paymentMethodOrder row with apple_pay/google_pay detail; enriched layout row with visibleAccordionItemsCount detail; added auto-hide and Finland/Sweden regulatory notes to key takeaways)
- Updated: `wiki/companies/stripe.md` (source_count 56 → 57, added source link)
- Updated: `wiki/index.md`
- No contradictions; new details supplement existing surface-level option descriptions

## [2026-04-21] ingest | Add Custom Payment Methods to the Payment Element (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-custom-payment-methods-2025.md`
- Assets: `raw/assets/stripe-payment-element-custom-pm-static.png`, `raw/assets/stripe-payment-element-custom-pm-embedded.png` (downloaded from CDN)
- Created: `wiki/sources/source-stripe-payment-element-custom-payment-methods.md` (source #56)
- Created: `wiki/concepts/stripe-custom-payment-methods.md` (new concept page)
- Updated: `wiki/companies/stripe.md` (source_count 55 → 56, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Design a Custom Payment Element Integration (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-design-integration-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-payment-element-design-integration.md` (source #55)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added 2×2 integration design framework section: deferred vs eager intent creation, client vs server confirmation)
- Updated: `wiki/companies/stripe.md` (source_count 54 → 55, added source link)
- Updated: `wiki/index.md`
- No contradictions found; content is genuinely new to the concept page

## [2026-04-21] ingest | Compare Checkout Sessions vs Payment Intents (docs.stripe.com)

- Raw file: `raw/stripe-checkout-sessions-vs-payment-intents-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-checkout-sessions-vs-payment-intents.md` (source #54)
- Updated: `wiki/concepts/stripe-checkout.md` (replaced 3-row summary table with full 11-row feature matrix from this source)
- Updated: `wiki/companies/stripe.md` (source_count 53 → 54, added source link)
- Updated: `wiki/index.md`
- No contradictions; new table adds session expiration, webhook scope, and all feature rows not previously documented

## [2026-04-21] ingest | Stripe Tax ID Element (docs.stripe.com)

- Raw file: `raw/stripe-tax-id-element-2025.md`
- No CDN images
- Created: `wiki/sources/source-stripe-tax-id-element.md` (source #53)
- Created: `wiki/concepts/stripe-tax-id-element.md` (new concept page)
- Updated: `wiki/concepts/stripe-elements.md` (enriched Tax ID Element row + concept page link)
- Updated: `wiki/companies/stripe.md` (source_count 52 → 53, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Stripe Payment Method Messaging Element (docs.stripe.com)

- Raw file: `raw/stripe-payment-method-messaging-element-2025.md`
- Asset: `raw/assets/stripe-payment-method-messaging-element-info-modal.png` (downloaded from CDN)
- Created: `wiki/sources/source-stripe-payment-method-messaging-element.md` (source #52)
- Created: `wiki/concepts/stripe-payment-method-messaging-element.md` (new concept page)
- Updated: `wiki/concepts/stripe-elements.md` (enriched Payment Method Messaging row + concept page link)
- Updated: `wiki/companies/stripe.md` (source_count 51 → 52, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Stripe Link Authentication Element (docs.stripe.com)

- Raw file: `raw/stripe-link-authentication-element-2025.md`
- Assets: `raw/assets/stripe-link-authentication-element-with-ae-pe.png`, `raw/assets/stripe-elements-appearance-example.png` (downloaded from CDN)
- Created: `wiki/sources/source-stripe-link-authentication-element.md` (source #51)
- Created: `wiki/concepts/stripe-link-authentication-element.md` (new concept page)
- Updated: `wiki/concepts/stripe-elements.md` (enriched Link Authentication Element row + link to concept page)
- Updated: `wiki/companies/stripe.md` (source_count 50 → 51, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Stripe Currency Selector Element (docs.stripe.com)

- Raw file: `raw/stripe-currency-selector-element-2025.md`
- Asset: `raw/assets/stripe-currency-selector-element-appearance.png` (downloaded from CDN)
- Created: `wiki/sources/source-stripe-currency-selector-element.md` (source #50)
- Created: `wiki/concepts/stripe-currency-selector-element.md` (new concept page)
- Updated: `wiki/concepts/stripe-elements.md` (enriched Currency Selector row with legal requirement note + link)
- Updated: `wiki/companies/stripe.md` (source_count 49 → 50, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Stripe Address Element (docs.stripe.com)

- Raw file: `raw/stripe-address-element-2025.md`
- Assets: `raw/assets/stripe-address-element-link-with-elements.png`, `raw/assets/stripe-address-element-appearance-example.png` (downloaded from CDN)
- Created: `wiki/sources/source-stripe-address-element.md` (source #49)
- Created: `wiki/concepts/stripe-address-element.md` (new concept page)
- Updated: `wiki/concepts/stripe-elements.md` (enriched Address Element row with detail + link to concept page)
- Updated: `wiki/companies/stripe.md` (source_count 48 → 49, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Migrate to the Express Checkout Element (docs.stripe.com)

- Raw file: `raw/stripe-express-checkout-element-migration-2025.md`
- Created: `wiki/sources/source-stripe-express-checkout-element-migration.md` (source #48)
- Updated: `wiki/concepts/stripe-express-checkout-element.md` (added migration comparison table, MPAN note, updated integration notes)
- Updated: `wiki/companies/stripe.md` (source_count 47 → 48, added source link)
- Updated: `wiki/index.md`
- No contradictions found

## [2026-04-21] ingest | Accept a Payment with the Express Checkout Element (docs.stripe.com)

- Raw file: `raw/stripe-express-checkout-element-accept-payment-2025.md`
- Created: `wiki/sources/source-stripe-express-checkout-element-accept-payment.md` (source #47)
- Updated: `wiki/concepts/stripe-express-checkout-element.md` (added integration paths, PM type mappings, customer detail collection, wallet events, Apple Pay MIT, Klarna limitation, testing table, Connect section)
- Updated: `wiki/companies/stripe.md` (source_count 46 → 47, added source link)
- Updated: `wiki/index.md`
- No contradictions found; Klarna absence from Checkout Sessions PM table is a scope difference, not a conflict

## [2026-04-21] ingest | Stripe Express Checkout Element (docs.stripe.com)

- Raw file: `raw/stripe-express-checkout-element-2025.md`
- Created: `wiki/sources/source-stripe-express-checkout-element.md` (source #46)
- Created: `wiki/concepts/stripe-express-checkout-element.md` (new concept page)
- Updated: `wiki/concepts/stripe-elements.md` (fixed Express Checkout Element method list: added Link, Klarna, Amazon Pay)
- Updated: `wiki/companies/stripe.md` (source_count 45 → 46, added Express Checkout Element section + source link)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Migrate to Confirmation Tokens (docs.stripe.com)

- Raw file: `raw/stripe-confirmation-tokens-migration-2025.md`
- Appended to: `wiki/sources/source-stripe-payment-element-migration.md` (2nd raw file, added ConfirmationToken Migration section)
- Updated: `wiki/concepts/stripe-payment-intents.md` (updated migration source description)

## [2026-04-21] ingest | Stripe Payment Element Migration to Checkout Sessions (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-migration-ewcs-2025.md`
- Created: `wiki/sources/source-stripe-payment-element-migration-ewcs.md` (source #45)
- Updated: `wiki/concepts/stripe-elements.md` (added EWCS migration source link)
- Updated: `wiki/companies/stripe.md` (source_count 44 → 45)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Payment Element Migration Guide (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-migration-2025.md`
- Created: `wiki/sources/source-stripe-payment-element-migration.md` (source #44)
- Updated: `wiki/concepts/stripe-elements.md` (added migration source link)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added migration source link)
- Updated: `wiki/companies/stripe.md` (source_count 43 → 44)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Payment Element vs Card Element Comparison (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-vs-card-element-2025.md`
- Created: `wiki/sources/source-stripe-payment-element-vs-card-element.md` (source #43)
- Updated: `wiki/concepts/stripe-elements.md` (added Card Element legacy callout + source link)
- Updated: `wiki/companies/stripe.md` (source_count 42 → 43)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Payment Element Best Practices (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-best-practices-2025.md`
- Created: `wiki/sources/source-stripe-payment-element-best-practices.md` (source #42)
- Updated: `wiki/concepts/stripe-elements.md` (added HTML confirm pattern, best practices highlights, 2 source links)
- Updated: `wiki/companies/stripe.md` (source_count 41 → 42)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Payment Element (docs.stripe.com)

- Raw file: `raw/stripe-payment-element-2025.md` (4 CDN images downloaded)
- Created: `wiki/sources/source-stripe-payment-element.md` (source #41)
- Updated: `wiki/concepts/stripe-elements.md` (added Payment Element details section + linter fixes)
- Updated: `wiki/companies/stripe.md` (source_count 40 → 41)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Web Elements Overview (docs.stripe.com)

- Raw file: `raw/stripe-web-elements-overview-2025.md` (generated from user-provided content + inline diagram)
- Created: `wiki/sources/source-stripe-web-elements-overview.md` (source #40)
- Created: `wiki/concepts/stripe-elements.md` (new concept page)
- Updated: `wiki/concepts/stripe-checkout.md` (added Elements overview source link + concept link)
- Updated: `wiki/concepts/stripe-payment-intents.md` (added Related Concepts section + linter fix)
- Updated: `wiki/companies/stripe.md` (source_count 39 → 40)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Payment Intents Quickstart (docs.stripe.com)

- Raw file: `raw/stripe-payment-intents-quickstart-2025.md` (generated from user-provided content)
- Created: `wiki/sources/source-stripe-payment-intents-quickstart.md` (source #39)
- Created: `wiki/concepts/stripe-payment-intents.md` (new concept page)
- Updated: `wiki/companies/stripe.md` (source_count 38 → 39)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Checkout Elements Quickstart (docs.stripe.com)

- Raw file: `raw/stripe-checkout-elements-quickstart-2025.md` (generated from user-provided content)
- Created: `wiki/sources/source-stripe-checkout-elements-quickstart.md` (source #38)
- Updated: `wiki/concepts/stripe-checkout.md` (added source link)
- Updated: `wiki/companies/stripe.md` (source_count 37 → 38)
- Updated: `wiki/index.md`

## [2026-04-21] ingest | Stripe Elements Advanced Payments Integration (docs.stripe.com)

- Raw file: `raw/stripe-elements-advanced-payments-2025.md` (generated from user-provided content)
- Created: `wiki/sources/source-stripe-elements-advanced-payments.md` (source #37)
- Updated: `wiki/concepts/stripe-checkout.md` (added Checkout Sessions vs Payment Intents comparison section + source link)
- Updated: `wiki/companies/stripe.md` (source_count 36 → 37)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Embedded Checkout Analytics (docs.stripe.com)

- Raw file: `raw/stripe-checkout-embedded-analytics-2025.md` (private preview as of ingestion)
- Created: `wiki/sources/source-stripe-checkout-embedded-analytics.md` (source #36)
- Updated: `wiki/concepts/stripe-checkout.md` (added embedded analytics + GA4 funnel source links)
- Updated: `wiki/companies/stripe.md` (source_count 35 → 36)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Analyze Conversion Funnel (docs.stripe.com)

- Raw file: `raw/stripe-checkout-conversion-funnel-2025.md`
- Created: `wiki/sources/source-stripe-checkout-conversion-funnel.md` (source #35)
- Updated: `wiki/companies/stripe.md` (source_count 34 → 35)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Recover Abandoned Carts (docs.stripe.com)

- Raw file: `raw/stripe-checkout-abandoned-carts-2025.md`
- Created: `wiki/sources/source-stripe-checkout-abandoned-carts.md` (source #34)
- Updated: `wiki/concepts/stripe-checkout.md` (added abandoned carts source link)
- Updated: `wiki/companies/stripe.md` (source_count 33 → 34)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Customize Redirect Behavior (docs.stripe.com)

- Raw file: `raw/stripe-checkout-custom-success-page-2025.md`
- Created: `wiki/sources/source-stripe-checkout-custom-success-page.md` (source #33)
- Updated: `wiki/concepts/stripe-checkout.md` (added custom success page source link)
- Updated: `wiki/companies/stripe.md` (source_count 32 → 33)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Email Receipts and Paid Invoices (docs.stripe.com)

- Raw file: `raw/stripe-checkout-receipts-2025.md` (3 CDN images downloaded)
- Created: `wiki/sources/source-stripe-checkout-receipts.md` (source #32)
- Updated: `wiki/concepts/stripe-checkout.md` (added receipts source link)
- Updated: `wiki/companies/stripe.md` (source_count 31 → 32)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Fulfill Orders (docs.stripe.com)

- Raw file: `raw/stripe-checkout-fulfillment-2025.md`
- Created: `wiki/sources/source-stripe-checkout-fulfillment.md` (source #31, also references after-payment nav index)
- Updated: `wiki/concepts/stripe-checkout.md` (added Fulfillment Pattern section + source link)
- Updated: `wiki/companies/stripe.md` (source_count 30 → 31)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Guest Customers (docs.stripe.com)

- Raw file: `raw/stripe-checkout-guest-customers-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (12th raw file)
- Updated: `wiki/concepts/stripe-checkout.md` (expanded Guest customers bullet with grouping logic + export note)

## [2026-04-20] ingest | Stripe Checkout Save Payment Details During Payment (docs.stripe.com)

- Raw file: `raw/stripe-checkout-save-during-payment-2025.md`
- Created: `wiki/sources/source-stripe-checkout-save-during-payment.md` (source #30)
- Updated: `wiki/concepts/stripe-checkout.md` (added save-during-payment bullet + source link)
- Updated: `wiki/companies/stripe.md` (source_count 29 → 30)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Set Up Future Payments (docs.stripe.com)

- Raw file: `raw/stripe-checkout-save-and-reuse-2025.md`
- Created: `wiki/sources/source-stripe-checkout-save-and-reuse.md` (source #29)
- Updated: `wiki/concepts/stripe-checkout.md` (added setup mode bullet + source link)
- Updated: `wiki/companies/stripe.md` (source_count 28 → 29)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Yearly Price Display (docs.stripe.com)

- Raw file: `raw/stripe-checkout-yearly-price-display-2025.md` (3 CDN images downloaded)
- Appended to: `wiki/sources/source-stripe-checkout-build-subscriptions.md` (6th raw file, added Yearly Prices in Monthly Terms section)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added Yearly Prices in Monthly Terms section)

## [2026-04-20] ingest | Stripe Checkout No-Cost Orders (docs.stripe.com)

- Raw file: `raw/stripe-checkout-no-cost-orders-2025.md`
- Appended to: `wiki/sources/source-stripe-checkout-discounts.md` (3rd raw file, added No-Cost Orders section)
- Updated: `wiki/concepts/stripe-checkout.md` (added no-cost orders bullet)

## [2026-04-20] ingest | Stripe Checkout Configure Optional Items (docs.stripe.com)

- Raw file: `raw/stripe-checkout-optional-items-2025.md` (2 video URLs retained, cannot download MP4)
- Created: `wiki/sources/source-stripe-checkout-optional-items.md` (source #28)
- Updated: `wiki/concepts/stripe-checkout.md` (added optional items bullet + source link)
- Updated: `wiki/companies/stripe.md` (source_count 27 → 28)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Subscription Upsells (docs.stripe.com)

- Raw file: `raw/stripe-checkout-upsells-2025.md` (3 GIFs downloaded)
- Appended to: `wiki/sources/source-stripe-checkout-build-subscriptions.md` (5th raw file, added Subscription Upsells section)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added Subscription Upsells section)

## [2026-04-20] ingest | Stripe Checkout Add Discounts (docs.stripe.com)

- Raw file: `raw/stripe-checkout-discounts-2025.md`
- Created: `wiki/sources/source-stripe-checkout-discounts.md` (source #27, also references nav index raw file)
- Updated: `wiki/concepts/stripe-checkout.md` (added discounts bullet + source link)
- Updated: `wiki/companies/stripe.md` (source_count 26 → 27)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Adaptive Pricing (docs.stripe.com)

- Raw files: `raw/stripe-checkout-local-currency-2025.md` (nav index), `raw/stripe-checkout-adaptive-pricing-2025.md` (full reference)
- Created: `wiki/sources/source-stripe-adaptive-pricing.md` (source #26, aggregates both raw files)
- Created: `wiki/concepts/stripe-adaptive-pricing.md` (new concept page)
- Updated: `wiki/concepts/stripe-checkout.md` (expanded Adaptive Pricing bullet + source link)
- Updated: `wiki/concepts/stripe-payment-links.md` (added stripe-adaptive-pricing link)
- Updated: `wiki/companies/stripe.md` (source_count 25 → 26)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Migrate Payment Methods to Dashboard (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dashboard-payment-methods-2025.md`
- Created: `wiki/sources/source-stripe-checkout-dashboard-payment-methods.md` (source #25, aggregates both payment method raw files)
- Updated: `wiki/concepts/stripe-checkout.md` (added payment method migration + delayed notification PM bullets + source link)
- Updated: `wiki/companies/stripe.md` (source_count 24 → 25)
- Updated: `wiki/index.md`
- Note: raw file creation step was inadvertently skipped initially; corrected before proceeding

## [2026-04-20] ingest | Stripe Checkout Manage Payment Methods (docs.stripe.com)

- Raw file: `raw/stripe-checkout-payment-methods-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (11th raw file)

## [2026-04-20] ingest | Stripe Checkout Billing Cycle Date (docs.stripe.com)

- Raw file: `raw/stripe-checkout-billing-cycle-2025.md`
- Appended to: `wiki/sources/source-stripe-checkout-build-subscriptions.md` (4th raw file, added Billing Cycle Anchor section)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added Billing Cycle Anchor section)

## [2026-04-20] ingest | Stripe Checkout Limit Subscriptions (docs.stripe.com)

- Raw file: `raw/stripe-checkout-limit-subscriptions-2025.md` (3 CDN images downloaded)
- Appended to: `wiki/sources/source-stripe-checkout-build-subscriptions.md` (3rd raw file, added Limit Customers to One Subscription section)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added Limit Customers to One Subscription section)

## [2026-04-20] ingest | Stripe Checkout Free Trials (docs.stripe.com)

- Raw file: `raw/stripe-checkout-free-trials-2025.md`
- Appended to: `wiki/sources/source-stripe-checkout-build-subscriptions.md` (2nd raw file, added Free Trials section)
- Updated: `wiki/concepts/stripe-subscriptions.md` (added Free Trials section)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Build Subscriptions Integration (docs.stripe.com)

- Raw file: `raw/stripe-checkout-build-subscriptions-2025.md`
- Created: `wiki/sources/source-stripe-checkout-build-subscriptions.md` (source #24)
- Created: `wiki/concepts/stripe-subscriptions.md` (new concept page)
- Updated: `wiki/concepts/stripe-checkout.md` (added stripe-subscriptions cross-link + source link)
- Updated: `wiki/concepts/recurring-payments.md` (added Platform-Specific Implementation section with Stripe link)
- Updated: `wiki/companies/stripe.md` (source_count 23 → 24)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Pay-What-You-Want (docs.stripe.com)

- Raw file: `raw/stripe-checkout-pay-what-you-want-2025.md` (1 CDN image downloaded)
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (10th raw file, added Pay-What-You-Want section)
- Updated: `wiki/concepts/stripe-checkout.md` (added pay-what-you-want bullet)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Adjustable Quantity (docs.stripe.com)

- Raw file: `raw/stripe-checkout-adjustable-quantity-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (9th raw file, added Adjustable Quantities section)
- Updated: `wiki/concepts/stripe-checkout.md` (added adjustable quantities bullet)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Manage Limited Inventory (docs.stripe.com)

- Raw file: `raw/stripe-checkout-limited-inventory-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (8th raw file, updated session expiry Key Takeaway with manual expire endpoint)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Custom Components (docs.stripe.com)

- Raw file: `raw/stripe-checkout-custom-components-2025.md` (12 CDN images downloaded, 1 .mov video URL retained)
- Created: `wiki/sources/source-stripe-checkout-custom-components.md` (source #23)
- Updated: `wiki/concepts/stripe-checkout.md` (added custom fields, custom text, ToS consent, payment method reuse, policies, submit_type bullets + source link)
- Updated: `wiki/companies/stripe.md` (source_count 22 → 23)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Dynamic Line Items (docs.stripe.com)

- Raw file: `raw/stripe-checkout-dynamic-line-items-2025.md`
- Appended to: `wiki/sources/source-stripe-checkout-custom-shipping-options.md` (2nd raw file, added Dynamic Line Items Limitation section)
- Updated: `wiki/concepts/stripe-checkout.md` (added dynamic line items limitation bullet)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Dynamic Shipping Options (docs.stripe.com)

- Raw file: `raw/stripe-checkout-custom-shipping-options-2025.md`
- Created: `wiki/sources/source-stripe-checkout-custom-shipping-options.md` (source #22)
- Updated: `wiki/sources/source-stripe-checkout-shipping.md` (added cross-link)
- Updated: `wiki/concepts/stripe-checkout.md` (added dynamic shipping bullet + source link)
- Updated: `wiki/companies/stripe.md` (source_count 21 → 22)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Manual Tax Rates (docs.stripe.com)

- Raw file: `raw/stripe-checkout-manual-tax-rates-2025.md`
- Created: `wiki/sources/source-stripe-checkout-manual-tax-rates.md` (source #21)
- Updated: `wiki/concepts/stripe-tax.md` (added Manual Tax Rates section + source link)
- Updated: `wiki/companies/stripe.md` (source_count 20 → 21)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Collect Taxes (docs.stripe.com)

- Raw file: `raw/stripe-checkout-taxes-2025.md`
- Created: `wiki/sources/source-stripe-checkout-taxes.md` (source #20)
- Created: `wiki/concepts/stripe-tax.md` (new concept page)
- Updated: `wiki/concepts/stripe-checkout.md` (added Stripe Tax Integration section + source link)
- Updated: `wiki/companies/stripe.md` (source_count 19 → 20)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Compliant Promotional Emails (docs.stripe.com)

- Raw file: `raw/stripe-checkout-compliant-promotional-emails-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (7th raw file, added Promotional Email Compliance section)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Collect Promotional Email Consent (docs.stripe.com)

- Raw file: `raw/stripe-checkout-promotional-emails-2025.md` (1 CDN image downloaded)
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (6th raw file, added Promotional Email Consent section)
- Updated: `wiki/concepts/stripe-checkout.md` (added promotional email consent to Notable Details)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Collect Customer Names (docs.stripe.com)

- Raw file: `raw/stripe-checkout-name-collection-2025.md` (1 CDN image downloaded)
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (5th raw file)
- Updated: `wiki/concepts/stripe-checkout.md` (added name collection to Notable Details)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Collect Phone Numbers (docs.stripe.com)

- Raw file: `raw/stripe-checkout-phone-numbers-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (4th raw file)
- Updated: `wiki/concepts/stripe-checkout.md` (added phone number collection to Notable Details)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Charge for Shipping (docs.stripe.com)

- Raw file: `raw/stripe-checkout-charge-shipping-2025.md` (3 CDN images downloaded)
- Created: `wiki/sources/source-stripe-checkout-shipping.md`
- Updated: `wiki/concepts/stripe-checkout.md` (added shipping rates to Notable Details + Sources)
- Updated: `wiki/companies/stripe.md` (source_count: 18→19, added source link)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Collect Physical Addresses (docs.stripe.com)

- Raw file: `raw/stripe-checkout-collect-addresses-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (3rd raw file)
- Updated: `wiki/concepts/stripe-checkout.md` (added address collection to Notable Details)
- Updated: `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Product Images (docs.stripe.com)

- Raw file: `raw/stripe-checkout-product-images-2025.md`
- New source page: `wiki/sources/source-stripe-checkout-product-images.md`
- Updated: `wiki/concepts/stripe-checkout.md`, `wiki/companies/stripe.md` (source_count 17→18), `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Card Brands (docs.stripe.com)

- Raw file: `raw/stripe-checkout-card-brands-2025.md`
- 2 CDN images downloaded to `raw/assets/`; URLs rewritten
- New source page: `wiki/sources/source-stripe-checkout-card-brands.md`
- Updated: `wiki/concepts/stripe-checkout.md`, `wiki/companies/stripe.md` (source_count 16→17), `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Appearance (docs.stripe.com)

- Raw file: `raw/stripe-checkout-appearance-2025.md`
- New source page: `wiki/sources/source-stripe-checkout-appearance.md`
- Updated: `wiki/concepts/stripe-checkout.md` (source link), `wiki/companies/stripe.md` (source_count 15→16), `wiki/index.md`

## [2026-04-20] ingest | Stripe Customize Checkout (docs.stripe.com)

- Raw file: `raw/stripe-checkout-customization-2025.md`
- Appended to: `wiki/sources/source-stripe-how-checkout-works.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-checkout.md` (custom domain scope — also covers Payment Links + customer portal)
- No source_count change

## [2026-04-20] ingest | Stripe How Checkout Works (docs.stripe.com)

- Raw file: `raw/stripe-how-checkout-works-2025.md` (371 lines)
- 2 MP4 + 1 PNG (already downloaded) CDN assets; URLs rewritten to local paths
- New source page: `wiki/sources/source-stripe-how-checkout-works.md`
- Updated: `wiki/concepts/stripe-checkout.md` (Notable Details section + source link), `wiki/companies/stripe.md` (source_count 14→15), `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Form Integration (docs.stripe.com)

- Raw file: `raw/stripe-checkout-form-integration-2025.md` (user-pasted; verbatim verified)
- 4 MP4 videos already in `raw/assets/`; CDN URLs rewritten to local paths
- New source page: `wiki/sources/source-stripe-checkout-form.md`
- Updated: `wiki/concepts/stripe-checkout.md` (source link added), `wiki/companies/stripe.md` (source_count 13→14), `wiki/index.md`

## [2026-04-20] ingest | Stripe Checkout Embedded Quickstart (docs.stripe.com)

- Raw file: `raw/stripe-checkout-embedded-quickstart-2025.md` (generated from pasted content)
- Appended to: `wiki/sources/source-stripe-checkout-quickstart.md` (raw_files + Hosted vs Embedded comparison + Embedded-specific section)
- Updated: `wiki/concepts/stripe-checkout.md` (expanded 3 Hosting Modes with embedded details)
- No source_count change

## [2026-04-20] ingest | Stripe Checkout Quickstart (docs.stripe.com)

- Raw file: `raw/stripe-checkout-quickstart-2025.md` (generated from pasted content)
- New source page: `wiki/sources/source-stripe-checkout-quickstart.md`
- Updated: `wiki/concepts/stripe-checkout.md` (source link added), `wiki/companies/stripe.md` (source_count 12→13), `wiki/index.md`

## [2026-04-20] ingest | Stripe Build a Payments Page (docs.stripe.com)

- Raw file: `raw/stripe-build-payments-page-2025.md` (generated from pasted content)
- 3 CDN PNGs downloaded to `raw/assets/` and embedded in raw file
- New source page: `wiki/sources/source-stripe-build-payments-page.md`
- New concept page: `wiki/concepts/stripe-checkout.md` (Checkout Page vs Elements, 3 hosting modes, Checkout vs Payment Links)
- Updated: `wiki/companies/stripe.md` (source_count 11→12), `wiki/index.md`

## [2026-04-20] ingest | Stripe Payment Links Promotions & Upsells (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-promotions-2025.md`
- 1 GIF + 2 MP4 videos downloaded to `raw/assets/`; URLs rewritten
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-payment-links.md` (Promotions, Upsells, and Optional Items section)
- No source_count change

## [2026-04-20] ingest | Stripe Payment Links Shipping Rates (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-shipping-2025.md`
- 1 CDN image downloaded to `raw/assets/`; URL rewritten
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-payment-links.md` (Shipping Rates section)
- No source_count change

## [2026-04-20] ingest | Stripe Customize Payment Links (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-customize-2025.md`
- 2 CDN images downloaded to `raw/assets/`; URLs rewritten
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-payment-links.md` (Checkout Customization table)
- No source_count change

## [2026-04-20] ingest | Stripe Buy Button (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-buy-button-2025.md`
- 1 CDN image downloaded to `raw/assets/`; URL rewritten to local path
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-payment-links.md` (Buy Button section)
- No source_count change

## [2026-04-20] ingest | Stripe Track a Payment Link (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-track-2025.md`
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-payment-links.md` (Tracking and Reconciliation section)
- No source_count change

## [2026-04-20] ingest | Stripe Share a Payment Link (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-share-2025.md`
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + Raw Sources)
- Updated: `wiki/concepts/stripe-payment-links.md` (Sharing and Lifecycle section)
- No source_count change

## [2026-04-20] ingest | Stripe Create a Payment Link (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-create-2025.md`
- Appended to: `wiki/sources/source-stripe-payment-links.md` (raw_files + API Creation Details section)
- Updated: `wiki/concepts/stripe-payment-links.md` (API Key Details + expanded Key Constraints)
- No source_count change

## [2026-04-20] ingest | Stripe Payment Links Overview (docs.stripe.com)

- Raw file: `raw/stripe-payment-links-overview-2025.md` (generated from pasted content)
- New source page: `wiki/sources/source-stripe-payment-links.md`
- New concept page: `wiki/concepts/stripe-payment-links.md`
- Updated: `wiki/companies/stripe.md` (source_count 10→11), `wiki/concepts/paypal-payment-links.md` (cross-link), `wiki/index.md`

## [2026-04-20] ingest | Stripe Design a Payments Integration (docs.stripe.com)

- Raw file: `raw/stripe-design-payments-integration-2025.md`
- Appended to: `wiki/sources/source-stripe-accept-a-payment.md` (raw_files + Raw Sources)
- No source_count change

## [2026-04-20] ingest | Stripe Upgrade Integration Guide (docs.stripe.com)

- Raw file: `raw/stripe-upgrade-integration-2025.md`
- Appended to: `wiki/sources/source-stripe-legacy-apis.md` (raw_files + Integration Upgrade Map section)
- No source_count change

## [2026-04-20] ingest | Stripe Accept a Payment (docs.stripe.com)

- Raw file: `raw/stripe-accept-a-payment-2025.md` (6128 lines, 340KB)
- 13 CDN images downloaded to `raw/assets/`; URLs rewritten to local paths
- New source page: `wiki/sources/source-stripe-accept-a-payment.md`
- Updated: `wiki/companies/stripe.md` (source_count 9→10), `wiki/index.md`

## [2026-04-20] ingest | Stripe Agent Skills Index (docs.stripe.com)

- Raw file: `raw/stripe-agent-skills-index-2025.md`
- Appended to: `wiki/sources/source-stripe-building-with-ai.md` (raw_files + Agent Skills Catalog table)
- Updated: `wiki/concepts/ai-developer-tools.md` (skill names and scope)
- No source_count change

## [2026-04-20] ingest | Stripe Build with AI (docs.stripe.com)

- Raw file: `raw/stripe-building-with-ai-2025.md`
- New source page: `wiki/sources/source-stripe-building-with-ai.md`
- New concept page: `wiki/concepts/ai-developer-tools.md` (MCP, agent skills, LLM SDKs — Stripe + PayPal comparison)
- Updated: `wiki/companies/stripe.md` (source_count 8→9), `wiki/concepts/agentic-commerce.md` (link to ai-developer-tools), `wiki/index.md`

## [2026-04-20] ingest | Stripe Glossary (docs.stripe.com)

- Raw file: `raw/stripe-glossary-2025.md` (reformatted from UI table to markdown)
- New source page: `wiki/sources/source-stripe-glossary.md`
- Updated: `wiki/companies/stripe.md` (source_count 7→8), `wiki/index.md`

## [2026-04-20] ingest | Stripe Charges vs Payment Intents (docs.stripe.com)

- Raw file: `raw/stripe-charges-vs-payment-intents-2025.md`
- Appended to: `wiki/sources/source-stripe-legacy-apis.md` (raw_files + Charges vs Payment Intents section)
- No source_count change

## [2026-04-20] ingest | Stripe Sources→Payment Methods Migration (docs.stripe.com)

- Raw file: `raw/stripe-sources-to-payment-methods-migration-2025.md`
- Appended to: `wiki/sources/source-stripe-legacy-apis.md` (raw_files + Sources→Payment Methods Migration section)
- No source_count change

## [2026-04-20] ingest | Stripe Sources API (docs.stripe.com)

- Raw file: `raw/stripe-sources-api-2025.md`
- 4 CDN images downloaded to `raw/assets/`
- Appended to: `wiki/sources/source-stripe-legacy-apis.md` (raw_files + Sources API Concepts section)
- No source_count change

## [2026-04-20] ingest | Stripe Payment Intents Migration Guide (docs.stripe.com)

- Raw file: `raw/stripe-payment-intents-migration-2025.md`
- Appended to: `wiki/sources/source-stripe-legacy-apis.md` (raw_files + Migration Guide section)
- No source_count change

## [2026-04-20] ingest | Stripe Legacy APIs (docs.stripe.com)

- Raw files: `raw/stripe-older-apis-2025.md`, `raw/stripe-charges-api-legacy-2025.md`
- New source page: `wiki/sources/source-stripe-legacy-apis.md`
- Updated: `wiki/companies/stripe.md` (source_count 6→7, API Deprecations table, Sources link), `wiki/index.md`

## [2026-04-20] update | Stripe Older APIs deprecation notes (docs.stripe.com)

- Raw file created: `raw/stripe-older-apis-2025.md`
- No source page created (thin content — migration notice only)
- Updated: `wiki/companies/stripe.md` (API Deprecations table added)

## [2026-04-20] ingest | Stripe Manage Products & Prices (docs.stripe.com)

- Raw file created: `raw/stripe-manage-products-prices-2025.md`
- Updated source page: `wiki/sources/source-stripe-products-prices.md`
- No new source page; no source_count change

## [2026-04-20] ingest | Stripe Products & Prices (docs.stripe.com)

- Raw file created: `raw/stripe-products-prices-2025.md`
- New source page: `wiki/sources/source-stripe-products-prices.md`
- Updated: `wiki/companies/stripe.md` (source_count 5→6), `wiki/index.md`

## [2026-04-19] ingest | Stripe Payment Records API (docs.stripe.com)

- Raw file created: `raw/stripe-payment-records-api-2025.md`
- New source page: `wiki/sources/source-stripe-payment-records.md`
- Updated: `wiki/companies/stripe.md` (source_count 4→5), `wiki/index.md`

## [2026-04-19] ingest | Stripe Payment Methods API (docs.stripe.com)

- Raw file created: `raw/stripe-payment-methods-api-2025.md`
- New source page: `wiki/sources/source-stripe-payment-methods.md`
- Updated: `wiki/companies/stripe.md` (source_count 3→4), `wiki/index.md`

## [2026-04-19] ingest | Stripe Checkout Sessions API (docs.stripe.com)

- Raw file created: `raw/stripe-checkout-sessions-api-2025.md`
- New source page: `wiki/sources/source-stripe-checkout-sessions.md`
- Updated: `wiki/companies/stripe.md` (source_count 2→3; added Checkout Sessions section)
- Updated: `wiki/index.md`

## [2026-04-19] ingest | Stripe Setup Intents API (docs.stripe.com)

- Raw file created: `raw/stripe-setup-intents-api-2025.md`
- Updated source page: `wiki/sources/source-stripe-payment-intents.md`
- No new source page; no source_count change

## [2026-04-19] ingest | Stripe Asynchronous Capture (docs.stripe.com)

- Raw file created: `raw/stripe-async-capture-2025.md`
- Updated source page: `wiki/sources/source-stripe-payment-intents.md`
- No new source page; no source_count change

## [2026-04-19] ingest | Stripe Payment Status Updates (docs.stripe.com)

- Raw file created: `raw/stripe-payment-status-updates-2025.md`
- Updated source page: `wiki/sources/source-stripe-payment-intents.md`
- No new source page; no source_count change

## [2026-04-19] ingest | Stripe PaymentIntents API Guide (docs.stripe.com)

- Raw file created: `raw/stripe-payment-intents-api-2025.md`
- Updated source page: `wiki/sources/source-stripe-payment-intents.md`
- No new source page; no source_count change

## [2026-04-19] ingest | Stripe PaymentIntents + SetupIntents Lifecycle (docs.stripe.com)

- Raw file created: `raw/stripe-payment-setup-intents-2025.md`
- New source page: `wiki/sources/source-stripe-payment-intents.md`
- Updated: `wiki/companies/stripe.md` (source_count 1→2; added requires_action + Checkout Sessions note)
- Updated: `wiki/index.md`

## [2026-04-19] ingest | Stripe API Tour (docs.stripe.com) — FIRST STRIPE SOURCE

- Raw file created: `raw/stripe-api-tour-2025.md`
- New company page: `wiki/companies/stripe.md` (source_count: 1)
- New source page: `wiki/sources/source-stripe-api-tour.md`
- Updated concept pages: disputes.md, recurring-payments.md, payment-reconciliation-reporting.md (added [[stripe]] links)
- Updated: `wiki/index.md` (companies + Stripe sources section)

## [2026-04-19] ingest | PayPal Agent Prompt Best Practices (docs.paypal.ai)

- Raw file created: `raw/paypal-agent-prompt-best-practices-2025.md`
- Updated source page: `wiki/sources/source-paypal-agent-toolkit.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal MCP Server Quickstart (docs.paypal.ai)

- Raw file created: `raw/paypal-mcp-quickstart-2025.md`
- CDN images downloaded: `raw/assets/paypal-mcp-create-invoice.png`, `raw/assets/paypal-mcp-cleaning-invoice-confirmation.png`, `raw/assets/paypal-mcp-invoice-sample.png`
- Updated source page: `wiki/sources/source-paypal-agent-toolkit.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal LLM Integration Quickstart (docs.paypal.ai)

- Raw file created: `raw/paypal-llm-integration-quickstart-2025.md`
- Updated source page: `wiki/sources/source-paypal-agent-toolkit.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Agent Tools Reference (docs.paypal.ai)

- Raw file created: `raw/paypal-agent-tools-reference-2025.md`
- Updated source page: `wiki/sources/source-paypal-agent-toolkit.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Agent Toolkit Quickstart (docs.paypal.ai)

- Raw file created: `raw/paypal-agent-toolkit-quickstart-2025.md` (681 lines)
- New source page: `wiki/sources/source-paypal-agent-toolkit.md`
- Updated: `wiki/sources/source-paypal-ai-developer-tools.md` (cross-reference added)
- Updated: `wiki/companies/paypal.md` (source_count 158→159), `wiki/index.md`

## [2026-04-19] ingest | PayPal AI Resources for Developers (docs.paypal.ai)

- Raw file created: `raw/paypal-ai-developer-overview-2025.md`
- New source page: `wiki/sources/source-paypal-ai-developer-tools.md`
- Updated concept: `wiki/concepts/agentic-commerce.md` (added 3-path AI tools table)
- Updated: `wiki/companies/paypal.md` (source_count 157→158), `wiki/index.md`

## [2026-04-19] ingest | PayPal Security Guidelines (docs.paypal.ai)

- Raw file created: `raw/paypal-security-guidelines-2025.md`
- New source page: `wiki/sources/source-paypal-security-guidelines.md`
- Updated concepts: `wiki/concepts/paypal-fraud-risk.md` + `wiki/concepts/paypal-checkout.md`
- Updated: `wiki/companies/paypal.md` (source_count 156→157), `wiki/index.md`

## [2026-04-19] ingest | PayPal Apps, Scopes & Credentials (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-apps-scopes-2025.md`
- Updated source page: `wiki/sources/source-paypal-rest-api-get-started.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal JS SDK v5→v6 Upgrade Guide (docs.paypal.ai)

- Raw file created: `raw/paypal-js-sdk-v5-to-v6-upgrade-2025.md`
- Updated source page: `wiki/sources/source-paypal-js-sdk-v6-setup.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal JS SDK v6 Test & Go Live (docs.paypal.ai)

- Raw file created: `raw/paypal-js-sdk-v6-test-go-live-2025.md`
- Updated source page: `wiki/sources/source-paypal-js-sdk-v6-setup.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal JS SDK v6 Advanced Config (docs.paypal.ai)

- Raw file created: `raw/paypal-js-sdk-v6-advanced-config-2025.md`
- Updated source page: `wiki/sources/source-paypal-js-sdk-v6-setup.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal JS SDK v6 Sandboxed iframe (docs.paypal.ai)

- Raw file created: `raw/paypal-js-sdk-v6-iframe-2025.md` (662 lines)
- Updated source page: `wiki/sources/source-paypal-js-sdk-v6-setup.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal JS SDK v6 Setup Guide (docs.paypal.ai)

- Raw file created: `raw/paypal-js-sdk-v6-setup-2025.md` (528 lines)
- New source page: `wiki/sources/source-paypal-js-sdk-v6-setup.md`
- Updated concept: `wiki/concepts/paypal-checkout.md` (JS SDK v6 details section + source link)
- Updated: `wiki/companies/paypal.md` (source_count 155→156), `wiki/index.md`

## [2026-04-19] ingest | PayPal Error: Validation Error (docs.paypal.ai)

- Raw file created: `raw/paypal-error-validation-error-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Unsupported Payee Currency (docs.paypal.ai)

- Raw file created: `raw/paypal-error-unsupported-payee-currency-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Not Authorized (docs.paypal.ai)

- Raw file created: `raw/paypal-error-not-authorized-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Merchant Not Enabled for Reference Transaction (docs.paypal.ai)

- Raw file created: `raw/paypal-error-merchant-reference-transaction-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Duplicate Transaction (docs.paypal.ai)

- Raw file created: `raw/paypal-error-duplicate-transaction-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Currency Not Allowed (docs.paypal.ai)

- Raw file created: `raw/paypal-error-currency-not-allowed-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Currency Mismatch (docs.paypal.ai)

- Raw file created: `raw/paypal-error-currency-mismatch-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Cannot Pay Self (docs.paypal.ai)

- Raw file created: `raw/paypal-error-cannot-pay-self-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Agreement Already Canceled (docs.paypal.ai)

- Raw file created: `raw/paypal-error-agreement-cancelled-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Unprocessable Entity (docs.paypal.ai)

- Raw file created: `raw/paypal-error-unprocessable-entity-2025.md` (253 lines, 24 sub-codes)
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Error: Resource Not Found (docs.paypal.ai)

- Raw file created: `raw/paypal-error-resource-not-found-2025.md`
- Updated source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md`
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal Orders API Common Errors (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-common-errors-2025.md`
- New source page: `wiki/sources/source-paypal-orders-api-troubleshooting.md` (aggregated — future error pages append here)
- Updated: `wiki/companies/paypal.md` (source_count 154→155), `wiki/index.md`

## [2026-04-19] ingest | PayPal Payment Failures (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-payment-failures-2025.md`
- New source page: `wiki/sources/source-paypal-payment-failures.md`
- Updated concepts: `wiki/concepts/paypal-checkout.md` (webhook events + source link), `wiki/concepts/paypal-subscriptions.md` (intelligent retry, failure codes, webhook events)
- Updated: `wiki/companies/paypal.md` (source_count 153→154), `wiki/index.md`

## [2026-04-19] ingest | PayPal REST API Rate Limiting (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-rate-limiting-2025.md`
- Updated source page: `wiki/sources/source-paypal-rest-api-get-started.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal REST API Handling Responses (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-handling-responses-2025.md`
- Updated source page: `wiki/sources/source-paypal-rest-api-get-started.md` (raw_files + error codes table + Raw Sources)
- No new source page; no source_count change

## [2026-04-19] ingest | PayPal REST API Making Requests (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-making-requests-2025.md`
- Updated source page: `wiki/sources/source-paypal-rest-api-get-started.md` (raw_files + HTTP headers table + Raw Sources)
- No new source page; no source_count change
- Concept audit: no concept page needed (procedural reference + platform-specific headers)

## [2026-04-19] ingest | PayPal REST API Getting Started (docs.paypal.ai)

- Raw file created: `raw/paypal-rest-api-get-started-2025.md`
- New source page: `wiki/sources/source-paypal-rest-api-get-started.md`
- Updated: `wiki/companies/paypal.md` (source_count 152→153)
- Updated: `wiki/index.md`
- Concept audit: no related concept page; content too thin to warrant new concept

## [2026-04-18] ingest | PayPal Agent Ready (docs.paypal.ai)

- Raw file created: `raw/paypal-agent-ready-2025.md`
- New source page: `wiki/sources/source-paypal-agent-ready.md`
- Updated: `wiki/companies/paypal.md` (source_count 151→152)
- Updated: `wiki/index.md`

## [2026-04-18] ingest | PayPal Store Sync Checkout API Spec (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-api-checkout-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-api-spec.md` (raw_files + endpoints table + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync PUT Cart API Spec (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-api-put-cart-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-api-spec.md` (raw_files + endpoints table + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync GET Cart API Spec (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-api-get-cart-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-api-spec.md` (raw_files + endpoints table + Raw Sources)
- No new source page; no source_count change (schemas duplicate POST spec)

## [2026-04-18] ingest | PayPal Store Sync Cart API OpenAPI Spec (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-api-reference-2025.md` (2757 lines)
- New source page: `wiki/sources/source-paypal-store-sync-api-spec.md`
- Updated: `wiki/companies/paypal.md` (source_count 150→151)
- Updated: `wiki/index.md`

## [2026-04-18] ingest | PayPal Store Sync Advanced Use Cases (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-advanced-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync Integration Use Cases (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-use-cases-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync Response Handling (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-response-handling-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources + body response handling section)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync Braintree Integration (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-braintree-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources + body Braintree differences)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync Setup API (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-setup-api-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources + body Cart API section)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync API Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-api-overview-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources + body agentic flow)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync Connect Feed (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-connect-feed-2025.md`
- Updated source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (raw_files + Raw Sources + body ingestion table)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Store Sync Product Catalog (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-product-catalog-2025.md` (293 lines)
- New source page: `wiki/sources/source-paypal-store-sync-product-catalog.md` (includes store-sync-overview raw file)
- Moved `paypal-store-sync-overview-2025.md` from source-paypal-agentic-commerce to new source page
- Updated: `wiki/companies/paypal.md` (source_count 149→150)
- Updated: `wiki/index.md`

## [2026-04-18] ingest | PayPal Store Sync Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-store-sync-overview-2025.md`
- Updated source page: `wiki/sources/source-paypal-agentic-commerce.md` (raw_files + Raw Sources)
- Updated concept page: `wiki/concepts/agentic-commerce.md` (Store Sync eligibility constraints: US/USD/physical goods/Orders v2)
- No new source page; no source_count change

## [2026-04-18] enrich | Update paypal.md for subscriptions/recurring split

- Updated Vault section: [[recurring-payments]] → [[paypal-subscriptions]] link
- Added Key Products section: PayPal Subscriptions & Recurring Payments (Orders API vault path + Subscriptions API)

## [2026-04-18] refactor | Split recurring-payments.md into generic + PayPal-specific concept pages

- Rewrote `wiki/concepts/recurring-payments.md` as generic industry concept: core mechanics, 4 models, stored credentials standard, dunning, SCA, platform comparison table
- Created `wiki/concepts/paypal-subscriptions.md`: Orders API vault path, 8 usage_pattern values, Subscriptions API billing plan, 4 pricing models
- Updated `wiki/index.md` (2 entries)

## [2026-04-18] meta | Update CLAUDE.md with concept page rules

- Phase 2 ingest: added concept page decision table (new topic/product → create; supplementary → update; thin → skip) + audit step + naming reminder
- Query workflow: added concept page trust rule (use as index, not source of truth; verify specifics against raw)
- Lint workflow: added concept staleness/gap check (c), updated scan list to include outdated concept pages

## [2026-04-18] enrich | Update paypal.md with new product sections

- Added Key Products sections: PayPal Payouts, Disputes, Reports & Analytics, Agentic Commerce
- Updated tags to include payouts/disputes/reporting/agentic-commerce

## [2026-04-18] concept | Create and update concept pages for disputes, payouts, agentic commerce, reporting

- Updated: `wiki/concepts/disputes.md` — added CHARGEBACK disambiguation, status transition table, time windows, API actions table, allowed_response_options offer types, 9 dispute reasons, Accelerated Response, sandbox endpoints; updated sources
- Updated: `wiki/concepts/paypal-payouts.md` — currency count discrepancy (20 vs 21), SDK version bump to 1.1.1, REVERSED status, cancel endpoint, API rate limit, updated sources
- Created: `wiki/concepts/agentic-commerce.md` — new concept: inbound/outbound patterns, key technical challenges, current state 2026, PayPal Store Sync + Agent Ready
- Created: `wiki/concepts/payment-reconciliation-reporting.md` — new concept: report types, access methods, Activity Download Report specs, T-codes, reconciliation best practices
- Updated: `wiki/index.md` (2 new concept entries)

## [2026-04-18] ingest | PayPal Agentic Commerce Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-agentic-commerce-overview-2025.md`
- New source page: `wiki/sources/source-paypal-agentic-commerce.md`
- Updated: `wiki/companies/paypal.md` (source_count 148→149)
- Updated: `wiki/index.md`

## [2026-04-18] ingest | PayPal Reports Troubleshooting (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-troubleshooting-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources)
- No new source page (thin content); key facts in Raw Sources line

## [2026-04-18] ingest | PayPal Activity Download Report Fields & Formats (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-fields-formats-2025.md` (1329 lines)
- New source page: `wiki/sources/source-paypal-reports-fields-formats.md`
- Updated: `wiki/companies/paypal.md` (source_count 147→148)
- Updated: `wiki/index.md`

## [2026-04-18] ingest | PayPal Reports Testing (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-testing-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources)
- No new source page (thin content)

## [2026-04-18] ingest | PayPal Reports Automate (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-automate-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources)
- No new source page (thin content); key facts in Raw Sources line

## [2026-04-18] ingest | PayPal Reports Transaction API (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-transaction-api-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources)
- No new source page (thin content); key facts captured in Raw Sources line

## [2026-04-18] ingest | PayPal Reports Dashboard Download (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-dashboard-download-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Reports Get Started (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-get-started-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources + body report types table)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Reports & Analytics How It Works (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-analytics-how-it-works-2025.md`
- Updated source page: `wiki/sources/source-paypal-reports-analytics.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Reports & Analytics Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-reports-analytics-overview-2025.md`
- New source page: `wiki/sources/source-paypal-reports-analytics.md`
- Updated: `wiki/companies/paypal.md` (source_count 146→147)
- Updated: `wiki/index.md`

## [2026-04-18] enrich | PayPal Disputes API source page body

- Updated: `wiki/sources/source-paypal-disputes-api.md`
- Added: CHARGEBACK disambiguation callout (stage ≠ card chargeback; check dispute_channel)
- Added: Status transition table (trigger → status change, deadline rule)
- Expanded: Stage × Status table (added INQUIRY/OPEN and INQUIRY/WAITING_FOR_BUYER_RESPONSE rows)
- Added: allowed_response_options decision tree (make-offer/accept-claim/acknowledge-returned-item types)

## [2026-04-18] ingest | PayPal Disputes Supported File Types (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-file-types-2025.md`
- Updated source page: `wiki/sources/source-paypal-disputes-api.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Disputes API Test Values (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-test-values-2025.md`
- Updated source page: `wiki/sources/source-paypal-disputes-api.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Disputes Reasons & Evidence Reference (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-reasons-evidence-2025.md`
- Updated source page: `wiki/sources/source-paypal-disputes-api.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Disputes Test & Go Live (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-test-go-live-2025.md` (1031 lines)
- Updated source page: `wiki/sources/source-paypal-disputes-api.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] refactor | Split Disputes API into own source page

- Created: `wiki/sources/source-paypal-disputes-api.md`
- Removed `paypal-disputes-api-2025.md` from `source-paypal-disputes-overview.md` raw_files
- Updated: `wiki/companies/paypal.md` (source_count 145→146)
- Updated: `wiki/index.md`, cross-references in both source pages

## [2026-04-18] ingest | PayPal Disputes API Guide (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-api-2025.md` (748 lines)
- Updated source page: `wiki/sources/source-paypal-disputes-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change
- Key: CHARGEBACK in API = PayPal lifecycle stage, not card chargeback; opt-out of inquiry stage available

## [2026-04-18] ingest | PayPal Disputes Resolution Center (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-resolution-center-2025.md`
- Updated source page: `wiki/sources/source-paypal-disputes-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Disputes Setup (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-setup-2025.md`
- Updated source page: `wiki/sources/source-paypal-disputes-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Disputes Choose Integration (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-choose-integration-2025.md`
- Updated source page: `wiki/sources/source-paypal-disputes-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-18] ingest | PayPal Disputes Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-disputes-overview-2025.md`
- CDN images downloaded: `raw/assets/paypal-disputes-internal-flow.png`, `raw/assets/paypal-disputes-external-flow.png`
- New source page: `wiki/sources/source-paypal-disputes-overview.md`
- Updated: `wiki/companies/paypal.md` (source_count 144→145)
- Updated: `wiki/index.md`

## [2026-04-17] ingest | PayPal Payouts Countries & Features (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-countries-features-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change
- Discrepancy flagged: 20 auto-conversion currencies here vs 21 in older page (TWD dropped)

## [2026-04-17] ingest | PayPal Payouts SDK (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-sdk-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change
- Note: Java SDK version bumped to 1.1.1; PHP/.NET dropped from this page

## [2026-04-17] ingest | PayPal Payouts Test Values (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-test-values-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Reports & Transaction Logs (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-reports-logs-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Handle Unclaimed (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-unclaimed-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Cancel/Reverse (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-cancel-reverse-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Track Item Status (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-track-item-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change
- Noted: REVERSED status is new (web-upload only); status count differs from older payment-processing page

## [2026-04-17] ingest | PayPal Payouts AAC (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-aac-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Customize API (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-customize-api-2025.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Web UI Customize (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-web-ui-customize.md`
- Updated source page: `wiki/sources/source-paypal-payouts-overview.md` (raw_files + Raw Sources)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts API Guide (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-api-2025.md`
- CDN image downloaded: `paypal-payouts-api-flow.png`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Large-Batch File Transfer (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-large-batch-2025.md`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- Contradiction flagged: email subject max 255 chars (this doc) vs 256 chars (Web UI doc)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Web UI Guide

- Raw file created: `raw/paypal-payouts-web-ui.md`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Plan Your Integration

- Raw file created: `raw/paypal-payouts-plan.md`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Setup Guide

- Raw file created: `raw/paypal-payouts-setup.md`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Product Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-payouts-product-overview.md`
- CDN image downloaded: `paypal-payouts-how-it-works.png`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payouts Overview (docs.paypal.ai 2025)

- Raw file created: `raw/paypal-payouts-overview-2025.md`
- Appended to existing source page: `wiki/sources/source-paypal-payouts-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | GitHub: paypal-examples/v6-web-sdk-sample-integration

- Cloned repo at commit dd9ef8a53c71d9d2107ad94c23b73b62f9811258
- Stub file created: `raw/github-paypal-v6-samples.md`
- Detail directory: `raw/github-paypal-v6-samples/` (36 files saved)
- Source page created: `wiki/sources/source-github-paypal-v6-samples.md`
- Updated: `wiki/companies/paypal.md` (source_count 143 → 144)
- Index updated
- Temp clone cleaned up

## [2026-04-17] ingest | GitHub: paypal/paypal-js (SDK v6 + React v9)

- Cloned repo at commit ffee35fcf23a510d691931ec237624edbb4762b2
- Stub file created: `raw/github-paypal-js-v6.md`
- Detail directory: `raw/github-paypal-js-v6/` (14 files saved)
- Source page created: `wiki/sources/source-github-paypal-js-v6.md`
- Updated: `wiki/companies/paypal.md` (source_count 142 → 143)
- Index updated
- Temp clone cleaned up

## [2026-04-17] ingest | @paypal/react-paypal-js v9.1.1 npm README

- Raw file created: `raw/npm-react-paypal-js.md` (generated from message content)
- Source page created: `wiki/sources/source-npm-react-paypal-js-v9.md`
- Updated: `wiki/companies/paypal.md` (source_count 141 → 142)
- Index updated

## [2026-04-17] ingest | PayPal Donate SDK

- Raw file created: `raw/paypal-donate-sdk.md`
- Source page created: `wiki/sources/source-paypal-donate-sdk.md`
- Updated: `wiki/companies/paypal.md` (source_count 140 → 141)
- Index updated

## [2026-04-17] ingest | PayPal Invoicing Troubleshooting

- Raw file created: `raw/paypal-invoicing-troubleshoot.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoicing Webhooks (docs.paypal.ai 2025)

- Raw file created: `raw/paypal-invoicing-webhooks-2025.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md` (no new wiki note — content matches existing paypal-invoicing-webhooks.md)
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoicing Test Values

- Raw file created: `raw/paypal-invoicing-test-values.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoicing Use Cases

- Raw file created: `raw/paypal-invoicing-use-cases.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoicing Quickstart (API)

- Raw file created: `raw/paypal-invoicing-quickstart-api.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoicing Quickstart (Dashboard)

- Raw file created: `raw/paypal-invoicing-quickstart-dashboard.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Choose Invoicing Solution

- Raw file created: `raw/paypal-invoicing-choose-solution.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoice Lifecycle and Status Flow

- Raw file created: `raw/paypal-invoicing-lifecycle.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Invoicing Overview (docs.paypal.ai 2025)

- Raw file created: `raw/paypal-invoicing-overview-2025.md`
- Appended to existing source page: `wiki/sources/source-paypal-invoicing-overview.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payment Method Tokens API Testing Guide

- Raw file created: `raw/paypal-payment-method-tokens-test.md`
- Appended to existing source page: `wiki/sources/source-paypal-payment-method-tokens-api.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Payment Method Tokens API (combined cards + PayPal)

- Raw file created: `raw/paypal-payment-method-tokens-api.md`
- Source page created: `wiki/sources/source-paypal-payment-method-tokens-api.md`
- Updated: `wiki/companies/paypal.md` (source_count 139 → 140)
- Index updated

## [2026-04-17] ingest | PayPal Save Cards Without Purchase SDK v6

- Raw file created: `raw/paypal-save-cards-without-purchase-sdk-v6.md`
- CDN images downloaded: `paypal-vault-visa-example.png`, `paypal-save-card-without-purchase.png`
- Appended to existing source page: `wiki/sources/source-paypal-save-cards-js-sdk.md`
- Fixed MD031/MD032 lint warnings in source page
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Save Cards with Purchase SDK v6

- Raw file created: `raw/paypal-save-cards-with-purchase-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-save-cards-js-sdk.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Save Without Purchase SDK v6

- Raw file created: `raw/paypal-save-without-purchase-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-save-payment-method.md`
- Fixed MD031/MD032 lint warnings in source page
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Google Pay SDK v6

- Raw file created: `raw/paypal-googlepay-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-apm-google-pay.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Apple Pay SDK v6

- Raw file created: `raw/paypal-applepay-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-apm-apple-pay.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal 3D Secure SDK v6

- Raw file created: `raw/paypal-3ds-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-card-fields-sdk-v6.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Guest Payments (Standalone Button) SDK v6

- Raw file created: `raw/paypal-guest-payments-sdk-v6.md`
- Source page created: `wiki/sources/source-paypal-guest-payments-sdk-v6.md`
- Updated: `wiki/companies/paypal.md` (source_count 138 → 139)
- Index updated

## [2026-04-17] ingest | PayPal Card Fields SDK v6

- Raw file created: `raw/paypal-card-fields-sdk-v6.md`
- Source page created: `wiki/sources/source-paypal-card-fields-sdk-v6.md`
- Updated: `wiki/companies/paypal.md` (source_count 137 → 138)
- Index updated

## [2026-04-17] ingest | PayPal Fastlane SDK v6 Integration

- Raw file created: `raw/paypal-fastlane-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-fastlane-getting-started.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Venmo SDK v6 Integration

- Raw file created: `raw/paypal-venmo-sdk-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-pay-with-venmo.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Pay Later Upgrade v5→v6

- Raw file created: `raw/paypal-pay-later-upgrade-v6.md`
- Appended to existing source page: `wiki/sources/source-paypal-pay-later.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Pay Later Analytics Logging

- Raw file created: `raw/paypal-pay-later-analytics-logging.md`
- Appended to existing source page: `wiki/sources/source-paypal-pay-later.md`
- No new source page; no source_count change

## [2026-04-17] ingest | PayPal Pay Later Overview (docs.paypal.ai)

- Raw file created: `raw/paypal-pay-later-overview.md`
- 14 CDN images downloaded to `raw/assets/` (paypal-pay-later-{country}-{flow,messaging}.png)
- Appended to existing source page: `wiki/sources/source-paypal-pay-later.md` (raw_files list + body note)
- No new source page created; no source_count change

## [2026-04-17] ingest | PayPal Troubleshoot Common Integration Issues

- Raw file created: `raw/paypal-troubleshoot.md`
- Source page created: `wiki/sources/source-paypal-troubleshoot.md`
- Updated: `wiki/companies/paypal.md` (source_count 136 → 137)
- Index updated

## [2026-04-17] ingest | PayPal Save Payment Method (Vault)

- Raw file created: `raw/paypal-save-payment-method.md`
- Source page created: `wiki/sources/source-paypal-save-payment-method.md`
- Updated: `wiki/companies/paypal.md` (source_count 135 → 136)
- Index updated

## [2026-04-17] ingest | PayPal Split Shipments

- Raw file created: `raw/paypal-split-shipments.md`
- Source page created: `wiki/sources/source-paypal-split-shipments.md`
- Updated: `wiki/companies/paypal.md` (source_count 134 → 135)
- Index updated

## [2026-04-17] ingest | PayPal Extend an Authorization (Reauthorize)

- Raw file created: `raw/paypal-reauthorize.md`
- Source page created: `wiki/sources/source-paypal-reauthorize.md`
- Updated: `wiki/companies/paypal.md` (source_count 133 → 134)
- Index updated

## [2026-04-17] ingest | PayPal Buy Online, Pick Up In Store (BOPIS)

- Raw file created: `raw/paypal-bopis.md`
- Source page created: `wiki/sources/source-paypal-bopis.md`
- Updated: `wiki/companies/paypal.md` (source_count 132 → 133)
- Index updated

## [2026-04-17] ingest | PayPal Authorize and Delay Capture

- Raw file created: `raw/paypal-delayed-capture.md`
- Source page created: `wiki/sources/source-paypal-delayed-capture.md`
- Updated: `wiki/companies/paypal.md` (source_count 131 → 132)
- Index updated

## [2026-04-17] ingest | PayPal Void an Authorized Payment

- Raw file created: `raw/paypal-void-authorization.md`
- Source page created: `wiki/sources/source-paypal-void-authorization.md`
- Updated: `wiki/companies/paypal.md` (source_count 130 → 131)
- Index updated

## [2026-04-17] ingest | PayPal Refund a Payment

- Raw file created: `raw/paypal-refund-payment.md`
- Source page created: `wiki/sources/source-paypal-refund-payment.md`
- Updated: `wiki/companies/paypal.md` (source_count 129 → 130)
- Index updated

## [2026-04-17] ingest | PayPal Payments Quickstart Integration

- Raw file created: `raw/paypal-payments-quickstart.md`
- CDN images downloaded: `paypal-orders-api-standard-flow.png`, `paypal-orders-api-merchant-website-flow.png`, `paypal-orders-api-single-step-buyer-approval.png`
- Source page created: `wiki/sources/source-paypal-payments-quickstart.md`
- Updated: `wiki/companies/paypal.md` (source_count 128 → 129)
- Index updated

## [2026-04-17] ingest | PayPal Standard Payments Overview

- Raw file created: `raw/paypal-standard-payments.md`
- Source page created: `wiki/sources/source-paypal-standard-payments.md`
- Updated: `wiki/companies/paypal.md` (source_count 127 → 128)
- Index updated

## [2026-04-16] ingest | PayPal Payment Links FAQ

- Raw file created: `raw/paypal-payment-links-faq.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, FAQ Highlights section
- Updated: `wiki/concepts/paypal-payment-links.md` — added Key Constraints section
- Key: Venmo sandbox not supported; no link expiration; one-time only; account shipping ignored; locale.x works on script tags too; CSS selector pattern for label hiding

## [2026-04-16] ingest | PayPal Payment Links Troubleshooting

- Raw file created: `raw/paypal-payment-links-troubleshooting.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Troubleshooting section
- Key: same ID/currency only renders first; CSP needs `unsafe-inline` + `*.paypal.com` + `*.paypalobjects.com`; billing address locale fix = locale.x+country.x query params (Payment Links only, affects all buyers); LANG cookie priority over browser locale

## [2026-04-16] ingest | PayPal Payment Links API Use Cases

- Raw file created: `raw/paypal-payment-links-api-use-cases.md` (705 lines)
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, API patterns section
- Key: PROFILE tax/shipping uses merchant's pre-configured PayPal settings; variant-level pricing omits line item unit_amount; customer_notes for custom checkout fields; secondary variants are selection-only

## [2026-04-16] ingest | PayPal Payment Links API

- Raw file created: `raw/paypal-payment-links-api.md` (690 lines, full request/response examples)
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Payment Links API section
- Updated: `wiki/concepts/paypal-payment-links.md` — added API Details section
- Key: PLB-* ID format; payment_link in links[rel=payment_link]; PUT is full replace; must enable "Payment Links & Buttons" in app credentials; pagination via page_size+page_token

## [2026-04-16] ingest | PayPal Payment Links — Inventory, Variants & Fees

- Raw file created: `raw/paypal-payment-links-inventory-variants.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Inventory/Variants/Fees section
- Key: quantity limit = One set price only; up to 3 variants × 10 options each; handling fee is flat per-transaction regardless of quantity; tax-inclusive = include in item price

## [2026-04-16] ingest | PayPal Payment Links — Customize Checkout

- Raw file created: `raw/paypal-payment-links-customize-checkout.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Customization Settings section
- Key: stacked = all existing, no custom colors; single = new only, custom colors OK; cart = all existing; auto-return scope differs (sitewide for cart, per-link for payment links/buy buttons); cart buttons auto-generate link+QR

## [2026-04-16] ingest | PayPal Payment Links — Shopping Cart Button

- Raw file created: `raw/paypal-payment-links-shopping-cart.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Shopping Cart Button Integration section
- Key: both buttons required together; View Cart is sitewide (Part 1 head + Part 2 nav); Add to Cart per product; Settings mid-build loses unsaved changes

## [2026-04-16] ingest | PayPal Payment Links — Buy Button

- Raw file created: `raw/paypal-payment-links-buy-button.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Buy Button Integration section
- Key: stacked = 2-part HTML / 3-part React; single = 1 snippet; config is server-side; currency code change requires new button code

## [2026-04-16] ingest | PayPal Payment Links — Share

- Raw file created: `raw/paypal-payment-links-share.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Share & QR Code section
- Key: QR code never expires but tied to the link (delete link → expiration page); payment methods are country/eligibility-dependent

## [2026-04-16] ingest | PayPal Payment Links — Create Payment Link

- Raw file created: `raw/paypal-payment-links-create.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Create Payment Link section
- Key: fixed vs customer-set pricing; Label for Invoice ID for customer-set price; auto-return URL must be publicly accessible

## [2026-04-16] ingest | PayPal Payment Links — Choose Integration Option

- Raw file created: `raw/paypal-payment-links-choose-integration.md`
- Updated: `wiki/sources/source-paypal-payment-links-overview.md` — added raw file, Integration Options section
- Updated: `wiki/concepts/paypal-payment-links.md` — added Integration Options section with API scope callout
- Key: API supports payment links only — buy/cart buttons are dashboard-only; API for high-volume/dynamic; UI Editor for low-medium volume

## [2026-04-16] ingest | PayPal Payment Links and Buttons Overview

- Raw file created: `raw/paypal-payment-links-overview.md`
- Created: `wiki/sources/source-paypal-payment-links-overview.md`
- Created: `wiki/concepts/paypal-payment-links.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 126 → 127
- Updated: `wiki/index.md` — added concept + source entries
- Source: docs.paypal.ai (newer docs domain)
- Key: 4 no-code options; Invoicing adds ACH + partial payments + reminders but is customer-specific; Payment Links are reusable/anyone

## [2026-04-16] ingest | Log in with PayPal Upgrade Options

- Raw file created: `raw/paypal-login-with-paypal-upgrade.md`
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file, Legacy Migration section
- Key: pre-2018 apps replace /connect with /signin/authorize; OpenID Connect recommended for new apps; legacy works but no new features

## [2026-04-16] ingest | GitHub paypal/PayPal-PHP-Server-SDK

- Cloned repo at commit f9aa309; saved 16 files to `raw/github-paypal-php-server-sdk/`
- Created stub: `raw/github-paypal-php-server-sdk.md`
- Created: `wiki/sources/source-github-paypal-php-server-sdk.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 125 → 126
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: PHP-specific: built-in retry/backoff (default retries on 408/413/429/500+), ProxyConfigurationBuilder, builder pattern init; same 5 controllers as TypeScript SDK

## [2026-04-16] ingest | GitHub paypal/paypal-applepay-components

- Cloned repo at commit 258fa15; saved 8 files to `raw/github-paypal-applepay-component/`
- Created stub: `raw/github-paypal-applepay-component.md`
- Created: `wiki/sources/source-github-paypal-applepay-component.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 124 → 125
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: validateMerchant session is base64-encoded (atob decode); countryCode auto-uppercased (Apple sends lowercase); partner attribution header sent; productFlow="CUSTOM_DIGITAL_WALLET"

## [2026-04-16] ingest | GitHub paypal/paypal-googlepay-component

- Cloned repo at commit 513783d; saved 8 files to `raw/github-paypal-googlepay-component/`
- Created stub: `raw/github-paypal-googlepay-component.md`
- Created: `wiki/sources/source-github-paypal-googlepay-component.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 123 → 124
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: uses GraphQL (not REST); productFlow hardcoded as "CUSTOM_DIGITAL_WALLET"; billingAddress injected into paymentMethodData before send; 3DS via ZalgoPromise; liabilityShift="UNKNOWN" on cancel/close/error

## [2026-04-16] ingest | GitHub paypal/PayPal-TypeScript-Server-SDK

- Cloned repo at commit ff27fa8; saved 16 files to `raw/github-paypal-ts-server-sdk/`
- Created stub: `raw/github-paypal-ts-server-sdk.md`
- Created: `wiki/sources/source-github-paypal-ts-server-sdk.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 122 → 123
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: 5 controllers (Orders/Payments/Vault/Subscriptions/TxSearch); all return `ApiResponse<T>`; paypalRequestId mandatory for single-step creates with payment source; paypalMockResponse for sandbox negative testing

## [2026-04-16] ingest | GitHub paypal/paypal-sdk-logos

- Cloned repo at commit bb24f9b; saved 4 source files + 117 SVGs from cdn/2.3.3/ to `raw/github-paypal-sdk-logos/`
- Created stub: `raw/github-paypal-sdk-logos.md`
- Created: `wiki/sources/source-github-paypal-sdk-logos.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 121 → 122
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: CDN URL pattern `https://www.paypalobjects.com/js-sdk-logos/2.3.3/{method}-{color}.svg`; 37+ payment methods; LOGO_COLOR constants; local SVG copies in raw/

## [2026-04-16] ingest | GitHub paypal/paypal-rest-api-specifications

- Cloned repo at commit 90e8041; saved 14 files (README + 13 OpenAPI specs) to `raw/github-paypal-rest-api-specs/`
- Created stub: `raw/github-paypal-rest-api-specs.md`
- Created: `wiki/sources/source-github-paypal-rest-api-specs.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 120 → 121
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: 13 OpenAPI 3.0.3 specs; authoritative schema reference for field-level detail not in prose docs; supports codegen (Java, TypeScript/Node)

## [2026-04-16] ingest | GitHub paypal/postman-collections

- Cloned repo at commit ee698700; saved 9 files to `raw/github-paypal-postman-collections/`
- Created stub: `raw/github-paypal-postman-collections.md`
- Created: `wiki/sources/source-github-paypal-postman-collections.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 119 → 120
- Updated: `wiki/index.md` — added source entry
- Cleaned up temp clone
- Key: fork from postman.com/paypal (not import JSON); paypal-postman-lib handles OAuth/debug ID/JWT/auth assertion; 3 collections cover full API surface including vault flows, FXaaS, partner APIs

## [2026-04-17] analysis | PayPal Pay Later Multi-Country Integration Guide (US, FR, GB, IT, ES)

- Created: `wiki/analyses/analysis-paypal-pay-later-multi-country-integration-guide.md`
- Coverage: 5 countries (US/FR/GB/IT/ES); per-country Pay Later products table; native vs cross-border merchant scenarios; `buyerCountry`/`data-pp-buyercountry` for cross-border; `enable-funding=paylater` required for non-US; standalone Pay Later button + message; radio button payment wall with `isEligible()` gating; `contextualComponents: 'PAY_LATER_BUTTON'`; per-country sandbox `buyer-country` URLs; cross-border quick reference matrix
- Sources: [[source-paypal-pay-later]], [[source-paypal-checkout-standalone-buttons]], [[source-paypal-checkout-messaging-with-buttons]]

## [2026-04-16] analysis | PayPal Pay Later CA Integration Guide

- Created: `wiki/analyses/analysis-paypal-pay-later-ca-integration-guide.md`
- Coverage: CA Pay Later (Pay in 4, CAD $30–$1,500, biweekly); `enable-funding=paylater` required; bilingual `locale` (SDK) + `data-pp-language` (message); React `resetOptions` for language switching; sandbox `buyer-country=CA`; radio wall pattern cross-reference
- Sources: [[source-paypal-pay-later]]

## [2026-04-16] ingest | Log in with PayPal Button Design Guide

- Raw file created: `raw/paypal-login-with-paypal-button-design.md`
- 12 images downloaded to `raw/assets/paypal-login-*.png`; CDN URLs rewritten
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file, Button Design section
- Key: #0070BA/#EEEEEE brand colors; pill shape preferred; icon must match button color; in-context trust messaging examples

## [2026-04-16] ingest | Log in with PayPal Button Placement

- Raw file created: `raw/paypal-login-with-paypal-button-placement.md`
- Images downloaded: `raw/assets/paypal-login-generic-login.png`, `raw/assets/paypal-login-set-preferences.png`; CDN URLs rewritten
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file and Raw Sources entry
- Key: two placements — login/registration page (primary) and payment preferences page (for payouts configuration flows)

## [2026-04-16] ingest | Log in with PayPal Reference (Scopes)

- Raw file created: `raw/paypal-login-with-paypal-reference.md`
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file, full scope map table
- Updated: `wiki/concepts/paypal-login-with-paypal.md` — expanded scopes section
- Key: 5 scopes; address covers all 5 address fields; paypalattributes covers both verification status and payer ID

## [2026-04-16] ingest | Log in with PayPal Best Practices

- Raw file created: `raw/paypal-login-with-paypal-best-practices.md`
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file, Best Practices section
- Updated: `wiki/concepts/paypal-login-with-paypal.md` — added Best Practices section
- Key: don't disconnect on logout; anti-spam prohibition on auto-newsletter; always show editable confirmation page; PayPal as default payment for SSO users

## [2026-04-16] ingest | Log in with PayPal Build Button

- Raw file created: `raw/paypal-login-with-paypal-build-button.md`
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file, Build Button section
- Key: do not self-host button image (CDN link only); openid always required in scope; redirect_uri must be URL-encoded and exact match; fullPage omit=mini/true=full

## [2026-04-16] ingest | Log in with PayPal Generate Button

- Raw file created: `raw/paypal-login-with-paypal-generate-button.md` (generated from pasted content)
- Updated: `wiki/sources/source-paypal-login-with-paypal.md` — added raw file, Generate Button Parameters table
- Updated: `wiki/concepts/paypal-login-with-paypal.md` — added authend/nonce gotchas
- Key: authend omitted for live (not "production"); nonce controls mini vs parent browser redirect

## [2026-04-16] ingest | Log in with PayPal Integration Guide

- Raw file created: `raw/paypal-login-with-paypal-integrate.md`
- Image downloaded: `raw/assets/paypal-login-token-flow.png`; CDN URL rewritten
- Created: `wiki/sources/source-paypal-login-with-paypal.md`
- Created: `wiki/concepts/paypal-login-with-paypal.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 118 → 119
- Updated: `wiki/index.md` — added concept + source entries
- Key: 8h token expiry + refresh pattern; payer ID scope required for payouts; live app review typically weeks; Privacy/User agreement URLs required for go-live

## [2026-04-16] ingest | PayPal Payouts FAQ

- Raw file created: `raw/paypal-payouts-faq.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, FAQ Highlights section; flagged country count discrepancy (156 vs 96)
- Key: recipients pay no fees; $20k limit raiseable; ARS/BRL/MYR no conversion; cancel = unclaimed only; unconfirmed email blocks payment

## [2026-04-16] ingest | PayPal Payouts Troubleshooting

- Raw file created: `raw/paypal-payouts-troubleshooting.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Troubleshooting section
- Key: no reversal for wrong email/phone — must wait 30 days or resend; no programmatic fix available

## [2026-04-16] ingest | PayPal Payouts Fees

- Raw file created: `raw/paypal-payouts-fees.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Fees section
- Updated: `wiki/concepts/paypal-payouts.md` — added Fees section
- Key: ~2% variable + country cap; $20k individual max; batch total unlimited; account must hold amount + fees

## [2026-04-16] analysis | PayPal Radio Button Payment Wall

- Created: `wiki/analyses/analysis-paypal-radio-button-payment-wall.md`
- Coverage: PayPal + Pay Later as separate radio rows; `isEligible()` gates both radio row visibility and button render; `paypal.Marks()` for logos; shared `createOrder`/`onApprove` helpers; pre-select first eligible row; Pay Later localisation table; `enable-funding` vs `isEligible()` distinction
- Sources: [[source-paypal-checkout-standalone-buttons]], [[source-paypal-checkout-display-payment-methods]], [[source-paypal-checkout-display-funding-source]]

## [2026-04-16] ingest | PayPal Payouts Payment Processing

- Raw file created: `raw/paypal-payouts-payment-processing.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Payment Processing & Payout Record Statuses section
- Updated: `wiki/concepts/paypal-payouts.md` — added Payment Processing section
- Key: instant for existing accounts; 30-day unclaimed window; Failed/Denied = no funds deducted; Unclaimed vs Returned distinction

## [2026-04-16] ingest | PayPal Payouts Country & Feature Support

- Raw file created: `raw/paypal-payouts-country-feature.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Country & Feature Support section
- Updated: `wiki/concepts/paypal-payouts.md` — added Country Support section
- Key: 96 countries; India/Mexico receive-only (merchant cannot send); China code is C2 not CN; Colombia/Monaco cross-border only

## [2026-04-16] ingest | PayPal Payouts Currency Conversion

- Raw file created: `raw/paypal-payouts-currency-conversion.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Currency Conversion section
- Updated: `wiki/concepts/paypal-payouts.md` — added Currency Conversion section
- Key: 21 auto currencies; HUF/JPY/TWD are zero-digit; 6 Asian exclusions; 32 Caribbean/LatAm USD-only; Brazil BRL in-country only; Malaysia MYR cross-border blocked

## [2026-04-16] ingest | PayPal Payouts Webhook Events

- Raw file created: `raw/paypal-payouts-webhooks.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Webhook Events section
- Updated: `wiki/concepts/paypal-payouts.md` — added Webhooks section
- Key: 11 events (3 batch + 8 item); PAYOUTSBATCH webhooks have no item info — must follow HATEOAS links

## [2026-04-16] ingest | GitHub paypal/Payouts-PHP-SDK

- Cloned repo at commit 3c102e0; saved 11 key files to `raw/github-paypal-payouts-php-sdk/`
- Created stub: `raw/github-paypal-payouts-php-sdk.md`
- Created: `wiki/sources/source-github-paypal-payouts-php-sdk.md`
- Updated: `wiki/companies/paypal.md` — source link added, source_count 117 → 118
- Updated: `wiki/index.md` — added source entry
- Key: 4 request classes (Post/Get/ItemGet/ItemCancel); PayPalHttpClient + SandboxEnvironment pattern; HttpException for error handling; PHP 5.6+, TLS 1.2 required
- Cleaned up temp clone

## [2026-04-16] ingest | PayPal Payouts SDK

- Raw file created: `raw/paypal-payouts-sdk.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Payouts REST SDK section
- Updated: `wiki/concepts/paypal-payouts.md` — added REST SDK section
- Key: Java/PHP/Python/.NET; auto-handles OAuth; SandboxEnvironment vs LiveEnvironment pattern

## [2026-04-16] ingest | PayPal Payouts to Venmo

- Raw file created: `raw/paypal-payouts-venmo.md`
- Images downloaded: `raw/assets/paypal-payouts-venmo-flow.png`, `raw/assets/paypal-payouts-venmo-csv-example.png`; CDN URLs rewritten
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Payouts to Venmo section
- Updated: `wiki/concepts/paypal-payouts.md` — added Venmo Payouts section
- Key: US only; USER_HANDLE is new; recipient_wallet is "Venmo" (capital V not all-caps); note required

## [2026-04-16] ingest | PayPal Payouts Log in with PayPal (AAC)

- Raw file created: `raw/paypal-payouts-login-with-paypal.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, AAC section
- Updated: `wiki/concepts/paypal-payouts.md` — added AAC section
- Key: payer IDs most reliable recipient identifier; 2-step server-side OAuth; account manager required to enable

## [2026-04-16] ingest | PayPal Payouts Settlement & Transaction Detail Reports

- Raw file created: `raw/paypal-payouts-settlement-transaction-reports.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Settlement & Transaction Detail Reports section with T-codes table
- Key: approved merchants only; 6 T-codes; T1503→T1105 hold lifecycle; declined payments excluded from both reports; FTP access also available

## [2026-04-16] ingest | PayPal Payouts View Transaction Activities

- Raw file created: `raw/paypal-payouts-view-transaction-activities.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Transaction Activity Error Codes section (key entries highlighted)
- Key: 42 error codes; RECEIVER_UNREGISTERED/UNCONFIRMED 30-day claim window; UNVERIFIED_RECIPIENT_NOT_SUPPORTED means account restricted to verified recipients; BatchLog.txt for details

## [2026-04-16] ingest | PayPal Payouts Search Transactions

- Raw file created: `raw/paypal-payouts-search-transactions.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Reporting section
- Key: Transaction Finder uses "Mass payments" filter; Activities Download covers up to 3 years of history

## [2026-04-16] ingest | PayPal Payouts Reports Index

- Raw file created: `raw/paypal-payouts-reports.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file and Raw Sources entry
- Note: navigation-only page; 3 report types: search transactions, view activity, Settlement and Transaction Details

## [2026-04-16] ingest | PayPal Payouts Web Customize

- Raw file created: `raw/paypal-payouts-web-customize.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Payouts Web Customization section
- Key: currency conversion preview before send; CSV/TXT activity export with exchange rates; maker-checker approval (one user cannot initiate + approve)

## [2026-04-16] ingest | PayPal Payouts Web

- Raw file created: `raw/paypal-payouts-web.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Payouts Web section with 10-column CSV table
- Updated: `wiki/concepts/paypal-payouts.md` — added Payouts Web section
- Key: 5k limit (vs 15k API / unlimited Large Batch); note max 400 chars (vs 1000 Large Batch); hold until Processed; not self-serve

## [2026-04-16] ingest | PayPal Payouts File Validation Errors

- Raw file created: `raw/paypal-payouts-file-validation-errors.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, error code list, EMAIL_SUBJECT limit discrepancy callout (256 vs 255)

## [2026-04-16] ingest | PayPal Payouts Large Batch

- Raw file created: `raw/paypal-payouts-large-batch.md`
- Image downloaded: `raw/assets/paypal-payouts-flow-sftp.svg`; CDN URL rewritten
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Large Batch section
- Updated: `wiki/concepts/paypal-payouts.md` — added Large Batch section
- Key: >15k payouts; 500k records/part; ACK/NACK/DUPS; Final report at 31 days; unclaimed returned at 30 days; PURPOSE field with 9 values

## [2026-04-16] ingest | PayPal Payouts Test & Go Live

- Raw file created: `raw/paypal-payouts-test-go-live.md` (generated from pasted content)
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Testing & Go Live section with error codes table
- Key: POST rate limit 400; webhook failed payouts have no error object (must GET); go-live = URL swap + credential swap; TRANSACTION_DECLINED_BY_TRAVEL_RULE and CIP_NOT_VERIFIED notable error codes

## [2026-04-16] ingest | PayPal Payouts API Customize

- Raw file created: `raw/paypal-payouts-customize-api.md` (generated from pasted content)
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, API Customization section
- Updated: `wiki/concepts/paypal-payouts.md` — added idempotency & deduplication section
- Key: 30-day sender_batch_id dedup window; simultaneous same-header requests → second fails; currency_conversion response shape

## [2026-04-16] ingest | PayPal Payouts API Integration

- Raw file created: `raw/paypal-payouts-integrate-api.md`
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, API Integration section
- Updated: `wiki/concepts/paypal-payouts.md` — added API integration details
- Key: 15k items per call max; one currency per batch; recipient_type precedence (item > batch); VENMO requires U.S. mobile + note; poll payout_batch_id for item status

## [2026-04-16] ingest | PayPal Standard Payouts

- Raw file created: `raw/paypal-payouts-standard.md`
- Images downloaded: `raw/assets/paypal-payouts-paypal-flow.svg`, `raw/assets/paypal-payouts-venmo-flow.svg`; CDN URLs rewritten
- Updated: `wiki/sources/source-paypal-payouts-overview.md` — added raw file, Standard Payouts Detail section
- Updated: `wiki/concepts/paypal-payouts.md` — expanded Standard tier with prerequisites, integration options, Venmo constraints, currency flexibility
- Key: 24 currencies (not "20+" as overview says); access requires approval; 3 integration modes (API/FTP/web); Venmo US+USD only

## [2026-04-16] ingest | PayPal Payouts Overview

- Raw file created: `raw/paypal-payouts-overview.md`
- Image downloaded: `raw/assets/paypal-checkmark.png` (internal.paypalinc.com); all 18 table references rewritten
- Created: `wiki/sources/source-paypal-payouts-overview.md`
- Created: `wiki/concepts/paypal-payouts.md` — Standard vs Advanced tiers, payment rails, use cases
- Updated: `wiki/companies/paypal.md` — source link added, source_count 116 → 117
- Updated: `wiki/index.md` — added paypal-payouts concept + source entries
- Key: Standard = 96 countries / 20+ currencies / self-serve; Advanced = 240+ countries / 50+ currencies / enterprise + bank/card/check/cash rails + 1099 reporting

## [2026-04-16] ingest | PayPal Disputes Lifecycle Reference

- Raw file created: `raw/paypal-disputes-lifecycle-reference.md`
- Image downloaded: `raw/assets/paypal-disputes-state-machine.svg`; CDN URL rewritten in raw file
- Updated: `wiki/sources/source-paypal-customer-disputes.md` — added raw file, Lifecycle Stages Reference section with status→actions map and stage→actions table
- Updated: `wiki/concepts/disputes.md` — added 20-day inquiry window
- Key: 20-day inquiry window; full status→actions map (OPEN/WAITING_FOR_BUYER/WAITING_FOR_SELLER/UNDER_REVIEW/RESOLVED); buyer can also accept-offer, deny-offer, cancel, change-reason (not in earlier docs)

## [2026-04-16] ingest | PayPal Disputes Webhooks

- Raw file created: `raw/paypal-disputes-webhooks.md`
- Updated: `wiki/sources/source-paypal-customer-disputes.md` — added raw file to frontmatter, Raw Sources, and Webhook Payload Schema section
- Key: full webhook payload field reference; 4 offer types; 21 evidence types; dispute_channel (INTERNAL vs EXTERNAL); response due date consequences; PROBLEM_WITH_REMITTANCE reason code not in integration guide (flagged)

## [2026-04-16] ingest | PayPal Disputes FAQ

- Raw file created: `raw/paypal-disputes-faq.md`
- Updated: `wiki/sources/source-paypal-customer-disputes.md` — added raw file to frontmatter, Raw Sources, and FAQ Highlights section
- Updated: `wiki/concepts/disputes.md` — expanded lifecycle stages (full 4-stage order, escalation eligibility)
- Key: merchant cannot see customer evidence; one dispute per transaction max; UNAUTHORISED → no escalation; dispute_outcome value table; full lifecycle INQUIRY→CHARGEBACK→PRE_ARBITRATION→ARBITRATION

## [2026-04-16] ingest | PayPal Disputes Acceptance Test Criteria

- Raw file created: `raw/paypal-disputes-acceptance-tests.md`
- Updated: `wiki/sources/source-paypal-customer-disputes.md` — added raw file to frontmatter, Raw Sources, and Acceptance Test Criteria section (34 scenarios)
- Updated: `wiki/concepts/disputes.md` — flagged document size contradiction
- Key: seller opt-in/out determines INQUIRY vs CHARGEBACK starting stage; NR disputes allow REFUND offer only; partial refund < dispute amount triggers customer consent email; HATEOAS links gate all actions
- Contradiction flagged: acceptance tests say 10 MB total / 5 MB per file; integration guide (newer) says 50 MB / 10 MB

## [2026-04-16] ingest | PayPal Disputes Testing

- Raw file created: `raw/paypal-disputes-testing.md`
- Updated: `wiki/sources/source-paypal-customer-disputes.md` — added raw file to frontmatter, Raw Sources, and Negative Testing section
- Key: ERRDIS0xx trigger IDs for 9 API actions; test values are case sensitive

## [2026-04-16] ingest | PayPal Disputes Integration Guide

- Raw file created: `raw/paypal-disputes-integration-guide.md`
- Updated: `wiki/sources/source-paypal-customer-disputes.md` — added raw file to frontmatter + expanded body (lifecycle stages, offer types, 9 dispute reasons + evidence, document constraints, sandbox setup, appeal outcomes)
- Updated: `wiki/concepts/disputes.md` — added lifecycle stages, evidence types, status transitions
- Updated: `wiki/companies/paypal.md` — source_count 116 → 117
- Key: 9 dispute reasons each with specific evidence requirements; sandbox buyer-side setup requires JWT assertion; appeal win → T0805 settlement entry

## [2026-04-16] rename + new concept | apple-pay → paypal-apple-pay; create paypal-google-pay

- Renamed: `wiki/concepts/apple-pay.md` → `wiki/concepts/paypal-apple-pay.md`
- Updated wikilinks in: `wiki/sources/source-paypal-apm-apple-pay.md`, `wiki/index.md`
- Created: `wiki/concepts/paypal-google-pay.md` — synthesized from existing source-paypal-apm-google-pay
- Updated: `wiki/index.md` — added paypal-google-pay entry, updated apple-pay entry

## [2026-04-16] ingest | PayPal Customer Disputes

- Raw file created: `raw/paypal-customer-disputes.md`
- Images downloaded: `raw/assets/paypal-disputes-flow-marketplace.svg`, `raw/assets/paypal-disputes-flow-bank.svg`
- Created: `wiki/sources/source-paypal-customer-disputes.md`
- Created: `wiki/concepts/disputes.md` — disputes & chargebacks concept page
- Updated: `wiki/companies/paypal.md` — added source link, source_count 115 → 116
- Updated: `wiki/index.md` — added disputes concept + source entries
- Key: two dispute paths (Resolution Center direct vs bank chargeback); Disputes API covers full lifecycle (list/view/message/offer/escalate/evidence/accept/appeal)

## [2026-04-15] ingest | PayPal Subscriptions — Sell on social media

- Raw file created: `raw/paypal-subscriptions-sell-social.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added sell-on-social detail + raw file entry; all 12 customization capabilities now fully documented
- Updated: `wiki/log.md`
- Key: no-code path via dashboard link; Facebook/Instagram/Twitter/email/SMS; 6-month link validity

## [2026-04-15] ingest | PayPal Subscriptions — Update plan pricing

- Raw file created: `raw/paypal-subscriptions-update-pricing.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added update pricing detail + raw file entry
- Updated: `wiki/log.md`
- Key: 10-day notice to existing subscribers; grace period if next cycle within 10 days; `billing_cycle_sequence` targets specific billing cycles

## [2026-04-15] ingest | FraudNet — Payloads reference

- Raw file created: `raw/paypal-fraudnet-payloads-reference.md`
- Updated: `wiki/sources/source-paypal-fraudnet.md` — added payload structure table + raw file entry
- Updated: `wiki/concepts/paypal-fraud-risk.md` — added payload summary to FraudNet section
- Updated: `wiki/log.md`
- Key: 4 payloads (P1 browser fingerprint, P2 plugins/GPU/perf timing, P3 IPv6/mouse, w typing speed); correlationId=f=CMID=PAYPAL-CLIENT-METADATA-ID

## [2026-04-15] ingest | FraudNet — Configuration parameters

- Raw file created: `raw/paypal-fraudnet-parameters.md`
- Updated: `wiki/sources/source-paypal-fraudnet.md` — added parameter details + raw file entry
- Updated: `wiki/log.md`
- Key: only f+s required; s format MERCHANT_NAME_FLOW_NAME; mm (mouse) + ts (typing speed/bot detection); 11 params total

## [2026-04-15] ingest | FraudNet — Integration guide

- Raw file created: `raw/paypal-fraudnet-integrate.md`
- Updated: `wiki/sources/source-paypal-fraudnet.md` — added 3-part integration section + raw file entry
- Updated: `wiki/concepts/paypal-fraud-risk.md` — added FraudNet integration specifics
- Updated: `wiki/log.md`
- Key: mandatory fncls value; CMID = f param = PAYPAL-CLIENT-METADATA-ID header; CSP: c.paypal.com + b.stats.paypal.com

## [2026-04-15] concept | PayPal Fraud & Risk Stack

- Concept page created: `wiki/concepts/paypal-fraud-risk.md`
- Covers full risk stack: FraudNet (web) + Magnes (mobile) → Risk Services → FP / FPA / Chargeback Protection
- Updated: `wiki/index.md`, `wiki/sources/source-paypal-fraudnet.md`, `wiki/sources/source-paypal-magnes.md` — linked to new concept
- Updated: `wiki/log.md`

## [2026-04-15] ingest | PayPal FraudNet (Web Risk)

- Raw file created: `raw/paypal-fraudnet-overview.md`
- Source summary created: `wiki/sources/source-paypal-fraudnet.md`
- Updated: `wiki/companies/paypal.md` — added source link, bumped source_count to 115
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: browser-only JS library; embed snippet + custom API header; web counterpart to Magnes

## [2026-04-15] ingest | PayPal Magnes — Android v5.5.1 AAR (binary inspection)

- Raw stub created: `raw/paypal-magnes-android-551-aar.md`
- Detail directory created: `raw/magnes-android-551/` (AndroidManifest, aar-metadata, 7 javap output files)
- Updated: `wiki/sources/source-paypal-magnes.md` — added Android binary inspection section
- Updated: `wiki/log.md`
- Key: minSdkVersion 16; SIMILITY+VENMO match iOS; disableBeacon undocumented; telemetry APIs; `getPaypalClientMetaDataId` exact casing

## [2026-04-15] ingest | PayPal Magnes — Android v5.5.1 Release Notes

- Raw file created: `raw/paypal-magnes-android-551-release-notes.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added Android v5.5.1 section + raw file entry
- Updated: `wiki/log.md`
- Key: setHasUserLocationConsent(boolean) defaults false; 10 location-gated fields; Google policy already enforced

## [2026-04-15] ingest | PayPal Magnes — iOS v5.5.0 XCFramework (binary inspection)

- Raw stub created: `raw/paypal-magnes-ios-550-xcframework.md`
- Detail directory created: `raw/magnes-ios-550/` (11 files: headers, swiftinterface, abi.json, PrivacyInfo, plists)
- Updated: `wiki/sources/source-paypal-magnes.md` — added binary inspection findings section
- Updated: `wiki/log.md`
- Key discrepancies: DEFAULT=19 (not -1), SIMILITY=17+VENMO=18 undocumented, disableBeacon param, iOS 12 min (not 11), undocumented telemetry APIs

## [2026-04-15] ingest | PayPal Magnes — iOS v5.5.0 Release Notes

- Raw file created: `raw/paypal-magnes-ios-550-release-notes.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added v5.5.0 release notes section + raw file entry
- Updated: `wiki/log.md`
- Key: Apple Privacy Manifest compliance; 3 deprecated fields; no update for JS SDK integrations

## [2026-04-15] ingest | PayPal Magnes — Sample Payloads

- Raw file created: `raw/paypal-magnes-sample-payloads.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added sample payload findings + raw file entry
- Updated: `wiki/log.md`
- Key: undocumented fields pairing_id + pm; vpn_setting casing inconsistency; iOS app_id "com.paypal.Dyson" confirms codename

## [2026-04-15] ingest | PayPal Magnes — Payload Parameters

- Raw file created: `raw/paypal-magnes-payload-parameters.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added ~60-parameter payload table + raw file entry
- Updated: `wiki/log.md`
- Key: page is login-gated but table visible; Android-only vs iOS-only vs shared fields; conf_url reveals internal dyson_config JSON URLs

## [2026-04-15] ingest | PayPal Magnes — Reference index

- Raw file created: `raw/paypal-magnes-reference.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added raw file entry
- Updated: `wiki/log.md`

## [2026-04-15] ingest | PayPal Magnes — iOS Objective-C Integration

- Raw file created: `raw/paypal-magnes-ios-objc.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added iOS Obj-C detail + raw file entry
- Updated: `wiki/log.md`
- Key: PPRMOCMagnesSDK singleton; libPPRiskMagnesOC.a; separate collect vs collectAndSubmit; numeric MagnesSource values; `setEnviroment` typo in source

## [2026-04-15] ingest | PayPal Magnes — Android Integration

- Raw file created: `raw/paypal-magnes-android.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added Android detail section + raw file entry
- Updated: `wiki/log.md`
- Key: MagnesSDK singleton; 8 optional permissions; simple/advanced setup; MagnesSource (PAYPAL/EBAY/BRAINTREE/DEFAULT); collectAndSubmit; MagnesResult

## [2026-04-15] ingest | PayPal Magnes — Integration index

- Raw file created: `raw/paypal-magnes-integrate.md`
- Updated: `wiki/sources/source-paypal-magnes.md` — added 3 integration platforms + raw file entry
- Updated: `wiki/log.md`

## [2026-04-15] ingest | PayPal Magnes (Mobile Risk)

- Raw file created: `raw/paypal-magnes-overview.md`
- Images downloaded to `raw/assets/`: paypal-magnes-payment-model.svg, paypal-magnes-risk-flow.svg
- Source summary created: `wiki/sources/source-paypal-magnes.md`
- Updated: `wiki/companies/paypal.md` — added source link, bumped source_count to 114
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: limited-release mobile fingerprinting SDK; PayPal-Client-Metadata-Id bridge; formerly "Dyson"; FraudNet is web equivalent

## [2026-04-15] ingest | PayPal Invoicing — Webhooks

- Raw file created: `raw/paypal-invoicing-webhooks.md`
- Updated: `wiki/sources/source-paypal-invoicing-overview.md` — added 6-event webhooks table + raw file entry
- Updated: `wiki/log.md`
- Key: PAID fires for full/partial/pending; webhook links use v1 (integration uses v2); CANCELLED link doc error

## [2026-04-15] ingest | PayPal Invoicing — Reference

- Raw file created: `raw/paypal-invoicing-reference.md`
- Updated: `wiki/sources/source-paypal-invoicing-overview.md` — added raw file entry
- Updated: `wiki/log.md`

## [2026-04-15] ingest | PayPal Invoicing — Test and go live

- Raw file created: `raw/paypal-invoicing-test-golive.md`
- Updated: `wiki/sources/source-paypal-invoicing-overview.md` — added raw file entry
- Updated: `wiki/log.md`
- Key: 13 operations with ERRINV test codes; business-logic errors unique to invoicing (CANT_CANCEL_IN_DRAFT, CANT_SEND_WITHOUT_EMAIL, CANT_PAY_MORE_THAN_AMOUNT, etc.)

## [2026-04-15] ingest | PayPal Invoicing — Customize

- Raw file created: `raw/paypal-invoicing-customize.md`
- Updated: `wiki/sources/source-paypal-invoicing-overview.md` — added customization options table + raw file entry
- Updated: `wiki/log.md`
- Key: QR code via /generate-qr-code (Base64 response); tips via allow_tip; partial payments via allow_partial_payment + minimum_amount_due

## [2026-04-15] ingest | PayPal Invoicing — Integrate (Quick Start)

- Raw file created: `raw/paypal-invoicing-integrate.md`
- Updated: `wiki/sources/source-paypal-invoicing-overview.md` — added integration quick start section + raw file entry
- Updated: `wiki/log.md`
- Key: 2-step flow (create draft → send); cannot delete after send; lifecycle: Draft→Sent→Viewed→Paid/Cancelled/Overdue

## [2026-04-15] ingest | PayPal Invoicing (Overview)

- Raw file created: `raw/paypal-invoicing-overview.md`
- Image downloaded to `raw/assets/`: paypal-invoicing-how-it-works.svg
- Source summary created: `wiki/sources/source-paypal-invoicing-overview.md`
- Updated: `wiki/companies/paypal.md` — added source link, bumped source_count to 113
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-15] ingest | PayPal Subscriptions — Webhooks

- Raw file created: `raw/paypal-subscriptions-webhooks.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added 17-event webhooks table + raw file entry
- Updated: `wiki/log.md`

## [2026-04-15] ingest | PayPal Subscriptions — Test and go live

- Raw file created: `raw/paypal-subscriptions-test-golive.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added Testing & Go Live section + raw file entry
- Updated: `wiki/log.md`
- Key: 2 simulation methods (JSON pointer + path param); 40+ error codes; 6 API error types; go-live URL swap

## [2026-04-15] ingest | PayPal Subscriptions — Multiple subscription buttons

- Raw file created: `raw/paypal-subscriptions-multiple-buttons.md`
- Image downloaded to `raw/assets/`: paypal-subscriptions-multi-buttons.svg
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added multiple buttons detail + raw file entry
- Updated: `wiki/log.md`
- Key: load SDK once; unique container div id per plan; separate Buttons().render() call per plan

## [2026-04-15] ingest | PayPal Subscriptions — Payment failure and recovery

- Raw file created: `raw/paypal-subscriptions-payment-failure.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added payment failure detail + raw file entry
- Updated: `wiki/log.md`
- Key: retry every 5 days, max 2× per cycle; outstanding balance captured via `/capture` + `OUTSTANDING_BALANCE`; partial capture supported

## [2026-04-15] ingest | PayPal Subscriptions — Setup fee

- Raw file created: `raw/paypal-subscriptions-setup-fee.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added setup fee detail + raw file entry
- Updated: `wiki/log.md`
- Key: `payment_preferences.setup_fee` on Create Plan; source has `payment_preferencesobject` typo (missing space in link text)

## [2026-04-15] ingest | PayPal Subscriptions — Trial period

- Raw file created: `raw/paypal-subscriptions-trial-period.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added trial period detail + raw file entry
- Updated: `wiki/log.md`
- Key: up to 2 trial periods per plan; `tenure_type: "TRIAL"`; code blocks appear as line-numbered concatenated strings (docs platform rendering artifact)

## [2026-04-15] ingest | PayPal Subscriptions — Future start date

- Raw file created: `raw/paypal-subscriptions-future-date.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added future date detail + raw file entry
- Updated: `wiki/companies/paypal.md` — bumped source_count to 118
- Updated: `wiki/log.md`
- Key: `start_time` on Create Subscription; setup fees charged immediately even if subscription starts later

## [2026-04-15] ingest | PayPal Subscriptions — Change quantity

- Raw file created: `raw/paypal-subscriptions-change-quantity.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added quantity change detail + raw file entry
- Updated: `wiki/companies/paypal.md` — bumped source_count to 117
- Updated: `wiki/log.md`
- Key: same `/revise` endpoint as plan change but URL omits `billing/` prefix — possible doc inconsistency

## [2026-04-15] ingest | PayPal Subscriptions — Upgrade or downgrade

- Raw file created: `raw/paypal-subscriptions-revise.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added revise detail + raw file entry
- Updated: `wiki/companies/paypal.md` — bumped source_count to 116
- Updated: `wiki/log.md`
- Key: PayPal payments require re-consent via HATEOAS URL; card payments do not; new price takes effect next billing cycle; no automatic proration

## [2026-04-15] ingest | PayPal Subscriptions — Pause or resume

- Raw file created: `raw/paypal-subscriptions-pause-resume.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added pause/resume detail + raw file entry
- Updated: `wiki/companies/paypal.md` — bumped source_count to 115
- Updated: `wiki/log.md`
- Key: pause = soft-cancel (`/suspend`); resume = `/activate`; outstanding balances still recoverable during pause

## [2026-04-15] ingest | PayPal Subscriptions — Billing cycles

- Raw file created: `raw/paypal-subscriptions-billing-cycles.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added Billing cycles section + raw file entry
- Updated: `wiki/companies/paypal.md` — bumped source_count to 114
- Updated: `wiki/log.md`
- Key: finite (`total_cycles: N`) vs infinite (`total_cycles: 0`); 5 cycle options including Custom

## [2026-04-15] ingest | PayPal Subscriptions — Pricing plans

- Raw file created: `raw/paypal-subscriptions-pricing-plans.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added pricing models detail section + raw file entry
- Updated: `wiki/companies/paypal.md` — bumped source_count to 113
- Updated: `wiki/log.md`
- Key finding: Volume (all units at single tier rate) vs Tiered (units split across tiers) — critical distinction. Source has typo: `"starting_quantity": 11"` in tiered sample.

## [2026-04-15] ingest | PayPal Subscriptions — Customize catalog

- Raw file created: `raw/paypal-subscriptions-customize.md`
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added 12-capability customization table + raw file entry
- Updated: `wiki/log.md`

## [2026-04-15] ingest | PayPal Subscriptions — Integrate guide

- Raw file created: `raw/paypal-subscriptions-integrate.md`
- Images downloaded to `raw/assets/`: paypal-subscriptions-button.png, paypal-subscriptions-details.png
- Updated: `wiki/sources/source-paypal-subscriptions-overview.md` — added integration guide section + raw file entry
- Updated: `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key findings: one currency per plan; JS SDK shipping callbacks incompatible with subscriptions; 3-step flow (product→plan→button)

## [2026-04-15] ingest | PayPal Subscriptions Overview

- Raw file created: `raw/paypal-subscriptions-overview.md`
- Image downloaded to `raw/assets/`: paypal-subscriptions-how-it-works.png
- Source summary created: `wiki/sources/source-paypal-subscriptions-overview.md`
- Updated: `wiki/concepts/recurring-payments.md` — added subscriptions source link
- Updated: `wiki/companies/paypal.md` — added source link, bumped source_count to 111
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-14] analysis | PayPal Pay Later FR Integration Guide

- Created: `wiki/analyses/analysis-paypal-pay-later-fr-integration-guide.md`
- Coverage: US merchant cross-border Pay Later messaging for French buyers ("4X PayPal"); single SDK tag with `enable-funding=paylater` + `currency=EUR`; Part 1 message components with `buyerCountry=FR`; Part 2 standalone Pay Later button with `isEligible()` guard; rules and restrictions table
- Sources: [[source-paypal-pay-later]]

## [2026-04-14] ingest | Payment Methods Reference

- Raw file created: `raw/paypal-payment-methods-reference.md`
- Source summary created: `wiki/sources/source-paypal-payment-methods-reference.md`
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Updated: `wiki/companies/paypal.md` — bumped source_count to 110
- Doc errors flagged: Google Pay listed as "bank redirect" (should be "push"); Apple Pay listed as "US only" (contradicts 34-country guide); Multibanco absent

## [2026-04-14] ingest | Error Codes (APM Reference)

- Raw file created: `raw/paypal-apm-error-codes.md`
- Source summary created: `wiki/sources/source-paypal-apm-error-codes.md`
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Updated: `wiki/companies/paypal.md` — bumped source_count to 109
- Key: 19 error codes in cancel_url; `payment_method_error` and `declined_by_payment_method` are duplicates; `order_completion_in_progress` = retry needed

## [2026-04-14] ingest | Custom Style for Payment Fields (APM Reference)

- Raw file created: `raw/paypal-apm-style-reference.md`
- Source summary created: `wiki/sources/source-paypal-apm-style-reference.md`
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Updated: `wiki/companies/paypal.md` — bumped source_count to 108
- Notable: `paypal.FUNDING.OXXO` seen in code example — OXXO is a Mexican voucher APM not documented elsewhere

## [2026-04-14] ingest | JS SDK Reference for Payment Fields (APM Reference)

- Raw file created: `raw/paypal-apm-js-sdk-reference.md`
- Source summary created: `wiki/sources/source-paypal-apm-js-sdk-reference.md`
- Updated: `wiki/concepts/paypal-apm.md` — linked reference source
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 107
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: 7 active + 2 sunset funding constants; vertical-layout-only; Trustly/Multibanco absent from table

## [2026-04-14] ingest | Handle Uncaptured Payments (APM Reference)

- Raw file created: `raw/paypal-apm-handle-uncaptured-payments.md`
- Source summary created: `wiki/sources/source-paypal-apm-handle-uncaptured-payments.md`
- Updated: `wiki/concepts/paypal-apm.md` — linked reference source
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 106
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: 3-hour default capture window (merchant-configurable); `CHECKOUT.PAYMENT-APPROVAL.REVERSED` triggers cancel+refund

## [2026-04-14] ingest | Payment Method Icons (APM Reference)

- Raw file created: `raw/paypal-apm-method-icons.md`
- 6 inline icon SVGs downloaded to `raw/assets/`
- Source summary created: `wiki/sources/source-paypal-apm-method-icons.md`
- Updated: `wiki/concepts/paypal-apm.md` — linked icon reference source
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 105
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: iDEAL has no white variant; "Prezelewy24" typo in source corrected

## [2026-04-14] ingest | Subscribe to Checkout Webhooks (APM Reference)

- Raw file created: `raw/paypal-apm-subscribe-webhooks.md`
- Source summary created: `wiki/sources/source-paypal-apm-subscribe-webhooks.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Standard APM Webhooks section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 104
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-14] ingest | Integrate Trustly using the Orders API

- Raw file created: `raw/paypal-apm-trustly-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-trustly.md` — added raw file + Orders API section; fixed MD032
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Doc errors: DENIED webhook says "Multibanco" (should be Trustly); cancel_url is "placeholder for now"

## [2026-04-14] ingest | Integrate Trustly using the JavaScript SDK

- Raw file created: `raw/paypal-apm-trustly-js-sdk.md`
- Updated: `wiki/sources/source-paypal-apm-trustly.md` — added raw file + JS SDK section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: `onApprove` does NOT capture (auto-captured already); non-instant PENDING→7-day webhook pattern; `CURRENCY_NOT_SUPPORTED_BY_PAYMENT_SOURCE` error for mismatched currency/country

## [2026-04-14] ingest | Accept Trustly Payments

- Raw file created: `raw/paypal-apm-trustly.md` (SVG reused)
- Source summary created: `wiki/sources/source-paypal-apm-trustly.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Trustly section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 103
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: 12 countries/5 currencies (broadest); 365-day refunds (longest); non-instant 7-day settlement; no Japan exclusion (unlike other bank redirect APMs)

## [2026-04-14] ingest | Integrate Swish using the Orders API

- Raw file created: `raw/paypal-apm-swish-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-swish.md` — added raw file + Orders API section; fixed MD028 linter warning
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: `payer` object required (unique); auto+manual capture; `swish://` URL scheme; seller protection eligible; approval links empty; doc cross-contamination (Klarna path)

## [2026-04-14] ingest | Accept Swish Payments

- Raw file created: `raw/paypal-apm-swish.md`
- Image downloaded: `paypal-swish-buyer-flow.png`
- Source summary created: `wiki/sources/source-paypal-apm-swish.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Swish section (not in original APM overview table)
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 102
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: push payment (not bank redirect); 13-month refunds (longest); Merchant-hosted pattern with `qr_details.qr_image` unique to Swish

## [2026-04-14] ingest | Integrate Przelewy24 using the Orders API

- Raw file created: `raw/paypal-apm-przelewy24-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-przelewy24.md` — added raw file + Orders API section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: `payment_source.p24` with email required (unlike Bancontact/EPS name-only); same `p24` short alias as JS SDK

## [2026-04-14] ingest | Integrate Przelewy24 using the JavaScript SDK

- Raw file created: `raw/paypal-apm-przelewy24-js-sdk.md` (multipage images reused)
- Updated: `wiki/sources/source-paypal-apm-przelewy24.md` — added raw file + JS SDK section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: `enable-funding=p24` (short alias); name+email fields (same as BLIK); no mark image; EUR as default currency

## [2026-04-14] ingest | Accept Przelewy24 Payments

- Raw file created: `raw/paypal-apm-przelewy24.md` (SVG reused)
- Source summary created: `wiki/sources/source-paypal-apm-przelewy24.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Przelewy24 section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 101
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinction: supports PLN and EUR (BLIK is PLN only)

## [2026-04-14] ingest | Integrate Crypto Payments using Orders API

- Raw file created: `raw/paypal-apm-crypto-orders-api.md`
- Image downloaded: `paypal-crypto-e2e-workflow.png`
- Updated: `wiki/sources/source-paypal-apm-crypto.md` — added raw file + Orders API section; fixed MD032
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: `payment_source.crypto` USD-only; `cancel_url` handles errors (not just cancellations); PYUSD refunds; self-serve onboarding via dashboard

## [2026-04-14] ingest | Accept Crypto Payments

- Raw file created: `raw/paypal-apm-crypto.md`
- 7 images downloaded: paypal-crypto-wallet-1/2/3/4.png, paypal-crypto-exchange-1/2/3.png
- Source summary created: `wiki/sources/source-paypal-apm-crypto.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Crypto section (not in original APM overview table)
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 100
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: US merchants only / global buyers; ~100 cryptos; auto local-currency settlement; PYUSD refunds; no PayPal account needed

## [2026-04-14] ingest | Integrate FraudNet (Pay upon Invoice)

- Raw file created: `raw/paypal-apm-pay-upon-invoice-fraudnet.md`
- Updated: `wiki/sources/source-paypal-apm-pay-upon-invoice.md` — added raw file + FraudNet section
- Updated: `wiki/concepts/paypal-apm.md` — added FraudNet detail
- Key: `f` param → `PAYPAL-CLIENT-METADATA-ID` header; `s` = `merchant_id_page_id`; fixed `fncls` key; CSP allowlist for `c.paypal.com`

## [2026-04-14] ingest | Integrate Pay upon Invoice

- Raw file created: `raw/paypal-apm-pay-upon-invoice-integrate.md`
- Updated: `wiki/sources/source-paypal-apm-pay-upon-invoice.md` — added raw file + integration guide section; fixed MD032 linter warnings
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: FraudNet required; PHYSICAL_GOODS only; PENDING_APPROVAL status; payment_reference+deposit_bank_details; CHECKOUT.PAYMENT-APPROVAL.REVERSED webhook unique to PUI; 5 sandbox test emails

## [2026-04-14] ingest | Pay upon Invoice with Ratepay

- Raw file created: `raw/paypal-apm-pay-upon-invoice.md`
- 6 images downloaded: paypal-pui-selected.png, paypal-pui-form.png, paypal-pui-transaction-details.png, paypal-pui-email-notifications.png, paypal-pui-sample-invoice.svg, paypal-pui-payment-instructions-email.svg
- Source summary created: `wiki/sources/source-paypal-apm-pay-upon-invoice.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Pay upon Invoice section (most restrictive APM)
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 99
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: Germany+Ratepay BNPL; immediate merchant funding; VAT ID + Ratepay T&C required; date of birth collected; 10-day dispute window; `notify_buyer: false` in tracking

## [2026-04-14] ingest | Integrate MyBank using the Orders API

- Raw file created: `raw/paypal-apm-mybank-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-mybank.md` — added raw file + Orders API section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Doc error noted: second webhook heading says "CHECKOUT.ORDER.DENIED" but event_type is PAYMENT.CAPTURE.DENIED

## [2026-04-14] ingest | Integrate MyBank using the JavaScript SDK

- Raw file created: `raw/paypal-apm-mybank-js-sdk.md` (multipage images reused)
- Updated: `wiki/sources/source-paypal-apm-mybank.md` — added raw file + JS SDK section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Notable: no dedicated mark image, no self-serve onboarding links, different APM agreement URL

## [2026-04-14] ingest | Accept MyBank Payments

- Raw file created: `raw/paypal-apm-mybank.md` (SVG reused)
- Source summary created: `wiki/sources/source-paypal-apm-mybank.md`
- Updated: `wiki/concepts/paypal-apm.md` — added MyBank section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 98
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-14] ingest | Integrate Multibanco using the Orders API

- Raw file created: `raw/paypal-apm-multibanco-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-multibanco.md` — added raw file + Orders API section; fixed MD031 linter warnings
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: 2-step flow unique among APM Orders API guides; `payment_reference`+`payment_entity` for voucher; 7-day payment window; `application_context` at root (not inside payment_source)

## [2026-04-14] ingest | Integrate Multibanco using the JavaScript SDK

- Raw file created: `raw/paypal-apm-multibanco-js-sdk.md`
- Image downloaded: `paypal-apm-multibanco-mark.png`
- Updated: `wiki/sources/source-paypal-apm-multibanco.md` — added raw file + JS SDK section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: `BARCODE_URL` in `CHECKOUT.ORDER.APPROVED`; auto-capture (no code needed); `PAYMENT.CAPTURE.DENIED` = voucher expired; doc typo "Bancontact" should be "Multibanco"

## [2026-04-14] ingest | Accept Multibanco Payments

- Raw file created: `raw/paypal-apm-multibanco.md`
- SVG downloaded: `paypal-apm-unbranded-flow-non-instant.svg` (new — non-instant flow variant)
- Source summary created: `wiki/sources/source-paypal-apm-multibanco.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Multibanco section (voucher, non-instant, no refunds)
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 97
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: only APM with voucher type, non-instant settlement, no refunds, no minimum, max 99,999.99 EUR

## [2026-04-14] ingest | Integrate iDEAL using the Orders API

- Raw file generated from user-pasted content: `raw/paypal-apm-ideal-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-ideal.md` — added raw file + Orders API section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key distinctions: two onboarding failure scenarios documented; `experience_context` nested inside `payment_source.ideal` (vs root `application_context` in other APMs)

## [2026-04-14] ingest | Integrate iDEAL using the JavaScript SDK

- Raw file created: `raw/paypal-apm-ideal-js-sdk.md`
- Image downloaded: `paypal-apm-ideal-mark.png` (multipage images reused)
- Updated: `wiki/sources/source-paypal-apm-ideal.md` — added raw file + JS SDK section; fixed MD032 linter warnings
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: name-only fields; unique onboarding error message documented (not in other APM JS SDK guides)

## [2026-04-14] ingest | Accept iDEAL Payments

- Raw file created: `raw/paypal-apm-ideal.md` (SVG reused)
- Source summary created: `wiki/sources/source-paypal-apm-ideal.md`
- Updated: `wiki/concepts/paypal-apm.md` — added iDEAL section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 96
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: 0.01 EUR minimum (lowest of all APMs); unique ISU onboarding (skip capabilities); offline onboarding path for unlisted countries

## [2026-04-14] ingest | Google Pay test card suite

- Raw file created: `raw/paypal-apm-google-pay-test-cards.md`
- Updated: `wiki/sources/source-paypal-apm-google-pay.md` — added raw file + test cards section
- Updated: `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- 38 test cards across US/CA/GB/IT/FR; 3DS step-up success/failure + frictionless scenarios

## [2026-04-14] ingest | Integrate Google Pay with JS SDK

- Raw file created: `raw/paypal-apm-google-pay.md`
- Images downloaded: `paypal-googlepay-mobile.png`, `paypal-googlepay-dashboard.png`
- Alt text added to empty `![]()` image (rendering artifact fix)
- Source summary created: `wiki/sources/source-paypal-apm-google-pay.md`
- Updated: `wiki/concepts/paypal-apm.md` — added Google Pay section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 95
- Updated: `wiki/index.md`, `wiki/log.md`
- Key: 36 countries (adds Greece vs 35-country vault list); all browsers; Japan PAN_ONLY override; full SDK API reference included

## [2026-04-14] ingest | Integrate EPS using the Orders API

- Raw file created: `raw/paypal-apm-eps-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-eps.md` — added raw file + Orders API section
- Updated: `wiki/concepts/paypal-apm.md`, `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: EPS Orders API has no `email` field (same as Bancontact; BLIK has optional email)

## [2026-04-14] ingest | Integrate EPS using the JavaScript SDK

- Raw file created: `raw/paypal-apm-eps-js-sdk.md`
- Image downloaded: `paypal-apm-eps-mark.png` (multipage images reused)
- Updated: `wiki/sources/source-paypal-apm-eps.md` — added raw file + JS SDK section
- Updated: `wiki/concepts/paypal-apm.md` — added JS SDK detail (name-only fields)
- Updated: `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key: EPS collects name only (same as Bancontact; BLIK also collects email)

## [2026-04-14] ingest | Accept EPS Payments

- Raw file created: `raw/paypal-apm-eps.md` (SVG reused)
- Source summary created: `wiki/sources/source-paypal-apm-eps.md`
- Updated: `wiki/concepts/paypal-apm.md` — added EPS section
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 94
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-14] ingest | Integrate BLIK using the Orders API

- Raw file created: `raw/paypal-apm-blik-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-blik.md` — added raw file + Orders API section
- Updated: `wiki/concepts/paypal-apm.md` — noted BLIK Orders API includes optional email field
- Key difference vs Bancontact Orders API: `payment_source.blik` has optional `email` field

## [2026-04-14] ingest | Integrate BLIK using the JavaScript SDK

- Raw file created: `raw/paypal-apm-blik-js-sdk.md`
- Image downloaded: `paypal-apm-blik-mark.png` (multipage images reused from Bancontact)
- Updated: `wiki/sources/source-paypal-apm-blik.md` — added raw file + JS SDK section
- Updated: `wiki/concepts/paypal-apm.md` — noted BLIK collects email (unlike Bancontact name-only)
- Key difference: BLIK payment fields collect name + email; Bancontact collects name only

## [2026-04-14] ingest | Accept BLIK Payments

- Raw file created: `raw/paypal-apm-blik.md` (SVG reused from Bancontact)
- Source summary created: `wiki/sources/source-paypal-apm-blik.md`
- Updated: `wiki/concepts/paypal-apm.md` — added BLIK section; linked source
- Updated: `wiki/companies/paypal.md` — linked, bumped source_count to 93
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-14] ingest | Integrate Bancontact using the Orders API

- Raw file created: `raw/paypal-apm-bancontact-orders-api.md`
- Updated: `wiki/sources/source-paypal-apm-bancontact.md` — added raw file + Orders API section
- Updated: `wiki/concepts/paypal-apm.md` — added Orders API integration detail to Bancontact section
- Key distinctions: `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` = auto-capture; `application_context` not `experience_context`; different webhook set vs JS SDK

## [2026-04-14] ingest | Integrate Bancontact using the JavaScript SDK

- Raw file created: `raw/paypal-apm-bancontact-js-sdk.md`
- Images downloaded: `paypal-apm-bancontact-mark.png`, `paypal-apm-multipage-1.png`, `paypal-apm-multipage-2.png` (multipage images shared across APM guides)
- Updated: `wiki/sources/source-paypal-apm-bancontact.md` — added raw file + full JS SDK integration section
- Updated: `wiki/concepts/paypal-apm.md` — added JS SDK details to Bancontact restrictions section
- Updated: `wiki/companies/paypal.md`, `wiki/index.md`, `wiki/log.md`
- Key note: Progressive Onboarding not supported for APMs; German merchants use multi-page flow for regulatory compliance

## [2026-04-14] ingest | Accept Bancontact Payments

- Raw file created: `raw/paypal-apm-bancontact.md`
- SVG downloaded: `raw/assets/paypal-apm-unbranded-flow.svg` (shared across APM pages)
- Source summary created: `wiki/sources/source-paypal-apm-bancontact.md`
- Updated: `wiki/concepts/paypal-apm.md` — added "APM-Specific Restrictions" section with Bancontact details
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 92
- Updated: `wiki/index.md`, `wiki/log.md`
- Key restrictions: capture-only (no auth), no chargebacks, Belgium/EUR only, global merchant eligibility (ex RU/JP/BR)

## [2026-04-14] ingest | Integrate Apple Pay with JS SDK

- Raw file created: `raw/paypal-apm-apple-pay.md`
- Images downloaded: `raw/assets/paypal-applepay-sheet.png`, `raw/assets/paypal-applepay-mobile.png`
- Source summary created: `wiki/sources/source-paypal-apm-apple-pay.md`
- Updated: `wiki/concepts/apple-pay.md` — fixed "Safari only" claim (non-Safari supported with latest SDK); added one-time checkout integration section; updated sources
- Updated: `wiki/concepts/paypal-apm.md` — linked new source
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 91
- Updated: `wiki/index.md`, `wiki/log.md`
- Contradiction resolved: previous apple-pay concept page said "Safari only"; this guide confirms non-Safari browsers supported with latest Apple Pay SDK

## [2026-04-14] ingest | Alternative Payment Methods (APM) Overview

- Raw file created: `raw/paypal-apm-overview.md`
- Source summary created: `wiki/sources/source-paypal-apm-overview.md`
- Concept page created: `wiki/concepts/paypal-apm.md` — APM taxonomy, full table, Trustly 365-day refund, Multibanco no-refund, sunset notices
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 90
- Updated: `wiki/index.md` (new concept + new source), `wiki/log.md`

## [2026-04-14] ingest | Save PayPal with the Payment Method Tokens API

- Raw file created: `raw/paypal-save-paypal-payment-tokens-api.md`
- Source summary created: `wiki/sources/source-paypal-save-paypal-payment-tokens-api.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal (Payment Method Tokens API)" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 89
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: billing agreement approval required; `usage_type: MERCHANT` (vs PLATFORM in mobile purchase-later); new fields `shipping_preference`, `payment_method_preference: IMMEDIATE_PAYMENT_REQUIRED`; 3-day token expiry; `PayPal-Client-Metadata-Id` in off-session requests

## [2026-04-14] ingest | Save Cards with the Payment Method Tokens API

- Raw file created: `raw/paypal-save-cards-payment-tokens-api.md`
- Source summary created: `wiki/sources/source-paypal-save-cards-payment-tokens-api.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards (Payment Method Tokens API)" section with 3-mode verification table
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 88
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: SAQ D required; 3 verification modes (none/smart-auth/3DS); smart auth minimal hold not auto-voided; full AVS/CVV test tables; `experience_context` on card setup token (unusual)

## [2026-04-14] ingest | Save PayPal for Purchase Later with the iOS SDK

- Raw file generated from user-pasted content: `raw/paypal-save-paypal-purchase-later-ios-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-paypal-purchase-later-ios-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal for Purchase Later (iOS SDK)" section; confirmed `usage_type: PLATFORM` consistent with Android PayPal purchase-later
- Updated: `wiki/concepts/paypal-ios-sdk.md` — added "PayPal Wallet Vault Without Purchase" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 87
- Updated: `wiki/index.md`, `wiki/log.md`
- Note: `usage_type: PLATFORM` consistent across Android + iOS purchase-later; `MERCHANT` for all during-purchase — likely intentional distinction

## [2026-04-14] ingest | Save Cards for Purchase Later with the iOS SDK

- Raw file generated from user-pasted content: `raw/paypal-save-cards-purchase-later-ios-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-cards-purchase-later-ios-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards for Purchase Later (iOS SDK)" section
- Updated: `wiki/concepts/paypal-ios-sdk.md` — added "Card Vault Without Purchase" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 86
- Updated: `wiki/index.md`, `wiki/log.md`
- Note: availability section in source truncated ("See supported countries" only, no list) — 35 countries assumed
- Key distinction: `CardVaultDelegate` (vs `CardDelegate` for during-purchase); `cardVaultDidCancel` callback; same `environemnt` typo as other iOS/Android guides

## [2026-04-14] ingest | Save PayPal for Purchase Later with the Android SDK

- Raw file created: `raw/paypal-save-paypal-purchase-later-android-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-paypal-purchase-later-android-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal for Purchase Later (Android SDK)" section with `usage_type` contradiction callout
- Updated: `wiki/concepts/paypal-android-sdk.md` — added "PayPal Wallet Vault Without Purchase" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 85
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinction: `usage_type: PLATFORM` (vs `MERCHANT` in during-purchase Android and JS SDK purchase-later) — flagged as potential inconsistency

## [2026-04-14] ingest | Save Cards for Purchase Later with the Android SDK

- Raw file created: `raw/paypal-save-cards-purchase-later-android-sdk.md`
- Image reused: `raw/assets/paypal-save-card-visa-example.png`
- Source summary created: `wiki/sources/source-paypal-save-cards-purchase-later-android-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards for Purchase Later (Android SDK)" section
- Updated: `wiki/concepts/paypal-android-sdk.md` — added "Card Vault Without Purchase" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 84
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: `CardClient.vault()` not `approveOrder()`; `CardVaultListener`; `CREATED` setup token status; doc typo `environemnt`

## [2026-04-14] ingest | Save PayPal for Purchase Later with the JavaScript SDK

- Raw file created: `raw/paypal-save-paypal-purchase-later-js-sdk.md`
- Image downloaded: `raw/assets/paypal-save-pp-wo-purchase.png`
- Source summary created: `wiki/sources/source-paypal-save-paypal-purchase-later-js-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal for Purchase Later (JS SDK)" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 83
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: Buttons (not CardFields); setup token uses `experience_context` with return/cancel URLs; `merchant-id` param in SDK script; no 3DS

## [2026-04-14] ingest | Save Cards for Purchase Later with the JavaScript SDK

- Raw file created: `raw/paypal-save-cards-purchase-later-js-sdk.md`
- Images downloaded: `paypal-save-card-visa-example.png`, `paypal-save-card-wo-purchase.png`
- Source summary created: `wiki/sources/source-paypal-save-cards-purchase-later-js-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards for Purchase Later (JS SDK)" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 82
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: setup token→payment token flow (no `store_in_vault`); `createVaultSetupToken` cannot coexist with `createOrder`; don't expose token IDs client-side

## [2026-04-14] ingest | Save payment methods for purchase later (overview)

- Raw file created: `raw/paypal-save-payment-methods-purchase-later.md`
- Updated: `wiki/sources/source-paypal-save-payment-methods.md` — added raw file to `raw_files:`, added "Save for purchase later" section (integration path table, no Venmo, JS SDK caveat)
- Updated: `wiki/concepts/paypal-vault.md` — added "Save for Purchase Later" section
- Updated: `wiki/index.md`, `wiki/log.md`
- No new source page (short overview, absorbed into existing source page)

## [2026-04-14] ingest | Save PayPal with the Orders API

- Raw file created: `raw/paypal-save-paypal-orders-api.md`
- Source summary created: `wiki/sources/source-paypal-save-paypal-orders-api.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal Wallet (during purchase, Orders API)" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 81
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinctions: reference transaction approval required; two-step flow with payer redirect; `VAULT.PAYMENT-TOKEN.DELETION-INITIATED` webhook only documented here
- Doc typo noted: `"id" = "ROaPMoZUaV"` same as cards Orders API guide

## [2026-04-14] ingest | Save Cards with the Orders API

- Raw file created: `raw/paypal-save-cards-orders-api.md`
- Source summary created: `wiki/sources/source-paypal-save-cards-orders-api.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards (during purchase, Orders API)" section
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 80
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinction: requires PCI SAQ D (raw card in request); no client-side SDK; single-step capture; no Venmo support
- Doc typo noted: `"id" = "ROaPMoZUaV"` uses `=` instead of `:` in response sample

## [2026-04-14] ingest | Save PayPal with the iOS SDK

- Raw file created: `raw/paypal-save-paypal-ios-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-paypal-ios-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal Wallet (during purchase, iOS SDK)" section
- Updated: `wiki/concepts/paypal-ios-sdk.md` — added "PayPal Wallet Vault" section, linked new source
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 79
- Updated: `wiki/index.md`, `wiki/log.md`
- Notable: iOS PayPal Wallet vault supports 35 countries (unlike iOS card vault which claims US only)
- Notable: SDK snippet uses `environment: .live` — may require live environment for this flow

## [2026-04-14] ingest | Save Cards with the iOS SDK

- Raw file created: `raw/paypal-save-cards-ios-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-cards-ios-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards (during purchase, iOS SDK)" section with contradiction callout
- Updated: `wiki/concepts/paypal-ios-sdk.md` — added "Card Vault" section, linked new source
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 78
- Updated: `wiki/index.md`, `wiki/log.md`
- Contradiction flagged: iOS card vault docs say "US only" while Android SDK and JS SDK both support 35 countries

## [2026-04-14] ingest | Save PayPal with the Android SDK

- Raw file created: `raw/paypal-save-paypal-android-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-paypal-android-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal Wallet (during purchase, Android SDK)" section
- Updated: `wiki/concepts/paypal-android-sdk.md` — added "PayPal Wallet Vault" section, linked new source
- Updated: `wiki/companies/paypal.md` — linked new source, bumped source_count to 77
- Updated: `wiki/index.md`, `wiki/log.md`
- Key distinction captured: returning payer uses `vault.id` as payment source (vs cards where `customer.id` goes in Create Order body)

## [2026-04-14] ingest | Save Cards with the Android SDK

- Raw file created: `raw/paypal-save-cards-android-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-cards-android-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Cards (during purchase, Android SDK)" section
- Updated: `wiki/concepts/paypal-android-sdk.md` — added "Card Vault" section, linked new source
- Updated: `wiki/index.md`, `wiki/log.md`
- Updated: `wiki/companies/paypal.md` — added "Save during purchase" subsection to vault section, linked new sources, bumped source_count to 72
- Key distinction captured: Android returning payer passes `customer.id` in Create Order body (vs JS SDK `target_customer_id` in token request)

## [2026-04-14] ingest | Save Venmo with the JavaScript SDK

- Raw file created: `raw/paypal-save-venmo-js-sdk.md`
- Images downloaded to `raw/assets/`: `paypal-save-venmo-vault-flow.png`, `paypal-save-venmo-sdk-return-payer.png`
- Updated: `wiki/sources/source-paypal-save-payment-methods.md` — added raw file to `raw_files:`, added Venmo vault section (US-only, no sandbox, incompatible callbacks, Venmo payload, richer capture response)
- Updated: `wiki/concepts/paypal-vault.md` — added "Save Venmo (during purchase, JS SDK)" section
- Updated: `wiki/index.md`, `wiki/log.md`
- No new company/concept pages needed

## [2026-04-14] ingest | Save PayPal with the JavaScript SDK

- Raw file created: `raw/paypal-save-paypal-js-sdk.md`
- Image already present: `raw/assets/paypal-save-paypal-sdk-return-payer.png`
- Updated: `wiki/sources/source-paypal-save-payment-methods.md` — added raw file to `raw_files:`, added JS SDK PayPal vault section (user ID token, `data-user-id-token`, `target_customer_id`, Create Order payload, APPROVED/VAULTED, webhook, best-practices warning contradiction)
- Updated: `wiki/concepts/paypal-vault.md` — added "Save PayPal Wallet (during purchase, JS SDK)" section
- Updated: `wiki/index.md`, `wiki/log.md`
- No new company/concept pages needed (content absorbed into existing vault concept page)

## [2026-04-14] ingest | Save Cards with the JavaScript SDK

- Raw file created: `raw/paypal-save-cards-js-sdk.md`
- Source summary created: `wiki/sources/source-paypal-save-cards-js-sdk.md`
- Updated: `wiki/concepts/paypal-vault.md` — added card vault source, updated country count to 35
- Updated: `wiki/sources/source-paypal-save-payment-methods.md` — added Japan to country list, flagged contradiction
- Updated: `wiki/index.md`, `wiki/log.md`
- Contradiction resolved: overview listed 34 countries; this page lists 35 (adds Japan) — both pages updated

## [2026-04-14] ingest | Save Apple Pay with the JavaScript SDK

- Raw file created: `raw/paypal-save-applepay-js-sdk.md`
- Image downloaded to `raw/assets/`: paypal-applepay-sandbox-settings.png
- Source summary created: `wiki/sources/source-paypal-save-applepay-js-sdk.md`
- Concept page created: `wiki/concepts/apple-pay.md`
- Updated: `wiki/concepts/paypal-vault.md` — added Apple Pay source reference
- Updated: `wiki/sources/source-paypal-save-payment-methods.md` — linked to Apple Pay detail guide
- Updated: `wiki/index.md` (new source + new apple-pay concept), `wiki/log.md`
- Key findings: Apple Pay vaulted = merchant-initiated recurring only (Apple guideline); APPROVED vs VAULTED status; VAULT.PAYMENT-TOKEN.CREATED webhook for async vault_id; go-live requires manual PayPal onboarding

## [2026-04-14] ingest | Save Payment Methods During Purchase

- Raw file created: `raw/paypal-save-payment-methods-during-purchase.md`
- Updated: `wiki/sources/source-paypal-save-payment-methods.md` — expanded integration options table (added Android/iOS SDK rows), added Pay Later + Billing With Purchase warning callout, added JS SDK client-only vs client+server section
- Updated: `wiki/log.md`
- Key finding: JS SDK client-side only saves PayPal Wallets only; needs Expanded Checkout (client+server) for cards+Venmo; Billing With Purchase required if offering Pay Later

## [2026-04-14] ingest | Save Payment Methods (Overview)

- Raw file created: `raw/paypal-save-payment-methods.md`
- Images downloaded to `raw/assets/`: paypal-vault-flow.svg, paypal-vault-card-payment.svg, paypal-vault-during-purchase.png, paypal-vault-purchase-later.png
- Source summary created: `wiki/sources/source-paypal-save-payment-methods.md`
- Updated: `wiki/concepts/paypal-vault.md` — added 34-country eligibility, Venmo vault limitation
- Updated: `wiki/index.md`, `wiki/log.md`
- Key finding: Venmo vaultable during purchase (JS SDK) but NOT for save-for-purchase-later; card vaulting requires Expanded Checkout approval

## [2026-04-14] ingest | Test Venmo in sandbox

- Raw file created: `raw/paypal-pay-with-venmo-test.md`
- Images downloaded to `raw/assets/`: paypal-venmo-sandbox-desktop-web.gif, paypal-venmo-sandbox-mobile-no-app.png (mobile-with-app reused existing asset)
- Updated: `wiki/sources/source-paypal-pay-with-venmo.md` — added sandbox testing section + raw file entry
- Updated: `wiki/log.md`
- Key finding: desktop QR code unavailable in sandbox (web login only); 5 error trigger amounts by specific USD values

## [2026-04-14] ingest | Pay with Venmo integration guide

- Raw file created: `raw/paypal-pay-with-venmo-integrate.md`
- Updated: `wiki/sources/source-paypal-pay-with-venmo.md` — added integration guide raw file + integration section with enable-funding=venmo, sandbox param, onClick handler
- Updated: `wiki/index.md`, `wiki/log.md`
- Key finding: Venmo NOT shown by default — requires enable-funding=venmo param; sandbox requires buyer-country=US

## [2026-04-14] ingest | Pay with Venmo

- Raw file created: `raw/paypal-pay-with-venmo.md`
- Images downloaded to `raw/assets/`: paypal-venmo-mobile-flow.png, paypal-venmo-desktop-button.jpg, paypal-venmo-desktop-qr.jpg, paypal-venmo-qr-scan.png, paypal-venmo-qr-paysheet.png, paypal-venmo-desktop-confirmation.jpg
- Source summary created: `wiki/sources/source-paypal-pay-with-venmo.md`
- Updated: `wiki/companies/paypal.md` — expanded Venmo section
- Updated: `wiki/index.md`, `wiki/log.md`

## [2026-04-14] ingest | GitHub: paypal/paypal-messages-android

- Raw stub file created: `raw/github-paypal-messages-android.md` (commit `1d2238c9`, 13 files saved)
- Raw detail directory created: `raw/github-paypal-messages-android/`
- Source summary created: `wiki/sources/source-github-paypal-messages-android.md`
- Updated: `wiki/concepts/paypal-android-sdk.md` — added Messages Module section
- Updated: `wiki/index.md`, `wiki/log.md`
- Temp clone cleaned up: `/tmp/paypal-messages-android`
- Key finding: still in development (sandbox recommended); `textAlignment` field vs iOS `textAlign`; int-indexed enums for XML attr binding; `PayPalLanguage`/`PayPalLocale` typed enums vs iOS raw strings

## [2026-04-14] ingest | GitHub: paypal/paypal-messages-ios

- Raw stub file created: `raw/github-paypal-messages-ios.md` (commit `432d6b83`, 13 files saved)
- Raw detail directory created: `raw/github-paypal-messages-ios/`
- Source summary created: `wiki/sources/source-github-paypal-messages-ios.md`
- Updated: `wiki/concepts/paypal-ios-sdk.md` — added Messages Module section
- Updated: `wiki/index.md`, `wiki/log.md`
- Temp clone cleaned up: `/tmp/paypal-messages-ios`

## [2026-04-14] ingest | PayPal Pay Later — Cross-Border Messaging

- Raw file created: `raw/paypal-pay-later-cross-border.md`
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`

## [2026-04-14] ingest | PayPal Pay Later — Upgrade Options (duplicate of code-samples)

- Raw file created: `raw/paypal-pay-later-upgrade-options.md` (near-identical to code-samples page)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md` (noted as duplicate)

## [2026-04-14] ingest | PayPal Pay Later — Code Samples (Upgrade Options)

- Raw file created: `raw/paypal-pay-later-code-samples.md`
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`

## [2026-04-14] ingest | PayPal Pay Later — Messaging Reference

- Raw file created: `raw/paypal-pay-later-reference.md`
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`

## [2026-04-14] ingest | PayPal Pay Later — Analytics

- Raw file created: `raw/paypal-pay-later-analytics.md`
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`

## [2026-04-14] ingest | PayPal Pay Later — Advanced JS Options

- Raw file created: `raw/paypal-pay-later-advanced-js.md`
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`

## [2026-04-14] ingest | PayPal Pay Later — Integrate (messages + buttons)

- Raw file created: `raw/paypal-pay-later-integrate.md`
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`
- Updated: `wiki/concepts/paypal-pay-later.md` (integration section with placements table)

## [2026-04-14] ingest | PayPal Pay Later (UK)

- Raw file created: `raw/paypal-pay-later-uk.md` (2 images downloaded)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`
- Updated: `wiki/concepts/paypal-pay-later.md` (UK rows; PayPal Credit noted as unique revolving product)

## [2026-04-14] ingest | PayPal Pay Later (ES)

- Raw file created: `raw/paypal-pay-later-es.md` (2 images downloaded)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`
- Updated: `wiki/concepts/paypal-pay-later.md` (ES rows; noted identical to IT)

## [2026-04-14] ingest | PayPal Pay Later (IT)

- Raw file created: `raw/paypal-pay-later-it.md` (2 images downloaded)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`
- Updated: `wiki/concepts/paypal-pay-later.md` (IT rows added; Pay in 3 noted as distinct from Pay in 4)

## [2026-04-13] ingest | PayPal Pay Later (DE)

- Raw file created: `raw/paypal-pay-later-de.md` (2 images downloaded)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`
- Updated: `wiki/concepts/paypal-pay-later.md` (DE rows added; Pay in 30 noted as unique product)

## [2026-04-13] ingest | PayPal Pay Later (FR)

- Raw file created: `raw/paypal-pay-later-fr.md` (2 images downloaded)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md`
- Updated: `wiki/concepts/paypal-pay-later.md` (FR row added)

## [2026-04-13] ingest | PayPal Pay Later (CA)

- Raw file created: `raw/paypal-pay-later-ca.md` (1 new image: paypal-pay-later-ca-how-it-works.png)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md` (country table updated, CA raw link added)
- Updated: `wiki/concepts/paypal-pay-later.md` (CA row + bilingual support notes)

## [2026-04-13] ingest | PayPal Pay Later (AU)

- Raw file created: `raw/paypal-pay-later-au.md` (2 images downloaded)
- Appended to existing source: `wiki/sources/source-paypal-pay-later.md` (country comparison table)
- Updated: `wiki/concepts/paypal-pay-later.md` (AU product row added)

## [2026-04-13] ingest | PayPal Pay Later (US)

- Raw file created: `raw/paypal-pay-later-us.md` (2 images downloaded)
- Source summary: `wiki/sources/source-paypal-pay-later.md`
- Concept page created: `wiki/concepts/paypal-pay-later.md`
- Updated: `wiki/companies/paypal.md` (source_count → 70)
- Index updated

## [2026-04-13] ingest | PayPal FXaaS — Reference (currency code tables)

- Raw file created: `raw/paypal-fxaas-reference.md`
- Appended to existing source: `wiki/sources/source-paypal-fxaas-overview.md` (currency counts, BGN deprecation, MGA rule, in-country restriction)

## [2026-04-13] ingest | PayPal FXaaS — Integrate

- Raw file created: `raw/paypal-fxaas-integrate.md` (1 image: fxaas-integrate-flow.png)
- Appended to existing source: `wiki/sources/source-paypal-fxaas-overview.md` (integration flow, rate validity, market event handling)

## [2026-04-13] ingest | PayPal FXaaS — Get Started (key terms + account setup)

- Raw file created: `raw/paypal-fxaas-get-started.md`
- Appended to existing source: `wiki/sources/source-paypal-fxaas-overview.md` (currency type table, account config steps)

## [2026-04-13] ingest | PayPal FXaaS — Overview

- Raw file created: `raw/paypal-fxaas-overview.md` (1 image: fxaas-overview.png)
- Source summary: `wiki/sources/source-paypal-fxaas-overview.md`
- Concept page created: `wiki/concepts/paypal-fxaas.md`
- Updated: `wiki/companies/paypal.md` (source_count → 69)
- Index updated

## [2026-04-13] ingest | GitHub: fastlane-sample-application

- Cloned: <https://github.com/paypal-examples/fastlane-sample-application> @ bd9ba8c
- Stub file created: `raw/github-fastlane-sample-application.md`
- Detail directory: `raw/github-fastlane-sample-application/` (10 files)
- Source summary: `wiki/sources/source-github-fastlane-sample-application.md`
- Updated: `wiki/companies/paypal.md` (source_count → 68)
- Index updated

## [2026-04-13] ingest | PayPal Fastlane — Upgrade Guide

- Raw file created: `raw/paypal-fastlane-upgrade.md`
- Appended to existing source: `wiki/sources/source-paypal-fastlane-getting-started.md`

## [2026-04-13] ingest | PayPal Fastlane — Reference

- Raw file created: `raw/paypal-fastlane-reference.md`
- Appended to existing source: `wiki/sources/source-paypal-fastlane-getting-started.md` (key facts, full types, Raw Sources)

## [2026-04-13] ingest | PayPal Fastlane — 3D Secure

- Raw file created: `raw/paypal-fastlane-3d-secure.md`
- Appended to existing source: `wiki/sources/source-paypal-fastlane-getting-started.md` (3DS section + Raw Sources)

## [2026-04-13] ingest | PayPal Fastlane — Integrate Flexible (second tab)

- Raw file created: `raw/paypal-fastlane-integrate-flexible.md`
- Appended to existing source: `wiki/sources/source-paypal-fastlane-getting-started.md` (Quick Start vs Flexible comparison table + third raw file)

## [2026-04-13] ingest | PayPal Fastlane — Integrate (full code)

- Raw file created: `raw/paypal-fastlane-integrate.md`
- Appended to existing source: `wiki/sources/source-paypal-fastlane-getting-started.md` (integration details + Raw Sources)
- Updated: `wiki/concepts/paypal-fastlane.md` (client token pattern, SDK flow)
- Updated: `wiki/companies/paypal.md` (source_count → 67)
- Index updated

## [2026-04-13] ingest | PayPal Fastlane — Getting Started

- Raw file created: `raw/paypal-fastlane-getting-started.md` (7 images downloaded to raw/assets/)
- Source summary: `wiki/sources/source-paypal-fastlane-getting-started.md`
- Concept page created: `wiki/concepts/paypal-fastlane.md`
- Updated: `wiki/companies/paypal.md` (source_count → 66)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Upgrade Guide

- Raw file created: `raw/paypal-expanded-checkout-upgrade.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-upgrade.md`
- Updated: `wiki/companies/paypal.md` (source_count → 65)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Eligibility

- Raw file created: `raw/paypal-expanded-checkout-eligibility.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-eligibility.md`
- Updated: `wiki/companies/paypal.md` (source_count → 64)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Card Decline Errors

- Raw file created: `raw/paypal-expanded-checkout-card-decline-errors.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-card-decline-errors.md`
- Updated: `wiki/companies/paypal.md` (source_count → 63)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Reference Transactions (Initiate Future Transactions)

- Raw file created: `raw/paypal-expanded-checkout-reference-transactions.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-reference-transactions.md`
- Updated: `wiki/companies/paypal.md` (source_count → 62)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Handle Buyer Errors

- Raw file created: `raw/paypal-expanded-checkout-handle-errors.md`
- Appended to existing source: `wiki/sources/source-paypal-checkout-handle-errors.md` (confirms identical patterns for Expanded Checkout)

## [2026-04-13] ingest | PayPal Expanded Checkout — Update Order Details

- Raw file created: `raw/paypal-expanded-checkout-update-order-details.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-update-order-details.md`
- Updated: `wiki/companies/paypal.md` (source_count → 61)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Third-Party Network Token Processing

- Raw file created: `raw/paypal-expanded-checkout-3rd-party-token-processing.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-3rd-party-token-processing.md`
- Updated: `wiki/companies/paypal.md` (source_count → 60)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Level 2/Level 3 Processing

- Raw file created: `raw/paypal-expanded-checkout-level-2-3-processing.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-level-2-3-processing.md`
- Updated: `wiki/companies/paypal.md` (source_count → 59)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — SCA Payment Indicators

- Raw file created: `raw/paypal-expanded-checkout-sca-payment-indicators.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-sca-payment-indicators.md`
- Updated: `wiki/companies/paypal.md` (source_count → 58)
- Index updated

## [2026-04-13] concept | PayPal iOS SDK

- Created: `wiki/concepts/paypal-ios-sdk.md`
- Synthesizes: source-paypal-ios-card-payments, source-github-paypal-ios, source-paypal-ios-in-app-purchases
- Fills gap: Android SDK had a concept page but iOS did not

## [2026-04-13] ingest | PayPal Expanded Checkout — Real-Time Account Updater (RTAU)

- Raw file created: `raw/paypal-expanded-checkout-rtau.md` (2 images downloaded: rtau_diagram_mastercard.png, rtau_diagram_visa.png)
- Source summary: `wiki/sources/source-paypal-expanded-checkout-rtau.md`
- Updated: `wiki/companies/paypal.md` (source_count → 57)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Chargeback Protection Integration Guide

- Raw file created: `raw/paypal-expanded-checkout-chargeback-protection-integrate.md`
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-chargeback-protection.md` (mandatory fields + evidence submission flow)

## [2026-04-13] ingest | PayPal Expanded Checkout — Chargeback Protection

- Raw file created: `raw/paypal-expanded-checkout-chargeback-protection.md` (1 new image: CBP_Activate.png)
- Source summary: `wiki/sources/source-paypal-expanded-checkout-chargeback-protection.md`
- Updated: `wiki/companies/paypal.md` (source_count → 56)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Monitor Activity

- Raw file created: `raw/paypal-expanded-checkout-fpa-monitoring.md` (3 images downloaded to raw/assets/)
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Review Transactions

- Raw file created: `raw/paypal-expanded-checkout-fpa-review.md` (2 images downloaded to raw/assets/)
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Lists

- Raw file created: `raw/paypal-expanded-checkout-fpa-lists.md` (5 new images downloaded to raw/assets/)
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Filters

- Raw file created: `raw/paypal-expanded-checkout-fpa-filters.md` (9 images downloaded to raw/assets/)
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Disable

- Raw file created: `raw/paypal-expanded-checkout-fpa-disable.md` (2 new images downloaded to raw/assets/)
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Upgrade (FP → FPA)

- Raw file created: `raw/paypal-expanded-checkout-fpa-upgrade.md` (2 new images downloaded to raw/assets/)
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Activate (direct merchants)

- Raw file created: `raw/paypal-expanded-checkout-fpa-activate.md`
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`

## [2026-04-13] ingest | PayPal Expanded Checkout — FPA Getting Started (nav page)

- Raw file created: `raw/paypal-expanded-checkout-fpa-getting-started.md`
- Appended to existing source: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md` (raw_files + sub-pages section)

## [2026-04-13] ingest | PayPal Expanded Checkout — Fraud Protection Advanced (FPA)

- Raw file created: `raw/paypal-expanded-checkout-fraud-protection-advanced.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-fraud-protection-advanced.md`
- Updated: `wiki/companies/paypal.md` (source_count → 55)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Fraud Protection

- Raw file created: `raw/paypal-expanded-checkout-fraud-protection.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-fraud-protection.md`
- Updated: `wiki/companies/paypal.md` (source_count → 54)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Card Fields Events & Methods

- Raw file created: `raw/paypal-expanded-checkout-card-fields-events.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-card-fields-events.md`
- Updated: `wiki/companies/paypal.md` (source_count → 53)
- Index updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Card Field Properties

- Raw file created: `raw/paypal-expanded-checkout-card-field-properties.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-card-field-properties.md`
- Updated: `wiki/companies/paypal.md` (source_count → 52)
- Index and log updated

## [2026-04-13] ingest | PayPal Expanded Checkout — Card Fields Style Guide

- Raw file created: `raw/paypal-expanded-checkout-card-field-style.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-card-field-style.md`
- Updated: `wiki/companies/paypal.md` (source_count → 51)
- Index and log updated

## [2026-04-13] ingest | PayPal Expanded Checkout — acquirer reference number

- Raw file created: `raw/paypal-expanded-checkout-acquirer-reference-number.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-acquirer-reference-number.md`
- Updated: `wiki/companies/paypal.md` (source_count → 50)
- Index and log updated

## [2026-04-13] ingest | PayPal 3DS test scenarios

- Raw file created: `raw/paypal-3ds-test-scenarios.md` (all test card numbers preserved)
- Source summary: `wiki/sources/source-paypal-3ds-test-scenarios.md`
- Updated: `wiki/companies/paypal.md` (source_count → 49)
- Index and log updated

## [2026-04-13] ingest | PayPal 3DS response parameters

- Raw file created: `raw/paypal-3ds-response-parameters.md`
- Source summary: `wiki/sources/source-paypal-3ds-response-parameters.md`
- Updated: `wiki/companies/paypal.md` (source_count → 48)
- Index and log updated

## [2026-04-13] ingest | PayPal 3DS Orders API integration

- Raw file created: `raw/paypal-expanded-checkout-3ds-orders-api.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-3ds-orders-api.md`
- Updated: `wiki/companies/paypal.md` (source_count → 47)
- Index and log updated

## [2026-04-13] ingest | PayPal 3DS CardFields integration

- Raw file created: `raw/paypal-expanded-checkout-3ds-card-fields.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-3ds-card-fields.md`
- Updated: `wiki/companies/paypal.md` (source_count → 46)
- Index and log updated

## [2026-04-13] ingest | PayPal 3D Secure authentication

- Demo GIF CDN-restricted (not saved); noted in raw file
- Raw file created: `raw/paypal-expanded-checkout-3d-secure.md` (full 36-country eligibility table)
- Source summary: `wiki/sources/source-paypal-expanded-checkout-3d-secure.md`
- Updated: `wiki/companies/paypal.md` (source_count → 45)
- Index and log updated

## [2026-04-13] ingest | PayPal Expanded Checkout customize overview

- Raw file created: `raw/paypal-expanded-checkout-customize-overview.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-customize-overview.md`
- Updated: `wiki/companies/paypal.md` (source_count → 44)
- Index and log updated

## [2026-04-13] ingest | PayPal iOS in-app purchases flow

- Images downloaded: 3 option card icons to raw/assets/paypal-ios-iap-*.png
- Raw file created: `raw/paypal-ios-in-app-purchases.md`
- Source summary: `wiki/sources/source-paypal-ios-in-app-purchases.md`
- Updated: `wiki/companies/paypal.md` (source_count → 43)
- Index and log updated

## [2026-04-13] ingest | GitHub paypal/paypal-ios

- Cloned: <https://github.com/paypal/paypal-ios> @ 600a97a5f69ea6f44db3cf2f8b631276fd0152d8
- Stub file: `raw/github-paypal-ios.md`
- Detail directory: `raw/github-paypal-ios/` (17 files — 14 SDK + 3 Demo)
- Source summary: `wiki/sources/source-github-paypal-ios.md`
- Key finding: `.paylater` (not `.payLater`) — pending rename in next major version
- Key finding: `CardClient` also exposes `vault()` for card-without-purchase flow
- Updated: `wiki/companies/paypal.md` (source_count → 42)
- Index and log updated

## [2026-04-13] ingest | PayPal iOS SDK — card payments integration

- Raw file created: `raw/paypal-ios-card-payments.md`
- Source summary: `wiki/sources/source-paypal-ios-card-payments.md`
- Updated: `wiki/concepts/paypal-android-sdk.md` (iOS equivalent cross-reference)
- Updated: `wiki/companies/paypal.md` (source_count → 41)
- Index and log updated

## [2026-04-13] ingest | GitHub paypal/paypal-android

- Cloned: <https://github.com/paypal/paypal-android> @ 2685f88374fa09c17e5af6f3ea88ba622d940901
- Stub file: `raw/github-paypal-android.md`
- Detail directory: `raw/github-paypal-android/` (18 files — 13 SDK + 5 Demo)
- Source summary: `wiki/sources/source-github-paypal-android.md`
- Contradiction flagged: `PayPalWebCheckoutFundingSource` has no VENMO value despite docs claiming it
- Updated: `wiki/concepts/paypal-android-sdk.md` (contradiction callout)
- Updated: `wiki/companies/paypal.md` (source_count → 40)
- Cleaned up: `/tmp/paypal-android`
- Index and log updated

## [2026-04-13] ingest | PayPal Android SDK — card payments integration

- Images downloaded: 3 native checkout screenshots (deprecated section) to raw/assets/paypal-android-*.png
- Raw file created: `raw/paypal-android-card-payments.md`
- Source summary: `wiki/sources/source-paypal-android-card-payments.md`
- Concept page created: `wiki/concepts/paypal-android-sdk.md`
- Updated: `wiki/companies/paypal.md` (source_count → 39)
- Index and log updated

## [2026-04-13] ingest | PayPal Expanded Checkout integration guide

- Raw file created: `raw/paypal-expanded-checkout-integrate.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-integrate.md`
- Updated: `wiki/concepts/paypal-expanded-checkout.md` (3DS config, INSTRUMENT_DECLINED card vs button)
- Updated: `wiki/companies/paypal.md` (source_count → 38)
- Index and log updated

## [2026-04-13] ingest | GitHub @paypal/react-paypal-js v8.x source

- Cloned: <https://github.com/paypal/paypal-js> branch `release/react-paypal-js-v8` @ a074daab91e24b0f05232e942509f3f268a6a758
- Stub file: `raw/github-react-paypal-js-v8.md`
- Detail directory: `raw/github-react-paypal-js-v8/` (14 files saved)
- Source summary: `wiki/sources/source-github-react-paypal-js-v8.md`
- Updated: `wiki/companies/paypal.md` (source_count → 37)
- Index and log updated

## [2026-04-13] ingest | GitHub paypal/paypal-js

- Cloned: <https://github.com/paypal/paypal-js> @ f59f94baefea4b2ddb38553669ed0ac4ede86167
- Stub file: `raw/github-paypal-js.md`
- Detail directory: `raw/github-paypal-js/` (8 files saved)
- Source summary: `wiki/sources/source-github-paypal-js.md`
- Updated: `wiki/companies/paypal.md` (source_count → 36)
- Index and log updated
- Cleaned up: `/tmp/paypal-js-repo`

## [2026-04-13] ingest | @paypal/react-paypal-js v8.x README

- Raw file created: `raw/paypal-react-paypal-js-readme.md`
- Source summary: `wiki/sources/source-paypal-react-paypal-js-readme.md`
- Updated: `wiki/companies/paypal.md` (source_count → 35)
- Index and log updated

## [2026-04-13] ingest | PayPal JavaScript SDK best practices (CSP + COOP)

- Raw file created: `raw/paypal-javascript-sdk-best-practices.md`
- Source summary: `wiki/sources/source-paypal-javascript-sdk-best-practices.md`
- Updated: `wiki/companies/paypal.md` (source_count → 34)
- Index and log updated

## [2026-04-13] ingest | PayPal JavaScript SDK performance

- Raw file created: `raw/paypal-javascript-sdk-performance.md`
- Source summary: `wiki/sources/source-paypal-javascript-sdk-performance.md`
- Updated: `wiki/companies/paypal.md` (source_count → 33)
- Index and log updated

## [2026-04-13] ingest | PayPal JavaScript SDK reference

- Raw file pasted by user (3,727 lines): `raw/paypal-javascript-sdk-reference.md`
- Source summary: `wiki/sources/source-paypal-javascript-sdk-reference.md`
- Updated: `wiki/companies/paypal.md` (source_count → 32)
- Index and log updated

## [2026-04-13] ingest | PayPal JavaScript SDK script configuration

- Raw file created: `raw/paypal-javascript-sdk-configuration.md` (full param reference; locale table preserved verbatim)
- Source summary: `wiki/sources/source-paypal-javascript-sdk-configuration.md`
- Updated: `wiki/companies/paypal.md` (source_count → 31)
- Index and log updated

## [2026-04-13] ingest | PayPal JavaScript SDK overview

- Raw file created: `raw/paypal-javascript-sdk-overview.md`
- Source summary: `wiki/sources/source-paypal-javascript-sdk-overview.md`
- Updated: `wiki/companies/paypal.md` (source_count → 30)
- Index and log updated

## [2026-04-13] ingest | PayPal Expanded Checkout getting started

- Images downloaded: `paypal-expanded-checkout-3ds-sequence-diagram.png` (315K), `paypal-expanded-checkout-payment-methods.png` (261K)
- Raw file created: `raw/paypal-expanded-checkout-getting-started.md`
- Source summary: `wiki/sources/source-paypal-expanded-checkout-getting-started.md`
- Concept page created: `wiki/concepts/paypal-expanded-checkout.md`
- Updated: `wiki/companies/paypal.md` (source_count → 29)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout upgrade integration (checkout.js → JS SDK)

- Image downloaded: `paypal-checkout-upgrade-flow-diagram.svg` (55K)
- Raw file created: `raw/paypal-checkout-upgrade-integration.md`
- Source summary: `wiki/sources/source-paypal-checkout-upgrade-integration.md`
- Updated: `wiki/companies/paypal.md` (source_count → 28)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout validate user input

- Raw file created: `raw/paypal-checkout-validate-user-input.md`
- Source summary: `wiki/sources/source-paypal-checkout-validate-user-input.md`
- Updated: `wiki/companies/paypal.md` (source_count → 27)
- Index and log updated
- Completes full ingest of all 20 items in the Customize the Checkout Experience catalog

## [2026-04-13] ingest | PayPal Checkout update order details

- Raw file created: `raw/paypal-checkout-update-order-details.md`
- Source summary: `wiki/sources/source-paypal-checkout-update-order-details.md`
- Updated: `wiki/companies/paypal.md` (source_count → 26)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout standalone buttons

- Raw file created: `raw/paypal-checkout-standalone-buttons.md`
- Source summary: `wiki/sources/source-paypal-checkout-standalone-buttons.md`
- Updated: `wiki/companies/paypal.md` (source_count → 25)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout show cancellation page

- Raw file created: `raw/paypal-checkout-show-cancellation-page.md`
- Source summary: `wiki/sources/source-paypal-checkout-show-cancellation-page.md`
- Updated: `wiki/companies/paypal.md` (source_count → 24)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout shipping module

- Image downloaded: `paypal-shipping-module-review-page.png` (1.1MB)
- Raw file created: `raw/paypal-checkout-shipping-module.md`
- Source summary: `wiki/sources/source-paypal-checkout-shipping-module.md`
- Updated: `wiki/companies/paypal.md` (source_count → 23)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout save payment methods for recurring

- 7 images downloaded to `raw/assets/paypal-rba-use-case-*.png`
- Raw file pasted by user (1280+ lines): `raw/paypal-checkout-save-payment-methods-recurring.md`
- Source summary: `wiki/sources/source-paypal-checkout-save-payment-methods-recurring.md`
- Updated: `wiki/companies/paypal.md` (source_count → 22)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout recurring payments module

- Raw file created: `raw/paypal-checkout-recurring-payments-module.md`
- Source summary: `wiki/sources/source-paypal-checkout-recurring-payments-module.md`
- Updated: `wiki/concepts/recurring-payments.md` — expanded usage_pattern table to all 8 values; fixed H1→H2
- Updated: `wiki/companies/paypal.md` (source_count → 21)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout single-page applications

- Raw file created: `raw/paypal-checkout-single-page-app.md`
- Source summary: `wiki/sources/source-paypal-checkout-single-page-app.md`
- Updated: `wiki/companies/paypal.md` (source_count → 20)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout pay another account

- Raw file created: `raw/paypal-checkout-pay-another-account.md`
- Source summary: `wiki/sources/source-paypal-checkout-pay-another-account.md`
- Updated: `wiki/companies/paypal.md` (source_count → 19)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout pass line items

- Image downloaded: `paypal-line-items-paysheet-example.png`
- Raw file created: `raw/paypal-checkout-pass-line-items.md`
- Source summary: `wiki/sources/source-paypal-checkout-pass-line-items.md`
- Updated: `wiki/companies/paypal.md` (source_count → 18)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout pass buyer identifier

- Raw file created: `raw/paypal-checkout-pass-buyer-identifier.md`
- Source summary: `wiki/sources/source-paypal-checkout-pass-buyer-identifier.md`
- Updated: `wiki/companies/paypal.md` (source_count → 17)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout overcharge handling

- Image downloaded: `paypal-overcharge-handling-flow.png` (715K swimlane diagram)
- Raw file created: `raw/paypal-checkout-overcharge-handling.md`
- Source summary: `wiki/sources/source-paypal-checkout-overcharge-handling.md`
- Updated: `wiki/companies/paypal.md` (source_count → 16)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout messaging with buttons

- Images downloaded: 5 PNG files to `raw/assets/` (header, vertical stack, horizontal stack, standalone PayPal, standalone Pay Later)
- Raw file created: `raw/paypal-checkout-messaging-with-buttons.md`
- Source summary: `wiki/sources/source-paypal-checkout-messaging-with-buttons.md`
- Updated: `wiki/companies/paypal.md` (source_count → 15)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout handle funding failures

- Raw file created: `raw/paypal-checkout-handle-funding-failures.md`
- Source summary: `wiki/sources/source-paypal-checkout-handle-funding-failures.md`
- Updated: `wiki/companies/paypal.md` (source_count → 14)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout handle errors

- Raw file created: `raw/paypal-checkout-handle-errors.md`
- Source summary: `wiki/sources/source-paypal-checkout-handle-errors.md`
- Updated: `wiki/companies/paypal.md` (source_count → 13)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout display payment methods

- Raw file created: `raw/paypal-checkout-display-payment-methods.md`
- Source summary: `wiki/sources/source-paypal-checkout-display-payment-methods.md`
- Updated: `wiki/companies/paypal.md` (source_count → 12)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout display funding source

- Raw file created: `raw/paypal-checkout-display-funding-source.md`
- Source summary: `wiki/sources/source-paypal-checkout-display-funding-source.md`
- Updated: `wiki/companies/paypal.md` (source_count → 11)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout contact module

- Images downloaded: `paypal-contact-module-add-email.png`, `paypal-contact-module-select-phone.png`
- Raw file created: `raw/paypal-checkout-contact-module.md`
- Source summary: `wiki/sources/source-paypal-checkout-contact-module.md`
- Updated: `wiki/companies/paypal.md` (source_count → 10)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout authorize and capture

- Raw file created: `raw/paypal-checkout-authorize-and-capture.md`
- Source summary: `wiki/sources/source-paypal-checkout-authorize-and-capture.md`
- Updated: `wiki/companies/paypal.md` (source_count → 9)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout customize overview

- Raw file created: `raw/paypal-checkout-customize-overview.md`
- Source summary: `wiki/sources/source-paypal-checkout-customize-overview.md` (feature catalog with thematic groupings)
- Updated: `wiki/companies/paypal.md` (source_count → 8)
- Index and log updated

## [2026-04-13] ingest | PayPal best practices — vaulted payments

- Images downloaded: `paypal-best-practices-vault-onboarding-preselect.png`, `paypal-best-practices-vault-frictionless-login.png` (overview image reused from prior ingest)
- Raw file created: `raw/paypal-best-practices-vault-payment.md`
- Source summary: `wiki/sources/source-paypal-best-practices-vault-payment.md`
- Updated: `wiki/companies/paypal.md` (source_count → 7)
- Index and log updated

## [2026-04-13] ingest | PayPal best practices — recurring payments

- Image downloaded: `raw/assets/paypal-best-practices-recurring-implementation.png` (overview image reused from prior ingest)
- Raw file created: `raw/paypal-best-practices-recurring-payment.md`
- Source summary: `wiki/sources/source-paypal-best-practices-recurring-payment.md`
- Updated: `wiki/companies/paypal.md` (source_count → 6)
- Index and log updated

## [2026-04-13] ingest | PayPal best practices — one-time payments

- Images downloaded: 7 PNG files to `raw/assets/` (overview, cart placement, PDP placement, checkout page, loading page, paysheet, Pay Now flow diagram)
- Raw file created: `raw/paypal-best-practices-one-time-payment.md`
- Source summary: `wiki/sources/source-paypal-best-practices-one-time-payment.md`
- Updated: `wiki/companies/paypal.md` (source_count → 5)
- Index and log updated

## [2026-04-13] ingest | PayPal best practices for Pay with PayPal

- Images downloaded: 4 PNG files to `raw/assets/` (overview, one-time, recurring, vaulted flows)
- Raw file created: `raw/paypal-best-practices-pay-with-paypal.md`
- Source summary: `wiki/sources/source-paypal-best-practices-pay-with-paypal.md`
- Updated: `wiki/companies/paypal.md` (source_count → 4, lint fixes)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout recurring payments guide

- Raw file created: `raw/paypal-checkout-recurring-payment.md`
- Source summary: `wiki/sources/source-paypal-checkout-recurring-payment.md`
- Concept page created: `wiki/concepts/paypal-vault.md` (setup tokens, payment tokens, VaultController)
- Concept page created: `wiki/concepts/recurring-payments.md` (billing cycles, usage patterns, stored credentials)
- Updated: `wiki/companies/paypal.md` (vault section, source_count → 3)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout server-side shipping callbacks variant

- Raw file created: `raw/paypal-checkout-integrate-server-side-shipping.md` (same page, "Server Side Shipping Callback" tab selected)
- New content: `orderUpdateCallbackConfig` (callbackUrl, callbackEvents), merchant 422 decline error codes, `landingPage`/`shippingPreference` experienceContext fields, updated server.js
- Updated source page: `wiki/sources/source-paypal-checkout-integrate-one-time-payment.md` — appended raw file, expanded shipping callbacks section

## [2026-04-13] ingest | PayPal Checkout integrate one-time payment guide

- Raw file created: `raw/paypal-checkout-integrate-one-time-payment.md` (verbatim webpage content + full code samples)
- Source summary: `wiki/sources/source-paypal-checkout-integrate-one-time-payment.md`
- Updated: `wiki/companies/paypal.md` (App Switch, error handling, refunds, source_count → 2)
- Updated: `wiki/concepts/paypal-checkout.md` (error handling table, App Switch section)
- Index and log updated

## [2026-04-13] ingest | PayPal Checkout getting started guide

- Raw file created: `raw/paypal-checkout-getting-started.md` (verbatim webpage content + image references)
- Images referenced: `raw/assets/paypal-checkout-workflow-sequence-diagram.png`, `raw/assets/paypal-optimal-payment-methods-ui.png` (inline attachments — saved to assets directory)
- Source summary: `wiki/sources/source-paypal-checkout-getting-started.md`
- Company page created: `wiki/companies/paypal.md`
- Concept page created: `wiki/concepts/paypal-checkout.md`
- Index updated

## [2026-04-13] init | Wiki created

Payments industry research wiki initialized. Schema forked from my-wiki and adapted for payments-only focus. Directory structure created. Seed content written (index, log, overview).

## [2026-11-08] ingest | Stripe S01 canonical updates

- Approved update of 48 existing Stripe source summaries and 31 concepts; 32 factual November captures and 16 navigation-only indexes, retained dated raw history and scoped contradictions. Independent reviews, 96 closing answers, three coordinator audits and scoped validation recorded under `tracking/ingest/stripe/stripe-campaign-01/updates/`. Zero new sources; historical count/catalog repair and S02 execution remain separate. No commit or push. See [[stripe-log]].

## [2026-11-09] ingest | Stripe S02 canonical updates

- Applied the approved 91 contributions to 86 existing source summaries after full independent first reviews and bounded corrections. Consolidated six Payment Links updates plus unchanged URL-parameter context in one independently reviewed source, preserving all eight historical raw identities. Audited 29 existing concepts and applied reviewed concept merges before sources. 68 new captures provide factual evidence; 23 remain navigation only. Three fixed coordinator evidence audits and 182 actual answers passed, with scoped validation under `tracking/ingest/stripe/stripe-campaign-02/updates/`. Zero new sources; recorded count 666 and historical owner-inventory 668 discrepancy remain. Broader catalog repair, outside-scope counterparts, S03, collection and publication are separate. No commit or push.
