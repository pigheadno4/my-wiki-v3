---
title: "Adyen Web Payment Disclaimers"
type: concept
category: technology
tags: [adyen, web-sdk, checkout, accessibility]
---

## Definition and version boundary

In `@adyen/adyen-web@6.46.0`, `disclaimerMessage` is a payment Component configuration for text above the shared SDK Pay button. The Card-specific configuration from earlier releases moves to the shared UIElement surface. This is informational presentation, not an acceptance checkbox, consent record, or legal-validity guarantee.

## Configuration and rendering

- Supply `message` and optionally `linkText`/`link`, each accepting a string or array. `%{placeholder}` slots consume entries in appearance order; placeholder names do not select keys.
- A link label without a URL becomes plain text; a slot without a string label disappears. Supplied link URLs must pass the renderer's HTTP URL validation or its label content is omitted.
- When the SDK button renders, PayButton merges its disclaimer ID into the existing description association. This is implementation evidence, not screen-reader verification.
- `showPayButton: false` hides the button but preserves the disclaimer when its parent renders PayButton. Card still gates that parent rendering on its card UI state. A merchant-supplied button does not automatically inherit the SDK description association.
- The retained configuration explicitly excludes express/wallet Components with branded buttons: PayPal, Apple Pay, Google Pay, Amazon Pay, and Cash App Pay. Do not promise universal payment-method support.

Configure the payment Component, or its `paymentMethodsConfiguration` entry in Drop-in, rather than assuming this is a global AdyenCheckout option. See [[source-github-adyen-web]] for an illustrative Card snippet and exact implementation links.

## Web 6.51.0: which message wins?

The shared renderer predates this release. What changes is the ability to use the selected payment method's `configuration` from `/paymentMethods` and to pass the result to Click to Pay. [[source-github-adyen-web]]

| Input | Result |
| --- | --- |
| Merchant supplies a nonblank `disclaimerMessage.message` | The merchant object wins as a whole. Its missing links are not filled from the response. |
| Merchant message is missing, empty or only whitespace | The SDK can use a nonblank backend `configuration.disclaimerMessage`. An empty override is not a way to hide it. |
| Backend includes link metadata | The mapper accepts strings for `disclaimerLinkText` and `disclaimerLink`. This differs from the arrays permitted on the merchant object. |

The 6.51.0 renderer checks interpolated URLs using the HTTPS-only default. A supplied HTTP or malformed URL can leave the whole label empty. A missing URL with a valid label instead produces plain text. No fallback to the backend occurs after an invalid merchant link is selected.

The ordinary SDK Pay button can be hidden while its disclaimer remains. Standalone Click to Pay and Click to Pay inside Card both pass the message to the card-selection button, but that button does not forward the parent's `showPayButton` flag. Test the two paths separately. The branded wallet exclusions above still apply.

The [[adyen-becs-direct-debit]] mandate uses its own translated text and fixed agreement URL. It is not the configurable Pay button message.

## Review and evidence limits

`onReview` remains a separate payment lifecycle in [[adyen-review-page-checkout]]. A displayed disclaimer does not submit or authorize a payment. The retained story documents configuration intent; no upstream build, browser, wallet, payment, or accessibility test was executed.

## Sources and related

- [[source-github-adyen-web]] - 6.46.0 shared disclaimer implementation, configuration, and boundaries
- [[source-github-adyen-web]] - 6.51.0 backend fallback, HTTPS link checks and Click to Pay propagation
- [[changelog-github-adyen-web]] - version-qualified migration and preserved older Card history
- [[adyen]] - independent SDK and merchant eligibility boundaries
