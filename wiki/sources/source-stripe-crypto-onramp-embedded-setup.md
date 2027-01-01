---
title: "Stripe — Crypto Onramp: Embedded Setup Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded"
raw_files:
  - "stripe-crypto-onramp-embedded-overview-2026-12-29.md"
  - "stripe-crypto-onramp-embedded-2026-12-29.md"
  - "stripe-crypto-onramp-embedded-overview-2026-11-07.md"
  - "stripe-api-crypto-onramp-quotes-2026-11-07.md"
  - "stripe-crypto-onramp-embedded-2026-11-07.md"
  - "stripe-crypto-onramp-embedded-setup-2026.md"
tags: [stripe, crypto, onramp, embedded, fiat-to-crypto, session-states, quotes-api, mobile, webhook]
---

## December 29, 2026 · Embedded onramp

Platforms can embed Stripe’s fiat-to-crypto widget in a website or mobile webview so customers can purchase crypto without leaving the platform. Stripe acts as merchant of record and handles fraud liability, disputes, regulatory requirements, KYC verification and sanctions screening.

- Platforms can prefill transaction parameters and customize the widget. Session status changes generate webhooks, and returning customers can check out faster with Link.
- The overview lists credit and debit cards. Contact your Stripe sales associate to enable Apple Pay. Supported methods qualify for instant crypto delivery after KYC completion, which does not guarantee delivery.
- The overview lists US and EU countries and warns that available currencies can change. New York excludes XLM and USDC on Stellar, Avalanche and Polygon. The EU excludes ETH on Base, MATIC, AVAX and USDC on Solana, Polygon, Avalanche and Base.

On November 7, 2026, the currency-change warning applied to integration options in private preview. MATIC and AVAX lacked footnote markers in the list, although the footnote already excluded both in the EU (lines 24–42). On December 29, 2026, the warning applies without the private-preview qualifier and both assets carry the marker (lines 21–24). The asset list and regional exclusions remain unchanged. The edit broadens the caution and makes the existing EU restriction easier to find. It establishes no change in preview status or live availability.

Evidence — [[raw/stripe-crypto-onramp-embedded-overview-2026-12-29|Embedded onramp, December 29]] · December 29, 2026, lines 7–9 and Features, lines 13–24

## December 29, 2026 · Set up an Embedded onramp integration

The platform creates one Stripe `OnrampSession` per customer on its server and mounts the embedded fiat-to-crypto widget with the returned client secret and a publishable key. The December 29, 2026 mobile setup calls for a new session on every customer visit, while optional persistence lets a returning customer resume an existing session with its previously issued client secret (lines 87, 375–407, 506, 977–979).

- Only private-preview server SDK releases support session creation through the SDKs. The guide also shows curl. For optional customer prefill, use `kyc_details`, exclude SSN and supply year, month and day together if providing a birth date. The example shows `kyc_details_provided` on an `initialized` session without establishing KYC approval.
- Use `GET /v1/crypto/onramp_quotes` for estimated quotes unless the account joined the pilot before general availability and the request omits an onramp beta version. In that case use `GET /v1/crypto/onramp/quotes` with `source_exchange_amount` or `destination_exchange_amount` in place of the standard amount names. Responses also use the v1 names. The underscore route returns HTTP 400 `crypto_onramp_quote_incorrect_route` in that case.

> [!warning] Contradiction
> The mobile example places `client_secret` in a URL and reads it back from the path. The persistence instructions forbid putting it in URLs, logging it or exposing it to anyone except the customer because it reveals private information such as wallet addresses. Use TLS on every page containing it. The guide leaves this conflict unresolved (lines 510–538, 983).

On November 7, 2026 the guide described no built-in server library support, used `customer_information` for prefill and printed the slash quote route with `source_amount` and `destination_amount` (lines 83, 274–292, 336–349, 575–581, 639–642, 793–798). On December 29, 2026 it identifies private-preview SDK releases for session creation, uses `kyc_details` and documents the underscore quote route with a legacy pilot exception (lines 83, 273–291, 336–349, 576–588). It also distinguishes unsupported geography from other customer support failures and revises validation codes (November lines 916, 966–976, December lines 905, 954–964). Both retain the public-preview application prerequisite, one session per customer in general setup, a new session per mobile visit, optional resumption of an existing session and the distinction between payment and confirmed delivery (November lines 19–21, 87, 152–153, 506, 989–991, December lines 19–21, 87, 151–152, 506, 977–979).

Evidence — [[raw/stripe-crypto-onramp-embedded-2026-12-29|Set up an Embedded onramp integration, December 29]] · December 29, 2026 lines 17–29, 81–87, 138–152, 260–349, 375–407, 500–566, 568–594, 830–895, 897–969 and 971–985.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The May 11 and November 7, 2026 captures are an extended embedded onramp setup guide for [[stripe]]'s fiat-to-crypto widget, distinct from the simpler quickstart and from the private-preview headless Embedded Components flow in [[stripe-crypto-onramp]]. Both captures describe SDK loading, server-minted sessions, state changes, optional pre-population and appearance, mobile web views, estimated quotes, webhooks, validation and persistence. The guide's regional and preview descriptions do not prove access or a completed payment/delivery for an individual platform.

## November 2026 embedded crypto onramp widget overview

The November 7 [[stripe|Stripe]] overview describes the fiat-to-crypto widget embedded in a website or mobile webview. Customers complete purchase within the platform. Stripe acts as merchant of record and handles fraud liability, disputes, regulatory requirements, KYC and sanctions screening. The overview lists transaction parameter prefilling, webhooks on session status change and faster checkout for returning Link customers. The detailed setup guide scopes the webhook to status changes after creation and says there is no creation event. [Overview, lines 9–22](../../raw/stripe-crypto-onramp-embedded-overview-2026-11-07.md#L9-L22) · [Setup guide webhook](../../raw/stripe-crypto-onramp-embedded-2026-11-07.md#L831-L835)

The overview lists credit and debit cards and directs platforms to their Stripe sales associate to enable Apple Pay. Supported methods are described as eligible for instant crypto delivery after KYC completion. The currencies can change for private-preview integration options. [Overview, lines 23–39](../../raw/stripe-crypto-onramp-embedded-overview-2026-11-07.md#L23-L39)

| Region | Scope in the widget overview |
| --- | --- |
| US and EU countries | The general geographic availability row. The separate setup guide explicitly excludes Hawaii from the US scope. |
| New York | XLM, USDC (Stellar), USDC (Avalanche), and USDC (Polygon) are unavailable. |
| EU | ETH on Base, MATIC, AVAX, and USDC on Solana, Polygon, Avalanche, and Base are unsupported. |

The overview's Hawaii omission leaves the separate dated setup-guide qualification in place. These are widget-specific product descriptions and asset/network restrictions. Eligibility for a particular account and completed delivery remain unverified. See [[stripe-crypto-onramp#Embedded Integration (dated Node/React and November variants)|embedded widget integration]]. [Overview geography](../../raw/stripe-crypto-onramp-embedded-overview-2026-11-07.md#L24-L42) · [Setup guide geography](../../raw/stripe-crypto-onramp-embedded-2026-11-07.md#L17-L21)

## Access and integration setup

- Both captures describe embedded onramp as available in the EU and US except Hawaii, with the Onramp API in **public preview** and an application required before development. The May capture says "testing environment"; November says **sandbox**. After access, use Dashboard keys; this is an access prerequisite, not proof of approval.
- Load the onramp scripts directly from Stripe's `js.stripe.com` and `crypto-js.stripe.com` domains; the guide warns against bundling or self-hosting. Its May script example uses `https://js.stripe.com/dahlia/stripe.js`; November's example uses `https://js.stripe.com/endive/stripe.js`. The sample path change alone does not establish a mandatory new API version or runtime compatibility for an account. The package-manager alternative uses `@stripe/stripe-js` and `@stripe/crypto`. Both captures say official server libraries lack built-in support for these public-preview endpoints and show curl examples.
- The server calls `POST /v1/crypto/onramp_sessions` and mints one session per customer. Render the onramp only after successful session creation and provide a fallback for creation errors. The client uses a publishable key and the returned client secret to initialize and mount JavaScript or React UI. See the full raw examples for exact setup code.

## Session and UI behavior

The five documented states are `initialized` (new session), `rejected` (customer rejected), `requires_payment` (onboarding or sign-in complete and payment page reached; a failed payment can leave it there), `fulfillment_processing` (**payment completed but crypto not yet delivered**), and `fulfillment_complete` (**payment succeeded and delivery confirmed**). The mobile flow may return a customer to the app at `fulfillment_processing` while the backend continues to poll; that redirect is not evidence of delivery.

Optional transaction pre-population includes `wallet_addresses`, `lock_wallet_address`, `source_currency` (`usd`/`eur` in the captures), `source_amount` **or** `destination_amount` (mutually exclusive), destination currency/network and allowed arrays. Customer pre-population can include email, name, date of birth and address. SSN cannot be pre-populated; if supplying date of birth, provide year, month and day together. Appearance supports dark mode at creation and updates after render. Sandbox examples use OTP `000000`, SSN `000000000`, address line 1 `address_full_match`, and card `4242424242424242`; the guide says sandbox transaction amounts are overridden by preset limits.

## Quotes, events and errors

`GET /v1/crypto/onramp/quotes` supplies **estimated** conversions by destination currency/network. A fixed source or destination amount can be requested, with currency/network filters; source and destination amounts are mutually exclusive, and a fixed destination amount requires one destination currency and one network. Quotes can change before the customer opens the widget. The November guide explicitly says **by default**, transaction and network fees are added on top of `source_amount`; `source_total_amount` represents the fiat total paid **including fees**. May example responses show fee and total fields but do not state this default rule. Example numbers are not guaranteed pricing.

> [!warning] Quotes endpoint spelling
> The 2026-05-11 and 2026-11-07 embedded guide captures at this page's canonical URL use the slash form above, `GET /v1/crypto/onramp/quotes`. The separate [2026-11-07 Quotes REST family reference](https://docs.stripe.com/api/crypto/onramp_quotes) lists `GET /v1/crypto/onramp_quotes` and describes estimated quotes for display before opening the widget (API lines 7–15). The captures leave aliasing and runtime behavior unverified. See [[source-stripe-api-crypto-onramp-quotes-retrieve]] for the separate Retrieve contract.

`crypto.onramp_session.updated` fires on post-creation status changes, **not** initial session creation. Front-end events include `onramp_ui_loaded`, `onramp_session_updated`, and modal-only opened/closed events; `'*'` subscribes to all. Session-creation validation can return customer supportability, unsupported geography, incident/fraud shutdown, invalid source/destination combinations, wallet/network mismatch or merchant setup errors. For example, passing `customer_ip_address` can produce HTTP 400 `crypto_onramp_unsupportable_customer`; an incident can produce `crypto_onramp_disabled`. See the full error table in each raw. Stripe describes itself as merchant of record and says it may restrict session creation during fraud attacks. These examples do not establish whether a particular customer is supportable.

## Mobile and persistence

Both captures discuss hosting the widget in a mobile web view/browser and returning via universal link, with backend status checks. Both also contain this unresolved credential-handling conflict:

> [!warning] Contradiction
> The May and November mobile examples place `client_secret` in a front-end URL path and read it from the URL (May lines 477, 499–520; November lines 510, 529–550). Their own persistence sections say the secret exposes private wallet-address information and must **not** be logged, embedded in URLs, or exposed to anyone other than the customer; any page containing it must use TLS (May line 959; November line 995). This source does not reconcile those instructions or validate an alternative transport. Do not treat its URL-path sample as safe implementation guidance.

OnrampSession is a stateful server-side resource; reusing a previously issued client secret can resume a customer. The captures suggest linking the session to an authenticated Web2 customer or privacy-preserving local storage for an account-less Web3 experience. Either route remains subject to the secret-disclosure and TLS restrictions above.

## Use-case and raw detail locators

- Wallet funding, transaction top-ups, Dapp/NFT checkout and DEX configurations, including wallet and destination restrictions: both raws, final "Configure the onramp by use case" sections. These are examples, not evidence of completed exchanges.
- Access, script channels, server/client scope and one-session-per-customer rule: both raws, "Before you begin", "Install the SDK and client library", and "Create a crypto onramp session".
- State meanings, pre-population and sandbox test values: both raws, "States", "Pre-populate parameters", and "Sandbox values".
- Quote parameter defaults, response fields, sample amounts and fee statement: both raws, "Configure conversion quotes"; default fee statement is in November only.
- Status webhook and front-end event payload examples: both raws, "Listen to webhook events".
- Supportability/fraud conditions and full 16-row additional-validation table: both raws, "Handle customer supportability and fraud".
- Mobile sample versus sensitive-secret prohibition: both raws, "Configure the onramp for mobile use" and "Use session persistence".

## Related

- [[stripe-crypto-onramp]] — onramp modes and reciprocal source route
- [[source-stripe-crypto-onramp-embedded-quickstart]] — simpler widget setup
- [[stripe]] — provider context

- [[source-stripe-api-crypto-onramp-sessions-create]] — Dated REST session creation and settlement-speed setting.

## Raw Sources

- [[raw/stripe-crypto-onramp-embedded-overview-2026-12-29|December 29, 2026 · Embedded onramp]]

- [[raw/stripe-crypto-onramp-embedded-2026-12-29|December 29, 2026 · Set up an Embedded onramp integration]]

- [[raw/stripe-api-crypto-onramp-quotes-2026-11-07|2026-11-07 Crypto Onramp Quotes REST family reference]]
- [[raw/stripe-crypto-onramp-embedded-2026-11-07|Stripe embedded-onramp extended guide, fetched 2026-11-07]]
- [[raw/stripe-crypto-onramp-embedded-setup-2026|Stripe embedded-onramp extended guide, fetched 2026-05-11]]
- [[raw/stripe-crypto-onramp-embedded-overview-2026-11-07|November 2026 embedded onramp widget overview]]
