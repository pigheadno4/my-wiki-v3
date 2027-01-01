---
title: "November 2026 Connect verification with Account and Person Tokens"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/account-tokens"
raw_files:
  - "stripe-connect-account-tokens-2026-11-07.md"
tags: [stripe, connect, account-tokens, person-tokens, verification]
---

## November 2026 Connect verification with Account and Person Tokens

The November 7, 2026 Connect guide uses Account and Person Tokens for legal-entity details, Person details and Connected Account Agreement acceptance. In the browser flow, those details go to Stripe and the platform receives token IDs. Account settings such as payout schedules, nonsensitive details such as support contacts, and connected-account country stay outside tokenization. Stripe's dated guidance says French platforms must use Account Tokens and recommends them elsewhere (raw lines 7–35).

### Create and consume tokens

In Stripe.js, send `company` or `individual` as the top-level Account Token data branch, and pass Person fields directly in the Person Token request. The guide needs both token types for company legal-entity and person details. An individual flow can use an Account Token with its `individual` data. The Android and iOS examples create Account Tokens only. For a company, create the required Person Token with Stripe.js. Send token IDs to the platform server, then use `account_token` in Accounts v1 Create and `person_token` in Persons Create under the returned Account ID (lines 27–35, 117–139, 175–236).

When creating a connected account using an Account Token, indicate that the user accepted the Stripe Connected Account Agreement. The guide limits Account Tokens specifying `tos_shown_and_accepted` to platforms permitted to accept the service agreement through the API. Setting it to `true` populates the Account's `tos_acceptance.date`, `ip`, and `user_agent`. The guide says Account creation without a token must supply the values directly (lines 103–109, 132–139, 216–218).

The Account Create prose puts country and business type outside the token (line 187). The Stripe.js token example puts `business_type` inside its Account Token request (lines 150–162), and the two REST fixtures pass outer `country` along with either controller properties or `type=custom` (lines 189–214). These are different request surfaces. The REST account `type` selector does not resolve the prose's `business_type` placement.

### Verification files and later updates

First upload the identity document to Stripe, then include the returned File ID on the branch where the verification requirement appears. The example uses `individual.verification.document.front` in an Account Token (lines 308–359). Use a fresh token with Accounts v1 Update or Persons Update for changes to token-set details, including fields originally entered through a token. A missing field remains unchanged, `tos_shown_and_accepted` is ignored on token updates, and a token cannot unset a value. To clear an optional attribute, send an empty string in a direct Account or Person update even if it was originally token-set. Required attributes cannot be cleared this way (lines 362–391). The examples establish no identity verification, activated capability or SDK version guarantee.

## Related Pages

- [[stripe]], [[stripe-api-tokens#Token types and operations]], and [[stripe-index#Tokens API (v1)]] — provider and token navigation.
- [[source-stripe-api-tokens-create-account]] and [[source-stripe-api-tokens-create-person]] — token-create operations.
- [[source-stripe-api-accounts-create]], [[source-stripe-api-accounts-update]], [[source-stripe-api-persons-create]], and [[source-stripe-api-persons-update]] — consuming Accounts v1 and Persons operations.

- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]] — Dated Accounts API verification requirements and remediation.

## Raw Sources

- [[raw/stripe-connect-account-tokens-2026-11-07|Connect verification with tokens, 2026-11-07]]
