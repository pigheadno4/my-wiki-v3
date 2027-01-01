---
title: "Stripe Global Payouts Recipient Creation"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/recipient-creation"
raw_files:
  - "stripe-global-payouts-recipient-creation-2026-12-29.md"
  - "stripe-global-payouts-recipient-creation-2026-11-07.md"
tags: [stripe, global-payouts, accounts-v2, recipients, account-links]
---

## December 29, 2026 · Create recipients

Create a reusable Stripe Global Payouts recipient before sending funds. Choose Stripe-hosted or self-managed collection in the Dashboard or API, then verify readiness for the intended payout method.

- Dashboard creation supports bank accounts and crypto wallets only. Manual debit card entry is prohibited. Pay via email requires sender and recipient in the same country and is unavailable in the EU. Dashboard links expire at the earliest of three days, two opens or form completion (lines 33–49).
- For live API requests, use a limited-permission secret key and check all five permissions before creating it. Request each intended capability on the v2 `Account`. The guide lists US RTP, Eurozone SEPA Instant, Pix for BRL in Brazil and stablecoin wallet payouts for US senders outside New York. Method availability also depends on recipient country (lines 67–95, 129–158).
- Authenticate recipients before redirecting them to single-use API `AccountLink` URLs and before replacing used or expired links. These links expire after five minutes by default. Never email, message or embed them in iframes. Form submission can precede verification. Check for an `active` capability and an attached matching payout method before sending funds (lines 178–184, 350–356).

On November 7, 2026, Stripe directed live integrations to use a restricted API key and listed six bank rails. The text mentioned crypto wallets but the accompanying nonbank table listed only debit cards (lines 67–75, 135–152). On December 29, 2026, Stripe described a limited-permission secret key, added template and permission checks, and documented RTP, SEPA Instant, crypto wallet and Pix capability paths (lines 67–77, 137–158). Both captures retain the same five permissions and payout readiness checks (November 7 lines 71–75, 344–350, December 29 lines 73–77, 350–356).

Evidence — [[raw/stripe-global-payouts-recipient-creation-2026-12-29|Create recipients, December 29]] · December 29, 2026, Use API keys lines 67–77, Capabilities lines 129–158 and API Confirm recipient is enabled lines 350–365.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Global Payouts recipient creation

Create a person or business as a recipient before sending a payout. The guide supports Stripe-hosted collection and merchant-managed collection in both Dashboard and API workflows. Stripe's hosted form localizes and adjusts to the recipient's country, payout methods and requested capabilities (raw lines 7–25 and 154–162).

### Dashboard collection links

In **Treasury > Payouts > Recipients**, add the recipient's email and country. Use **Pay via email**, send a Dashboard-created hosted form link yourself, or enter details manually. The Dashboard link expires at the earliest of three days, two opens, or completion. The guide excludes manual debit card entry and describes bank accounts and wallets for Dashboard creation. Pay via email requires sender and recipient in the same country and the guide says it is unavailable in the EU. Verify that no information remains required and at least one payout method is enabled (raw lines 27–61).

### Create and verify the API recipient

The recipient is a v2 Account with recipient capabilities. In this Global Payouts workflow, supply `identity.country`, `identity.entity_type`, `contact_email`, `display_name` and the intended `configuration.recipient.capabilities`. Set `requested=true` for each appropriate capability. Include `requirements`, `configuration.recipient` and `identity` at creation to read their values. Omitted properties are returned as null regardless of their value. In a merchant-managed flow, retrieve `requirements`, inspect entries with nonempty `impact.restricts_capabilities`, and submit the requested information through Accounts Update (raw lines 77–95, 127–152 and 262–307).

Use sandbox secret keys in sandbox. Live mode requires a restricted key. The guide lists Recipient Configuration Write, Financial Accounts Read, Payout Methods Write, Outbound Payments Write and Payout Intents Write. Its versioned requests use `2026-10-28.endive` (raw lines 63–75, 97–124 and 324–340).

### Hosted collection through Account Links

The API `AccountLink` is single-use and defaults to five minutes. Read `expires_at` for its actual expiry. Authenticate the recipient before browser-tab or window redirection and again at `refresh_url` before generating a replacement. Keep these API links out of email, messages and iframes. Use `account_onboarding` with the relevant return and refresh URLs for first collection and `account_update` for updates. A return can follow form completion or departure (raw lines 154–178, 194–217 and 233–260).

`v2.core.account_link.returned` indicates that the hosted form was submitted. Capability verification is asynchronous and can change later. Listen for `v2.core.account[configuration.recipient].capability_status_updated` for changes. Before sending funds, retrieve the Account with `configuration.recipient` in `include`, verify that the relevant capability is `active`, and separately confirm that a payout method of the corresponding type is attached. `v2.core.account[requirements].updated` can signal later information needs (raw lines 344–359 and 413–417).

### Payout methods and currency defaults

Use the recipient Account ID in `Stripe-Context` to create an OutboundSetupIntent and to list the recipient's PayoutMethods. For the later PayoutIntent or OutboundPayment, use the PayoutMethod ID returned by setup (`usba_test_…` in the example). The `osi_test_…` ID identifies the OutboundSetupIntent itself. The bank account spec is the separate country-specific field and validation lookup. The guide lists bank rail and card capability paths. It mentions crypto wallets in the introductory capability prose, while the paired table prints only the debit card row (raw lines 127–152 and 309–374).

Set per-currency defaults in `defaults.payout_methods` using lowercase ISO currency codes and recipient-owned PayoutMethod IDs. Specifying a PayoutMethod on a payout overrides the recipient's default for that currency (raw lines 376–410).

## Related Pages

- [[stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-api-v2-core-accounts-create#Create a configured Account]]
- [[source-stripe-api-v2-core-account-links-create#Create a single-use hosted flow]]
- [[source-stripe-api-v2-core-accounts-update#August 2026 preview Accounts v2 default payout methods]]
- [[source-stripe-global-payouts-recipient-requirements#November 2026 Global Payouts recipient requirements]]
- [[source-stripe-global-payouts-send-money#November 2026 sending Stripe Global Payouts]]

## Raw Sources

- [[raw/stripe-global-payouts-recipient-creation-2026-12-29|December 29, 2026 · Create recipients]]

- [[raw/stripe-global-payouts-recipient-creation-2026-11-07|November 2026 Global Payouts recipient creation guide]]
