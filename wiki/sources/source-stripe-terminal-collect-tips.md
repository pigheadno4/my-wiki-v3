---
title: "Stripe Terminal: Collect Tips"
type: source
date_ingested: 2026-04-27
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/collecting-tips/overview"
raw_files:
  - "stripe-terminal-features-collecting-tips-overview-2026-11-07.md"
  - "stripe-terminal-collect-tips-2025.md"
tags: [stripe, stripe-terminal, tipping, in-person-payments, payment-intents]
date_updated: 2026-12-22
---

## November 2026 · terminal/features/collecting-tips/overview

The November 7, 2026 Terminal overview compared voluntary on-reader and on-receipt tipping, including capture requirements, reader and market coverage, integration support, charge limits and how tips appeared in payment records.

> [!warning] Contradiction
> The April 27, 2026 overview said both methods required manual capture. The November overview allowed `capture_method=automatic` or `capture_method=manual` for on-reader tipping because the total was known at authorization. On-receipt tipping still required `capture_method=manual` because the merchant added the tip after authorization through overcapture (L44).

- Both methods used the PaymentIntents API. Only one method could apply to a `PaymentIntent`. Mandatory tips had to be included in the original `PaymentIntent` amount and could not use either voluntary method (L9–14, L49–51).
- **On-reader tipping** covered any merchant category and card brand. The overview described support across all Terminal SDKs generally, but listed only Android, iOS and React Native SDKs for BBPOS WisePad 3 in AU, CA, FR, DE, IE, NL, NZ, SG and GB (L22–23, L31–35, L40–41, L49).
- **Stripe Reader S700/S710 and BBPOS WisePOS E** shared a 40-market on-reader list, including HK and MX, and supported all SDKs and server-driven integrations in the comparison (L24–30, L37–39). The tipping list alone did not establish general WisePOS E deployment or account eligibility in HK or MX.
- **On-receipt tipping** was listed for the US only, with any reader, all SDKs and server-driven integrations. Merchant categories were restricted and the listed brands were Visa, Mastercard, American Express and Discover (L25–41).
- For both methods, the maximum charge amount applied to the total including the tip. The on-reader column specified eight or nine digits depending on the currency (L42).
- The reader automatically added the selected tip before authorization. The response returned the tip in `amount_details`. After capture, `amount`, `amount_authorized` and `amount_captured` on the Charge all included the tip. The customer’s statement showed the total without waiting for settlement (L44–45, L57–65).
- For on-receipt tipping, the merchant passed the total including the tip as `amount_to_capture`. The Charge retained the original pre-tip `amount_authorized`, so the tip was `amount` minus `amount_authorized`. The customer’s initial pending authorization was later updated to include the tip (L43–45, L57–58, L65–68).

## Summary

Overview of the two voluntary tip collection methods in Stripe Terminal, plus guidance on mandatory tips. Both methods use the PaymentIntents API and require manual capture.

## Key Takeaways

- **Two voluntary tip methods**:
  - **On-reader tipping** — reader displays suggested tip amounts to the customer before payment is collected; tip is automatically added by the reader and appears in `amount_details` on the PaymentIntent
  - **On-receipt tipping** — tip is added by the merchant at capture time via `amount_to_capture`; most commonly used with printed paper receipts
- **Mandatory tips** must be baked into the original `PaymentIntent` `amount`; on-receipt and on-reader methods cannot be used for mandatory tips
- **Can't mix methods**: once on-reader tipping is used on a `PaymentIntent`, on-receipt tipping cannot be applied to the same `PaymentIntent`

## On-reader vs On-receipt: Key Differences

| Dimension | On-reader | On-receipt |
| --- | --- | --- |
| Country availability | Wide (AU, CA, FR, DE, IE, NL, NZ, SG, GB for WisePad 3; many more for S700/S710 + WisePOS E) | US only |
| Supported readers | BBPOS WisePad 3, WisePOS E, Stripe Reader S700/S710 | Any reader |
| Merchant category | Any | Restricted |
| Card brands | Any | Visa, Mastercard, American Express, Discover |
| Customer experience | Tip prompt shown on reader screen | Tip set via POS integration or paper receipt |
| Credit card statement | Shows full amount immediately | Shows pending auth updated at settlement |

## API Behavior

| | On-reader | On-receipt |
| --- | --- | --- |
| How tip is submitted | Reader adds tip automatically during payment processing | Merchant passes `amount_to_capture` (inclusive of tip) at capture |
| Tip in API response | Returned in `amount_details` object on the PaymentIntent | Derivable from Charge: `amount` − `amount_authorized` |
| Charge object fields | `amount`, `amount_authorized`, `amount_captured` all equal (inclusive of tip) | `amount_authorized` = pre-tip; `amount` = `amount_captured` = inclusive of tip |

## See Also

- [[stripe-terminal-tipping]] — concept page for tipping in Stripe Terminal
- [[stripe-terminal]] — full Stripe Terminal concept page
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-terminal-features-collecting-tips-overview-2026-11-07|terminal/features/collecting-tips/overview · 2026-11-07]]

- [[stripe-terminal-collect-tips-2025]] — verbatim webpage content
