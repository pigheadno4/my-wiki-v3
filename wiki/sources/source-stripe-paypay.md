---
title: "Stripe: PayPay Payments"
type: source
date_ingested: 2026-05-07
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/paypay"
raw_files:
  - "stripe-payments-paypay-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-paypay-payments-japan-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-removes-capture-method-parameter-for-paypay-payments-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-paypay-connect-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-accounts-paypay-onboarding-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-add-paypay-payments-settings-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-add-paypay-public-preview-2026-11-07.md"
  - "stripe-payments-paypay-2026-11-07.md"
  - "stripe-paypay-2025.md"
tags: [stripe, wallets, paypay, japan, jpy, redirect]
---

## December 29, 2026 · PayPay payments

Stripe’s December 29, 2026 guide requires approval for PayPay and lists B2C businesses in Japan as eligible, excluding B2B. Customers in Japan can authorize single-use domestic payments of 50 to 1,000,000 JPY.

- Check Stripe’s restrictions and PayPay’s additional prohibitions. Vouchers require PayPay approval, and MCC `6051` is prohibited. PayPay can decline any business. The website must match onboarding information, describe the offer and payment flow, identify digital sales and include a complete Specified Commercial Transactions Act disclosure.
- Enable PayPay in Dashboard payment method settings for Stripe front-end products or follow the manual configuration guide. PayPay authorization expires five minutes after redirect. Stripe expires the attempt one hour after its creation and reports `payment_intent_payment_attempt_expired`.

> [!warning] Contradiction
> The December product matrix excludes Connect. The earlier May and November wallet tables and November payment-method support table described invitation-based access. These sources do not establish eligibility for a particular platform.

November 7, 2026 listed instant provisional access, B2B and B2C, and a complete Specific Conditions of Transaction Acceptance page (lines 11–12, 18–29). December 29, 2026 requires approval, excludes B2B, adds PayPay’s prohibited categories and discretionary review, and calls for a complete Specified Commercial Transactions Act disclosure (lines 11–12, 18–41). Domestic JPY limits and both expiry rules stayed the same (November lines 50–59, December lines 62–71). December drops the account-type row but still marks Connect unsupported and adds a private-preview label to the negative off-session entry (November lines 18–21, 125–132, December lines 18–22, 135–152).

Evidence — [[raw/stripe-payments-paypay-2026-12-29|PayPay payments, December 29]] · December 29, 2026 lines 11–14, 18–52, 62–71, 125–152, 164–172 and 180–184.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

[[stripe]] documents PayPay as a customer-initiated, single-use digital wallet (`paypay`). The November 7, 2026 overview lists domestic Japanese merchants and customers, JPY, prices from JPY 50 to JPY 1,000,000, and the standard payout schedule. It confirms payment outcomes immediately. May 7, 2026 documents the same currency, transaction range and standard payout.

## Eligibility

November lists B2B and B2C merchants, instant provisional access, and possible review after activation. The website must match the onboarding information, clearly describe the products or services and payment flow, identify any digital goods or services for sale, and include a complete Specific Conditions of Transaction Acceptance (SCTA) page. The table prohibits MCC 6051 for cryptocurrency exchanges and wallets. It explains that restricted MCCs can require additional onboarding information and gives Stripe Support as the route to appeal capability restrictions. May also listed other categories at PayPay's discretion.

## Authorization and expiry

The customer chooses PayPay, opens it by QR code or web on desktop, or in the PayPay app or browser on mobile, and authorizes with PayPay. In the standard redirect flow the customer leaves the checkout page and returns automatically after a short delay or manually. An eligible custom integration can keep its page open and present a separate custom QR variant. The overview gives no eligibility criteria or integration contract for this variant. Stripe immediately confirms success or failure after authorization. Browser return alone does not establish the payment outcome.

PayPay-side authorization expires five minutes after redirect. Stripe separately expires the payment attempt one hour after creation of that attempt and reports `payment_intent_payment_attempt_expired`. See [[source-stripe-paypay-accept-payment]] for the separately dated acceptance guide.

## Product and API support

The November overview lists full-page and embedded Checkout, Payment Links, Payment Element, and in-app payments. It excludes Express Checkout Element, Payment Method Messaging Element, Managed Payments, Billing, Invoicing, Customer Portal, and Terminal. Radar is in private preview, with access by request to Stripe. The matrix lists Checkout Sessions and PaymentIntents and excludes SetupIntents, `setup_future_usage`, off-session charges, recurring payments, manual capture, partial capture, multicapture, and overcapture. May documented Checkout in payment mode only and excluded Express Checkout Element. Eligible front-end integrations can enable PayPay in the Dashboard for dynamic method selection, and manually configured integrations follow the acceptance guide.

### September 2025 PayPay single-use preview

This September 30, 2025 changelog introduces single-use PayPay for businesses in Japan. It appears under the Clover release family, and the endpoint links and direct API upgrade header pin `2025-09-30.preview`.

The REST table adds `paypay_payments` in `capabilities` on Account Create, Update, and the Account object. It lists `paypay` in Charge, PaymentRecord, and PaymentAttemptRecord payment-method details, ConfirmationToken preview and test creation data, and the PaymentMethod Create and object and PaymentMethodConfiguration Create, Update, and object surfaces. It also lists `paypay` under PaymentIntent Create, Confirm, and Update `payment_method_data` and `payment_method_options`, under returned PaymentIntent `payment_method_options`, and under SetupIntent Create, Confirm, and Update `payment_method_data`.

Separate enum rows label Checkout Session Create, payment method data, type and list surfaces, excluded methods on PaymentIntent Create and the object, and Payment Link Create, Update, and the object. Some differently labeled rows share destinations, including ConfirmationToken test Create, Customer payment-method List, and Payment Link Create. The `PaymentMethod` enum label points to the ConfirmationToken object’s `type` anchor. The `PaymentIntent` object label for `excluded_payment_method_types` points to the corresponding PaymentIntent Create anchor. These are link destinations in the enum table. The separate REST parameter table lists the direct schema surfaces described above. The SDK tables vary by language and the upgrade lists beta SDKs.

The SetupIntent rows are preview schema entries. The announcement’s product scope is single-use, and the later method profile above excludes SetupIntents and recurring payments. Account capability fields alone do not establish eligibility, activation, or Connect access. See the separate dated profiles and support tables below for Connect.

### September 2026 preview PayPay capture method parameter removal

The September 30, 2026 changelog says PayPay is generally available for eligible businesses in Japan accepting one-time online payments. In the public preview, the REST change row removes `payment_method_options.paypay.capture_method` from PaymentIntent Create, Update, and Confirm. The field links in the prose point to the earlier `2026-08-26.preview` schema, and the REST upgrade specifies `Stripe-Version: 2026-09-30.preview`. Stripe directs integrations that set the field to remove it before upgrading and warns of possible compile or type-check errors. Manual capture requests already failed and automatic capture continues. The capture gives no exact error or post-upgrade handling for a legacy request that still sets the field to `automatic` (raw lines 9–29 and 93–102).

A separate REST change row marks the Account object field `Account.business_profile.specified_commercial_transactions_act_url` as changing from optional to required. That row gives no request operation or URL validation rules. See the [[#January 2026 preview PayPay Accounts v1 onboarding parameters|January preview onboarding note]] for the separately dated URL history. The September capture establishes no specific account’s eligibility or transaction outcome (raw lines 9–21 and 31–33).

### September 2026 Endive PayPay API support

The September 30, 2026 Endive release documents PayPay for eligible Japan-based accounts accepting one-time online payments. Customers authorize each payment by redirecting to PayPay. Stripe lists PaymentIntents, Checkout, Payment Element, Payment Links, and iOS and Android Payment Sheets, with full and partial refunds. This release excludes recurring payments, subscriptions and Terminal. Enable PayPay in Dashboard payment method settings. Onboarding platform-controlled connected accounts requires an approved PayPay Connect platform (changelog raw lines 9–21).

| REST change | Named scope |
| --- | --- |
| `specified_commercial_transactions_act_url`, `paypay_payments` | Account Create, Update and returned object. The URL is in `business_profile`. `paypay_payments` is listed under both `capabilities` and `settings`. |
| `paypay` parameter and readback | Charge and Payment Record and Payment Attempt Record `payment_method_details`, ConfirmationToken preview and test Create, PaymentIntent Create, Confirm and Update in `payment_method_data` and `payment_method_options` plus returned options, PaymentMethod Create and object, PaymentMethodConfiguration Create, Update and object, and SetupIntent Create, Confirm and Update `payment_method_data`. |
| `paypay` enum | Checkout Session Create exclusions, Payment Link Create, Update and object `payment_method_types`, PaymentIntent Create, Confirm and Update exclusions and object, SetupIntent Create and Update exclusions and object, the listed Intent and test ConfirmationToken payment method data types, ConfirmationToken preview type, and PaymentMethod type on Create, object and List including Customer List. |

The tables cover specific schemas (raw lines 25–35). Their SetupIntent entries do not establish PayPay support for setup or successful recurring use. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 115–122). The note leaves individual activation, eligibility criteria and approval mechanics unspecified. See [[#Connect documentation|the separately documented Connect scope]] and [[stripe-wallets#PayPay Details|PayPay wallet guidance]].

## Connect documentation

- [[#September 2026 Endive PayPay API support|September 2026 Endive eligibility and Connect access]] — Onboarding for platform-controlled connected accounts requires a PayPay-approved platform.

The May 7 and November 7 method profiles exclude Connect. November explicitly excludes platforms and marketplaces in account eligibility and marks Connect unsupported in the product matrix. Three captured tables list PayPay Connect as supported with footnote 8, which directs readers to request an invite. See the May wallets table ([row 80](../../raw/stripe-wallets-2025.md#L80), [footnote line 88](../../raw/stripe-wallets-2025.md#L88)), the November wallets table ([row 91](../../raw/stripe-payments-wallets-2026-11-07.md#L91), [footnote line 100](../../raw/stripe-payments-wallets-2026-11-07.md#L100)), and the November payment-method support table ([row 200](../../raw/stripe-payments-payment-methods-payment-method-support-2026-11-07.md#L200), [footnote line 209](../../raw/stripe-payments-payment-methods-payment-method-support-2026-11-07.md#L209)). These dated documents disagree. They do not establish whether a particular platform can get an invitation or accept PayPay in live mode. See [[stripe-wallets]] for the companion wallet summary.

Stripe sends a computed statement descriptor based on the payment descriptor and applicable account configuration to its PayPay partner integration. PayPay controls whether and how it displays the descriptor. The link to general Connect descriptor guidance does not establish PayPay Connect eligibility.

- [[source-stripe-paypay#September 2026 Endive PayPay API support]] — 2026-09-30.endive reference. Dated PayPay API and separately scoped Connect capabilities.

### August 2025 Basil PayPay Accounts v1 onboarding

The August 27, 2025 Basil changelog documents two Accounts v1 inputs for PayPay onboarding of applicable connected accounts: `settings.paypay_payments.goods_type` and `business_profile.specified_commercial_transactions_act_url`. Stripe says an update to either field causes PayPay to attempt onboarding automatically. The note gives no exact eligibility criteria, validation rules, approval or status notification. The differently dated Connect disagreement above still applies to those sources. (Changelog raw lines 9–16.)

The REST table adds the business-profile URL to [[source-stripe-api-accounts-create|Account Create]], [[source-stripe-api-accounts-update|Update]] and the [[source-stripe-api-accounts-object|Account object]]. It lists the `settings.paypay_payments` parent only on Create and Update, even though the introductory prose calls both Account object fields. The direct upgrade header is `Stripe-Version: 2025-08-27.basil`. The SDK tables list different bindings, with no PHP binding change and Go and .NET using parameter types linked to Create. (Changelog raw lines 20–82.)

### November 2025 preview PayPay Connect capability

The November 17, 2025 preview documents a PayPay onboarding path for connected Accounts v1 in Japan. It calls for `settings.paypay_payments.goods_type` and `business_profile.specified_commercial_transactions_act_url`, then directs the platform to request the `paypay_payments` capability for the account. The earlier August Basil note separately describes an automatic onboarding attempt when either field is updated for an applicable account. Neither changelog shows that an attempt or capability request resulted in approval or activation. (November changelog lines 9–20. August changelog lines 9–16.)

The REST table lists the profile URL on [[source-stripe-api-accounts-create|Account Create]], [[source-stripe-api-accounts-update|Account Update]] and the [[source-stripe-api-accounts-object|Account object]]. It lists the settings parent `paypay_payments` on Create and Update only. The SDK change tables mark PHP unaffected and link Go and .NET parameter bindings to Create. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. The note gives no exact `goods_type` values, acceptance criteria, status, timing or validation response. (November changelog lines 24–86.)

The November 2026 general method profile separately excludes Connect in its eligibility and product lists. The dated sources leave live availability for an individual platform unresolved. (November 2026 PayPay overview lines 18–21 and 118–126.) See [[stripe-wallets#PayPay Details|PayPay wallet guidance]] and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]].

### January 2026 preview PayPay Accounts v1 onboarding parameters

The January 28, 2026 preview adds programmatic onboarding information for Japanese PayPay Connect through Accounts v1. Under `settings.paypay_payments`, `site.type` describes an accessible, restricted or in-development website. The release names `username` and `site_password` as required development-site credentials. The password is write-only. Account readback gives a `password_provided` boolean. `additional_files` is an array of supplementary file IDs. Upload these through [[source-stripe-api-files-create|Files Create]] with `purpose=account_requirement`. (January changelog lines 9–23.)

The REST table adds `site` and `additional_files` on Account Create, [[source-stripe-api-accounts-update#Onboarding and field restrictions|Update]] and the returned Account object. It gives no separate URL row. Go and .NET show object and Update-linked bindings. The direct REST upgrade uses `Stripe-Version: 2026-01-28.preview`. The capture gives no full validation contract, approval state, or result for a specific platform. The separately dated method-profile and support-table disagreement above remains unresolved. (Lines 27–84.)

> [!warning] Contradiction
> The [January preview prose](../../raw/stripe-changelog-clover-2026-01-28-accounts-paypay-onboarding-2026-11-07.md#L17) says `business_profile.specified_commercial_transactions_act_url` had previously been Dashboard-only. The [August 2025 Basil change](../../raw/stripe-changelog-basil-2025-08-27-add-paypay-payments-settings-2026-11-07.md#L9-L25) describes API updates to that field and lists it on Account Create, Update and the object. The [November 2025 preview](../../raw/stripe-changelog-clover-2025-11-17-paypay-connect-2026-11-07.md#L9-L29) likewise lists the URL on those Accounts v1 surfaces. These are versioned documentation claims. They leave the historical Dashboard-only boundary unresolved.

See [[stripe-wallets#PayPay Details|PayPay wallet guidance]] and [[#November 2025 preview PayPay Connect capability|the November preview capability request]].

- [[source-stripe-paypay#September 2026 preview PayPay capture method parameter removal]] — 2026-09-30.preview reference. Dated PayPay capture-method request migration.

## Refunds and disputes

Merchants can submit full or partial refunds from the Dashboard or Refunds API up to 365 days from the original payment. The method's maximum window is separate from the merchant's return policy. November describes instant refunds that cannot be canceled. PayPay returns the amount to the original PayPay balance or linked payment source without processing a reversal. Check the Refund object's final `succeeded` or `failed` status in the Dashboard or API, or read Stripe's `refund.updated` and `refund.failed` events. Failure returns funds to the merchant's Stripe balance and requires another method to refund the customer. May already describes the window, instant processing, and final status handling.

The November overview excludes standard partial and full disputes. Customers cannot file PayPay chargebacks through that standard process, and Stripe does not debit the merchant's balance for a dispute. PayPay may direct customer inquiries to the merchant, who can issue a full or partial refund.

## Raw Sources

- [[raw/stripe-payments-paypay-2026-12-29|December 29, 2026 · PayPay payments]]

- [[raw/stripe-changelog-endive-2026-09-30-paypay-payments-japan-2026-11-07|September 2026 Endive PayPay API support]]
- [[raw/stripe-changelog-endive-2026-09-30-removes-capture-method-parameter-for-paypay-payments-2026-11-07|September 30, 2026 preview PayPay capture method removal changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-paypay-connect-2026-11-07|November 17, 2025 preview PayPay Connect capability changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-accounts-paypay-onboarding-2026-11-07|January 28, 2026 preview PayPay Accounts v1 onboarding parameters changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-add-paypay-payments-settings-2026-11-07|August 27, 2025 Basil PayPay Accounts v1 onboarding changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-add-paypay-public-preview-2026-11-07|September 30, 2025 PayPay single-use preview changelog]]
- [[raw/stripe-payments-paypay-2026-11-07|November 7, 2026 PayPay overview]]
- [[raw/stripe-paypay-2025|May 7, 2026 PayPay overview]] — verbatim webpage content (109 lines), with Markdown emphasis normalized for webhook
