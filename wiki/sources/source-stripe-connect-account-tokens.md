---
title: "November 2026 Connect verification with Account and Person Tokens"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/account-tokens"
raw_files:
  - "stripe-connect-account-tokens-2026-12-29.md"
  - "stripe-connect-account-tokens-2026-11-07.md"
tags: [stripe, connect, account-tokens, person-tokens, verification]
---

## December 29, 2026 · Handle verification with tokens

Connect platforms can send identity details directly to Stripe and use returned Account and Person Token IDs on their server to create or update connected accounts and people. Stripe must verify the required KYC information before enabling charges and payouts.

- Create both token types with a live publishable key in live mode. A sandbox accepts secret or publishable keys. For company legal entity and person details, the Stripe.js flow uses both tokens. Individuals can use an Account Token alone. Android and iOS SDKs support only Account Tokens. React Native apps must call the token creation endpoints directly with a publishable key because the SDK supports neither type.
- French platforms must use Account Tokens for Accounts v1. For Accounts v2, when the account has or the request adds `merchant`, they must tokenize `identity` except `identity.country`, plus `display_name`, `contact_email` and `contact_phone`. They must use Person Tokens to create or update people on accounts with `merchant`. Other countries can optionally use both v2 tokens and Stripe recommends them.

In the v1 flow, indicate agreement acceptance when creating an account with a token. Only platforms permitted to accept through the API can specify `tos_shown_and_accepted`. To record fresh acceptance on update, set it to `true` on a new Account Token. Only `tos_acceptance.service_agreement` can be set directly on update. Use a new token to change token-set details. Clear optional fields with an empty string in a direct update, even if originally tokenized. Required fields cannot be cleared this way.

> [!warning] Contradiction
> The v1 account creation prose puts business type outside the token, while the Stripe.js example includes `business_type` in the token request. The REST examples show controller properties or `type=custom`, which does not settle `business_type` placement (lines 167–179, 204–231).

On November 7, 2026, Stripe said token updates ignored `tos_shown_and_accepted` and gave a general French Account Token rule without distinguishing API versions (lines 17–25, 378–386). On December 29, 2026, Stripe describes recording fresh acceptance through an Account Token, specifies live and sandbox keys, distinguishes French v1 and v2 requirements and adds a React Native API route (lines 17–42, 251–255, 397–405). Both captures retain the company and individual split and direct clearing of optional fields (November 7 lines 35, 389–391 and December 29 lines 52, 409–411).

Evidence — [[raw/stripe-connect-account-tokens-2026-12-29|Handle verification with tokens, December 29]] · Lines 9–42 cover token scope, keys and Accounts v2. Lines 46–52, 120–156, 202–255 cover onboarding, agreement acceptance and mobile SDKs. Lines 327–357 cover document uploads and lines 381–411 cover updates and clearing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-account-tokens-2026-12-29|December 29, 2026 · Handle verification with tokens]]

- [[raw/stripe-connect-account-tokens-2026-11-07|Connect verification with tokens, 2026-11-07]]
