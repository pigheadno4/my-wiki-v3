---
title: "Stripe — Set Up and Configure Smart Disputes"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/set-up-smart-disputes"
raw_files:
  - "stripe-disputes-set-up-smart-disputes-2026-12-29.md"
  - "stripe-changelog-clover-2025-09-30-restructure-smart-disputes-recommended-evidence-2026-11-07.md"
  - "stripe-disputes-set-up-smart-disputes-2026-11-07.md"
  - "stripe-disputes-smart-disputes-setup-2026.md"
tags: [stripe, disputes, smart-disputes, api, evidence, intended-submission-method, radar-sessions]
---

## December 29, 2026 · Set up and configure Smart Disputes

> [!warning] Contradiction
> The December 29 guides differ on auto-respond timing. See [[stripe-disputes|the timing comparison]] before relying on time to edit a dispute response.

Stripe prepares responses for eligible disputes using available data. You can review and send an available response in the Dashboard without changing your integration, or turn on auto-respond for Stripe to send it at the deadline if you haven’t submitted manually.

- For **Needs evidence**, add the evidence Stripe identifies until you meet the threshold. **High impact** indicates priority only. For **Not available**, additional evidence cannot qualify the dispute. To contest it, send a manual response before the deadline.
- The guide links to `2025-10-29.preview` for dispute updates and Smart Disputes fields. Default `prefer_manual` uses your evidence if supplied, otherwise an available Smart Disputes response. `prefer_smart_disputes` merges evidence when available and falls back to supplied manual evidence otherwise. After sending, check `evidence_details.submission_method` through the linked `2025-10-29.clover` reference.

On 2026-11-07, the guide described automatic submission before the deadline after enrollment when enough data was available (lines 9–11, 17–27). On 2026-12-29, it explicitly requires auto-respond for Stripe to send an available response at the deadline if you haven’t submitted manually, and explains the Dashboard evidence threshold and optional High impact priority (lines 9–19, 70–72). The example changes `customer_email` to `customer_email_address`, retaining the alternative shipping pair. Supplying either alternative triggers re-evaluation, and the status changes to `available` only if scoped rules are satisfied. The curl submission is unchanged (2026-11-07 lines 133–160, 2026-12-29 lines 104–131).

Evidence — [[raw/stripe-disputes-set-up-smart-disputes-2026-12-29|Set up and configure Smart Disputes, December 29]] · Check the Smart Disputes status, lines 11–19. Collect information at checkout, lines 21–64. Add evidence after you receive a dispute, lines 66–133.

Related — [[stripe]] · [[stripe-disputes]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The 2026-11-07 setup guide describes Smart Disputes enrollment, evidence packet submission choices, data-quality guidance at charge and dispute time, and `smart_disputes.status` packet availability. After enrollment, Stripe builds packets for eligible disputes when enough data is available; merchants can accept, submit manually, or let an available packet submit before the deadline. Submission is not a guarantee of a win. The guide links to preview-version Disputes API documentation; this captured link does not establish general availability.

## Key API Fields

### `intended_submission_method` (on dispute update)

| Value | Behavior |
| --- | --- |
| `prefer_manual` (default) | Submits your evidence if added; otherwise submits a Smart Disputes packet only if one is available |
| `prefer_smart_disputes` | Merges your evidence with generated Smart Disputes evidence when a packet is available; **recommended** by Stripe for stronger submissions |

Stripe recommends `prefer_smart_disputes` when updating a dispute to combine merchant and generated evidence. This preference does not itself make an unavailable packet eligible.

- [[raw/stripe-changelog-clover-2025-09-30-dispute-submission-method-2026-11-07]] — 2025-09-30.preview reference. Dated Smart Disputes submission intent input and output fields.

### `smart_disputes` on Dispute object

| Field | Description |
| --- | --- |
| `smart_disputes.status` | `available` / `requires_evidence` / `unavailable` |
| `smart_disputes.recommended_evidence` | Array of fields (or field groups) that would strengthen packet or make dispute eligible |

**Status meanings**:
- `available` — packet ready; auto-submitted if no action taken
- `requires_evidence` — recommended field groups can make a packet available if the dispute's scoped rules are satisfied
- `unavailable` — not eligible; additional evidence won't change this

If `prefer_smart_disputes` is set but status is not `available`, Stripe falls back to any manual evidence supplied while no Smart Disputes packet is available. `unavailable` cannot be changed by adding more fields.

- [[raw/stripe-changelog-basil-2025-07-30-adds-smart-disputes-2026-11-07]] — 2025-07-30.preview reference. Preview Dispute smart_disputes response availability field with a mismatched nested href.

### September 2025 preview Smart Disputes recommended evidence restructuring

The September 30, 2025 preview changes the [[source-stripe-disputes-api#Dispute object API reference|Dispute object’s]] `smart_disputes.recommended_evidence` from an array of strings to an array of string arrays. Each inner array groups evidence fields that must be supplied together. The REST table describes the element change as `string → array(string)`. Integrations that use recommendations to decide which evidence to supply need to parse the nested response.

The direct API upgrade uses `Stripe-Version: 2025-09-30.preview`. The release gives no response fixture, null or empty array behavior, guarantee that satisfying a group makes a packet eligible, or availability outside the preview. The evidence submission and packet status fields have their own scope.

See [[stripe]] for the provider overview.

### `evidence_details.submission_method`

Post-submission field on Dispute object showing how evidence was submitted.

- [[raw/stripe-changelog-basil-2025-06-30-add-submission-method-to-disputes-evidence-details-2026-11-07]] — 2025-06-30.preview reference. Dispute evidence submission method response examples in the June preview.

## Data to Provide at Charge Time

Include via stripe.js / Radar Sessions (for fraud signals) plus these API fields:

| Data | Key fields |
| --- | --- |
| Customer identity | email, phone, name, billing address |
| Product | line_items (on PaymentIntent/Checkout), product images/URL/description |
| Shipping | shipping address, tracking_number, carrier, recipient phone |
| Receipt | receipt_email |

For Stripe-hosted products (Checkout, Payment Links, Billing): enable cardholder name, phone, billing address, email, ToS acceptance in Dashboard settings. Add business URL to business profile.

## Data to Provide at Dispute Time

At dispute time, additional evidence can strengthen an available packet or, if scoped rules are satisfied, make a `requires_evidence` packet available. The setup guide distinguishes:

1. **Recommended evidence** (`smart_disputes.recommended_evidence` array) — dynamically generated field alternatives or groups based on dispute reason and network rules. In the guide's example, either `customer_email` or both `shipping_carrier` and `shipping_tracking_number` prompt re-evaluation; the move to `available` remains conditional on scoped rules. A Dashboard tracking ID can help Stripe retrieve fulfillment data such as delivery history and proof of delivery.
2. **Additional evidence** — Dashboard context outside the recommended fields, such as screenshots, or custom fields through the Disputes API. The separate [[source-stripe-disputes-api]] capture documents `uncategorized_file` for submitting a single file; this setup capture describes an additional-evidence field but does not name that API key.

## Example API Flow

The earlier 2026-05-10 capture used the Node example below. The 2026-11-07 capture renders the same evidence keys, submission preference, and `submit=true` in curl; this presentation change adds no separate runtime requirement. `evidence_details.submission_method` can be inspected after submission to see how evidence was submitted.

```js
// Set prefer_smart_disputes + provide recommended evidence
stripe.disputes.update('dp_123', {
  evidence: {
    shipping_tracking_number: '123',
    shipping_carrier: 'ups',
  },
  intended_submission_method: 'prefer_smart_disputes',
  submit: true,
})
```

## Related Pages

- [[disputes]] — concept page (updated with API fields)
- [[source-stripe-smart-disputes]] — Smart Disputes overview
- [[source-stripe-disputes-api]] — general disputes API

## Raw Sources

- [[raw/stripe-disputes-set-up-smart-disputes-2026-12-29|December 29, 2026 · Set up and configure Smart Disputes]]

- [[raw/stripe-changelog-clover-2025-09-30-restructure-smart-disputes-recommended-evidence-2026-11-07|September 30, 2025 preview Smart Disputes recommended evidence changelog]]
- [[raw/stripe-disputes-set-up-smart-disputes-2026-11-07|Set up and configure Smart Disputes, 2026-11-07]] — current setup guide with corrected recommended evidence key and curl example
- [[raw/stripe-disputes-smart-disputes-setup-2026|Set up and configure Smart Disputes, 2026-05-10]] — earlier setup guide with Node example
