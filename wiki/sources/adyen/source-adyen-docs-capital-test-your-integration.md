---
title: "Adyen · Test your Capital integration"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/test-your-integration"
raw_files:
  - "adyen/docs/capital/test-your-integration/2026-12-27.md"
tags: [adyen, capital, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to create a Capital offer in the test Customer Area for an account holder on your own balance platform, retrieve a dynamic or static offer, and test the grant flow through settlement before going live (lines 17–21, 38–42, 75–90, 128–140).

## Key takeaways

You need an Adyen for Platforms integration that supports Capital and the Capital base role in the Customer Area. Complete the required integration checklist steps, follow the Capital guidelines for interfaces and processes, and subscribe to Capital, Transfer and Transaction webhooks. API retrieval requires a Balance Platform API key with both the Balance Platform Capital Configuration and Balance Platform Capital Grant Initiation roles (lines 23–36, 40–42).

Choose an account holder on your own test balance platform with no active offer. Check that GET /dynamicOffers for dynamic offers or GET /grantOffers for static offers returns no offers for that accountHolderId. In the test Customer Area, go to Financial products > Capital > Create offer, enter the account holder, expiration date, currency, repayment term and amount, then select Create offer (lines 38–42, 60–67, 79–84).

Adyen creates the test offer without a risk assessment and reduces amounts above its current cap to that cap. The cap can change. Expiration defaults to seven days from today. You can select any future date at creation but cannot change it afterward. If an offer is already active, Adyen silently ignores later submissions, even those with later expiration dates. They never enter a queue or activate after expiry. Wait for expiry before creating a replacement for the same account holder, or use separate account holders to compare offers (lines 37–39, 46–56, 134).

Creation is asynchronous and normally takes a few seconds. Retrieve the offer using the matching GET endpoint or check that your server receives balancePlatform.capital.dynamicOffer.created for a dynamic offer or balancePlatform.balanceAccountHolder.capitalOffer.created for a static offer. Verify the account holder, the entered or capped amounts in minor units, repayment and expiresAt. Dynamic offers use minimumAmount and maximumAmount, while static offers use amount (lines 51, 75–108). For UI components, create a session token on your server with the selected accountHolderId in policy.resources and check the displayed amounts, term and expiry. The CSV includes the offer after the next daily run at midnight CET (lines 110–124).

Test offer presentation, grant configuration, showing the grant’s Terms of Service for users to read and accept before receiving a loan or advance, and settlement to the balance account. Check that your server receives and accepts Capital and Transfer webhooks for the grant and transfer, and retrieve the grant balances and status (lines 19, 128–138).

> [!info] Scope and limitations
> Self-service offer creation is test-only. Adyen creates every live offer based on its risk assessment of the user. Test offers never appear in live, and you must set up the live balance platform, account holders and other resources from scratch and follow the go-live checklist (December 27, lines 21, 46, 140).

## Related

- [[adyen]] · [[adyen-capital]]

## Raw Sources

- [[raw/adyen/docs/capital/test-your-integration/2026-12-27|December 27, 2026 snapshot]]
