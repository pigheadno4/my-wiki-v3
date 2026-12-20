---
title: "Stripe — Manage disputes through pre-arbitration and arbitration"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/arbitration"
raw_files:
  - "stripe-disputes-arbitration-2026-11-07.md"
tags: [stripe, disputes, arbitration, connect, webhooks]
---

## November 2026 Stripe dispute arbitration

The November 7 [[stripe]] guide covers eligible businesses that enable manual appeals in **Settings → Payments → Disputes**. For indirect Connect charges, including those using `on_behalf_of`, the platform enables and manages appeals. For direct charges, enable appeals on the connected account and use the full Dashboard or the API. Express Dashboard and embedded components lack this workflow. A platform managing direct-charge appeals through the API needs appeals enabled on both accounts and sends the connected account in `Stripe-Account`. It can also use the connected account's full Dashboard (raw lines 17–32).

### Network deadlines and fees

- **Visa non-fraud and Mastercard:** When the issuer rejects the initial response and files pre-arbitration, the business has 20 days to submit targeted evidence or implicitly assumes liability. If escalating to arbitration, the issuer has 10 days for Visa or 15 days for Mastercard and implicitly assumes liability if it misses that window.
- **Visa fraud:** The business's initial response counts as pre-arbitration. If the issuer rejects it, the business has seven days to appeal directly to arbitration or implicitly assumes liability.
- Stripe's appeal fee is nonrefundable regardless of outcome. Separate card network filing, ruling and possible technical-violation fees vary. Technical violations can incur fees even if the business wins. Stripe charges network fees after the network invoices it, generally about a month after the ruling (raw lines 34–59).

### Appeal status and evidence submission

After appeals are enabled, an eligible dispute moves from `under_review` to `appeal_needs_response`. Its `evidence_details.due_by` becomes the appeal deadline, while `payment_method_details.card.case_type` stays `chargeback`. Monitor the documented `charge.dispute.updated` snapshot or `v1.charge.dispute.updated` thin event and verify signatures before acting. After submission, status becomes `appeal_under_review` and the appeal evidence is read-only. Terminal `won` or `lost` emits `charge.dispute.closed`. Ordinary dispute evidence remains readable during an appeal and cannot be updated (raw lines 61–79).

Use [[source-stripe-disputes-api#Stage or submit dispute evidence|Dispute Update]] with `evidence.appeal.card.reason_for_filing`. Submission requires a nonempty reason and permits up to five optional file IDs uploaded with purpose `dispute_evidence`. The guide supports the parameter with any GA REST API version. An SDK must target `2026-10-28.endive` or later. Specify `submit=false` to stage changes. Omitting it during an evidence update submits all staged evidence immediately. Set `submit=true` alone to submit staged evidence without changing it (raw lines 81–123).

[[source-stripe-api-disputes-close#Overview|Closing the dispute]] while it is in `appeal_needs_response` irreversibly marks it `lost`. The sandbox section illustrates making a dispute eligible for appeal and simulating the outcome (raw lines 125–155).

## Related Pages

- [[disputes#Dispute Lifecycle|Dispute lifecycle]]
- [[source-stripe-disputes-responding#September 2026 preview dispute appeals|September 2026 preview dispute appeals]]
- [[source-stripe-api-files-create|Upload dispute evidence files]]

## Raw Sources

- [[raw/stripe-disputes-arbitration-2026-11-07|November 2026 capture]]
