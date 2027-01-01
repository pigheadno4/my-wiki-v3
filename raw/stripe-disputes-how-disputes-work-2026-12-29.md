<!-- Source URL: https://docs.stripe.com/disputes/how-disputes-work -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How disputes work

Learn how card disputes progress from the first notification to the final decision.

A dispute starts when a customer questions a payment with their card issuer, such as their bank. They might not recognize the payment or say they didn’t receive what they paid for. Card networks use [reason codes](https://docs.stripe.com/disputes/reason-codes-defense-requirements.md) to identify the claim. Stripe groups similar reasons into [dispute categories](https://docs.stripe.com/disputes/categories.md) to help you identify what evidence to provide.

When the card issuer opens a dispute, the *card network* (A network that processes the transactions of a particular card brand. It might be an intermediary in front of an issuing bank as with Visa or Mastercard, or a standalone entity as with American Express) reverses the disputed amount. This reversal is called a *chargeback* (The action taken by a cardholder's bank to debit a business's account in response to a dispute from the cardholder. The debited funds are held until the dispute is resolved) and is different from a refund you issue yourself.
![Dispute lifecycle: pre-dispute warnings and inquiries, chargeback, evidence submission, and the card issuer's final decision](https://b.stripecdn.com/docs-statics-srv/assets/lifecycle.b60ea78efb3b484b36c415a2b71887e3.png)

### Card disputes at a glance

1. **Before a dispute**. You might receive an early fraud warning or an inquiry. A dispute can open without either.
2. **The dispute opens**. Stripe notifies you and provides available details about the customer’s claim. Stripe debits the disputed amount and any applicable fee from your balance.
3. **You decide how to respond**. Accept the dispute or send evidence by the deadline. Stripe can help guide you through sending evidence.
4. **The card issuer reviews your response and decides**. Stripe forwards your response, but the card issuer decides whether to return the disputed amount.
5. **You might be able to appeal**. If your business has appeals enabled and the dispute is eligible, you can challenge the initial decision.

If you receive a dispute, open it on the [Disputes](https://dashboard.stripe.com/test/disputes) page in the Dashboard and check the response deadline. Then [learn how to respond](https://docs.stripe.com/disputes/responding.md).

## Before a dispute 

Review any warning or inquiry you receive. Explaining an unfamiliar payment or resolving the issue with your customer might prevent a dispute. Stripe’s [dispute prevention tools](https://docs.stripe.com/disputes/prevention.md) can also help customers recognize payments or resolve some cases automatically.

### Early fraud warnings 

An early fraud warning means a *card issuer* (The entity that issued a payment card to a cardholder. This could be a bank, such as with the Visa or Mastercard network, or it could be the card network itself, such as with American Express) suspects a payment might be fraudulent. Card issuers on the Visa, Mastercard, and JCB networks send these reports, including Visa TC40 and Mastercard System to Avoid Fraud Effectively (SAFE) reports. Card networks require card issuers to report fraud, but a warning doesn’t mean the card issuer has opened a dispute.

You don’t have to respond. You can [refund the payment proactively](https://docs.stripe.com/risk/fraud/best-practices.md#consider-proactively-refunding-suspicious-payments) or wait to see whether the customer disputes it. Even if the payment qualifies for [liability shift](https://docs.stripe.com/payments/3d-secure/authentication-flow.md#disputed-payments), you might still receive a dispute. Stripe can provide evidence such as *3D Secure* (3D Secure (3DS) provides an additional layer of authentication for credit card transactions that protects businesses from liability for fraudulent card payments) data.

A significant number of Visa and Mastercard early fraud warnings become fraud disputes if you don’t refund the payment. Before refunding a payment flagged by an early fraud warning, consider how likely it is to become a dispute. That likelihood varies by card network and payment amount. If you refund every flagged payment, you’ll refund some that wouldn’t have been disputed.

Weigh the cost of the refund against the dispute fee you might avoid. Stripe’s analysis suggests that a proactive refund offers the most value when the payment amount is at or below the [dispute fee](https://docs.stripe.com/disputes/how-disputes-work.md#dispute-fees). If a dispute might affect your account or business, a refund might still make sense even when the payment amount exceeds the fee. See [best practices for preventing fraud](https://docs.stripe.com/risk/fraud/best-practices.md#consider-proactively-refunding-suspicious-payments).

A refund doesn’t remove an existing warning. It can prevent a fraud report only if it’s processed as a reversal, which usually happens within two hours of capture. A warning can also arrive after a dispute because networks process warnings and disputes separately.

If you use the API, listen for `radar.early_fraud_warning.created` [event](https://docs.stripe.com/api/events/types.md) and [verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also retrieve warnings using the [Early Fraud Warnings API](https://docs.stripe.com/api/radar/early_fraud_warnings.md).

### Inquiries 

An *inquiry* (A pre-dispute request from a card issuer, asking for information about a charge. Based on the response from the business, an inquiry might or might not escalate to a full chargeback. Inquiries are sometimes called "retrievals" or "requests for information.") is a request for more information from the card issuer, often because the customer doesn’t recognize the payment. Some networks call this a retrieval or request for information. American Express and Discover use inquiries most often. Visa and Mastercard generally don’t use them, but disputes on domestic payments in Mexico start as inquiries regardless of card brand.

Evidence that explains the payment or a full refund might resolve the inquiry without a dispute triggering the dispute received fee. A partial refund doesn’t prevent escalation. If the inquiry becomes a dispute, respond to it separately if you can. An unanswered Discover inquiry, for example, can escalate to a dispute you can’t respond to.

> #### Unwinnable chargebacks
> 
> Failing to respond to an inquiry can signal to the card issuer your implicit acceptance of the claim, resulting in an escalation to a likely unwinnable chargeback. Unless you intend to accept financial liability, always respond to inquiries immediately, making every effort to amicably resolve issues with your customer during this stage.

#### Dashboard

The [Transactions](https://dashboard.stripe.com/test/payments) page in the Dashboard shows inquiries. The API events summary shows warnings or dispute warnings.

#### API

In the API, the [Dispute object](https://docs.stripe.com/api/disputes/object.md#dispute_object-status) `status` starts with `warning_` for inquiries:

- `warning_needs_response`: The inquiry is awaiting your response to provide evidence for this dispute.
- `warning_under_review`: The card issuer is reviewing your evidence.
- `warning_closed`: The inquiry closed without escalating.

A dispute awaiting your response has the status `needs_response`, without the `warning_` prefix.

To [notify your team about dispute inquiries](https://dashboard.stripe.com/workflows/create?workflow=eyJkZWVwX2xpbmtfdmVyc2lvbiI6MSwibmFtZSI6Ik5vdGlmeSB5b3VyIHRlYW0gYWJvdXQgZGlzcHV0ZSBpbnF1aXJpZXMiLCJkZWZpbml0aW9uIjoiQ3N3REVsa0tFbkpsZEhKcFpYWmxYMkZmWkdsemNIVjBaUkFCR2tFS0luTjBjbWx3WlM1aGNHbGZZMkZzYkY5blpYUmZkakZmWkdsemNIVjBaWE5mYVdRU0d3b1pDZ0pwWkJJVEdoRWtlM3NnZEhKcFoyZGxjaTVwWkNCOWZSTE5BZ29HWW5KaGJtTm9FQU1xd0FJS3ZRSUtQSE4wWlhCekxuSmxkSEpwWlhabFgyRmZaR2x6Y0hWMFpTNXpkR0YwZFhNZ1BUMDlJQ0ozWVhKdWFXNW5YMjVsWldSelgzSmxjM0J2Ym5ObEloTDhBUW9SWlcxaGFXeGZkR1ZoYlY5dFpXMWlaWElRQVJya0FRb3FjM1J5YVhCbExuTmxibVJmYldWeVkyaGhiblJmYm05MGFXWnBZMkYwYVc5dVgyVnRZV2xzWDNZeUVyVUJDcklCQ2dSdFpXMXZFcWtCR3FZQlFTQmthWE53ZFhSbElHbHVjWFZwY25rZ2JtVmxaSE1nWVNCeVpYTndiMjV6WlM0Z1VtVjJhV1YzSUhSb1pTQnBibkYxYVhKNUlHbHVJSFJvWlNCRVlYTm9ZbTloY21RZ1lXNWtJSEpsYzNCdmJtUWdjSEp2YlhCMGJIa2dkRzhnYUdWc2NDQndjbVYyWlc1MElHVnpZMkZzWVhScGIyNGdkRzhnWVNCamFHRnlaMlZpWVdOckxpQkpibkYxYVhKNUlFbEVPaUFrZTNzZ2RISnBaMmRsY2k1cFpDQjlmUm9mQ0FJU0d3b1dZMmhoY21kbExtUnBjM0IxZEdVdVkzSmxZWFJsWkJvQkFSSVJNakF5Tmkwd09TMHpNQzVsYm1ScGRtVSIsInN0cmlwZV9hcGlfdmVyc2lvbiI6IjIwMjYtMDktMzAuZW5kaXZlIn0), use the [Workflows](https://docs.stripe.com/workflows.md) template that emails the inquiry ID when the status is `warning_needs_response`. Choose the recipient before publishing. To notify a Slack channel instead, replace the email action with a Slack action and install the Slack app if prompted.

## During a dispute 

### Receive a dispute 

The card network debits Stripe for the [disputed amount](https://docs.stripe.com/disputes/how-disputes-work.md#disputed-amount) and related fees. Stripe debits your balance for the disputed amount and any applicable dispute received fee. While the dispute is open, you can’t issue a separate refund for the payment. The dispute counts toward your [dispute rate](https://docs.stripe.com/disputes/measuring.md) with the card network.

Stripe notifies you in the Dashboard and by email. You can review the dispute reason and any documents the card issuer made available. If you use the API, you can [retrieve disputes and handle dispute events](https://docs.stripe.com/disputes/api.md#handle-dispute-events).

### Dispute timing 

| Event | Typical timing for card disputes |
| --- | --- |
| A customer files a dispute. | Usually within 120 days of payment. For a future service or event, such as a reservation or concert, the window generally starts on the service or event date, rather than the payment date. Network rules can allow more time. |
| You respond. | Usually 7-21 days after the dispute opens, depending on the network. Use the deadline shown in your dispute. |
| The card issuer reviews your response. | Usually 60-75 days after you send evidence, depending on the network. The initial decision can take 2-3 months from the date the dispute opens. If you accept the dispute, it closes without an evidence review. If you send evidence, you can’t reliably speed up the card issuer’s review. |

### Respond to a dispute 

Check the dispute reason, available actions, and deadline. If you accept the dispute, it closes without an evidence review and you can’t send evidence afterward. To respond to it, send evidence that addresses the claim. For example, if the customer says an item didn’t arrive, include tracking information or delivery records. Stripe can help you identify the most important evidence to provide in the response form.

If the customer says they [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md), don’t assume it’s closed. To recover the funds, send evidence by the deadline if you can still counter the dispute. See [Dispute withdrawals](https://docs.stripe.com/disputes/withdrawing.md).

- **Smart Disputes**: [Smart Disputes](https://docs.stripe.com/disputes/smart-disputes.md) prepares evidence for eligible card disputes. You can review and add evidence before submission. If you [enable auto-respond](https://docs.stripe.com/disputes/smart-disputes/auto-respond.md) and the dispute qualifies, Stripe can send the response automatically at the deadline.
- **Manual response**: Gather your own evidence and send it through the [Dashboard](https://docs.stripe.com/disputes/responding.md) or [API](https://docs.stripe.com/disputes/api.md). Turn on auto-respond in your **Disputes** settings to automatically send evidence.

### Dispute fees 

See [Stripe pricing](https://stripe.com/pricing) or your Stripe contract for the dispute fees that apply to your business, including for Smart Disputes or manual responses.

| Fee | Description |
| --- | --- |
| Dispute received fee | Stripe deducts this fee when a dispute opens, if applicable. Outside Mexico, the fee is generally nonrefundable, unless your Stripe contract states otherwise. For businesses in Mexico, Stripe might return the fee if you win or the customer withdraws the dispute. Businesses in the Single Euro Payments Area (SEPA) don’t pay this fee for card payments processed on the [Cartes Bancaires network](https://docs.stripe.com/payments/cartes-bancaires.md). |
| Dispute countered fee | Stripe might charge this separate fee when you manually respond to a dispute. Stripe returns this fee if you win. This fee doesn’t apply to businesses in Mexico or Japan. |
| Smart Disputes fee | If you respond with Smart Disputes, Stripe doesn’t charge the manual dispute countered fee. If you win, Stripe charges a percentage of the disputed amount. |

### Disputes you can’t respond to 

Card network rules or local regulations prevent you from sending evidence for some disputes. Stripe generally closes these disputes as lost when it notifies you.

#### Dashboard

The [Dashboard](https://dashboard.stripe.com/test/disputes) explains when the card issuer doesn’t allow a response for the dispute.

#### API

In the API, these disputes can open as `lost`.

- **Cartes Bancaires**: The network requires stronger evidence from the customer to open a dispute, but businesses in the [Single Euro Payments Area (SEPA)](https://en.wikipedia.org/wiki/Single_Euro_Payments_Area) can’t challenge disputes on payments processed on the network. This restriction doesn’t apply to businesses outside SEPA solely because the customer used a [Cartes Bancaires](https://docs.stripe.com/payments/cartes-bancaires.md)-issued card.

- **Discover**: An unanswered [inquiry](https://docs.stripe.com/disputes/how-disputes-work.md#inquiries) can escalate to a dispute you can’t challenge.

- **Nigerian payment methods**: Local regulations prevent you from challenging these disputes.

### Multiple disputes on one payment 

In rare cases, you might receive more than one dispute for a payment. A customer might dispute a different item or give a different reason, a payment might have multiple captures, or a card issuer might refile after receiving new information. Handle each dispute separately and review its amount, currency, reason, and claim details before responding.

### Disputed amount 

A disputed amount might be lower or higher than the amount of the original charge. The following table outlines some of the most common reasons for this difference.

| Scenario | Example |
| --- | --- |
| Currency conversion | If a 100 EUR payment converts to 113.74 USD for the customer based on the current exchange rate when they dispute 113.74 USD, the exchange rate might have changed and the disputed amount might convert to 107.86 EUR. |
| Recurring payments | A customer disputes three 50 USD subscription payments. The card issuer opens one dispute for 150 USD against one payment. Card issuers can do this for non-recurring payments, but it’s rare. |
| Partial disputes | A customer buys several items and disputes only the amount for one item. |
| Partially refunded payments | You refund one item, but the customer disputes the full payment amount. |

## Review and initial decision 

After you send evidence, the card issuer reviews it and decides the outcome. Stripe notifies you in the Dashboard, by email, and through any other channels you’ve configured.

- **Won**: The card issuer returns the disputed amount to Stripe, and Stripe credits it to your balance.
- **Lost**: Stripe doesn’t return the disputed amount. Stripe already debited it when the dispute opened, so you don’t pay it again.

### Appeal a decision

Most disputes end with the initial decision. If your business has appeals enabled and the dispute is eligible, you might be able to send evidence that addresses the card issuer’s rejection or ask the card network for a final decision. The available actions depend on the network and dispute reason. An [appeal](https://docs.stripe.com/disputes/arbitration.md) has its own deadline. Stripe charges a [nonrefundable fee](https://stripe.com/pricing) when you send an appeal, and additional card network fees can apply.

### Late withdrawals and late wins 

A customer can ask their card issuer to withdraw a dispute even after you lose it. A [late withdrawal](https://docs.stripe.com/disputes/withdrawing.md#late-dispute-withdrawal) is separate from an appeal and can take weeks or months to appear in Stripe.

In rare cases, the card issuer changes the outcome from `lost` to `won` outside the regular dispute process. Stripe labels the dispute **Late win** and credits the disputed amount to your balance. Card issuers might make these changes to correct an amount or decision. Stripe can’t predict when or why a late win occurs.

## Disputes for other payment methods 

Other payment methods set their own rules. A provider such as Klarna or PayPal can decide the dispute if these payment methods were used instead of a card. Filing windows, fees, response deadlines, and evidence requirements vary by provider. Some allow up to 180 days to file a dispute, charge a fee only if you lose, or let you resolve an inquiry before it becomes a dispute.

See [Klarna disputes](https://docs.stripe.com/payments/klarna/disputes.md) and [Disputed PayPal payments](https://docs.stripe.com/payments/paypal/disputed-payments.md) for details.

## See also

- [Disputes and Connect](https://docs.stripe.com/connect/disputes.md)
- [Disputes and currency conversions](https://docs.stripe.com/currencies.md)
- [Disputes and Revenue Recognition](https://docs.stripe.com/revenue-recognition/methodology/refunds-and-disputes.md)
