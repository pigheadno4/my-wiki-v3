---
title: "Stripe — Dispute Prevention"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/prevention"
raw_files:
  - "stripe-disputes-prevention-2026-12-29.md"
  - "stripe-disputes-prevention-overview-2026.md"
  - "stripe-disputes-prevention-2026.md"
tags: [stripe, disputes, prevention, radar, verifi, order-insights, smart-disputes, ce-30, vamp]
---

## December 29, 2026 · Dispute prevention

Stripe routes transaction data through Verifi’s Order Insights for Visa and Ethoca’s Consumer Clarity for Mastercard to help cardholders recognize charges before disputing them. Businesses can also use Radar rules to refund selected disputes automatically without increasing their dispute rate or incurring a dispute received fee.

- Sign up through Dispute settings and manage prevention in the Dashboard. Stripe supplies existing transaction data at lookup without requiring a separate integration. CE 3.0-eligible Order Insights data can block a dispute entirely.
- Automatic resolution can cost less than contesting certain disputes and may help businesses exit VAMP or similar monitoring programs.
- Smart Disputes prepares evidence for eligible card disputes that still arrive. The May 10, 2026 wiki summary overstated its effect by attributing dispute-rate reductions to all three tools. Stripe distinguishes responding to remaining disputes from preventing them.

The May 10, 2026 capture titled Understand fraud linked to fraud detection and prevention resources (lines 4–16). A separate May 10 capture at the same URL, Dispute prevention, already described Radar refunds, Order Insights, eligible CE 3.0 blocking and Smart Disputes (lines 8–16, 35–47). Its integration description named only Verifi (lines 27–29). December 29, 2026 names both direct integrations and explicitly maps Visa to Verifi’s Order Insights and Mastercard to Ethoca’s Consumer Clarity (lines 25–29). December also replaces “any that do come through” with “eligible remaining disputes,” consistent with the eligibility restriction already stated in May (May lines 45–47, December lines 39–41). These edits clarify routing and scope without establishing a launch date or a change in eligibility.

Evidence — [[raw/stripe-disputes-prevention-2026-12-29|Dispute prevention, December 29]] · December 29, 2026 lines 9–17, Benefits lines 19–25, Deflection lines 27–29, Resolution lines 32–34 and Smart Disputes lines 37–41.

Related — [[stripe]] · [[stripe-disputes]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Overview of Stripe's three dispute prevention tools: resolution (Radar rules auto-refund), deflection (Order Insights / Verifi transaction data), and Smart Disputes (AI evidence submission). All reduce dispute rate and costs.

- [[source-stripe-disputes-api#August 2025 Basil Dispute Preventions]] — 2025-08-27.basil reference. Dated dispute prevention case-type values and separately described statuses.

## Three Prevention Tools

### 1. Resolution (Radar Rules)
- Set custom rules in Radar to automatically refund specific disputes
- Auto-resolved disputes: **don't count toward dispute rate** + **no dispute received fee**
- Configure at: Dashboard → Dispute settings → Radar rules

### 2. Deflection (Order Insights via Verifi)
- Sends extra transaction data to cardholders when they call their issuer
- Helps cardholder recognize the charge before initiating a dispute
- With CE 3.0 eligible data (Order Insights): can **block disputes entirely**
- **No integration required** — Stripe connects directly to Verifi using existing transaction data

### 3. Smart Disputes
- AI rules engine builds tailored evidence packet from transaction + cardholder + Stripe network data
- Automatically submits before deadline for eligible card disputes
- Complements prevention: prevention reduces inbound disputes; Smart Disputes handles those that still arrive

## Key Benefit

Auto-resolved disputes don't count toward dispute rate → helps exit VAMP and other monitoring programs.

## Related Pages

- [[disputes]] — concept page (updated with prevention tools)
- [[stripe-dispute-monitoring-programs]] — VAMP and other programs
- [[source-stripe-disputes-how-disputes-work]] — full dispute lifecycle

## Raw Sources

- [[raw/stripe-disputes-prevention-2026-12-29|December 29, 2026 · Dispute prevention]]

- [[raw/stripe-disputes-prevention-overview-2026|Previous capture for comparison]]

- [[stripe-disputes-prevention-2026]] — verbatim Stripe dispute prevention overview (5 diagram images)
