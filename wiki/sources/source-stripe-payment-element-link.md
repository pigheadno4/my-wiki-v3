---
title: "Stripe Docs — Link in the Payment Element"
type: source
date_ingested: 2026-05-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/link/payment-element-link"
raw_files:
  - "stripe-payments-link-payment-element-link-2026-12-29.md"
  - "stripe-payments-link-payment-element-link-2026-11-07.md"
  - "stripe-payment-element-link-2025.md"
tags: [stripe, link, payment-element, prefill, autofill, accelerated-signup, defaultValues]
---

## December 29, 2026 · Link in the Payment Element

Pass an available customer email through `defaultValues.billingDetails.email` so customers can authenticate with Link in the browser Payment Element. Alternatively, customers can enter their email and authenticate or enroll directly in the Element without integration changes.

- With Link enabled, the prefill tool is on by default. It scans the same checkout page for relevant fields when `defaultValues` hasn’t already supplied Stripe customer data. Link holds detected values temporarily in session memory and stores them for account creation only after customer action and consent.
- Accelerated sign-up is separately configurable and enabled by default. Availability depends on customer country and local privacy rules. Customers can opt out.
- Keep real user data out of sandbox Link accounts. Treat them as publicly accessible because they are associated with the publishable key.

On 2026-11-07, the prefill scan description used `defaultValue` (line 85), while the JavaScript examples used `defaultValues` (lines 28–35 and 46–60). On 2026-12-29, the scan description uses `defaultValues` (line 83), matching the unchanged examples (lines 26–33 and 44–58). This resolves the naming discrepancy without documenting a runtime change or requiring migration for integrations following the examples.

Evidence — [[raw/stripe-payments-link-payment-element-link-2026-12-29|Link in the Payment Element, December 29]] · 2026-12-29 lines 14–34 and 38–58 cover email integration and billing details. Lines 60–89 cover accelerated sign-up, automatic prefill and consent. Lines 91–108 cover sandbox authentication and funding sources.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe documents Link in the browser Payment Element, including email collection, account authentication and enrollment, field prefill and sandbox testing.

## Integration Options

The default Payment Element integration includes a Link prompt in the card form. The merchant controls Link in Payment Methods settings. Customers already logged in to Link can autofill details saved with another business.

| Option | When | How |
| --- | --- | --- |
| **Pass email (recommended)** | The merchant already has the customer's email | Pass it through `defaultValues.billingDetails.email` when creating the Payment Element. Returning Link customers can authenticate in the payment form and use saved details. |
| **Collect in Payment Element** | The customer enters an email in the payment form | This route needs no code changes. A customer who has enrolled can use saved details. An unenrolled customer who selects a supported payment method is prompted to save their details and can choose whether to enroll. |

Name and address are optional in the billing-details example.

```js
elements.create('payment', { defaultValues: { billingDetails: { name, email, address } } })
```

## Accelerated sign-up

By default, Link expands the sign-up fields and can prefill email and phone to make enrollment easier. Configure this under Settings → Payment Methods → Link or in Connected Accounts settings. The behavior depends on customer country, can be limited or disabled by local privacy laws, and allows the customer to opt out.

## Prefill tool

Stripe enables the separate prefill tool by default when Link is enabled. Disable it under Link settings → Features in the Dashboard without changing code. It detects customer fields on the same checkout page as the Link-enabled Payment Element when Stripe customer data has yet to be supplied programmatically. The scan description calls the parameter `defaultValue`, while the browser code examples use `defaultValues`.

During sign-up, Link can prefill email, phone and name. The page-scanning tool holds detected values temporarily in local session memory without persisting them in cookies, local storage or another service. Link stores prefilled data for account creation only after the customer acts and consents. For returning login, Link uses the email to prompt one-time passcode authentication and stores no page data from that flow.

## Sandbox OTP codes

Create sandbox Link accounts with any valid email. Treat them as effectively public because they are tied to the publishable key. Keep real user data out of them.

| Code | Sandbox authentication result |
| --- | --- |
| `000001` | Invalid code |
| `000002` | Expired code |
| `000003` | Maximum attempts exceeded |
| Any other six digits | Successful authentication |

The separate [[source-stripe-checkout-link|Checkout guide]] documents the same sandbox code outcomes. These codes exercise Link account authentication. Payment confirmation and settlement have separate evidence requirements.

## Funding and domain registration

- **2026-05-08 capture** describes credit cards, debit cards and qualified US bank account purchases as the only supported choices and explicitly links to domain registration. It describes additional funding sources as using the same settlement time and guarantees as card and bank account payments.
- **2026-11-07 capture** lists the same three choices without exclusivity and drops the registration sentence. The separate [[raw/stripe-payments-payment-methods-pmd-registration-2026-11-07|November domain-registration overview]] expressly includes Link in Elements and Checkout's embeddable payment form and routes to the Dashboard and API variants. See [[source-stripe-pmd-registration]] for the registration route. The Payment Element guide's wording change leaves that independently documented prerequisite in scope.
- **2026-11-07 capture** describes the same transaction settlement time and processing behavior for additional funding sources as for card and bank account payments. Both captures describe automatic support without integration changes. The dated phrasing establishes the guide's comparison. Market-specific eligibility, contractual guarantees and actual funds availability require separate evidence.

## CDN Assets

- `raw/assets/stripe-link-in-payment-element.png` — Payment Element with Link prompt (430 KB)

## Related Pages

- [[stripe-link]] — Link concept page, including browser Payment Element
- [[source-stripe-checkout-link]] — Link with Checkout, including its sandbox testing
- [[source-stripe-pmd-registration]] — Domain registration for Elements and embeddable Checkout
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-link-payment-element-link-2026-12-29|December 29, 2026 · Link in the Payment Element]]

- [[raw/stripe-payments-link-payment-element-link-2026-11-07]] — 2026-11-07 full webpage capture (117 lines)
- [[raw/stripe-payment-element-link-2025]] — 2026-05-08 full webpage capture (116 lines)
