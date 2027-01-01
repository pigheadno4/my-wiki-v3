<!-- Source URL: https://docs.stripe.com/disputes/use-smart-disputes -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use Smart Disputes

Collect evidence and respond to disputes automatically.

Smart Disputes uses AI to build evidence packets relevant to the [dispute reason](https://docs.stripe.com/disputes/reason-codes-defense-requirements.md). You can enhance these packets by reviewing, editing, or adding more evidence. If you enable auto-respond, Smart Disputes can automatically submit evidence packets for you before the dispute deadline. This can help you recover revenue you might otherwise lose to timeouts or incomplete responses. You can manually submit evidence at any time, even with auto-respond enabled.

 We determine Smart Disputes eligibility using multiple factors, including the dispute reason code, payment method, evidence availability, evidence relevance, and cost.  Not all disputes qualify for automatic submission.

## Before you begin

- [Set up and configure](https://docs.stripe.com/disputes/set-up-smart-disputes.md) Smart Disputes
- [Configure auto-respond settings](https://docs.stripe.com/disputes/smart-disputes/auto-respond.md) for Smart Disputes

## How it works 
![The dispute lifecycle](https://b.stripecdn.com/docs-statics-srv/assets/dispute-flow.a082c69dafa1503c33d5f7bc7c92cdf4.png)

Stripe notifies you of a dispute by email and in the [Dashboard](https://dashboard.stripe.com/disputes). Open the dispute and click **Respond to dispute**. To continue an existing response, click **Resume dispute response**.

### Tell us more about this dispute 

Answer the questions about the product or service you provided and what happened with the payment. Stripe uses your answers to display relevant evidence categories and fields, and prepare a recommended response and evidence. For example, if you select **I shipped the customer a physical product**, the form includes **Shipping information**.

### View analysis 

Click **View analysis** to review the summary that Stripe built for your dispute using AI. You can use this information to build your dispute response and add relevant evidence.

The summary includes the following:

- The customer’s claim and requested resolution for the dispute
- The amount of the dispute
- The reason code for the dispute
- The due date for responding to the dispute with evidence

### Evidence strength 

As you add evidence, the bar adjusts to indicate how much of the recommended evidence you’ve added to your dispute response. To respond with Smart Disputes, you must reach a certain strength level before you can submit your evidence. The evidence strength isn’t a prediction or guarantee of the dispute outcome.

### Respond with Smart Disputes or manually 

You can decide whether to respond with Smart Disputes or respond manually.

|  |
| Smart Disputes | If you use Smart Disputes, your response uses prepared evidence and automations, including the documents from your evidence library. You’ll see the policy field in the submission form noted as autofilled from your existing library. These documents contribute to your evidence strength, which must reach a certain level before you can use Smart Disputes to submit your evidence. |
| Manual disputes | If you manually respond to a dispute, we include any relevant documents and note them as autofilled from your existing library. You must prepare your own evidence for most of the categories. |

Smart Disputes can assist you, but it’s not a replacement for professional advice on handling disputes. Look into each dispute individually to determine how to respond to it.

### Add evidence

Stripe displays evidence categories and fields based on your answers. For example, if you select **I shipped the customer a physical product** and **I refunded the customer**, you might see the following categories:

- Customer information
- Transaction details
- Shipping information
- Refund details
- Customer communication

Certain categories display the following badge:

|  |
| (High impact) | The evidence in this category contributes more to the [evidence strength](https://docs.stripe.com/disputes/use-smart-disputes.md#evidence-strength). |

We recommend using the Smart Disputes response and adding your evidence to the prepared evidence packet. This allows us to add more information to what you provide, for example by parsing your policy documents for relevant information.

Learn more about [adding your policy documents to the evidence library](https://docs.stripe.com/disputes/evidence-library.md).

### Review evidence

After adding evidence, resolve any highlighted issues and click **Review evidence**. To use Smart Disputes, add the required evidence to make that response option available.

You can’t make changes or resubmit your evidence after sending your response, so make sure you verify the evidence is complete and accurate. This includes exclusive data from Stripe that we added to help increase the strength of your dispute response.

Certain categories display the following badge:

|  |
| ![Smart Disputes](https://b.stripecdn.com/docs-statics-srv/assets/review-badge.c27abbd5d483b713078938381658c82b.svg) | Smart Disputes automatically analyzed the documents you provided and used the relevant information. |

### Send response

Click **Send response**, then confirm. Stripe sends your response to the customer’s bank and provides an expected response date and next steps.

Each evidence packet contains data available to Stripe at the time we generate the packet, and you’re responsible for making sure that data is accurate and complete.

We don’t guarantee that disputes countered with Smart Disputes will be resolved in your favor, because the final decision lies with the issuer. However, we only bill you a [Smart Disputes fee](https://stripe.com/pricing) if you win. You don’t incur a Smart Disputes fee on lost disputes.
