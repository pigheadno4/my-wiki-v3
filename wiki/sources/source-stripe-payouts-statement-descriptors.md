---
title: "Stripe — Payout Statement Descriptors"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/statement-descriptors"
raw_files:
  - "stripe-connect-payout-statement-descriptors-2026-12-29.md"
  - "stripe-connect-payout-statement-descriptors-2026-11-07.md"
  - "stripe-payouts-statement-descriptors-2026-11-07.md"
  - "stripe-payouts-statement-descriptors-2026.md"
tags: [stripe, payouts, statement-descriptor, bank-statement, connect]
---

## December 29, 2026 · Payout statement descriptors

The December 29, 2026 Connect guide requires the connected account to be unable to use `read_write` OAuth for the platform-wide payout descriptor to apply. An account without Dashboard access meets both the API and OAuth access conditions, but the platform must still satisfy the fee or controls condition and payout precedence must reach its default.

- Connect platforms configure the default in Dashboard Connect settings. For manual and automatic payouts, when precedence reaches that default, the platform must pay Stripe fees for the account or have platform controls for it. The account must lack Stripe API access and be unable to use `read_write` OAuth. If the criteria fail, Stripe gives `STRIPE` as the fallback, subject to external factors such as the processing bank. Stripe also uses `STRIPE` when no descriptor is defined.
- Connected accounts can customize their descriptor in Balance Settings. The example targets the connected account through `Stripe-Account` and sends `payments[payouts][statement_descriptor]` to `/v1/balance_settings`.
- For standard US ACH payouts, Stripe silently truncates descriptors longer than 10 characters before bank submission to fit the ACH Company Entry Description field. The beneficiary bank decides what appears on the statement.

On November 7, 2026, the guide required the connected account to be unrestricted from using `read_write` OAuth and described Dashboard access and the absence of an explicit platform restriction as enabling its use (lines 19–25). On December 29, 2026, it instead requires inability to use that scope and explicitly says accounts without Dashboard access satisfy both access conditions. The fee or controls condition, lack of API access, precedence and qualified `STRIPE` fallback remain (lines 19–27). The Balance Settings example also changes the response path from `settings.payments.payouts.statement_descriptor` to `payments.payouts.statement_descriptor` and omits the sample account ID. The request field is unchanged (November 7, lines 33–54, December 29, lines 35–54). These edits do not establish a service rollout or an API contract change.

Evidence — [[raw/stripe-connect-payout-statement-descriptors-2026-12-29|Payout statement descriptors, December 29]] · Lines 9–15 cover payout scope, bank display and standard US ACH truncation. Default statement descriptor, lines 17–31, covers eligibility and Dashboard configuration. API, lines 33–56, shows Balance Settings. Precedence order, lines 58–63, gives the no-descriptor fallback.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 11 and November 7, 2026 guides describe [[stripe]] statement descriptors for connected-account payouts. Stripe sends descriptor information to the beneficiary bank, which decides whether and how to display it.

## Two Levels

| Level | Scope | Set via |
| --- | --- | --- |
| Account-level | Automatic and manual payouts for the account | Dashboard payout settings |
| Payout-level | One manual payout | Dashboard balance overview when creating the payout, or API `statement_descriptor` |

Stripe uses the payout-level descriptor if supplied, then the account-level descriptor, then the fallback `STRIPE` if neither is configured.

### November 2026 Connect payout default descriptors

The November 7, 2026 Connect guide applies descriptor precedence to both manual and automatic payouts. If precedence reaches the platform-wide default configured in Connect Dashboard settings, the guide requires all three conditions for that default to apply.

- The platform pays Stripe fees for the account or has platform controls for it.
- The connected account lacks Stripe API access.
- The connected account is described as not restricted from using `read_write` OAuth.

The same passage says Stripe API access requires Dashboard access and describes `read_write` as usable with Dashboard access and no explicit platform-control restriction. It leaves the practical combinations of those criteria unresolved. If the three conditions are unmet, the guide gives `STRIPE`, subject to external factors such as the processing bank. It also gives `STRIPE` when no descriptor is defined. See [default eligibility and fallback](../../raw/stripe-connect-payout-statement-descriptors-2026-11-07.md#L17-L29) and [precedence note](../../raw/stripe-connect-payout-statement-descriptors-2026-11-07.md#L58-L63).

The connected account’s customized setting uses Balance Settings with the connected account in `Stripe-Account` and input `payments[payouts][statement_descriptor]`. See [the Balance Settings example](../../raw/stripe-connect-payout-statement-descriptors-2026-11-07.md#L31-L54). The payout-level Create input and [[#Standard US ACH transmission|standard US ACH transmission limit]] are separate scopes. The beneficiary bank decides what to display, and the Connect capture shows no bank statement result.

- [[source-stripe-api-payouts-create#Descriptor and initial outcome]] — Create payout descriptor input and initial status, scoped separately from ACH transmission.

## Standard US ACH transmission

The November 7, 2026 guide maps the descriptor for standard US ACH payouts to the ACH Company Entry Description field. The NACHA field limit is 10 characters. Stripe silently truncates longer values before submission to its banking partner. A descriptor of 10 characters or fewer fits that field, and display remains at the beneficiary bank's discretion.

The separate November [Create a payout API reference](../../raw/stripe-api-payouts-create-2026-11-07.md#L86-L93) documents a generic 22-character maximum for the request field and an initial `pending` Payout object when creation passes its initial checks. The 10-character limit applies to the later standard US ACH transmission.

- [[source-stripe-api-payouts-create]] — Create API statement descriptor input. This guide separately scopes transmission and truncation.

- [[source-stripe-payouts-statement-descriptors#November 2026 Connect payout default descriptors]] — Connect platform and connected-account default payout statement descriptors.

## API example

The May guide uses Node.js, and the November guide shows the equivalent cURL request. This is the May example's request shape.

```js
stripe.payouts.create({ amount: 100, currency: 'usd', statement_descriptor: 'Cactus Payouts 001' })
```

Both captures show a `pending` response with the long descriptor echoed and a sample amount of `1100` despite the request's `100`. The illustrative response supplies no evidence of the transmitted value, eventual status, or bank display.

## Related Pages

- [[stripe-payouts]] — payout settings and statement descriptors

## Raw Sources

- [[raw/stripe-connect-payout-statement-descriptors-2026-12-29|December 29, 2026 · Payout statement descriptors]]

- [[raw/stripe-payouts-statement-descriptors-2026-11-07|November 7, 2026 payout statement descriptors guide]]
- [[raw/stripe-payouts-statement-descriptors-2026|May 11, 2026 payout statement descriptors guide]] — verbatim guide with three SVG diagram references
- [[raw/stripe-connect-payout-statement-descriptors-2026-11-07|Connect payout statement descriptors (2026-11-07)]]
