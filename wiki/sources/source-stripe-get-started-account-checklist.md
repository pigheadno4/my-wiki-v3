---
title: "Stripe Account Checklist"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/checklist"
raw_files:
  - "stripe-get-started-account-checklist-2026-12-29.md"
  - "stripe-get-started-account-checklist-2026-11-07.md"
tags: [stripe, dashboard, account, security]
---

## December 29, 2026 · Account checklist

Before taking your Stripe account live, complete the checks that apply to your account. If you only build Stripe Apps and don’t accept payments, you can skip payment-specific checks while retaining account security and health notifications.

- Enable 2FA, preferably with passkeys or security keys. Use SMS only as a last resort. Give collaborators individual access, require 2FA and remove access when no longer needed. For an Apps-only account without payments, review App Marketplace requirements and restrictions before publishing.
- For card payments, review public details and use a 5–22-character descriptor with at least one letter and no angle brackets or single or double quotes. Verify bank details before live charges and confirm the default currency if you process multiple currencies with multiple bank accounts. Restricted industries might require additional documents. Prohibited industries cannot use Stripe.

On 2026-11-07, the checklist applied all items to all accounts, required at least five letters in a 5–22-character descriptor and described daily payouts as the recommended default as funds became available (lines 13, 19, 40). On 2026-12-29, it limits checks to applicable items, spells out the Stripe Apps exception, lowers the documented minimum to one letter without changing the length or excluded characters, and limits the daily default to most countries. Japan illustrates a country where daily payouts are unavailable (lines 13–19, 27, 48). The December wording resolves the five-letter discrepancy recorded in the November chapter without establishing a change in Dashboard validation.

Evidence — [[raw/stripe-get-started-account-checklist-2026-12-29|Account checklist, December 29]] · 2026-12-29 lines 7–24 cover scope, Stripe Apps and 2FA, 26–43 cover descriptors, notifications and fraud, 45–55 cover payouts and team access, and 57–62 cover industry restrictions.

Related — [[stripe]] · [[stripe-account-setup]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe account checklist

This account-level checklist applies regardless of how or where the user signed up. Checkbox state is stored in the browser cache. The guide separately points to the integration go-live and website payment checklists.

- Enable 2FA and prefer phishing-resistant passkeys or security keys. Give team members individual access with role-based permissions, require 2FA and remove access when it is no longer needed. SSO can enforce authentication policy centrally.
- Confirm the card statement descriptor and other public account details issuers might display. The checklist recommends telling customers what will appear on their statements. It says the descriptor must be 5–22 characters, include at least five letters and exclude angle brackets and single or double quotes (raw lines 18–21).
- Choose your own email and SMS preferences. Stripe recommends email notifications for successful charges and disputes. Review payments, report suspicious transactions, prepare dispute evidence and mitigate card testing.
- Verify bank details before live charges and confirm the default currency if multiple currencies and bank accounts are used. The checklist describes daily payouts as recommended and default as funds become available. See the separate payout schedule source for regional timing.
- Review industry restrictions. The guide says restricted industries might require more documents. Prohibited industries cannot use Stripe under this guidance.

> [!warning] Contradiction
> The November 7 checklist states a five-letter minimum (raw line 19). The [[raw/stripe-get-started-account-statement-descriptors-2026-11-07|same-date Statement descriptors guide]] gives a one-letter minimum for the complete descriptor and requires at least one letter in each component when using a prefix and suffix. Both give 5–22 characters for the descriptor; the detailed guide lists additional excluded characters (companion raw lines 19–24). The captures leave actual Dashboard validation unresolved. See [[source-stripe-get-started-account-statement-descriptors#November 2026 Stripe account statement descriptors]] for the dedicated direct-account descriptor guide and its dated validation scope.

- [[raw/stripe-get-started-checklist-go-live-2026-11-07]] — Stripe developer go-live checklist and setup navigation.

## Related Pages

- [[stripe]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-payouts#Schedule and settlement timing]]

- [[source-stripe-get-started-account-teams#November 2026 Stripe account team access]] — Standalone account team administration and security settings.

- [[source-stripe-get-started-checklist-website#November 2026 Stripe business website checklist]] — Business website requirements, customer policies and contact information.

## Raw Sources

- [[raw/stripe-get-started-account-checklist-2026-12-29|December 29, 2026 · Account checklist]]

- [[raw/stripe-get-started-account-checklist-2026-11-07|November 2026 capture]]
