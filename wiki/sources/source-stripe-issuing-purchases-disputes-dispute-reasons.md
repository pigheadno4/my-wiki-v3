---
title: "Stripe Issuing — Dispute reasons and evidence"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/disputes/dispute-reasons"
raw_files:
  - "stripe-issuing-purchases-disputes-dispute-reasons-2026-12-29.md"
  - "stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, card-networks]
---

## December 29, 2026 · Dispute reasons

For Stripe Issuing disputes filed as **Not received** or **Other**, select service for digital products. **Canceled** still requires a return initiation date for merchandise, but the December guide no longer says Stripe checks that date against receipt for this reason.

- Use **Not received** if the business canceled the purchase. Also use **Not received** if the cardholder canceled, never received the merchandise and received no refund. For **Canceled**, the cardholder must have canceled without a refund and must prove they returned or attempted to return merchandise received despite cancellation. Record the product type, description, expected date, cancellation policy availability, cancellation date and reason, plus the return date and status for merchandise. A cancellation contrary to a provided policy is invalid. Networks automatically reject filings within 15 days of cancellation (lines 13–34).
- For a quality-related return with a refund expected, use **Not as described**. Stripe still documents checking that the merchandise return date follows receipt. For services or digital products, wait 15 days after cancellation and dispute only the unused portion (lines 33, 98–134).

On November 7, 2026, **Not received** and **Other** listed digital product separately. On December 29, 2026, both required product type fields count digital products as services (both captures, lines 142 and 158). The November **Canceled** row described Stripe validating that return followed receipt. December removes that statement while retaining the merchandise return date and status requirements. Both captures retain the check for **Merchandise not as described** (lines 25–26 and 106). The flight and rental date edits and revised success-rate heading are editorial (lines 170–175 and 188–195).

Evidence — [[raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-12-29|Dispute reasons, December 29]] · Canceled, lines 13–34. Merchandise not as described, lines 104–116. Not received and Other, lines 136–166. Before submitting any dispute, lines 180–186.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Before submitting

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Disputes|Issuing]] guide describes reason selection and evidence. Review the information before filing because submission locks dispute evidence. Exclude any partial refund from the disputed amount. For consumer disputes such as Not received, Not as described or Canceled, the cardholder must first try to resolve the issue with the business. Provide a precise description of what was purchased beyond the details in the clearing record. The guide gives a withdrawal window of the first 24 hours after submission. See [[source-stripe-api-issuing-disputes-create|Create]], [[source-stripe-api-issuing-disputes-update|Update]] and [[source-stripe-api-issuing-dispute-submit|Submit]] for the distinct API steps and [Evidence](https://docs.stripe.com/issuing/purchases/disputes/how-to-submit.md#evidence) for file format guidance. [November guide, lines 168–195](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L168-L195)

## Cancellation, non-delivery and condition

- **Canceled.** Use for an eligible cardholder cancellation or return without a refund. The guide directs canceled merchandise that never arrived or a merchant-canceled purchase to **Not received**. Received merchandise requires proof of return or an attempt to return it. Supply the complete current location if the business refused delivery of the return. For a provided cancellation policy, explain how the cancellation complied with it. Stripe checks that return follows receipt. The guide says networks reject filings within 15 days of the cancellation date. [November guide, lines 11–34](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L11-L34)
- **Not received.** The cardholder participated and did not receive the purchase. Required evidence includes product type and description, and the expected date. The general missing-refund instruction in this section points to **Canceled**. The **Canceled** section separately sends canceled, undelivered merchandise to **Not received**. Keep the facts of who canceled, whether the purchase arrived and whether goods were returned. [November guide, lines 11–15 and 32–34](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L11-L34) · [Not received, lines 136–150](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L136-L150)
- **Merchandise or service not as described.** The Dashboard combines the separate merchandise and service reasons under **Not as described**. Merchandise requires receipt and attempted return evidence, a return date after receipt, and a return description. Dispute only the unused or returned amount. For services or digital products, provide receipt, cancellation and explanatory evidence, wait 15 days after cancellation, and dispute only the unused portion. [November guide, lines 98–134](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L98-L134)

## Processing errors, fraud and authorization

- **Duplicate, paid by other means, or incorrect amount.** The processing errors section requires exactly one of the four evidence types it lists: cash receipt, check image, original transaction ID or card statement. Dispute only the duplicate transaction for Duplicate or Paid by other means. For Incorrect Amount, document the correct amount and dispute only the incorrect portion. When the duplicate used a different card or alternative payment method, the guide calls for the applicable statement image, check image or cash receipt. [November guide, lines 36–55](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L36-L55)
- **Fraudulent.** Confirm the cardholder did not participate and that the actor was not known to them. Cancel the affected card before API filing. The guide says Dashboard fraud filing automatically cancels it. The network might reject card-present cases where liability defaults to the issuer, or card-not-present cases where the buyer authenticated. [November guide, lines 57–76](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L57-L76)
- **No valid authorization.** This reason is available in the API. In the Dashboard, use **Other** and identify the lack of authorization in the explanation. For overcapture, dispute only the excess. Network and regional rules can allow overcaptures or bar authorization disputes for certain merchant categories. [November guide, lines 78–96](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L78-L96)
- **Other.** Explain the applicable situation. Stripe manually recategorizes this reason and says the situation must fit a network-approved dispute condition. [November guide, lines 152–166](../../raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07.md#L152-L166)

## Raw Sources

- [[raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-12-29|December 29, 2026 · Dispute reasons]]

- [[raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-11-07|November 7, 2026 Issuing dispute reasons and evidence guide]]
