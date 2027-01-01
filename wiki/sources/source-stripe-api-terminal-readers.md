---
title: "Stripe — Readers"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/api/terminal/readers"
raw_files:
  - "stripe-api-terminal-readers-2026-12-29.md"
  - "stripe-api-terminal-readers-2026-11-07.md"
---

## December 29, 2026 · Readers

The Stripe Terminal Readers API reference distinguishes deferred, failed and successful reader asset deployments from updates and outcomes for actions sent to a reader. It also indexes reader management, payment, gift card, display, input collection and simulation endpoints.

- `terminal.reader.deployment_deferred` reports a deferred asset deployment. `terminal.reader.deployment_failed` reports failure and `terminal.reader.deployment_succeeded` reports success.
- `terminal.reader.action_updated`, `terminal.reader.action_failed` and `terminal.reader.action_succeeded` describe actions sent to a reader. An action update alone does not establish success.
- The three simulation endpoints use `/v1/test_helpers/terminal/readers/:id/`.

On November 7, 2026, the Events section listed only the three reader action events (L93–105). On December 29, 2026, it retained those entries and added three asset deployment events (L93–114). The endpoint list remained unchanged (both captures L7–91). The addition documents distinct deployment outcomes without establishing a rollout date or a change to request requirements.

Evidence — [[raw/stripe-api-terminal-readers-2026-12-29|Readers, December 29]] · Endpoints L7–91, including simulation helpers L81–91. Events L93–111, including asset deployments L104–111. Reader definition L113.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-api-terminal-readers-2026-12-29|December 29, 2026 · Readers]]

- [[raw/stripe-api-terminal-readers-2026-11-07|Previous November 7 capture for comparison]]

