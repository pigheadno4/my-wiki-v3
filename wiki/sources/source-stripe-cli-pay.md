---
title: "Stripe — Plugin: Stripe pay"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/pay"
raw_files:
  - "stripe-cli-pay-2026-12-29.md"
  - "stripe-cli-pay-2026-11-07.md"
---

## December 29, 2026 · Plugin: Stripe pay

`stripe pay` prioritizes financial-account transfers to another business identified by its Stripe profile. Fees and delivery timing depend on the route, and a fallback payment link requires the user to complete Checkout.

- The financial-account workflow is in preview for eligible US and UK businesses making same-currency USD, GBP or USDC transfers. The sender needs a funded Stripe Treasury financial account. The recipient needs a Treasury financial account or a payout-enabled bank account linked to their Stripe profile (lines 7–9).
- If the sender lacks an eligible financial account or the recipient lacks transfer setup, the command offers the recipient’s configured payment link when available. Returning or opening the URL sends no money (line 11).
- Verify the active account with `stripe whoami`. For OAuth, use `stripe login` as an Administrator or Super Administrator. A restricted API key needs Write access to Stripe Profiles, Money Management and Approval Requests (lines 24–34).
- Use an exact recipient handle or profile network ID. If neither is supplied, verify candidates through Stripe Directory and ask the user to choose. Never guess (lines 13–15).
- The command can move money. Review with `--format json --dry-run` without sending funds or submitting an approval request. If confirmation is required, review the details with the user before rerunning with `-y` (line 22).

November 7, 2026 described the plugin as a preview, directed users to `stripe login` and recommended `--agent` or `--json` for review. It reserved `--yes` for user confirmation of the recipient, amount, currency and source financial account and described `--dry-run` as validating without creating or sending a transfer (lines 7, 13, 18–19). December 29, 2026 scopes the same preview restrictions to financial-account transfers, gives them priority and documents a conditional Checkout fallback with route-dependent fees and timing (lines 7–11). It adds installation instructions, specifies OAuth roles and restricted-key permissions, and directs users to `--format json --dry-run` for review without payment or approval submission, followed by user review and `-y` if confirmation is required (lines 17, 22–34). The wording does not establish removal of earlier flags or a service rollout.

Evidence — [[raw/stripe-cli-pay-2026-12-29|Plugin: Stripe pay, December 29]] · December 29, 2026, lines 7–15 for routing, eligibility and recipient selection, lines 17–22 for installation, profile setup and review, and lines 24–34 for authentication.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-pay-2026-12-29|December 29, 2026 · Plugin: Stripe pay]]

- [[raw/stripe-cli-pay-2026-11-07|Previous November 7 capture for comparison]]

