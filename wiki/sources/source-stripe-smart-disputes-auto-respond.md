---
title: "Stripe — Configure Smart Disputes Auto-Respond Settings"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/smart-disputes/auto-respond"
raw_files:
  - "stripe-disputes-smart-disputes-auto-respond-2026-12-29.md"
  - "stripe-disputes-smart-disputes-auto-respond-2026-11-07.md"
  - "stripe-disputes-smart-disputes-auto-respond-2026.md"
tags: [stripe, disputes, smart-disputes, connect, auto-respond, platform]
---

## December 29, 2026 · Configure auto-respond settings for Smart Disputes

With Smart Disputes auto-respond enabled, Stripe sends an available evidence packet at the deadline unless you already responded or accepted the dispute. If the status is **Needs evidence**, add evidence to meet the submission threshold.

- In Dashboard Payments settings, open Disputes and enable auto-respond under **Manage your evidence response**. You can review and supplement the packet before submission, send your own response or accept the dispute. Changes apply immediately to disputes still requiring a response. With auto-respond off, send evidence by the deadline to contest a dispute or lose it.
- Platforms use Connect dispute settings for direct and destination charges, including destination charges with `on_behalf_of`, and platform Payments dispute settings for separate charges and transfers.
- Connected accounts inherit the platform default until the platform sets an API override or the account changes its setting. Platforms can allow full or Express Dashboard users to change their setting. Permission alone leaves the setting unchanged. Connected accounts unable to change it should contact the platform. Enabling Smart Disputes in Express Dashboard Payments settings separately allows a per-dispute response choice without granting permission to change auto-respond.
- The Accounts API accepts `settings.smart_disputes.auto_respond.preference` values `on`, `off` and `inherit`. Explicit overrides persist through default changes until reset to `inherit`. Read-only `value` reports the effective `on` or `off` setting. The example uses `2026-02-25.preview`.

> [!warning] Contradiction
> The December 29 configuration guide says Stripe sends an available packet at the deadline. The same day's usage guide is described in the Stripe Disputes overview as allowing submission before the deadline. Review evidence early because the guides disagree on the final editing window.

November 7, 2026 described automatic submission for qualifying disputes before the deadline and manual submission at any time (lines 9–19). December 29, 2026 describes submission at the deadline for an available packet when auto-respond is enabled, excludes disputes already answered or accepted and explains how to address **Needs evidence** (line 9). November described permission to override as an exception to inheritance (lines 55–59). December clarifies that permission alone changes nothing and that Express per-dispute choice grants no setting permission (lines 29–31, 39–44). Charge routing, explicit API overrides and the `2026-02-25.preview` example remain consistent (November lines 28–38, 65–82 and December lines 22–25, 48–64). These edits do not establish a service rollout or a new default.

Evidence — [[raw/stripe-disputes-smart-disputes-auto-respond-2026-12-29|Configure auto-respond settings for Smart Disputes, December 29]] · December 29, 2026 lines 9–18 for submission conditions and account settings, 20–40 for charge routing and overrides, 42–44 for Express per-dispute choices and 46–64 for the Accounts API fields and preview example.

Related — [[stripe]] · [[stripe-disputes]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-disputes-smart-disputes-auto-respond-2026-12-29|December 29, 2026 · Configure auto-respond settings for Smart Disputes]]

- [[raw/stripe-disputes-smart-disputes-auto-respond-2026-11-07|November 2026 capture]]

- [[stripe-disputes-smart-disputes-auto-respond-2026]] — verbatim auto-respond configuration guide
