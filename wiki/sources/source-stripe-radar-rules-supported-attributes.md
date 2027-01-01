---
title: "Stripe — Radar Supported Attributes"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/rules/supported-attributes"
raw_files:
  - "stripe-radar-rules-supported-attributes-2026-12-29.md"
  - "stripe-radar-rules-supported-attributes-2026-11-07.md"
  - "stripe-radar-rules-supported-attributes-2026.md"
tags: [stripe, radar, rules, attributes, reference, velocity, fingerprint, ip, email, distance, platform]
---

## December 29, 2026 · Supported attributes

Merchants can target any payment method Radar supports for their account, including `bacs_debit` where supported. Radar treats method-specific non-Boolean attributes as missing on other methods, so rules that depend on them cannot act on those transactions.

- The private-preview `bank_initiated_return_score` estimates return-related payment failure from 0 to 99. It covers ACH Direct Debit using `us_bank_account` and SEPA Direct Debit for businesses processing bank payments through Stripe. Legacy `ach_debit` is excluded. In private preview, rerouted payments count toward `blocked_transactions_*`, including fingerprint counters, without affecting charges-only blocked counters.
- Stripe can detect free trials through Checkout or Billing. Integrators can also set `radar_options.is_free_trial` to `true` when creating a SetupIntent or PaymentIntent. `billing_reason` is missing without an associated invoice carrying a billing reason. Radar Plus and Pro expose Mastercard’s virtual-card identification from its authorization response. A `false` result or type `none` leaves physical status unconfirmed.

November 7, 2026 described Accounts v2 as generally available for Connect. December 29, 2026 includes Global Payouts as well. Both place other Stripe users in public preview, require preview participants to specify a preview version and recommend customer-configured Account objects for most use cases (both dates, lines 9–15).

November listed three `payment_method_type` values. December makes them examples, adds `bacs_debit` and explicitly ties support to the account (November line 170, December line 172). December adds the private-preview bank return score and reroute counting guidance while retaining the three recommended fraud scores and separate charge and transaction scopes (November lines 33–41, 450–455, December lines 33–42, 456–463). Radar Pro’s free-trial abuse levels gain `elevated` and lose the explicit card-only wording, which leaves non-card coverage uncertain. December explicitly limits name verification to cards and retains card-only bot and refund abuse attributes (November lines 213–216, December lines 215–218).

December resolves the earlier counter description discrepancies. `refund_count_on_card_all_time` covers refunds associated with the card over the past five years, where November described a billing address. In both Connect transaction and account rules, `usd_amount_disputed_for_account_daily` refers to the past day instead of the past week. `usd_amount_refunded_for_account_monthly` and `usd_amount_refunded_for_account_weekly` refer to the past month and past week respectively, where November described the past day for both. These corrections establish the documented scope only (November lines 408, 706, 726–727, 791, 817–818, December lines 414, 716, 736–737, 801, 827–828).

Evidence — [[raw/stripe-radar-rules-supported-attributes-2026-12-29|Supported attributes, December 29]] · December 29, 2026 lines 9–15, 31–42, 167–184, 209–218, 224–228, 256–258, 289–290, 414–417, 456–463, 683–697, 716, 736–737, 768–777, 801–804, 827–832 and 845–891.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe’s May 10 and November 7, 2026 captures catalog the signals merchants can use in Radar rules. Stripe evaluates each rule with the inputs available for the payment method, transaction or connected account. Consult the dated raw tables for attribute names, windows and applicability.

## Attribute Categories

| Category | Applies to |
| --- | --- |
| Transaction rule attributes | All Radar-screened payment methods, with constraints on individual attributes |
| Cross-payment-method attributes | Shared by multiple methods, with applicability varying by attribute |
| Payment method–specific attributes | Single payment method only. Non-Boolean attributes are missing for other methods. |
| Payment outcome counters | Authorization, block, decline and total. Charge counters use card charges, and transaction counters cover supported methods with setup-attempt scope specified by row. |
| Platform attributes | Connect platforms, with separate transaction, account and November Treasury scopes |

## Notable Transaction Attributes

**Risk.** November recommends three 0–99 rule scores. `fraudulent_dispute_score` applies to cards, ACH Direct Debit and SEPA Direct Debit. `fraudulent_payment_score` and `early_fraud_warning_score` apply to cards only. Classic `risk_level` (normal, elevated, highest, not_assessed) and `risk_score` remain supported. Both captures give adjustable classic thresholds of 65 for elevated and 75 for highest.

> **Classic risk range and rule retirement (2026-11-07).** Both Supported Attributes captures list the classic `risk_score` rule attribute as 0–100. The separate November Risk Settings capture describes the classic model as 0–99, says selecting a risk setting disables the default high-risk block rule, and still documents custom `:risk_score:` rules. Whether the model emits 100 remains unresolved. See [[source-stripe-radar-risk-settings]] and its November raw lines 141–156.

**Amount.** `amount_in_xyz` auto-converts using the explicit currency list (May raw line 60, November line 66). Decimal currencies use base units, such as dollars.

**IP and client.** See `ip_address`, `ip_country`, `ip_state`, `ip_address_connection_type`, `is_anonymous_ip` and `is_my_login_ip`, plus `browser`, `isp`, `operating_system` and `user_agent`. November says iCloud Private Relay users can share the same IP counters. It suggests using `isp` to identify the traffic and considering exclusion from rules.

**Email, distance and time.** `email`, `email_domain`, `is_disposable_email` and `email_commonality` (common, uncommon, rare, early access). Distance predicates measure billing, shipping and IP distances in km. `dispute_count_on_ip_hourly/daily/weekly/all_time` is bounded at 25. See `seconds/minutes/hours_since_email_first_seen` and the Stripe-wide and transaction variants.

**Payment details.** See `payment_method_type`, `currency`, `charge_description`, `is_checkout`, `is_off_session`, `is_recurring`, `is_setup_intent` and `destination`. November adds `is_free_trial_transaction` for transactions Stripe identifies as coming from a free trial, primarily through Checkout or Billing. Both captures deprecate the payment `transaction_type` predicate, recommend `is_setup_intent` where possible, and reserve the `payment_intent` value for Request Credentials rules.

> **Bacs rule example and enum (2026-05-10 and 2026-11-07).** The May and November Supported Attributes enum rows list `card`, `sepa_debit` and `us_bank_account`. The dated examples in [[source-stripe-radar-supported-payment-methods]] use `bacs_debit` in `:payment_method_type:`. The documentation leaves parser acceptance and entitlement for Bacs unresolved. See the May and November Attributes raw lines 166 and 170 and the paired Supported Payment Methods raw lines 46–48 and 43–45.

**Customers.** See `customer`, `hours_since_customer_was_created`, `total_customers_for_email_weekly/yearly` and `total_customers_with_prior_fraud_activity_for_email_*`. Both captures describe Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview users must specify a preview version. November gives the Dashboard enrollment route through **Account previews and features** → **Reusable payment methods for Global Payouts**. The dated captures recommend customer-configured Account objects for most use cases.

May includes 12 yearly transaction counters for customers, emails, cards and names. November omits those rows while retaining shorter transaction windows and separately scoped yearly counters. Whether the omitted predicates still evaluate remains unresolved. See the May **Customers**, **Email usage**, **Card usage** and **Name** tables.

## Cross-Payment-Method Fingerprint Attributes

Applies to cards, ACH and SEPA. See `authorized/blocked/declined_transactions_per_payment_instrument_fingerprint_hourly/daily/weekly`, `average_usd_amount_attempted_on_payment_instrument_fingerprint_all_time` and `hours_since_per_payment_instrument_fingerprint_first_seen`.

## Card and Radar Pro Attributes

- Radar documents the results of the issuer’s address and CVC checks as post-authorization rule attributes. The `card_description`, `card_issuer` and `card_3d_secure_result` inputs remain public preview in both captures.
- `has_liability_shift` is approximate. May starts from a non-wallet card payment’s preauthorization liability shift and allows false negatives for certain digital wallets. November describes preauthorization card liability shift, possible later downgrade under network rules and false negatives for some Google Pay payments.
- November adds `network_token` to `digital_wallet`. In both captures the listed values require a registered-device cryptogram, with `android_pay` valid with or without one. November also adds `is_agent_initiated` for card payments Stripe identifies as initiated by an AI agent.
- November’s Radar Pro table lists 0–99 `bot_score` and the `free_trial_abuse_risk_level` and `refund_abuse_risk_level` predicates for cards only. `name_verification` compares the supplied cardholder name with names inferred by Stripe, with separate match, unavailable and not-provided outcomes. The [[raw/stripe-radar-bot-abuse-2026-11-07|November 7, 2026 Bot Abuse capture]] names Stripe Checkout, Custom Checkout, Radar Sessions and Web Elements for bot scoring. The [[source-stripe-radar-bot-abuse|May 10, 2026 Bot Abuse guide]] documents the earlier Checkout scope.

## Crypto Attributes (Early Access)

`crypto_fingerprint`, `crypto_payins_network`, `crypto_payins_token_currency`

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-crypto-fingerprint-support-to-radar-value-list-items-2026-11-07]] — 2026-03-25.dahlia reference. Dated Radar crypto wallet fingerprint list item enum.

## Connect and Treasury Rules

- **Transaction rules** can review, block or allow connected-account transactions. May names destination charges and separate charges and transfers, and requires Radar for Platforms access for direct charges. November lists all three charge types under charge-type and Radar-tier conditions. The [[raw/stripe-radar-risk-settings-2026-11-07|November 7, 2026 Risk Settings capture]] separately describes merchant-of-record scope and the platform controls that determine whose Radar rules apply to connected-account direct charges. That configuration applies only to connected accounts controlled solely by the platform.
- **Account rules** can submit the connected account itself for review. May restricts them to Radar for Platforms and lists `account_risk_level`. November makes availability tier-dependent and lists `account_fraud_risk_level` and `account_fraud_risk_score`. Coexistence of these names, automatic migration and exact entitlement changes remain unresolved.
- **Treasury transaction rules** are a November private preview for certain Radar plans. They can review or block connected-account Treasury transactions and list `account_risk_level` in this scope. The Treasury `transaction_type` values are `INBOUND_TRANSFER` and `RECEIVED_CREDIT`, with separate inbound and return aggregates in the raw.

> **Counter descriptions (2026-05-10 and 2026-11-07).** In both captures `refund_count_on_card_all_time` refers to a billing address while companion windows refer to a card. In both platform rule tables, the daily disputed-dollar row describes the past week, and the monthly and weekly refunded-dollar rows both describe the past day. The actual counting entity and windows remain unresolved. See May raw lines 399–402, 696, 716–718, 780 and 806–808, and November raw lines 408–411, 706, 726–728, 791 and 817–819.

## Related Pages

- [[stripe]] — company page
- [[stripe-radar]] — concept page
- [[source-stripe-radar-rules-reference]] — attribute types and operators
- [[source-stripe-radar-rules]] — how to build rules using these attributes

## Raw Sources

- [[raw/stripe-radar-rules-supported-attributes-2026-12-29|December 29, 2026 · Supported attributes]]

- [[raw/stripe-radar-rules-supported-attributes-2026-11-07|November 7, 2026 Supported Attributes reference]]
- [[stripe-radar-rules-supported-attributes-2026]] — May 10, 2026 verbatim supported attributes reference (827 lines)
