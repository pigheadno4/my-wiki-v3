---
title: "Stripe: iDEAL | Wero Payments"
type: source
date_ingested: 2026-05-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/ideal"
raw_files:
  - "stripe-payments-ideal-2026-12-29.md"
  - "stripe-changelog-clover-2025-11-17-ideal-transaction-id-2026-11-07.md"
  - "stripe-payments-ideal-2026-11-07.md"
  - "stripe-ideal-2025.md"
tags: [stripe, ideal, wero, netherlands, eur, bank-redirect, authenticated, sepa-debit, kvk]
---

## December 29, 2026 · iDEAL - Wero payments

Enable iDEAL | Wero to accept bank redirects from customers in the Netherlands for at least 0.01 EUR. Customers authenticate with their bank and Stripe immediately confirms success or failure.

- Activation is immediate subject to review. Check account location and business restrictions. Netherlands-based businesses must display their KvK registration number on their website. Businesses elsewhere must display the equivalent local official registration number. Disclose drop-shipping if applicable, avoid deceptive practices and provide at least two of email, phone, support URL and support mailing address. Connect accounts must identify their actual business.
- Manual and partial capture are unsupported. Off-session and subscription payments use a reusable SEPA Direct Debit `PaymentMethod` generated after iDEAL | Wero authentication. Stripe’s API support table marks off-session payments as private preview.

Full, partial and multiple refunds are limited to the remaining refundable amount within 180 days of the original payment and cannot be canceled after submission. After seven days without a failure signal Stripe considers the refund successful. If it fails, Stripe returns the amount to your balance and you must refund another way.

> [!warning] Contradiction
> The archived May 3, 2026 acceptance guide’s source caption says “no minimum”. The December 29, 2026 overview specifies 0.01 EUR for payments (line 81).

November 7, 2026 listed merchant countries, registration-number display and category rules without specifying a transaction minimum or contact-count requirement (lines 26–111, 155–180). December 29, 2026 retains those countries, display requirements and categories, specifies a 0.01 EUR minimum and adds review, website and appeal guidance (lines 31–81). It clarifies how SEPA supports recurring payments, marks off-session payments as private preview and explains refund cancellation and failure rules (November lines 44–46, 151–153, December lines 107–124, 142–163).

Evidence — [[raw/stripe-payments-ideal-2026-12-29|iDEAL - Wero payments, December 29]] · Lines 20–27, 31–81, 82–130, 132–163, 165–197

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The May 3 and November 7, 2026 full captures describe iDEAL | Wero (formerly iDEAL) as a Netherlands-based, customer-initiated online bank payment method. A Dutch customer pays in **EUR**, redirects to their bank to authenticate with a second factor, and Stripe describes immediate notification of payment success or failure. The bank experience varies. The captured merchant-location list includes 40 Stripe account countries; this differs from the Netherlands customer location. Listing an account country or product does not establish a particular merchant's enablement, buyer authentication, payment execution, settlement, or a specific SDK flow.

## Migration notice, dated to the captures

Both captures repeat Stripe's notice that Wero acquired iDEAL, integrations should be rebranded to **iDEAL | Wero in Q1 2026**, and merchants should **switch to Wero during 2026 and 2027** to continue accepting bank redirects from Dutch customers. The Q1 instruction was already in the May 3 capture and is past relative to the November 7 capture. The repeated notice does not establish a later exact cutoff, completion for any merchant, or replacement of a particular API or SDK. See the separately linked Wero migration guide for implementation details.

## Method properties and setup

- **Customer and currency**: customers in the Netherlands; presentment in EUR. The captured page lists 40 eligible Stripe account locations separately from payer location.
- **Bank flow**: customer-initiated authenticated bank transfer with redirect, second-factor authentication, and immediate payment outcome notification. Manual capture support is **No**.
- **Recurring**: the overview points to **SEPA Direct Debit** for recurring payments; it does not itself specify a saved mandate, later off-session charge, or subscription implementation.
- **Products**: Connect, Checkout, Payment Links, Subscriptions, Invoicing, and Elements are listed. Standard payout timing is stated; no specific payout date is guaranteed.
- **Front-end display**: for Stripe front-end products, enable iDEAL in the Stripe Dashboard payment-method settings. Stripe then determines relevant methods to display. The page routes to hosted Checkout and Elements quickstarts, with Invoicing and Payment Links also configurable from Dashboard. This setup/display step does not authenticate the buyer or prove payment success. The November Elements quickstart link differs from May's link, without evidence here of SDK or endpoint removal.
- **Manual or future-use paths**: the overview links separate accept-a-payment and save-details guides and a GitHub sample. Their links are navigation; this overview alone does not define their client/server or version conditions.

- [[raw/stripe-changelog-basil-2025-06-30-ideal-buut-support-2026-11-07]] — 2025-06-30.basil reference. iDEAL BUUT bank and readback-only BIC additions.

- [[source-stripe-ideal-accept-payment#November 2025 Clover Finom iDEAL issuer]] — 2025-11-17.clover reference. Dated addition of the Finom issuer for iDEAL.

- [[raw/stripe-changelog-clover-2025-12-15-mollie-ideal-issuer-2026-11-07]] — 2025-12-15.clover reference. Dated Mollie issuer option for iDEAL.

- [[raw/stripe-changelog-clover-2026-01-28-adds-adyen-as-an-issuer-for-ideal-payments-2026-11-07]] — 2026-01-28.clover reference. Dated Adyen issuer option for iDEAL.

### November 2025 Clover iDEAL transaction ID

The November 17, 2025 Clover changelog adds the returned `payment_method_details.ideal.transaction_id` for a successful iDEAL payment. The three documented readback surfaces are the [[source-stripe-api-charges-object#Detail locators|Charge]], [[source-stripe-api-payment-attempt-record-object|Payment Attempt Record]], and [[source-stripe-api-payment-record-object|Payment Record]]. The note says iDEAL fraud-prevention scheme rules require the card issuer to request the identifier in some cases. It does not specify those cases, the identifier format, nullability, what unsuccessful payments return, or a settlement outcome. (November changelog lines 9–23.)

All seven SDK change tables list the matching three object bindings, with language-specific names. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. See [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 25–76.)

## Disputes, refunds, and registration

The captures say customers cannot dispute iDEAL | Wero payments with their bank and should contact the merchant with concerns. Full and partial refunds are supported. A payment can be refunded up to **180 days after the original payment**; a refund can remain `pending` for **up to seven days**, and is considered successful after seven days only **if no failure signal is received**. Immediate payment outcome notification is distinct from refund finality and from settlement.

For website registration, a Netherlands-based business must clearly show its **KVK Chamber of Commerce company registration number**; a business based elsewhere must display its equivalent local official registration number. For Connect, the connected account's name must map to its **actual business**, not the platform, because customers see that name during the payment flow.

## November 7, 2026 eligibility category addition

The November capture adds a list **in addition to** Stripe's general prohibited and restricted business categories. It says the following are **prohibited or restricted** from using iDEAL | Wero: adult content, entertainment and sex-related products or services; cannabis businesses except cannabidiol (CBD); NFTs; payment facilitators processing for sub-merchants; peer-to-peer money transfers; contracts for difference; weapons and firearms; donation-based crowdfunding; creator economy and live-streaming businesses; open-loop gaming; traders in precious metals or minerals; and businesses whose activities are prohibited by applicable law or regulation, with examples including terrorist financing, human trafficking, illegal narcotics dealing, and shell banks (new raw lines 165-180). The page groups these under one combined label; it does **not** classify each listed category individually as prohibited versus restricted or establish any particular merchant's eligibility. The older full capture ends after its Connect section and has no such list (old raw lines 153-159).

## Related

- [[stripe]] — company context.
- [[stripe-ideal]] — iDEAL | Wero concept and connected source routes.
- [[stripe-sepa-debit]] — SEPA Direct Debit used for recurring payments.

## Raw Sources

- [[raw/stripe-payments-ideal-2026-12-29|December 29, 2026 · iDEAL - Wero payments]]

- [[raw/stripe-changelog-clover-2025-11-17-ideal-transaction-id-2026-11-07|November 17, 2025 Clover iDEAL transaction ID changelog]]
- [[raw/stripe-payments-ideal-2026-11-07|November 7, 2026 iDEAL | Wero overview]] — full 180-line page, including the new eligibility category section.
- [[raw/stripe-ideal-2025|May 3, 2026 iDEAL | Wero overview]] — prior 159-line page; MP4 payment-flow demonstration remains an external URL.
