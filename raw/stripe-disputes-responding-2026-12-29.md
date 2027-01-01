<!-- Source URL: https://docs.stripe.com/disputes/responding -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Respond to disputes

Use the Dashboard to review a dispute and accept it or send evidence before the deadline.

Stripe notifies you of a dispute by email, in the Dashboard, and by push notification if you’re subscribed. If your integration receives events through an *event destination* (An object that receives events and forwards them to your application via webhook or directly to your cloud infrastructure), Stripe also sends a `charge.dispute.created` event. If you receive events at a webhook endpoint, [verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing them to confirm they came from Stripe.

When a dispute is opened, you can review it, choose how to respond, and track the outcome. You typically have 7-21 days to respond, depending on the card network. Check the exact date and time in the dispute details in the [Dashboard](https://dashboard.stripe.com/disputes). If no response is sent by the deadline, you automatically lose the dispute and can’t recover the disputed funds.

> You can also [use the API](https://docs.stripe.com/disputes/api.md) to respond to disputes. You can retrieve disputes, upload or stage evidence, send a response, and handle dispute events.

## Review the dispute

In the Dashboard, go to the [Disputes tab](https://dashboard.stripe.com/disputes) and open a dispute. Review the deadline, the [dispute reason](https://docs.stripe.com/disputes/categories.md#dispute-category-types), and any documents from the card issuer, including the customer’s claim, if available.

If you use [Organizations](https://docs.stripe.com/get-started/account/orgs.md), the list includes disputed payments across all your accounts. You can filter by account and respond to disputes across accounts from this view.

An AI-generated dispute summary in the response form suggests what to address. Verify important details against the dispute information and any documents from the card issuer.

### Inquiries 

[Inquiries](https://docs.stripe.com/disputes/how-disputes-work.md#inquiries) appear as disputed payments in the Dashboard, but they aren’t disputes. They often start when a customer doesn’t recognize a payment. Responding promptly might prevent escalation, helping you avoid dispute fees and protect your standing with card networks. If an inquiry escalates and you want to challenge the dispute, send a new response.

### Compliance disputes 

A Visa or Mastercard compliance dispute can start when a card issuer believes a payment violated network rules. Both networks call issuer filings pre-compliance disputes. Mastercard uses a two-stage process in which a pre-compliance filing can escalate to a full compliance case. If the parties can’t resolve the dispute, the network can resolve it for a fee. For Visa’s process, see the [Visa rules](https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf).

If you contest a compliance dispute, Stripe collects a network fee in addition to the applicable [dispute fees](https://stripe.com/pricing). Stripe refunds the network fee only if you win.

### Visa CE 3.0 disputes 

For Visa disputes with reason code 10.4 (Card absent fraud), Stripe checks your transaction history for [Visa Compelling Evidence 3.0](https://docs.stripe.com/disputes/best-practices.md#visa-ce-30) eligibility. If the dispute qualifies, Stripe notifies you in the Dashboard and by email. Send evidence by the deadline. Eligibility can improve your chances of overturning the dispute, but it doesn’t resolve the dispute on its own.

### Liability shift 

If a fraud dispute might qualify for [liability shift](https://docs.stripe.com/payments/3d-secure/authentication-flow.md#disputed-payments), Stripe automatically provides most of the evidence, such as the *Electronic Commerce Indicator (ECI)* (An Electronic Commerce Indicator (ECI) is a code returned alongside a 3D Secure authentication result. It indicates the authentication method and result and may be used subsequently to, for example, determine eligibility for liability shift) from *3D Secure* (3D Secure (3DS) provides an additional layer of authentication for credit card transactions that protects businesses from liability for fraudulent card payments). Add relevant evidence to support the authentication results.

## Understand the complaint

When available, the dispute details page includes the card issuer’s submission to Stripe based on the cardholder’s claim. These documents come from the card network and might include additional details, such as the cardholder’s description of the complaint. Address the issues described in these documents in your response.

If the dispute is open and the card issuer has provided documents, select **Review the claim details** in the checklist modal in the Dashboard.

The dispute details page might also let you email the cardholder. Contacting them can help you understand the complaint and decide how to proceed. Keep a record of all communications to send as evidence.

## Decide how to respond

Review the customer’s claim. If you have evidence that contradicts it, gather that evidence before responding. If you resolve the complaint directly, for example by offering store credit or a replacement, ask the customer to withdraw the dispute. If they say they withdrew it and you still want to recover the funds, send evidence by the deadline.

On the dispute details page, choose an action:

- **Accept dispute**: Use this option if you don’t intend to challenge the dispute. This refunds the customer the disputed amount. You can’t undo this action or send evidence afterward.

- **Respond to dispute**: Use this option to explain what happened and send supporting evidence. If you already started a draft, select **Resume dispute response**.

You can respond to a dispute with Smart Disputes (when available) or manually. If you respond manually, you can send a single combined file as evidence.

See [Stripe pricing](https://stripe.com/pricing) or your Stripe contract for the [dispute fees](https://docs.stripe.com/disputes/how-disputes-work.md#dispute-fees) that apply to your business, including for Smart Disputes or manual responses.

### Accept disputes under a set amount with Workflows 

Some disputes cost more to counter than the disputed amount, especially when gathering evidence is time-consuming. To automatically accept disputes below a threshold, use [Workflows](https://docs.stripe.com/workflows.md) with the [Accept disputes under 15 USD](https://dashboard.stripe.com/workflows/create?workflow=eyJkZWVwX2xpbmtfdmVyc2lvbiI6MSwibmFtZSI6IkFjY2VwdCBkaXNwdXRlcyB1bmRlciAxNSBVU0QiLCJkZWZpbml0aW9uIjoiQ3Y0Q0Vsa0tFbkpsZEhKcFpYWmxYMkZmWkdsemNIVjBaUkFCR2tFS0luTjBjbWx3WlM1aGNHbGZZMkZzYkY5blpYUmZkakZmWkdsemNIVjBaWE5mYVdRU0d3b1pDZ0pwWkJJVEdoRWtlM3NnZEhKcFoyZGxjaTVwWkNCOWZSTF9BUW9HWW5KaGJtTm9FQU1xOGdFSzd3RUtqUUZ6ZEdWd2N5NXlaWFJ5YVdWMlpWOWhYMlJwYzNCMWRHVXVjM1JoZEhWeklEMDlQU0FpYm1WbFpITmZjbVZ6Y0c5dWMyVWlJQ1ltSUhOMFpYQnpMbkpsZEhKcFpYWmxYMkZmWkdsemNIVjBaUzVoYlc5MWJuUWdQQ0F4TlRBd0lDWW1JSE4wWlhCekxuSmxkSEpwWlhabFgyRmZaR2x6Y0hWMFpTNWpkWEp5Wlc1amVTQTlQVDBnSW5WelpDSVNYUW9QWTJ4dmMyVmZZVjlrYVhOd2RYUmxFQUVhU0FvcGMzUnlhWEJsTG1Gd2FWOWpZV3hzWDNCdmMzUmZkakZmWkdsemNIVjBaWE5mYVdSZlkyeHZjMlVTR3dvWkNnSnBaQklUR2hFa2Uzc2dkSEpwWjJkbGNpNXBaQ0I5ZlJvZkNBSVNHd29XWTJoaGNtZGxMbVJwYzNCMWRHVXVZM0psWVhSbFpCb0JBUklSTWpBeU5pMHdPUzB6TUM1bGJtUnBkbVUiLCJzdHJpcGVfYXBpX3ZlcnNpb24iOiIyMDI2LTA5LTMwLmVuZGl2ZSJ9) template.

When a dispute is created, the workflow accepts it if its status is `needs_response` and its amount is less than 15 USD. Before publishing, adjust the amount and currency to suit your business.

## Respond in the Dashboard

Before you start your response, check the deadline in the dispute details. You can send your initial response only once.

1. **Open the response form**. On the payment details page, select **Respond to dispute** or **Resume dispute response**.

2. **Describe what happened**. Answer the questions about what you sold and what happened with the payment, then select **Continue**. The form uses your answers to show relevant evidence fields. For example, if you indicate you shipped a physical product, the form can show **Shipping information**. If you don’t see a field you expect, check your answers before adding the information elsewhere.

3. **Review the dispute summary**. The AI-generated dispute summary uses the customer’s claim and card network rules to provide next steps and suggest the evidence to provide.

4. **Choose how to respond**. If the response form offers both options, select **Respond with Smart Disputes** to use evidence Stripe prepares and add your own, or select **Respond manually** to prepare the evidence yourself. This choice is separate from [auto-respond](https://docs.stripe.com/disputes/smart-disputes/auto-respond.md), which controls automatic submission. Turning off auto-respond doesn’t prevent you from choosing Smart Disputes when it’s available.

5. **Add evidence**. Use the recommended categories and prioritize any marked **High impact**. The form tracks your progress. To send using Smart Disputes, add enough evidence to meet the requirement shown in the form.

6. **Review and send your response**. Click **Review evidence** and check the response method, explanations, data, and attachments. Fix anything missing or inaccurate, then click **Send response** and confirm. Stripe sends your response to the card issuer. After you send it, you can’t edit it or add evidence.

   **Provide one combined file**. If you select **Respond manually** and the form shows **Combined evidence**, upload one PNG, PDF, or JPG instead of entering that evidence by category. Stripe doesn’t assess the combined evidence for completeness. Select **Review evidence** to confirm the file appears in your response before you send.

### Respond to compliance disputes in the Dashboard 

Stripe doesn’t automatically respond to compliance disputes. If the Dashboard provides a response form, use it to explain why the payment complied with Visa’s or Mastercard’s rules.

1. Open the compliance dispute and its response form, then review the card issuer’s claim.

2. In **Explain why this payment followed network rules**, explain why the payment complied and add supporting evidence.

3. Click **Review evidence** and check that the response and evidence are complete and accurate.

4. Click **Send response**, then review and select both acknowledgments. You can send evidence only once, and Stripe refunds the compliance fee only if you win.

5. Click **Send response** again to confirm.

To respond using the API, see [Visa compliance disputes](https://docs.stripe.com/disputes/api/visa-compliance.md) or [Mastercard compliance disputes](https://docs.stripe.com/disputes/api/mastercard-compliance.md).

## Track the outcome

The **Under review** status means Stripe sent your response and not that the card issuer has made a decision. The card issuer’s review can take up to 3 months. When Stripe receives the decision, Stripe updates the dispute status in the Dashboard and notifies you by email.

## Automatically manage disputes in the Dashboard 

Use these tools to automate dispute-related tasks.

| Automation tool | Purpose |
| --- | --- |
| [Stripe Workflows](https://docs.stripe.com/workflows.md) | Automate dispute-related tasks with custom logic, without writing code. See [set up a workflow](https://docs.stripe.com/workflows/set-up.md). |
| [Stripe Apps](https://docs.stripe.com/stripe-apps.md) | Automate dispute management with fraud and dispute apps from the [Stripe App Marketplace](https://marketplace.stripe.com/categories/fraud). |

## See also

- [Prevent disputes and fraud](https://docs.stripe.com/risk/fraud.md)
- [Dispute monitoring programs](https://docs.stripe.com/disputes/monitoring-programs.md)
- [Calculate dispute rates](https://docs.stripe.com/disputes/measuring.md)
