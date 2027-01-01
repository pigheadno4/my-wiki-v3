---
title: "Stripe — Workflows use cases"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/use-cases"
raw_files:
  - "stripe-workflows-use-cases-2026-12-29.md"
  - "stripe-workflows-use-cases-2026-11-07.md"
tags: [stripe, workflows]
---

## December 29, 2026 · Workflows use cases

The December 29, 2026 Stripe Dashboard examples send Slack notifications for large payments, tag customers as VIPs and route Radar early fraud warnings to refunds or team review. The Slack example triggers on `payment_intent.succeeded` for at least 1,000 USD. You can adjust or remove the threshold.

Before publishing, install and connect the Slack app if needed, invite it to the channel if absent and configure the channel and message (L22–24, L44–57).

- The separate tagging example emails a team member about a handwritten note for a successful payment over 1,000 USD. Only a payment over 2,000 USD also sets the triggering customer’s `Tier` metadata to `VIP`. Otherwise the workflow ends successfully after the email. The editor defaults both currencies to the business location (L63–72, L90–99, L123–134).
- Retrieve the charge using the Radar warning’s charge ID. Refund the charge only if its amount is below your regional dispute fee. At or above the fee, email a team member the charge ID and amount for review. The currency defaults to the business location (L145–151, L165–180, L193–215).

> [!warning] Contradiction
> The fraud branch calls for investigation, but its email body asks the recipient to add a handwritten thank-you note before shipping (L147–151, L195–199).

On November 7, 2026, the first example emailed a team member about a handwritten note for purchases over 1,000 USD and defaulted the currency to the business location (L13–20, L38–48). On December 29, 2026, it explicitly selects USD and sends a Slack notification starting at 1,000 USD (L13–24, L38–51). The tagging link changed from `order_personalization` to `customer_tagging` while the strict payment thresholds stayed the same (November 7 L81–89, December 29 L68–76). The fraud setup changed from entering 15 USD for a US example to entering your regional dispute fee, with `15` illustrative. The refund comparison and conflicting email instructions persisted (November 7 L161–166, L192–195, L210–214, December 29 L147–151, L177–180, L195–199).

Evidence — [[raw/stripe-workflows-use-cases-2026-12-29|Workflows use cases, December 29]] · December 29, 2026 L11–57 for Slack notifications, L59–136 for VIP tagging and L138–217 for Radar refund and review branches.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 capture described three Dashboard workflow examples for personalizing orders, tagging valuable customers and responding to Stripe Radar early fraud warnings.

## Key takeaways and detail locators

- **Personalize orders.** The example used a successful PaymentIntent with an amount strictly above 1,000 USD to trigger an email asking a team member to include a handwritten thank-you note before shipping. The email drew the customer ID and amount from the payment (L13–L20, L34–L64).
- **Tag valuable customers.** After the same email step, a second condition checked whether the individual payment exceeded 2,000 USD. If so, the workflow used the trigger’s customer ID to set customer metadata `Tier` to `VIP`. Otherwise, it ended successfully without further action (L76–L85, L109–L147).
- **Currency and recipe links.** The purchase examples specified USD, while the editor instructions said the currency defaulted to the business location for both thresholds (L19, L40, L81–L84, L105, L138). Both purchase recipe links pointed to `order_personalization`. The fraud recipe linked to `fraud_warning_refund` (L24, L89, L170). The links alone did not establish the templates’ contents.
- **Respond to early fraud warnings.** A Radar early fraud warning triggered retrieval of the charge using the warning’s charge ID. The workflow refunded the charge only when its amount was strictly below the dispute fee. The editor defaulted to the business location’s currency, and the US example used 15 USD. The refund used the amount and charge ID associated with the warning (L153–L166, L180–L208).
- **Escalate other charges.** At or above the fee, the workflow emailed a team member with the charge ID and amount (L161–L166, L210–L230).

> [!warning] Contradiction
> The fraud example described the email as a request to investigate the charge (L162–L166), but its setup instructions asked the recipient to include a handwritten thank-you note before shipping (L214).

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-use-cases-2026-12-29|December 29, 2026 · Workflows use cases]]

- [[raw/stripe-workflows-use-cases-2026-11-07|workflows/use-cases · 2026-11-07]]
