---
title: "Stripe Terminal: Regional Considerations (All Countries)"
type: source
date_ingested: 2026-04-24
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-basil-2025-03-31-deprecate-interac-present-manual-capture-method-2026-11-07.md"
  - "stripe-terminal-regional-2025.md"
tags: [stripe, terminal, in-person, regional, interac, eftpos, cartes-bancaires, girocard, sca, japan, germany, canada, australia, france]
---

## Stripe Terminal: Regional Considerations (All Countries)

Country-specific requirements for Terminal integration across 29 countries.

## Key Takeaways

### Universal rule

Stripe account AND Location must be in the same country; local currency only.

### Country-specific reader availability notes

- **DE (Germany)**: WisePOS E + S700 only — **no S710**
- **JP (Japan)**: S700 only — no WisePOS E, no S710, no Tap to Pay Android (iPhone only)
- **MY**: Tap to Pay on iPhone = public preview (not GA)
- **GI**: Tap to Pay on Android only (no smart or mobile readers)

### Canada (CA) — Interac

- Include `interac_present` in `payment_method_types`

- [[raw/stripe-changelog-endive-2026-09-30-card-present-and-interac-present-enum-values-for-allowed-payment-method-types-2026-11-07]] — 2026-09-30.endive reference. Dated card_present and interac_present allowlist enum support.

- **Interac = automatic capture only** — no manual hold/capture
- Use `manual_preferred` to support both Interac (auto) and other cards (manual)
- `manual` capture → Interac always declined
- **In-person refund mandatory** for Interac — cannot refund via API or Dashboard; reader must re-read original card
- Interac Flash: 250 CAD max contactless; PIN required after 100 CAD or 4th consecutive contactless
- French language compliance required (Quebec); reader auto-translates based on card preference after card read
- As of API `2025-03-31.basil`: `capture_method` must be `automatic`, `automatic_async`, or `manual_preferred`

#### March 2025 Basil Interac capture method migration

The breaking change in `2025-03-31.basil` removes top-level `capture_method=manual` for a PaymentIntent using `interac_present`, aligning the parameter with Interac’s single-message flow. Stripe directs callers to `automatic_async` or `automatic` and says either captures funds when the customer authorizes the payment. (Changelog raw lines 5–21 and 51–58.)

For mixed `card_present` and `interac_present` payments, the note specifies `payment_method_options.card_present.capture_method=manual` to keep manual capture only for `card_present`. The CAD example retains both `allowed_payment_method_types[]` entries and replaces the top-level `capture_method=manual` with the card-present-specific override. The After example omits a top-level capture method, while the prose separately names both supported automatic values for Interac. (Changelog raw lines 19–47.)

The regional guide above separately describes `manual_preferred`. The March note gives no separate rule for that value and does not specify a rejection code or an existing-Intent transition. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]]. (Changelog raw lines 7–47.)

### Australia (AU) — eftpos

- eftpos = least-cost routing (auto-routes to eftpos, Visa, or MC)
- **Capture**: automatic, `manual_preferred`, or `automatic_delayed` only — no manual hold
- **Minimum SDK versions**: iOS 2.20.0, Android 2.20.0, React Native 0.0.1-beta.12
- Cash out transactions not supported on Terminal

### France (FR) — Cartes Bancaires

- Include `cartes_bancaires` in `payment_method_types` for co-branded CB cards

### Germany (DE) — girocard

- girocard: WisePad 3 + S700 only; reader prompts for account selection on co-branded cards

### EEA countries (GB, IE, FR, DE, etc.) — SCA

- Chip + PIN satisfies SCA (chip = possession, PIN = knowledge)
- Contactless may trigger SCA: reader prompts card insertion + PIN
- **Two-charge pattern**: first charge = soft decline (`offline_pin_required` or `online_or_offline_pin_required`) + contactless read; second = authorized/declined with contact EMV
- Tap to Pay: same two-charge pattern; if PIN not supported contactless → hard decline before PIN screen

### SCA thresholds (EEA)

- Low-value exemption: under 50 EUR (or local equivalent) — may be exempt
- Exemption limit: 5 consecutive uses OR cumulative sum > 150 EUR → authentication required

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-deprecate-interac-present-manual-capture-method-2026-11-07|March 2025 Basil Interac capture method migration changelog]]
- [[stripe-terminal-regional-2025]] — verbatim regional considerations guide (2615 lines; 29 countries)

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-terminal-payments-regional-2026-11-07|terminal/payments/regional · 2026-11-07]] — Regional considerations for Stripe Terminal integration by country
  - United States (US) `?integration-country=US` (uncollected)
  - Canada (CA) `?integration-country=CA` (uncollected)
  - Mexico (MX) `?integration-country=MX` (uncollected)
  - Singapore (SG) `?integration-country=SG` (uncollected)
  - United Kingdom (GB) `?integration-country=GB` (uncollected)
  - Ireland (IE) `?integration-country=IE` (uncollected)
  - Australia (AU) `?integration-country=AU` (uncollected)
  - New Zealand (NZ) `?integration-country=NZ` (uncollected)
  - France (FR) `?integration-country=FR` (uncollected)
  - Germany (DE) `?integration-country=DE` (uncollected)
  - Netherlands (NL) `?integration-country=NL` (uncollected)
  - Austria (AT) `?integration-country=AT` (uncollected)
  - Belgium (BE) `?integration-country=BE` (uncollected)
  - Denmark (DK) `?integration-country=DK` (uncollected)
  - Spain (ES) `?integration-country=ES` (uncollected)
  - Sweden (SE) `?integration-country=SE` (uncollected)
  - Hong Kong (HK) `?integration-country=HK` (uncollected)
  - Malaysia (MY) `?integration-country=MY` (uncollected)
  - Czech Republic (CZ) `?integration-country=CZ` (uncollected)
  - Portugal (PT) `?integration-country=PT` (uncollected)
  - Finland (FI) `?integration-country=FI` (uncollected)
  - Luxembourg (LU) `?integration-country=LU` (uncollected)
  - Italy (IT) `?integration-country=IT` (uncollected)
  - Switzerland (CH) `?integration-country=CH` (uncollected)
  - Norway (NO) `?integration-country=NO` (uncollected)
  - Poland (PL) `?integration-country=PL` (uncollected)
  - Japan (JP) `?integration-country=JP` (uncollected)
  - Bulgaria (BG) `?integration-country=BG` (uncollected)
  - Cyprus (CY) `?integration-country=CY` (uncollected)
  - Estonia (EE) `?integration-country=EE` (uncollected)
  - Gibraltar (GI) `?integration-country=GI` (uncollected)
  - Croatia (HR) `?integration-country=HR` (uncollected)
  - Hungary (HU) `?integration-country=HU` (uncollected)
  - Liechtenstein (LI) `?integration-country=LI` (uncollected)
  - Lithuania (LT) `?integration-country=LT` (uncollected)
  - Latvia (LV) `?integration-country=LV` (uncollected)
  - Malta (MT) `?integration-country=MT` (uncollected)
  - Romania (RO) `?integration-country=RO` (uncollected)
  - Slovenia (SI) `?integration-country=SI` (uncollected)
  - Slovakia (SK) `?integration-country=SK` (uncollected)
