---
title: "November 2026 Stripe India international payments"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/india-accept-international-payments"
raw_files:
  - "stripe-india-accept-international-payments-2026-11-07.md"
tags: [stripe, india, exports, payments]
---

## November 2026 Stripe India international payments

The November 7, 2026 guide describes invite-only access for select India businesses. For buyers outside India, registered sole proprietorships, LLPs and companies can use INR or non-INR presentment within the guide's conditions. The capture describes Visa and Mastercard presentment in 135+ currencies and American Express in INR or USD. Non-INR transactions require additional onboarding and API information and an export declaration (raw lines 5–26).

### Enroll for exports and select a purpose code

Opt in to exports for live use. Without opt-in, export charges are sandbox-only. A valid Importer Exporter Code is required for physical goods. For services it is optional except for international Amex acceptance or when taking benefits under India's Foreign Trade Policy. Choose the RBI purpose code closest to the business's product from the supported list. A Stripe account has one purpose code. The Dashboard can update enrollment, IEC and code after activation, and a common beneficial owner's IEC can be shared by the owner's export businesses as described in the guide. The exact supported codes are in the [[raw/stripe-india-accept-international-payments-2026-11-07|captured purpose-code table]] (raw lines 17–47 and 341–384).

### Payment fields and billing

- For international payments with non-India-issued cards, send the customer's name, billing address with a two-letter country code and charge description. For physical goods also send shipping address with a two-letter country code. The service walkthrough passes its description on the PaymentIntent, and the goods walkthrough adds `shipping.address` there. The goods request fixture uses a software-services description despite the goods-specific prose (raw lines 49–56, 62–84 and 135–165).
- Both walkthroughs show the buyer's name and billing address on either a classic Customer or a customer-configured Account. The dated guide describes Accounts v2 as generally available for Connect users and in public preview for others. It points to the Reusable payment methods for Global Payouts Dashboard preview and pins the Accounts v2 samples to `2026-10-28.preview` (raw lines 84–133 and 165–206).
- For recurring services, supply name and address. Stripe generates the description from invoice item text. The v1 Invoice Item samples use `customer_account` for the customer-configured Account and `customer` for a classic Customer. Recurring physical goods require shipping on the buyer object (raw lines 212–324).

### Authentication and payouts

> [!warning] Contradiction
> The general fraud section says international card payments require two-factor authentication using 3D Secure. The recurring best-practices section says 3D Secure is not mandatory when selling to international customers. The capture leaves the exact authentication rules and any exemption unresolved (raw lines 208–210 and 326–330).

The recurring section recommends making terms and cancellation steps clear, canceling within two business days of the initial request, and limiting further attempts to the stated card-network rule of eight per card after an initial decline (raw lines 330–335).

Stripe describes paying out domestic and international proceeds in INR, with potentially separate same-day payouts and an **International** Dashboard label. Standard Chartered Bank emails advice listing included export charges on the day an export payout is processed (raw lines 58–60 and 337–339).

## Related Pages

- [[stripe]] and [[stripe-index#Additional Stripe documentation|Additional Stripe documentation]]
- [[source-stripe-accounts-v2-use-accounts-as-customers#Overview|Accounts v2 customer modeling]]
- [[source-stripe-api-mandates-object#September 2026 Endive India card mandate details|Separate India card mandate reference]]
- [India FAQ](https://support.stripe.com/questions/india-faq), [request a Stripe India invitation](https://stripe.com/in/contact/sales), [IEC application](https://dgft.gov.in/CP/) and [3D Secure guidance](https://support.stripe.com/questions/3d-secure-authentication-for-international-card-payments-to-indian-businesses)

## Raw Sources

- [[raw/stripe-india-accept-international-payments-2026-11-07|November 2026 Stripe India export payments guide]]
