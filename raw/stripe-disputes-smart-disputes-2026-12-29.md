<!-- Source URL: https://docs.stripe.com/disputes/smart-disputes -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Smart Disputes

Prepare evidence for eligible card disputes and send it automatically when auto-respond is on.

Smart Disputes uses AI to assemble evidence into a response that’s tailored to the dispute reason. It uses your transaction data, cardholder data, and other data available to Stripe.  We determine Smart Disputes eligibility using multiple factors, including the dispute reason code, payment method, evidence availability, evidence relevance, and cost. 

If you already use Stripe, you don’t need to change your integration to [use Smart Disputes](https://docs.stripe.com/disputes/set-up-smart-disputes.md).

## How it works 

When you receive an eligible dispute, Stripe notifies you by email and in the Dashboard. Before the response deadline, you can:

- Review the Smart Disputes response, add evidence, and send the response yourself.
- Send your own evidence instead.
- Accept the dispute.

If you turn on [auto-respond](https://docs.stripe.com/disputes/smart-disputes/auto-respond.md) in your [Dashboard settings](https://dashboard.stripe.com/settings/disputes) and a response is available, Stripe sends it at the deadline unless you already responded or accepted the dispute. If you turn off auto-respond or a response isn’t available, you can send evidence by the deadline to challenge the dispute.
![The dispute lifecycle](https://b.stripecdn.com/docs-statics-srv/assets/dispute-flow.a082c69dafa1503c33d5f7bc7c92cdf4.png)

## Evidence, outcomes, and fees

Each evidence packet contains data available to Stripe at the time we generate the packet, and you’re responsible for making sure that data is accurate and complete.

We don’t guarantee that disputes countered with Smart Disputes will be resolved in your favor, because the final decision lies with the issuer. However, we only bill you a Smart Disputes fee if you win. You incur no Smart Dispute fee on lost disputes.

[See pricing details here](https://stripe.com/pricing).

Smart Disputes can assist you, but it’s not a replacement for professional advice on handling disputes. Look into each dispute individually to determine how to respond to it.

## Test a response 

Use one of the following test values to create a dispute that’s eligible for Smart Disputes.

| Testing method | Test value |
| --- | --- |
| Card number | 4000000001000043 |
| PaymentMethod | `pm_card_createAutoRepresentmentEligibleDispute` |
| Token | `tok_createAutoRepresentmentEligibleDispute` |
