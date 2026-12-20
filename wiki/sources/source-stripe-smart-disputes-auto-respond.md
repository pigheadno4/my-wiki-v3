---
title: "Stripe — Configure Smart Disputes Auto-Respond Settings"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-06
original_format: webpage
raw_files:
  - "stripe-disputes-smart-disputes-auto-respond-2026-11-07.md"
  - "stripe-disputes-smart-disputes-auto-respond-2026.md"
tags: [stripe, disputes, smart-disputes, connect, auto-respond, platform]
---

## Summary

Configuration guide for Smart Disputes auto-respond for direct accounts, Connect platforms, and connected accounts. Platforms can control and optionally delegate settings to connected accounts via API.

## Direct Accounts

Toggle at Dashboard → Settings → Disputes. Disabling auto-respond means any uncountered dispute is automatically lost.

## Connect Platforms

Set platform default + control override permissions at Dashboard → Settings → Connect → Disputes.

**API**: use `accounts.update` with `settings.smart_disputes.auto_respond`:

| Field | Type | Values |
| --- | --- | --- |
| `preference` | writable | `on`, `off`, `inherit` |
| `value` | read-only | `on`, `off` (actual effective setting) |

- `inherit` (default): inherits platform default; immediately reflects any future platform default changes
- Explicit `on`/`off`: overrides platform default; unaffected by future platform default changes
- Reset to `inherit` to re-enable platform default inheritance

Applies to direct charges and destination charges (including `on_behalf_of`). Platform's own disputes configured separately.

## Connected Accounts

View at Dashboard → Settings → Disputes (separate setting per platform). If platform disabled overrides, setting is locked — contact platform to change.

## November 2026 Stripe Smart Disputes auto-respond

The November 7 guide says Smart Disputes can submit evidence for eligible disputes before the deadline. Eligibility depends on dispute characteristics and available evidence. Manual submission is still available. Changes apply immediately to disputes still requiring a response. If auto-respond is disabled, a dispute left unanswered at the deadline is accepted and lost (November raw lines 9–26).

The May guide at `/disputes/smart-disputes-auto-respond` describes eligible automatic submission at the deadline and gives a public-preview Node SDK example. The November guide at `/disputes/smart-disputes/auto-respond` describes eligible submission before the deadline and shows a preview REST request. These are separately dated documentation statements (May raw lines 8–20 and 54–87; November raw lines 9–19 and 75–82).

### Connect scope and settings

- **Platform Payments settings** cover separate charges and transfers. **Connect → Disputes** settings apply to direct charges and destination charges, including destination `on_behalf_of`. The platform chooses the default and whether connected accounts with full or Express Dashboard access may override it. A separate Express Payments feature lets connected accounts choose auto-response or manual response per dispute when enabled (November raw lines 21–49).
- The Accounts API writes `settings.smart_disputes.auto_respond.preference` as `on`, `off` or `inherit`. Read-only `value` shows the effective `on` or `off` setting. Inherited settings immediately follow platform default changes; explicit overrides persist until reset. The example uses `/v1/accounts/{ACCOUNT_ID}` with `Stripe-Version: 2026-02-25.preview`. The setting fields describe configuration and effective state. Evidence eligibility and actual submission are separate (November raw lines 51–82).

## Related Pages

- [[disputes]] — concept page
- [[source-stripe-smart-disputes]] — Smart Disputes overview
- [[source-stripe-smart-disputes-setup]] — Smart Disputes setup and API

## Raw Sources

- [[raw/stripe-disputes-smart-disputes-auto-respond-2026-11-07|November 2026 capture]]

- [[stripe-disputes-smart-disputes-auto-respond-2026]] — verbatim auto-respond configuration guide
