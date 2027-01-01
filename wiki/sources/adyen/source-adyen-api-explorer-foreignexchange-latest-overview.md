---
title: "Adyen Foreign Exchange API v1 overview"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/foreignexchange/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/foreignexchange/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/foreignexchange/latest/overview/2026-09-15.md"
tags: [adyen, foreign-exchange, currencies, api-reference]
---

## Overview

The 2026-12-27 Foreign Exchange API v1 overview covers managing and converting currencies enabled for an integration. It lists POST /rates/calculate for calculating an amount in another currency. The catalog does not establish that a calculation executes a conversion or locks in a rate (lines 5–7 and 46–51).

## Key takeaways

Adyen recommends API-key authentication and links to the test Customer Area for key generation. For rates/calculate, the integrator generates a key for the credential ws@BalancePlatform.[YourBalancePlatform] and sends the key in the X-API-Key header. The curl fragment illustrates the header format (2026-12-27, lines 9–24).

The version suffix follows the vXX format. The test example uses https://balanceplatform-api-test.adyen.com/fx/api/v1/rates/calculate. When going live, Adyen instructs the integrator to generate a key in the live Customer Area and identifies https://balanceplatform-api-live.adyen.com/fx/api/v1 as the live base URL. Both paths agree with the server list (2026-12-27, lines 26–44).

> [!warning] Contradiction
> Conflict in the 2026-09-15 overview is resolved in the 2026-12-27 text. The September test example used /fx/v1, and the going-live paragraph paired a live key with a test host under /fx/v1 (lines 30–36). The server list used /fx/api/v1 and separate test and live hosts (lines 38–44). The earlier wiki overstated the live instruction by saying Adyen directed use of the test host. September line 36 said the key could be used there, while line 44 listed a different live destination. December lines 30–36 use /fx/api/v1 for the test example and the live host for live requests, matching the unchanged server list at lines 38–44.
>
> September lines 11 and 36 specifically directed Issuing integrators to the Balance Platform Customer Area and its live counterpart. December lines 11 and 36 add a test Customer Area link and omit both Issuing-specific directions. This does not establish that Issuing access or credential requirements changed. Both captures retain v1, the enabled-currency scope, API-key recommendation, credential format, header instructions, version suffix and POST /rates/calculate listing (lines 5–28 and 46–51 in each). Neither overview supplies an operation schema or establishes a runtime migration.

## Related

- [[adyen]] · [[adyen-currencies-and-fx]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured Foreign Exchange API **v1** overview. It says the API manages and converts currencies enabled for an integration and catalogs `POST /rates/calculate` as an amount-calculation endpoint. This page gives authentication and endpoint routes, not that operation's request/response contract, an executable quote, or a completed currency conversion. See [[adyen]] and [[adyen-currencies-and-fx]].

### Key takeaways · 2026-09-15

- The page recommends API-key authentication via `X-API-Key`; for Issuing, it directs key generation in Balance Platform Customer Area. For `rates/calculate`, it specifies a credential of format `ws@BalancePlatform.[YourBalancePlatform]`. A live key must be generated in the relevant live Customer Area.
- The server list gives test `https://balanceplatform-api-test.adyen.com/fx/api/v1` and live `https://balanceplatform-api-live.adyen.com/fx/api/v1`. Other prose instead uses `/fx/v1`, and its going-live sentence directs use of a **test** host after generating a live key. These captured URL conflicts need resolution against the operation contract and current Adyen configuration before use; the overview alone cannot settle the correct live endpoint.
- The single endpoint table is navigation. It does not define required request fields, rate validity, amount units, eligibility, idempotency, error schema, execution, or a financial outcome. `latest` in the documentation URL does not change the captured v1 label.

### Detail locators · 2026-09-15

- Raw `Authentication`, `Credential format`, and `Header format`: key source and header example.
- Raw `Versioning`, `Going live`, and `## Servers`: conflicting versioned path and environment text.
- Raw `## Endpoints` / `### General`: `POST /rates/calculate` route only.

### Related raw API references · 2026-09-15

- The endpoint catalog names `POST /rates/calculate`; inspect its separate raw contract for method-specific fields and response behavior.

## Raw Sources

- [[raw/adyen/api-explorer/foreignexchange/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/foreignexchange/latest/overview/2026-09-15|Foreign Exchange API v1 overview (2026-09-15 capture)]]
