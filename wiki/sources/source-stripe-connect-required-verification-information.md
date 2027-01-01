---
title: "Required Connect Verification Information"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/required-verification-information"
raw_files:
  - "stripe-connect-required-verification-information-2026-12-29.md"
  - "stripe-connect-required-verification-information-2026-11-07.md"
tags: [stripe, connect, verification, onboarding, requirements]
---

## December 29, 2026 · Required verification information

The Stripe Connect documentation lookup identifies current and future verification requirements for a validated connected-account setup. When settlement-reserve limits apply, report the hold on incoming payments separately from any independent payout pause.

- Validate the Accounts API version, platform and account countries, Dashboard type, service agreement, business type and at least one compatible capability. Validate each setup independently for comparisons. Treat transport or build failures as retryable helper failures.
- Use `settlement_reserve_limit_amount` and `settlement_reserve_limit_time` for missing information and their `verified_` counterparts for unverified information. A limit of zero or less means immediate enforcement. Join time and amount thresholds for the same impact with `or`.

On November 7, 2026, the renderer listed capability, payment and payout limits and grouped impacts with identical thresholds (lines 318–338). On December 29, 2026, it added settlement-reserve amount and time fields for both conditions, restricted grouping to pauses and required a separate sentence for holds on incoming payments (lines 318–343). The immediate-enforcement and `or` rules stayed the same. The pause example was unchanged.

Evidence — [[raw/stripe-connect-required-verification-information-2026-12-29|Required verification information, December 29]] · December 29, 2026, Agent flow, lines 133–155, and Construct the result, lines 318–343.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 required Connect verification information

The November 7, 2026 [[stripe|Stripe]] capture documents a public documentation lookup for current and future connected-account verification requirements. Its selector resolves a specific setup and requested capabilities before fetching requirements. This is a documentation workflow, separate from retrieving an Account’s operational requirements or verifying a live account. Its examples do not establish country, capability or account eligibility. [Raw lines 5–11](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L5-L11) and [133–155.](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L133-L155)

### Validate the setup in dependency order

Start with Accounts API version, with v2 recommended. Validate the platform country against the public support list, then use the selected platform country's `country_map` to resolve the connected account country. Its account-country entry constrains Dashboard type, service agreement, legal entity type and applicable business structure. Business structure is optional for a validated, non-individual setup that exposes it. Skip it for an empty or nil-only map. Ask about a requirements update (`orrProgram`) only if the validated setup returns public programs. Changing an upstream selection requires checking the dependent choices again. [Raw lines 28–50](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L28-L50), [68–115](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L68-L115) and [245–267.](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L245-L267)

Resolve at least one capability by filtering the account-country list by service agreement and API version. The recipient agreement forces `transfers`, with `crypto_transfers` as a possible exception to dropping all others. With v1, selecting `crypto_transfers` also adds `transfers`. For v2, retain only values returned by `get-v2-supported-v1-capabilities`. If the validated list is empty, revise the earlier setup before requesting requirements. The guide distinguishes a successfully validated incompatibility from a retryable helper or transport failure. [Raw lines 117–155.](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L117-L155)

- [[source-stripe-connect-upcoming-requirements-updates#November 2026 Connect v1 verification requirement programs]] — Dated v1 Connect requirement programs and regional remediation paths.

### Request and interpret results

The documentation helper `get-requirements-for-setups` uses GET with nested query keys such as `account-setup-A[apiVersion]` and `account-setup-A[capabilities][i]`. A comparison independently validates both setups before sending `account-setup-A` and `account-setup-B`. Read the successful `requirements` for each setup. Correct `validation_errors` before interpreting data and treat transport or `build_errors` as retryable helper failures. The documentation viewer link uses separate encoding, including `accountSetupKeys` and comma-separated capabilities, rather than the helper’s indexed capability keys. [Raw lines 150–155](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L150-L155), [215–229](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L215-L229), [269–280](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L269-L280) and [383–394.](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L383-L394)

The guide’s agent flow calls both the website-requirements and merchant category code (MCC) helpers for the final validated capabilities. The example describes the supplemental tables as optional. Nonempty results supply separate tables, and an MCC restriction calls for clarifying the business activity. A successful empty map needs no populated table. [Raw lines 150–151](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L150-L151), [233–242](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L233-L242) and [282–286.](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L282-L286)

### Requirements tables and comparisons

Keep current and future requirements distinct. The renderer gives each nonempty account, entity or person section its own table. Fields outside the named prefixes fall into `account`. The tables keep alternatives together as choices and use `extras[].value` for verification text. Enforcement distinguishes fields absent from fields supplied but unverified. Time or amount limits at or below zero express immediate enforcement, with both populated limits for the same impact joined by “or.” v2 displays `v2_field_name` and `v2_alternatives`, omitting fields that lack a v2 name. The JSON-style `currently_due` and `eventually_due` lists and diff carry field names only, leaving verification text, thresholds and supplemental restrictions to other output. [Raw lines 288–350](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L288-L350), [361–379](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L361-L379) and [385–392.](../../raw/stripe-connect-required-verification-information-2026-11-07.md#L385-L392)

## Related Pages

- [[source-stripe-connect-identity-verification#Decide what and when to collect|Connect identity verification and deciding what to collect]]
- [[source-stripe-connect-api-onboarding#Create and collect requirements|API onboarding and Account requirements]]

## Raw Sources

- [[raw/stripe-connect-required-verification-information-2026-12-29|December 29, 2026 · Required verification information]]

- [[raw/stripe-connect-required-verification-information-2026-11-07|November 7, 2026 Required verification information selector and helper capture]]
