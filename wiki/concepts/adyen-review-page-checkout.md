---
title: "Adyen Review-page Checkout"
type: concept
category: technology
tags: [adyen, checkout, web-sdk, sessions, payment-actions]
---

## Definition and version boundary

In `@adyen/adyen-web@6.45.0`, the opt-in `onReview` callback separates valid payment-data collection from final submission. A merchant can present an order-review screen before paying. This is SDK orchestration, not a guarantee of payment-method availability or authorization. Earlier version knowledge remains in [[source-github-adyen-web]] and [[changelog-github-adyen-web]].

## Lifecycle

> [!warning] Version warning
> Adyen marks `@adyen/adyen-web@6.45.1` **do not use** because of a payment-action handling bug and directs users to 6.45.2. This warning applies beyond review-page checkout; do not interpret the established 6.45.0 lifecycle as proof that 6.45.1 action mounting works. See [[source-github-adyen-web]] and [[changelog-github-adyen-web]].

The retained 6.45.2 release reports a payment-action mounting fix by reverting the BaseElement/UIElement refactor. Its complete supplemental UIElement implementation is byte-identical to the retained 6.45.0 implementation, restoring status-prop forwarding while preserving the review lifecycle below. Core implementation is also unchanged versus the 6.45.0 snapshot. This is code/release-note evidence, not a reproduced browser or payment result; merchant action ownership and recovery responsibilities remain.

1. A supported Component validates on submit. With `onReview`, it supplies payment data, the Component, and optional order status, then returns without executing its normal payment call.
2. The merchant retains the data and displays a review screen. Card end digits in the retained story are captured separately through `onFieldValid`, not automatically included in review details.
3. For Sessions, `checkout.processPayment(data)` submits through the Session without needing the original payment Component. It returns `void`; completion is callback-driven. Advanced integrations continue their own backend payment flow instead.
4. `onAction` receives a created action Component for merchant mounting. The merchant owns its container and cleanup. Remaining partial-payment balances invoke `onOrderUpdated`; terminal results invoke completion/failure callbacks.

`processPayment` does not repeat Component validity checks or `beforeSubmit` transformations, and has no local in-flight submission guard. Preserve those responsibilities deliberately, handle stale data, disable duplicate confirmation, and implement error/partial-payment recovery. This is not evidence that server-side idempotency is absent.

## 6.46.0 compatibility boundary

The retained 6.46.0 UIElement preserves the opt-in review submit branch and Sessions/advanced flow distinction. Card and the shared UIElement status methods now take only `status`, no longer forwarding a second props argument. Drop-in explicitly overrides both status methods to keep props forwarding and passes the created action Component through its action status. This differs from treating the earlier 6.45.1 regression as automatically recurring; no runtime action-mounting test was performed. Recheck custom status calls and TypeScript integrations against the version-qualified evidence in [[source-github-adyen-web]].

The new shared payment disclaimer in [[adyen-web-disclaimers]] can accompany supported SDK button paths, including the review presentation. It does not alter who owns final confirmation, action cleanup, duplicate prevention, or backend payment calls.

## 6.48.0 partial-order continuation data

The public `onOrderUpdated` payload adds optional `sessionData` beside `order`. In retained Core.processPayment, an order with positive remaining amount emits current `this.session.data` when truthy, then returns; this branch still does not call Core.update. Ordinary UIElement.handleOrder instead waits for Core.update/reinitialization and emits the resolved Core Session blob. Do not present the two paths as an identical refresh sequence. Session already updates/stores response blobs; this change exposes continuation data to the callback rather than introducing persistence for the first time. [[source-github-adyen-web]] [[changelog-github-adyen-web]]

Merchants can retain callback-provided data for restoration, guarded for its absence. The payload does not prove completion of the remaining order, a captured payment or fulfillment eligibility; existing confirmation/action cleanup, stale-submission and backend-verification responsibilities remain. The historical ADR/Core.update discrepancy below remains relevant and is not silently corrected by this addition.

## Payment-method boundaries

- Card, Bacs Direct Debit, stored PayByBankUS, stored PayTo, and Twint wire the internal review button presentation. The primary label becomes Continue; this is not a universal public `showReview` option.
- Google Pay and Klarna widget execution bypass the normal review submit path. Klarna without its widget uses the inherited path.
- Gift cards can execute partial-balance payment before final review; a sufficient-balance confirmation can enter review. Initial Redeem is not a review button.
- Retained documentation additionally excludes Apple Pay, Amazon Pay, PayPal, and ANCV. Their complete implementations were not retained in this supplement, so those exclusions are documented rather than independently code-verified here.
- PayByBankPix needs branch-level qualification: the hosted stored-payment path bypasses review, while the merchant-page redirect branch still uses inherited submit.

## Documentation discrepancies

> [!warning] Contradiction
> At the exact 6.45.0 SHA, ADR-0004 says `askDonation` needs a type cast, but both retained response types include it. ADR-0003 describes `core.update` with the remaining-order callback, but `processPayment` only calls `onOrderUpdated`. The broad PayByBankPix exclusion also differs from its branch-specific implementation. For these details use the retained code, not the ADR shorthand; immutable documents remain unchanged.

## Integration and evidence limits

The Card and Drop-in stories demonstrate a two-screen Sessions flow and action modal. They are not production templates: the review screen prints the complete payment payload, lacks complete error/order recovery and cleanup, and does not close its modal on every failure. Do not copy its payload display into production.

Configuring `onAction` also changes ordinary mounted UIElement response handling even without `onReview`; it is not merely an observer. Donation presentation after `processPayment` is merchant-owned, using returned donation eligibility rather than assuming automatic setup.

No browser, payment, upstream test, or delegated wallet runtime verification was performed. Current merchant eligibility remains outside repository evidence.

## December 27, 2026 guide revisions

> [!info] Documentation changes
> The September 15 web guide required Advanced flow. December 27 covers Sessions and Advanced for Web Drop-in and Components. Check the Web version and payment method first. For a supported review path, `onReview` supplies valid data before payment. On Pay in Sessions use the same browser and original session ID with `checkout.processPayment()`. In Advanced the merchant server submits `/payments`. Stored data for that flow expires after one hour and expired data requires a fresh checkout. Methods that bypass review can take payment earlier, including an insufficient-balance gift card paying part of an order. The dated SDK observations above remain version-specific. [[source-adyen-docs-online-payments-two-step-checkout]]

## Sources and related

- [[source-adyen-docs-online-payments-two-step-checkout]] — 2026-12-27 · Adyen’s December 27, 2026 guide covers payment review pages for Web Drop-in and Components in the Sessions and Advanced flows.

- [[source-github-adyen-web]] - exact-SHA implementation links and grounding excerpts
- [[changelog-github-adyen-web]] - 6.44.0 to 6.45.0 changes and preserved history
- [[adyen]] - company and independent SDK boundaries
