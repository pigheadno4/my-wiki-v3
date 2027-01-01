---
title: "November 2026 Connect verification updates"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/handle-verification-updates"
raw_files:
  - "stripe-connect-handle-verification-updates-2026-11-07.md"
tags: [stripe, connect, verification]
---

## November 2026 Connect verification updates

This [[stripe|Stripe]] Connect guide covers Accounts v1 verification changes. Stripe handles upcoming changes automatically when `controller.requirement_collection=stripe`. A platform using `application` collection tracks the Account and Capability `future_requirements` hashes. Those entries do not affect capabilities while they remain future requirements. At `future_requirements.current_deadline`, they move to active `requirements` and can disable capabilities if unmet.

### Collection by channel

- For hosted onboarding, create an Account Link with `collection_options.future_requirements=include`. For embedded onboarding or account management, set `future_requirements` to `include` in the component collection options. These flows update automatically as requirements change and the guide also offers remediation links.
- In a custom API flow, track the new requirements, update the form and submit through Accounts or Persons. Check `future_requirements.eventually_due` for threshold-dependent fields. In test mode the guide names the email marker `enforce_future_requirements`. Both request examples show the marker in the email plus-address. The guide says this populates the test account's active `requirements` hash with known future requirements. After test onboarding, check that `requirements.currently_due` is empty.

### Verification and versions

- After a live submission, the guide checks for removal of the entry from `future_requirements`. If it remains, look for `future_requirements.errors` with a matching `requirement` name, then for the entry in `future_requirements.pending_verification` if there is no matching error. A pending entry is still being processed. Inspect `account.updated` for changes, and check the disabled capability's own active `requirements.disabled_reason` to identify the requested action.
- The guide's future-readiness check requires empty `future_requirements.currently_due` and `pending_verification` and null `future_requirements.disabled_reason`. This check covers future requirements. Active payments and payouts depend on their own capability and requirements state.
- Use API version `2021-09-07` or later when collecting new requirements through account or remediation links and the same minimum for the `account.updated` webhook API version. Separately, `2023-10-16` and later put verification error types in the Account's active `requirements.errors[].code`. Earlier versions use `detailed_code` for verification errors that were incompatible with `code`. The sample validation error under `future_requirements.errors` illustrates a different hash.

- [[source-stripe-connect-upcoming-requirements-updates#November 2026 Connect v1 verification requirement programs]] — Dated v1 Connect requirement programs and regional remediation paths.

## Related Pages

- [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]]
- [[source-stripe-api-accounts-object#Requirements and field visibility]]
- [[source-stripe-connect-dashboard-remediation-links#November 2026 Connect Dashboard remediation links]]

## Raw Sources

- [[raw/stripe-connect-handle-verification-updates-2026-11-07|Handle verification updates]]
