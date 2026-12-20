---
title: "November 2026 Connect sandbox testing"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/testing"
raw_files:
  - "stripe-connect-testing-2026-11-07.md"
tags: [stripe, connect, sandbox, verification, payouts]
---

## November 2026 Connect sandbox testing

Use the [[stripe|Stripe]] Connect sandbox to test account setup, OAuth, verification, funding and payouts. The Accounts API and Dashboard can create test accounts with different account types or controller properties. Sandbox capability enforcement is partial. Some capability-dependent actions can succeed while the relevant capability is inactive. Test OAuth for Stripe-hosted Dashboard accounts with the test client ID. It permits a non-HTTPS or localhost redirect, test access tokens and form skipping for Stripe Dashboard accounts. A preexisting account can be linked only if its email differs from the platform’s. [Sandbox account and OAuth behavior](../../raw/stripe-connect-testing-2026-11-07.md#L7-L36)

- [[raw/stripe-connect-testing-verification-2026-11-07]] — Separate Connect testing verification route and selector.

### Verification fixtures and capability states

- Test date of birth and ID number cases distinguish immediate verification in the response from event-delivered results. Test document images take precedence over test ID numbers. File tokens can enter `pending_verification` while simulating identity or relationship review, including failure and invalid-signer cases. [Identity and document fixtures](../../raw/stripe-connect-testing-2026-11-07.md#L38-L109)
- Individual address fixtures simulate verification and can make fields currently due. Business-address tokens separately simulate charges-only, neither, or both charges and payouts. Both sets require legitimate city, state and postal code values. For business addresses start with the least permissive intended condition. Use a new test account to move from an already applied permissive token to a more restrictive condition. [Individual addresses](../../raw/stripe-connect-testing-2026-11-07.md#L54-L64) · [Business addresses](../../raw/stripe-connect-testing-2026-11-07.md#L111-L129)
- Tax ID cases depend on country. Owner and director matching fixtures use the corresponding Person relationship where required. The guide also has business profile, website, phone and descriptor cases. Its inactivity fixture sets `requirements.disabled_reason` on inactive capabilities to `paused.inactivity`, or `rejected.other` before API version `2024-06-20`. [Business and registry fixtures](../../raw/stripe-connect-testing-2026-11-07.md#L131-L182) · [Profile and inactivity](../../raw/stripe-connect-testing-2026-11-07.md#L184-L253)
- Verification trigger cards require an `eventually_due` requirement and a Connect charge created directly on the connected account or with `on_behalf_of`. Advance a requirement to currently due with the next-requirements fixture. Charge and payout block fixtures need initial information sufficient to enable charges and payouts and move currently due requirements overdue. [Trigger prerequisites and effects](../../raw/stripe-connect-testing-2026-11-07.md#L255-L273)

### Funding, payout and regional tests

The bank-account ownership guide text names the US and India, but the two test bank outcomes are US-only: success after a short delay or a request for document upload. Top-up tests separately simulate success and named failures, including insufficient funds. Payout fixtures require test API keys and simulate outcomes without bank processing. Never enter the test bank or debit-card numbers on a live connected account in Dashboard. Test accounts with Stripe Dashboard access have payouts enabled when the required valid external bank information and other conditions are met, without real identity verification. [US bank ownership](../../raw/stripe-connect-testing-2026-11-07.md#L275-L284) · [Top-ups](../../raw/stripe-connect-testing-2026-11-07.md#L286-L299) · [Payout constraints](../../raw/stripe-connect-testing-2026-11-07.md#L301-L311)

Use the [regional bank fixture table](../../raw/stripe-connect-testing-2026-11-07.md#L309-L1661) and [separate debit card fixture table](../../raw/stripe-connect-testing-2026-11-07.md#L1663-L1983) for exact values. Bank fixtures include specific payout failure codes and some failures limited to Instant Payouts. The debit card tables distinguish success, `could_not_process`, and Instant Payout ineligibility. The Singapore fixtures use a sample business UEN as `company.tax_id` on sandbox account creation or update to simulate ownership and entity cases. [Singapore profiles](../../raw/stripe-connect-testing-2026-11-07.md#L1985-L2053)

## Related Pages

- [[source-stripe-connect-handling-api-verification#Related Pages]]
- [[source-stripe-connect-oauth-standard-accounts#Authorize and verify the redirect]]
- [[source-stripe-payouts#Minimums, failures and test payouts]]
- [[source-stripe-connect-upcoming-requirements-updates#November 2026 Connect v1 verification requirement programs]]

## Related raw API references

- [[raw/stripe-connect-testing-verification-2026-11-07|Dedicated Accounts v1/v2 Connect verification testing selector]]

## Raw Sources

- [[raw/stripe-connect-testing-2026-11-07|Connect sandbox testing, captured 2026-11-07]]
