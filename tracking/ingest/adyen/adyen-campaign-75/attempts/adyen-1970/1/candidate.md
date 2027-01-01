---
title: "Adyen Platforms onboarding components"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/onboard-users/components"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/onboard-users/components/2026-12-27.md"
  - "adyen/docs/platforms/onboard-users/components/2026-09-15.md"
tags: [adyen, platforms, onboarding, kyc-components, transfer-instruments, verification]
---

## Overview

Adyen’s Onboarding components let users enter data in the platform’s own UI. The component creates the relevant resource from that data, so the platform can omit the separate creation call. Compatibility is limited to legal entities created with Legal Entity Management API v3 or v4 (2026-12-27, lines 17–21).

## Key takeaways

Adyen recommends the components for API-only onboarding, where the platform must still implement API calls for other steps. Platforms using hosted onboarding can also let users manage submitted data in the platform UI (2026-12-27, lines 23–29).

Features and guidance may vary by component library version. Adyen recommends the latest version (2026-12-27, line 31).

The Transfer Instrument entry covers adding bank accounts for transfers. Its caption describes instant verification via permissions or document upload. The page gives no completion criteria or guarantee that an uploaded document yields immediate approval (2026-12-27, lines 33–39).

> [!info] Documentation changes
> On 2026-09-15, the guide distinguished user permission for instant bank verification from document upload for Adyen to validate the account (lines 33 and 59). On 2026-12-27, the Transfer Instrument caption groups both routes under instant verification (lines 33–39). The wiki cannot infer that document validation now finishes instantly. The December overview replaces September’s inline setup, management, event and language guidance with a component link (2026-09-15, lines 43–53, 71–75, 98–141, 154–234 and 564–633, compared with 2026-12-27, lines 31–44). This does not establish that those features or requirements were withdrawn. Both captures retain the v3/v4 entity restriction, partial API-only coverage, hosted onboarding use case and library-version caveat (2026-09-15, lines 19–29 and 35, and 2026-12-27, lines 19–31).
>
> The 2026-10-16 wiki summary overstated the September requirement by saying both components require a locale (wiki line 21). Both property tables marked locale required (2026-09-15, lines 184 and 198), but the template instructions explicitly said the components default to English when no localization settings are provided (line 234). The 2026-12-27 overview gives no locale rule (lines 31–44).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Platforms Onboarding components let a platform place prebuilt bank-account **transfer instrument** configuration and management UI inside its own frontend. They are compatible only with legal entities created using Legal Entity Management API **v3 or v4**. The components cover part of an API-only onboarding flow, and the guide also suggests using them alongside hosted onboarding so users can manage submitted data in the platform UI. Other API-only onboarding steps still need API calls.

### Key takeaways · 2026-09-15

- The **Transfer Instrument Configuration** component collects bank-account information and creates the transfer-instrument resource. A user can give permission for instant bank verification or upload documents for Adyen to validate the account. The **Management** component lists accounts with verification statuses/errors and lets users add or delete them; the page says changes are applied immediately. A submitted resource, `complete` event, or displayed status is not by itself verification approval, a valid payout destination for a specific payment, or proof of payout.
- Prerequisites include an Adyen for Platforms integration, a Legal Entity Management API key for Session authentication API, supported language/browser checks, completion of the linked API-only steps before creating transfer instruments, and review of verification guidance. Component-library features can vary by version; the page recommends the latest version and shows `@adyen/kyc-components`, but does not fix one package version for every integration. LEM entity-version compatibility and component-library version are separate conditions.
- The platform server creates an authentication session with the LEM API key. The request includes `allowOrigin` (the component's URL; **HTTPS only on live**), `product: onboarding`, and a policy scoped to the `legalEntityId` of the entity that has the contractual platform relationship **and owns the bank account**. For a sole proprietorship, use the individual owner's legal-entity ID. Policy roles are `transferInstrumentConfiguration` and/or `transferInstrumentManagement` for the components used. The frontend receives session data/token through a `fetchToken` refresh function; the LEM API key belongs in the server-side request, not in the example component markup.
- Component properties distinguish `test` and `live` environment and require the root legal-entity ID, token-refresh callback and locale. For configuration, `openBankingPartnerConfigId` is marked required for US/CA instant-bank-verification branding, with Adyen-contact customization; optional settings include limited intra-region cross-border account selection and local-format/IBAN choice. Consult the raw parameter rows for exact context, not as a blanket region or payout eligibility grant.
- The integration must listen for component events to manage the user flow. Configuration `complete` means the user finished and the transfer instrument was submitted; management `add`, `edit` and `remove` signal user actions. The guide's callback example contains bank-account details and partially empty verification fields; it is illustrative, not a consent record or approval payload. Handle these bank details as sensitive user data and verify the actual resource/status separately before relying on it.

### Detail locators · 2026-09-15

- Opening and `## Transfer Instrument components` — LEM v3/v4 entity compatibility, API-only versus hosted use, partial functionality and library-version warning.
- `## Requirements` / `## Transfer Instrument Configuration component` / `## Transfer Instrument Management component` — Platforms/API-key/language/browser prerequisites, permission-versus-document path, status/error display and immediate add/delete effects.
- `## 1. Create an authentication session from your server` — server request, `allowOrigin`, policy resource owner, component roles, onboarding product and token handoff.
- `## 2. Install component library in your front end` / `## 3. Configure component properties` — package import, environment, locale, root entity, refresh function, US/CA open-banking config and optional account-format/cross-border settings.
- `## User flow and events` — completion and management events plus example bank-account/verification data; an event is not a verification decision.
- `## Supported languages` — available locale codes; browser support is linked to a separate guide.

### Related · 2026-09-15

- Company: [[adyen]]
- Platforms concept: [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/onboard-users/components/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/onboard-users/components/2026-09-15|2026-09-15 Platforms Onboarding components guide]]
