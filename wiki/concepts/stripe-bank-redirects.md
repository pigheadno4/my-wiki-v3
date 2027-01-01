---
title: "Bank Redirects (Stripe)"
type: concept
category: technology
tags: [stripe, bank-redirects, bancontact, blik, eps, fpx, ideal, p24, twint, pay-by-bank]
---

## Definition

Bank redirects let customers pay online through bank authorization and usually return to the merchant after a browser redirect; BLIK is the no-browser-redirect exception. The May 3, 2026 overview covered seven product rows and eight API rows, including TWINT and API-only Pay by Bank. The November 7, 2026 capture has six product rows (Bancontact, BLIK, EPS, FPX, iDEAL|Wero, P24) and seven API rows (those six plus Pay by Bank), omitting TWINT from both. This is dated table coverage, not proof that TWINT support ended. See [[source-stripe-bank-redirects]]. The separate May payment methods overview groups TWINT, PayNow and UPI under bank redirects. Its November update lists TWINT under wallets and PayNow and UPI under real-time payments. See [[source-stripe-payment-methods-overview]] for these dated taxonomy scopes.

Subscription and recurring support is method- and route-specific. The November 7, 2026 matrix marks BLIK Subscriptions supported, while the BLIK method page requires an authorized recurring mandate and capability activation. Bancontact/EPS/FPX/P24 subscription cells are `send_invoice` only; iDEAL|Wero is Checkout-subscription-mode-only and excludes `charge_automatically` for subscriptions or invoices. A matrix support cell does not prove a particular merchant's capability or a completed off-session payment.

## Methods and API Enums

| Method | Enum | SetupIntents | setup_future_usage | Redirect |
| --- | --- | --- | --- | --- |
| Bancontact | `bancontact` | No in November and December (May listed Yes) | No in December. November listed Yes via SEPA Direct Debit despite the method page marking it unsupported. | Yes |
| BLIK | `blik` | Yes in December and November (May matrix listed No, May setup guide listed Yes) | Supported. The method guide documents `off_session` for recurring payments (May matrix listed No) | No |
| EPS | `eps` | No | No | Yes |
| FPX | `fpx` | No | No | Yes |
| iDEAL\|Wero | `ideal` | Yes | `off_session` only in December and November | Yes |
| P24 | `p24` | No | No | Yes |
| Pay by Bank | `pay_by_bank` | No | No | Yes |
| TWINT | `twint` | May 3 matrix: Yes; no November row | May 3 matrix: Yes; no November row | May 3 matrix: Yes; no November row |

The May Bancontact setup/save guides separately document generated SEPA Direct Debit paths. November's hub future-use checkmark with a generated-SEPA footnote conflicts with the same-date method overview's unsupported future-use cell; it does not establish current account eligibility or completed mandate setup. On December 29, 2026 the matrix removed the Bancontact SEPA note and marked future usage unsupported. In this table only BLIK and iDEAL | Wero support `setup_future_usage`. The footnote allows both values for cards and bank debits. Other methods with this field support only `off_session`. See [[source-stripe-bank-redirects#December 29, 2026 · Bank redirects|bank redirects and API limits]].

BLIK is the only bank redirect that does **not** require a browser redirect.

> [!warning] Contradiction
> The [[source-stripe-bank-redirects#December 29, 2026 · Bank redirects|December bank redirects matrix]] groups BLIK with redirects. The [[source-stripe-blik#December 29, 2026 · BLIK payments|BLIK overview]] calls it a bank debit and documents `setup_future_usage=off_session` for recurring payments. These descriptions leave BLIK’s `on_session` eligibility unresolved.

## Product Support Notes

- **Express Checkout Element**: unsupported for every method listed in both captured product tables; Pay by Bank has no product row and TWINT has no November row.
- **Checkout modes**: November EPS/FPX/P24 retain footnotes excluding setup and subscription modes. The May BLIK row also had those footnotes, but November BLIK does not. Its separate May accept-payment guide covered a one-time payment-mode path while its same-date setup guide documented Checkout setup mode; no single row resolves all guide routes. TWINT has only a May row with those exclusions.
- **Subscriptions**: November BLIK supported, with mandate/capability conditions in its method page; Bancontact/EPS/FPX/P24 `send_invoice` only; iDEAL|Wero Checkout subscription mode only plus `send_invoice`, excluding `charge_automatically`. TWINT's May row was unsupported and is absent in November.
- **Invoicing and portal**: November BLIK Invoicing and Customer Portal supported; May row marked both unsupported. November Bancontact/EPS/P24 Invoicing invite-only, FPX supported, iDEAL|Wero supported without `charge_automatically`; TWINT's May row said unsupported and November omits it.
- **BLIK Payment Element**: November footnotes still exclude collecting details before PI creation and Elements with the Checkout Sessions API. The bank-redirects table says Mobile Payment Element supported, while the same-date BLIK method overview says its in-app category unsupported; keep this apparent terminology/scope conflict visible. BLIK's deferred-intent creation path remains excluded in the November API footnote. The [[source-stripe-bank-redirects#December 29, 2026 · Bank redirects|December 29 matrix]] omits those November BLIK exclusions. That omission does not establish support. The [[source-stripe-blik#December 29, 2026 · BLIK payments|December 29 BLIK guide]] limits in-app payments to one-time purchases and marks off-session payments as private preview.

**Method-page conflicts**: November's hub marks Bancontact/EPS/P24 Invoicing invite-only. The November Bancontact method overview lists `send_invoice` collection without resolving account-specific gating. The EPS method overview lists Invoicing supported with a `send_invoice` footnote whose attachment is unclear and marks recurring and off-session payments unsupported. The same-date P24 method overview marks Billing and Invoicing supported and prints a `send_invoice`-only note after its matrix. The P24 hub row preserves invite-only Invoicing and Checkout setup/subscription-mode exclusions. Per-invoice collection does not establish automatic recurring charging or an invitation waiver. See [[source-stripe-bancontact]], [[source-stripe-eps]] and [[source-stripe-p24]].

The May FPX legacy Elements guide said Billing and recurring/additional payments were unsupported, despite the May hub's `send_invoice` subscription cell. The November FPX overview marks Billing/Invoicing supported with a `send_invoice` footnote while recurring, off-session, SetupIntents and future usage remain unsupported. Its November acceptance capture is only variant navigation. Keep the route-specific conflict; the broad Billing cell does not authorize automatic recurring charges. See [[source-stripe-fpx]] and [[source-stripe-fpx-accept-payment]].

## Sources

- [[source-stripe-payments-sofort-replace]] — November 7, 2026 SOFORT discontinuation and replacement guide covering integration removal, existing SEPA mandates and alternatives including Klarna pay in full.

- [[source-stripe-payments-giropay]] — Deprecated giropay overview covering the June 2024 cutoff, historical bank redirect flow, eligibility, chargebacks and refund deadline.

- [[source-stripe-bank-redirects]] — May 3 and November 7, 2026 product/API matrices: method-specific footnotes, BLIK and Bancontact changes, and TWINT's November row omission
- [[source-stripe-bancontact]] — Bancontact overviews (2026-05-03 and 2026-11-07): updated refund and eligibility boundaries and dated setup conflict
- [[source-stripe-blik]] — May 3 and November 7, 2026 BLIK overviews: reusable mandate path, operational limits, and route-specific support qualifications
- [[source-stripe-fpx]] — May 3 and November 7, 2026 FPX overviews: MY/MYR, dated refund change, B2C/B2B bounds, send_invoice-only Billing scope

## December 2026 documentation

- [[source-stripe-bank-redirects#December 29, 2026 · Bank redirects|Bank redirects]] — Stripe bank redirects guide, December 29, 2026 — product and API choices, Bancontact future usage and removed BLIK integration exclusions
