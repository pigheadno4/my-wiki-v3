---
title: "Stripe — Route off-session payments with Orchestration"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-off-session-payments]
canonical_url: "https://docs.stripe.com/payments/off-session-payments/orchestration"
raw_files:
  - "stripe-payments-off-session-payments-orchestration-2026-12-29.md"
  - "stripe-payments-off-session-payments-orchestration-2026-11-07.md"
---

## December 29, 2026 · Route off-session payments with Orchestration

Enable Orchestration on each off-session card payment so active routing rules select the processor. After the attempt, check the selected processor and matching configuration in the Dashboard or inspect the linked `PaymentRecord` for the processor type.

- Obtain access to both the Off-Session Payments and Stripe Orchestration private previews, onboard the destination processor and activate a routing configuration. Connect, raw card data and Smart Retries are excluded. (L13–21)
- Create and activate sandbox rules in the Dashboard. A rule can select a main processor and an optional retry processor. Set `payments_orchestration.enabled=true` in the server-side `POST /v2/payments/off_session_payments` request without supplying a processor ID or routing-rule ID. (L23–32, L52–58)
- Test with sandbox rules and test payment methods. After the attempt, check **Processor** and **Recent activity** on the Dashboard payment details page. Alternatively, retrieve the `PaymentRecord` referenced by `payment_record` and inspect `processor_details.type`. Confirm the intended rule and processor and review processor-specific limitations. These checks establish routing, not payment success. (L60–64)

November 7, 2026 directed users to confirm the intended rule and processor in a sandbox. December 29, 2026 adds the post-attempt Dashboard fields and the linked `PaymentRecord` lookup (November L50–52, December L60–64). The server-side example changed from `2026-04-22.preview` with `amount`, `cadence=recurring` and empty `metadata` to `2026-12-16.preview` with `raw_amount.amount`, `payment_method_options.card.stored_credential_usage=recurring` and `retries.enabled=false`. The new example omits `metadata` and uses sample customer and payment method IDs (November L29–46, December L31–56). Neither a mandatory migration nor a new retry default is established. Both captures retain the private-preview prerequisites, card-only scope, exclusions, optional routing-rule retry processor and per-payment opt-in (November L9–25, L48, December L9–27, L58).

Evidence — [[raw/stripe-payments-off-session-payments-orchestration-2026-12-29|Route off-session payments with Orchestration, December 29]] · Before you begin L17–21, Configure routing rules [Dashboard] L23–25, Create an off-session payment [Server-side] L27–58, Verify routing L60–64. Feature exclusions appear at L11–15.

## Related

[[stripe]] · [[stripe-off-session-payments]]

## Raw Sources

- [[raw/stripe-payments-off-session-payments-orchestration-2026-12-29|December 29, 2026 · Route off-session payments with Orchestration]]

- [[raw/stripe-payments-off-session-payments-orchestration-2026-11-07|Previous November 7 capture for comparison]]

