---
title: "Stripe — Bot Abuse Prevention"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/bot-abuse"
raw_files:
  - "stripe-radar-bot-abuse-2026-12-29.md"
  - "stripe-radar-bot-abuse-2026-11-07.md"
  - "stripe-radar-bot-abuse-2026.md"
tags: [stripe, radar, bot, bot-score, abuse, checkout, sigma, rules]
---

## December 29, 2026 · Bot abuse prevention

Radar Pro can automatically block payments through Checkout integrations, advanced integrations or Radar Sessions when their bot score exceeds the configured threshold.

- Scores range from 0 to 99. Higher scores indicate greater likelihood of bot activity without establishing fraud or malicious intent. Use them to enforce anti-scripting or anti-bot policies.
- View the score under **Risk scores** on the payment details page. Use the bot risk control without custom rules or write custom threshold rules using `:bot_score:`.

On November 7, 2026, Stripe listed Stripe Checkout, Custom Checkout, Radar Sessions and Web Elements for scoring and automatic blocking (L15, L30–L35). On December 29, 2026, it listed Checkout integrations, advanced integrations and Radar Sessions (L15, L30–L35). The revised labels do not establish a change in coverage. Both guides describe the same Radar Pro features, score interpretation and threshold options (L11, L15–L17, L25–L26, L35–L37 in both captures).

Evidence — [[raw/stripe-radar-bot-abuse-2026-12-29|Bot abuse prevention, December 29]] · How bot score works (L13–L17), Block payments using bot score (L19–L26) and Block payments using bot risk control (L28–L37)

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · radar/bot-abuse

The November 7, 2026 guide described Radar Pro bot scoring and automatic blocking for payments made through Stripe Checkout, Custom Checkout, Radar Sessions or Web Elements.

- Radar assigned a score from 0 to 99, with higher scores indicating a greater likelihood that a bot made the payment. A high score did not establish fraud or malicious intent. Stripe recommended using the score to enforce anti-scripting or anti-bot policies rather than as a standalone fraud signal (L15–L17).
- Merchants could view the score under **Risk scores** on the payment details page and write custom rules using `:bot_score:` to block payments above a threshold they defined (L25–L26).
- The Radar Pro bot risk control automatically blocked payments whose scores exceeded the configured threshold without requiring custom rules (L11, L30–L37).
- The May 10, 2026 guide documented Sigma access through `radar_abuse_prevention_attributes.bot_score`. The November guide did not address whether that access changed (May, “Block payments using bot score”, November L19–L37).

> [!warning] Contradiction
> The earlier summary limited bot scoring to Stripe Checkout. The May guide named Checkout without explicitly excluding other integrations. The November guide listed four integrations for both scoring and automatic blocking (L15, L30–L35).

- [[stripe]]

## Summary

Radar assigns a bot score (0–99) to Stripe Checkout payments to detect bot-driven payment attempts. Not a fraud signal — use for anti-bot/anti-scripting policies.

## Bot Score

- Range: 0–99 (higher = more likely bot-made)
- Available only for **Stripe Checkout** payments
- High score ≠ fraudulent; bot may not be malicious — use to enforce anti-scripting policies

## Access

| Method | Detail |
| --- | --- |
| Dashboard | Payment details → Risk scores section |
| Sigma | `radar_abuse_prevention_attributes.bot_score` |
| Radar rules | Custom rule on `:bot_score:` with threshold |

## Related Pages

- [[stripe-radar]] — concept page (updated with bot abuse section)

## Raw Sources

- [[raw/stripe-radar-bot-abuse-2026-12-29|December 29, 2026 · Bot abuse prevention]]

- [[raw/stripe-radar-bot-abuse-2026-11-07|radar/bot-abuse · 2026-11-07]]

- [[stripe-radar-bot-abuse-2026]] — verbatim bot abuse prevention guide
