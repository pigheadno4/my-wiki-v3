---
title: "Stripe Terminal: Test Stripe Terminal"
type: source
date_ingested: 2026-04-24
date_updated: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/references/testing"
raw_files:
  - "stripe-terminal-references-testing-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-make-cvc-optional-2026-11-07.md"
  - "stripe-terminal-testing-2025.md"
tags: [stripe, terminal, in-person, testing, simulated-reader, test-cards, physical-test-card, pin]
---

## November 2026 · terminal/references/testing

The November 7, 2026 guide covered simulated card payments, server-driven presentment, sandbox reader updates and physical test cards. It recommended testing with the simulator before ordering hardware, then testing the complete hardware integration with a physical test card. Mobile wallets such as Apple Pay and Google Pay were unavailable in a sandbox (L9–L14).

- The simulated reader had no UI. Successful SDK or API calls indicated that it was working. SDKs simulated card presentment automatically as needed. Server-driven integrations used `present_payment_method` to simulate a tap or insertion (L24–L28, L87–L94).
- Configure the simulated card before collection. Collection settings persisted for 30 minutes, with explicit confirmation settings taking precedence. The standard card table lists the supported test numbers and methods. The PIN scenarios distinguish direct PIN entry from an SCA retry after an initial contactless failure. The offline retry required insertion and PIN entry, while the online retry prompted for an online PIN (L37–L71).
- The error cards returned `setup_intent_authentication_failure` when saving directly without charging or testing SetupIntents. For payments, `refund_fail` simulated a successful charge followed by an asynchronous failure when refunding the captured charge. The refund initially appeared successful. Subsequent retrieval showed `failed` with `expired_or_canceled_card`, and Stripe sent a `refund.failed` webhook (L73–L85).
- Without presentment parameters, a PaymentIntent with `card_present` alone or alongside `interac_present` defaulted to Visa `4242424242424242`. Interac alone defaulted to `4506445006931933`. Supplying a card number or other type-specific details required a matching `type`. Standard test cards also supported amount-based failure tests (L113–L128, L132).
- Server-driven SetupIntent tests still required customer consent and `allow_redisplay` for `process_setup_intent` (L130).
- The earlier seven-option simulated Bluetooth update list describes the historical configuration. The November guide used `testReaderUpdate` during connection for simulated and physical mobile readers in a sandbox only. It explicitly prohibited setting it for live reader connections. Native iOS listed Bluetooth and USB configurations, Android listed Bluetooth and USB, and React Native listed Bluetooth, Bluetooth proximity and USB parameters (L136–L148, L194–L196, L242–L244).
- The November mobile reader tables covered optional updates with a `requiredAt` date, required updates during connection and random selection that could include no update. `requiredOffline` blocked offline connection because the reader version was disallowed. Online, the reader updated and connected. Both low-battery scenarios prevented installation from starting. `lowBattery` blocked connection, while `lowBatterySucceedConnect` allowed connection because the software was recent enough (L152–L159, L198–L205, L246–L253).
- Native iOS documented simulated Tap to Pay readers in a sandbox and accepted only `.required(components)`. Other scenarios returned an error. React Native’s `ConnectTapToPayParams` accepted `required` or `random` on iOS, with omission meaning no update. Setting `testReaderUpdate` there on Android returned an error (L148, L185, L281).
- The standard physical test card supported chip and contactless entry only with Stripe pre-certified readers against the sandbox API. Live mode returned an error. The default PIN was `1234` unless specified otherwise. The amount table gives approval and decline codes. For zero-decimal currencies, use the rightmost two digits of the whole amount (L285–L306).
- For endings `02` and `03`, the guide specified a cardholder-facing screen and insertion or a tap where supported. If the card required a PIN, `02` first declined with `offline_pin_required`. A reader supporting chip entry prompted for `1234` to complete the test payment. `03` first declined with `online_or_offline_pin_required` and prompted for any four-digit PIN to complete the test payment (L295–L296).
- Canada-only Interac and Australia-only eftpos tests used their respective simulated cards or separate physical cards available through the Dashboard. The Stripe-branded physical card could not substitute for either regional card. Both used `card_present` test amounts and PIN `1234` unless otherwise specified (L308–L320).
- The Interac test card supported `interac_present` payments and refunds without contactless payments. To simulate a declined refund, create a partial refund ending in `01`, `05`, `55`, `65` or `75` (L312–L314).

> [!warning] Contradiction
> The earlier source and Terminal concept describe physical amount ending `03` as an online PIN flow. The November guide specified `online_or_offline_pin_required` when the card required a PIN, followed by a prompt accepting any four-digit PIN (L296).

## Stripe Terminal: Test Stripe Terminal

Complete testing reference for Stripe Terminal: simulated reader, test card numbers, physical test card amount codes, simulated update scenarios.

## Key Takeaways

### Testing stages

1. Simulated reader (no hardware required)
2. Physical test card (requires reader)

**Mobile wallets (Apple Pay, Google Pay) cannot be tested in test mode.**

### Simulated reader

- Built into all SDKs + server-driven integration
- No UI — works when SDK/API calls succeed
- SDK integrations: auto-simulate card presentment
- Server-driven: must call `stripe.testHelpers.terminal.readers.presentPaymentMethod('tmr_xxx')` explicitly
- SimulatorConfiguration: test card config persists **30 minutes** across collect + confirm steps

- [[raw/stripe-api-terminal-readers-present-payment-method-2026-11-07]] — Simulate presenting a payment method to a test-mode Reader.

- [[raw/stripe-changelog-basil-2025-08-27-card-present-payment-method-2026-11-07]] — 2025-08-27.basil reference. Historical card_present PaymentMethod input for the simulated reader.

#### August 2025 Basil simulated reader CVC optionality

The August 27, 2025 Basil changelog makes `card.cvc` optional on the `present_payment_method` test helper for a simulated Terminal Reader. The direct upgrade header is `Stripe-Version: 2025-08-27.basil`. The note gives no validation behavior when CVC is supplied, action result or rule for a physical reader. (Changelog raw lines 9–21 and 61–68.)

Ruby, Python, Java and Node.js list changes to their corresponding request bindings. The PHP, Go and .NET change blocks list no binding change. The package upgrade blocks give separate guidance. (Changelog raw lines 23–57 and 72–147.)

### Standard simulated test cards (20 cards)

Full table in [[stripe-terminal-testing-2025]] raw file. Key cards:

| Card number | Method | Brand |
| --- | --- | --- |
| 4242424242424242 | `visa` | Visa |
| 5555555555554444 | `mastercard` | Mastercard |
| 378282246310005 | `amex` | American Express |
| 6011111111111117 | `discover` | Discover |
| 4506445006931933 | `interac` | Interac |
| 6280000360000978 | `eftpos_au_debit` | eftpos Australia |
| 4000002500001001 | `cartes_bancaires_visa_debit` | Cartes Bancaires / Visa |
| 4711009900000316877 | `girocard_debit` | Girocard |

### PIN test cards (success cases)

| Card number | Method | Simulates |
| --- | --- | --- |
| 4001007020000002 | `offline_pin_cvm` | Offline PIN entry |
| 4000008260000075 | `offline_pin_sca_retry` | SCA retry → insert + offline PIN |
| 4001000360000005 | `online_pin_cvm` | Online PIN entry |
| 4000002760000008 | `online_pin_sca_retry` | SCA retry → online PIN |

### Error test cards

| Card number | Method | Result |
| --- | --- | --- |
| 4000000000000002 | `charge_declined` | Declined: `card_declined` |
| 4000000000009995 | `charge_declined_insufficient_funds` | Declined: `insufficient_funds` |
| 4000000000009987 | `charge_declined_lost_card` | Declined: `lost_card` |
| 4000000000009979 | `charge_declined_stolen_card` | Declined: `stolen_card` |
| 4000000000000069 | `charge_declined_expired_card` | Declined: `expired_card` |
| 4000000000000119 | `charge_declined_processing_error` | Declined: `processing_error` |
| 4000000000005126 | `refund_fail` | Charge succeeds; refund fails async (`expired_or_canceled_card`) |

### Physical test card (sandbox only)

- Works only with Stripe pre-certified readers in sandbox mode
- Chip + contactless; PIN: **`1234`** (unless otherwise stated)
- **Test by amount decimal**:

| Last two digits | Result |
| --- | --- |
| **00** | Approved |
| **01** | Declined: `call_issuer` |
| **02** | Offline PIN flow (requires screen reader) |
| **03** | Online PIN flow (any 4-digit PIN) |
| **05** | Declined: `generic_decline` |
| **55** | Declined: `incorrect_pin` |
| **65** | Declined: `withdrawal_count_limit_exceeded` |
| **75** | Declined: `pin_try_exceeded` |

For zero-decimal currencies (e.g. JPY), use those digits as the rightmost two digits of the full amount (e.g. 105 JPY → `generic_decline`).

- [[source-stripe-get-started-use-cases-in-person-payments#Direct-retail server-driven setup]] — Direct-retail server-driven Terminal setup, sample exclusions and sandbox scope.

### Regional physical test cards

- **Interac** (CA only): separate card from Dashboard; supports `interac_present` payments + refunds; no contactless
- **eftpos** (AU only): separate card from Dashboard; same test amounts as `card_present`

### Simulated reader update scenarios (7 options)

Configure before `connectReader`. Options: `None/NONE`, `Required/REQUIRED`, `RequiredForOffline/REQUIRED_FOR_OFFLINE`, `Available/UPDATE_AVAILABLE`, `LowBattery/LOW_BATTERY`, `LowBatterySucceedConnect/LOW_BATTERY_SUCCEED_CONNECT`, `Random/RANDOM`.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-references-testing-2026-11-07|terminal/references/testing · 2026-11-07]]

- [[raw/stripe-changelog-basil-2025-08-27-make-cvc-optional-2026-11-07|August 27, 2025 Basil simulated reader CVC optionality changelog]]
- [[stripe-terminal-testing-2025]] — verbatim Terminal testing reference (simulated test cards, physical test card amounts, update scenarios)
