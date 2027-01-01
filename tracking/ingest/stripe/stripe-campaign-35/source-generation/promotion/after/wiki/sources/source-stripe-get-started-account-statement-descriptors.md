---
title: "Stripe Account Statement Descriptors"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/statement-descriptors"
raw_files:
  - "stripe-get-started-account-statement-descriptors-2026-11-07.md"
tags: [stripe, payments, statement-descriptors, japan]
---

## November 2026 Stripe account statement descriptors

Statement descriptors explain charges and payments to customers on bank or card statements. An account can use a static descriptor. Card charges can also pair a static account prefix with a transaction-specific suffix. Banks might display the text incorrectly or omit it (raw lines 9–15).

### General descriptor requirements

The guide's Latin rules require 5–22 characters for the whole descriptor, a description reflecting the DBA name, and at least one letter. If using both a prefix and suffix, each requires at least one letter. The guide excludes angle brackets, backslash, single and double quotes, and an asterisk from the submitted descriptor text. It excludes a generic term or generic website URL standing alone. A URL alone can qualify when it clearly and accurately describes the transaction. The static card prefix is 2–10 characters. If the account has a static descriptor but no explicit card prefix, Stripe uses that descriptor as the prefix, truncating it to ten characters when needed (raw lines 17–48).

> [!warning] Contradiction
> The [November 7 account checklist](../../raw/stripe-get-started-account-checklist-2026-11-07.md#L18-L23) states a minimum of five letters (checklist raw line 19). The same-date detailed guide requires at least one letter overall and at least one in each component when a prefix and suffix are used (descriptor raw lines 19–24). Both specify a total of 5–22 characters. The captures leave actual Dashboard validation unresolved. See [[source-stripe-get-started-account-checklist#November 2026 Stripe account checklist]].

### Card, non-card and subscription overrides

The combined card descriptor fits within 22 characters including the `* ` separator. Set the suffix through PaymentIntent `statement_descriptor_suffix` or Checkout Session `payment_intent_data.statement_descriptor_suffix`. For one-time non-card payments, set `statement_descriptor` when creating the PaymentIntent. For card payments the PaymentIntent override uses the suffix field (raw lines 50–75).

Stripe creates the subscription payment automatically. To override the descriptor, use the Invoice or Product field. For subscription payments the guide gives this precedence: Invoice descriptor, then the first product with a custom descriptor in the Subscription's `items.data` order, then the charge-type default. It explicitly distinguishes subscription-item order from the invoice's `lines.data`. For a custom subscription invoice descriptor the guide directs using `send_invoice` and says turning `auto_advance` off might also be necessary because finalized subscription invoices generally cannot be edited (raw lines 77–92).

### Japanese scripts and statement display

Japanese businesses can set static kanji and kana descriptors and prefixes in Dashboard. For card charges, the guide describes kanji and kana suffixes on PaymentIntents and Checkout Sessions. The PaymentIntent example puts both suffixes under `payment_method_options[card]`. The maximum complete length is 17 for kanji and 22 for kana, with prefix ranges of 1–10 and 2–10, respectively. The kanji field accepts kanji, kana and Latin and excludes the listed punctuation. The kana field allows kana, spaces, dashes and dots. Descriptors exceeding the applicable maximum are truncated (raw lines 94–127).

Both eligibility conditions apply: Visa or Mastercard issued in Japan, and processing by or on behalf of a Japanese business. The issuer decides whether to show kanji, kana or Latin, while Charge `calculated_statement_descriptor` readback is always Latin. Kanji and kana are sent at payment capture and typically take a few days to appear. The guide lists an English temporary label for Visa and Mastercard, and an account-default temporary label for JCB, Diners Club and Discover. Those latter examples concern temporary display and leave the preceding Japanese-script eligibility rule scoped to Visa and Mastercard (raw lines 129–145).

## Related Pages

- [[stripe]]
- [[stripe-payment-intents]]
- [[source-stripe-api-accounts-update#October 2023 Account statement descriptor defaults]]
- [[source-stripe-connect-charges#November 2026 Connect statement descriptor resolution]]
- [[source-stripe-get-started-account-checklist#November 2026 Stripe account checklist]]
- [[source-stripe-payouts-statement-descriptors#Summary]] — Separate payout statement descriptor surface.

## Raw Sources

- [[raw/stripe-get-started-account-statement-descriptors-2026-11-07|November 2026 account statement descriptors guide]]
