---
title: "Stripe — Workflows use cases"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/use-cases"
raw_files:
  - "stripe-workflows-use-cases-2026-11-07.md"
tags: [stripe, workflows]
---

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

- [[raw/stripe-workflows-use-cases-2026-11-07|workflows/use-cases · 2026-11-07]]
