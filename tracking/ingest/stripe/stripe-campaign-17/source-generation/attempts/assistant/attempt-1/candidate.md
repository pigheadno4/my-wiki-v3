---
title: "November 2026 Stripe Dashboard Assistant"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/assistant"
raw_files:
  - "stripe-assistant-2026-11-07.md"
tags: [stripe, dashboard, payments-analytics, ai]
---

## Answers and Dashboard actions

The Stripe Dashboard assistant summarizes relevant Stripe documentation and support articles using retrieval-augmented generation. It also queries Payments analytics and explains payment performance in natural language. Example questions include payment and refund lookup, payment success rates and shifts in authentication performance (raw lines 5–18, 31–42).

The assistant can take actions in the Dashboard. The product-creation illustration requires the user to confirm the action. Other examples ask for a Payment Link, a price change or a promotion code. A multi-task prompt is supported when the assistant can complete every step. The guide leaves account eligibility, the full action set and success for a particular prompt unspecified (raw lines 14–18, 44–52).

## Open or restart a conversation

Open the drawer from the Dashboard help icon or a prompt in **Understand your payments** on the Payments analytics page. To start over, open the assistant's overflow menu and choose **Restart conversation** (raw lines 20–29).

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-payments-recommendations]] for the separate Payments analytics recommendations surface.
- [[source-stripe-building-with-ai]] for Stripe's developer AI tools.

## Raw Sources

- [[raw/stripe-assistant-2026-11-07|Stripe Dashboard assistant guide]]
