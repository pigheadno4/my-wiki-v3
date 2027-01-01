---
title: "Stripe — Crypto Onramp: Embedded Quickstart"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-quickstart"
raw_files:
  - "stripe-crypto-onramp-embedded-quickstart-2026-12-29.md"
  - "stripe-crypto-onramp-embedded-quickstart-2026-11-07.md"
  - "stripe-crypto-onramp-embedded-quickstart-2026.md"
tags: [stripe, crypto, onramp, embedded, react, node, fiat-to-crypto, session-api]
---

## December 29, 2026 · Fiat-to-crypto onramp

Embed Stripe’s fiat-to-crypto onramp in a test web page by creating an `OnrampSession` on the server and returning its client secret to the React or direct-script client. Upgrade a beta integration before using the December samples, which require private-preview server SDK bindings and send top-level destination parameters.

- Allowlist the hosting domains and give the sample server a restricted API key with only `Crypto Onramp Sessions` write permission. Keep keys out of code and never send personal information with the public sample test key.
- Use the pinned private-preview server SDK for your language. The samples send `destination_currency`, `destination_amount` and `destination_network` alongside `customer_ip_address`. The beta expects nested `transaction_details` and rejects the new top-level parameters with `parameter_unknown`. For the direct-script client, load both scripts from Stripe’s domains without bundling or self-hosting them.

On November 7, 2026, the Node sample extended `StripeResource` and used nested `transaction_details.destination_exchange_amount`. The limited-beta note denied built-in SDK support despite Java and .NET service examples (lines 14–36, 139–166, 848–852). On December 29, 2026, Stripe specifies private-preview server SDKs, including Node `23.2.0-alpha.3`, documents restricted-key permissions and shows top-level `destination_amount` with an explicit beta upgrade warning (lines 15–32, 661–669, 767–775). Both retain the test-key setup, domain allowlist and client-secret handoff to an embedded iframe (November lines 9, 850, 880–902, December lines 9, 769, 801–825).

Evidence — [[raw/stripe-crypto-onramp-embedded-quickstart-2026-12-29|Fiat-to-crypto onramp, December 29]] · Lines 9–32, 156–185 and 295–329 cover setup and sample requests. Lines 661–775 cover server SDK versions, key permissions and beta migration. Lines 777–825 cover React and direct-script mounting.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe's [[stripe]] embedded fiat-to-crypto onramp quickstart describes a test-key integration that creates an `OnrampSession` on a server, returns its client secret, and mounts a client-side iframe. The May 11, 2026 capture gives a Node/Express plus React example; the November 7 capture adds alternative server-language panels and a direct browser-script path. These are examples for [[stripe-crypto-onramp]], not proof of account access, an executed purchase, payment finality, or crypto delivery.

## Key takeaways

- Add the hosting domains to the onramp domain allowlist before using the page. The guide frames the example with test keys and sandbox values. The server uses a secret key to create an `OnrampSession` and returns `clientSecret`; the browser uses a publishable key and that client secret to mount the widget. Stripe describes the session object as tracking the onramp lifecycle and order details to avoid charging twice, but the captured examples do not demonstrate a completed charge.
- In the May Node/Express example, the browser sends `transaction_details` with `destination_currency`, `destination_exchange_amount`, and `destination_network`; the server separately gets `customer_ip_address` from the request socket and passes those values in its session-creation example. The shown `usdc`, `13.37`, and `ethereum` values are sandbox example inputs. Neither dated capture supplies a complete request schema proving these sample fields universally required.
- The May Node example extends `Stripe.StripeResource` to call `crypto/onramp_sessions`. The November capture retains this example and adds Ruby, Python, PHP, Go, .NET, and Java server snippets. These panels and setup commands are alternatives, not one runnable program. The flattened November text even places two endpoint strings in single displayed fetch calls; select a coherent variant before adapting sample code.
- The React variant installs `@stripe/crypto` and `@stripe/stripe-js`, calls `loadStripeOnramp` with a publishable key outside render, and mounts `createSession({ clientSecret, appearance })` through a custom `CryptoElements`/`OnrampElement` wrapper. The example listens to `onramp_ui_loaded` and `onramp_session_updated`; a displayed `session.status` message is a UI update, not evidence of settled payment or delivered crypto. The page says the wrapper components are to be released as an ES module in the future.
- A **separate direct browser-script variant** loads Stripe.js and crypto-js scripts from `js.stripe.com` and `crypto-js.stripe.com`. The November guide says those scripts must load directly from Stripe domains and not be bundled or self-hosted. This restriction is scoped to the script variant; it does not contradict the documented React package installation.
- The page still calls the onramp API **limited beta**. Its general note says official libraries lack built-in endpoint support and demonstrates custom extensions, yet the same November capture shows a Java `client.v1().crypto().onrampSessions().create(params)` call and a .NET `OnrampSessionService` example. The capture does not establish which SDK versions implement those examples or this merchant's access.

> [!warning] Contradiction
> The November 7 guide's blanket statement that official libraries lack built-in onramp endpoint support conflicts with its Java and .NET service examples. Retain the May Node custom-extension example as dated code; do not infer a universal library-support status from this page alone.

## Detail locators

- Domain allowlist, sample server fields and client secret: [[raw/stripe-crypto-onramp-embedded-quickstart-2026-11-07|November 7 quickstart]], lines 9–36; the original Node/Express sequence is in [[raw/stripe-crypto-onramp-embedded-quickstart-2026|May 11 quickstart]], lines 4–62.
- November server alternatives and React/browser variants: November lines 37–338; per-language setup commands and package panels, lines 339–845.
- Limited-beta text, script-domain requirement, iframe, callbacks, and sandbox framing: November lines 848–902 and 916–922. May React wrappers, callbacks, and sample values: May lines 64–96, 98–233, 267–296.

## Related

- [[stripe-crypto-onramp]] — onramp integration context.
- [[source-stripe-crypto-onramp-embedded]] — embedded onramp overview.

## Raw Sources

- [[raw/stripe-crypto-onramp-embedded-quickstart-2026-12-29|December 29, 2026 · Fiat-to-crypto onramp]]

- [[raw/stripe-crypto-onramp-embedded-quickstart-2026-11-07|Stripe embedded onramp quickstart, 2026-11-07]]
- [[raw/stripe-crypto-onramp-embedded-quickstart-2026|Stripe embedded onramp quickstart, 2026-05-11]]
