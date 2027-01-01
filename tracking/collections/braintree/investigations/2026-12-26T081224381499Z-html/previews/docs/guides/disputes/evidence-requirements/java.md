> [Original Braintree page](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/java/) · Java · HTML recovery preview · 2026-12-26

# Evidence requirements

**Availability**

Managing disputes through the API is only available to merchants who can access disputes in the Braintree Control Panel.

## Overview

Certain [dispute reason codes](https://developer.paypal.com/braintree/docs/reference/response/dispute/java#reason_code) related to fraud and to merchandise or services not received have very specific evidence requirements:

1. If you choose to respond to the dispute, be sure to submit appropriately-formatted documentation that meets the card brands' definitions of compelling evidence.
2. You'll need to categorize each piece of evidence to indicate which specific requirement it satisfies.
3. If you do not respond by the [reply-by date](https://developer.paypal.com/braintree/docs/reference/response/dispute/java#reply_by_date) of the dispute, an  *Accept*  response will be sent on your behalf, and you will no longer be able to contest the dispute.

### Why some disputes require compelling evidence

These compelling evidence requirements were introduced by Visa as part of their Visa Claims Resolution (VCR) initiative in early 2018. The rules are intended to help reduce the complexity of the dispute process as well as to hold card-issuing banks to consistent standards.

Braintree enforces these requirements on all Visa, Mastercard, Discover, and American Express disputes. If you do not submit the required pieces of compelling evidence or categorize them appropriately, you may receive validation errors and ultimately are unlikely to win the dispute.

## How to manage disputes that require compelling evidence

[categorized,evidence,flow](https://www.paypalobjects.com/btdevdoc/braintree/img/developers/diagram--dispute-categorized-evidence-workflow.png)

### Identifying disputes that require compelling evidence

Visa, Mastercard, Discover, and Amex disputes related to fraud and merchandise/services not received require compelling evidence. These disputes can be identified by their [reason code](https://developer.paypal.com/braintree/docs/reference/response/dispute/java#reason_code) .

Below is a full list of reason codes that require compelling evidence:

- `37`
- `83`
- `1010`
- `1030`
- `1040`
- `7030`
- `4868`
- `4537`
- `C08`
- `F29`
- `UA02`
- Empty reason codes

If a dispute has any other reason code, there are no specific evidence requirements, and the evidence does not need to be categorized.

### Choosing what compelling evidence to submit

Most dispute reason codes that require compelling evidence permit all categories of evidence. However, some reason codes only permit evidence in specific categories.

If you have initiated a refund via Braintree, and the refund has a status of  *Submitted_For_Settlement* ,  *Settling* , or  *Settled* , the refund is automatically detected when you open a dispute and the evidence will be added to your submission to the processor. You may add additional compelling evidence according to the guidelines below, or call [`Dispute: Finalize`](https://developer.paypal.com/braintree/docs/reference/request/dispute/finalize) without adding additional evidence to submit your dispute.

If you issued the refund outside of Braintree, and the disputed transaction requires compelling evidence, you are responsible for providing evidence of the refund. [Contact us](https://developer.paypal.com/braintree/help/ChargebackDisputeInfo) for assistance with the dispute.

**Note**

Compelling evidence must also be in an appropriate format for the category. Some categories require [file-based evidence](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/java/#compelling-file-evidence-categories), while the others require [text-based evidence](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/java/#compelling-text-evidence-categories).

**Important Notice**

**Effective April 17, 2026, Discover is revising several dispute reason code values.**  For compelling evidence purposes:

- New reason code  **4868**  (previously  **7030**  /  **UA02**  — Fraud: Card-Not-Present Transaction) requires compelling evidence, the same as the prior code.
- New reason code  **4537**  (Fraud: Card-Present Transaction, formerly network value  **7010**  /  **UA01** ) requires compelling evidence.

 This revision applies to disputes initiated on or after April 17, 2026. Older or in-flight card-not-present disputes may still carry the previous values (7030 / UA02), which remain in the list above. Please ensure your integration and processes are updated to check for the new reason code values.

| Reason Code | Permitted Categories |
| --- | --- |
| `37` | All categories |
| `83` | All categories except:<br>- `PROOF_OF_AUTHORIZED_SIGNER`<br>- `LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE` |
| `1010` | All categories except:<br>- `PROOF_OF_AUTHORIZED_SIGNER`<br>- `LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE` |
| `1030` | All categories except:<br>- `PROOF_OF_AUTHORIZED_SIGNER`<br>- `LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE` |
| `1040` | All categories except:<br>- `PROOF_OF_AUTHORIZED_SIGNER`<br>- `LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE` |
| `7030` | All categories |
| `4868` | All categories |
| `4537` | All categories |
| `C08` | All categories |
| `F29` | All categories |
| `UA02` | All categories |
| Empty reason code | All categories |

#### Compelling file evidence categories

To submit evidence under the following categories, the evidence must be file-based and added to the dispute in a [`Dispute: Add File Evidence`](https://developer.paypal.com/braintree/docs/reference/request/dispute/add-file-evidence) request. In general, a PDF or screenshot will suffice.

| Category | Description |
| --- | --- |
| `LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE` | Evidence of spending across multiple payment types for the same merchandise. |
| `MERCHANT_WEBSITE_OR_APP_ACCESS` | Evidence of merchant website or app access. |
| `PROFILE_SETUP_OR_APP_ACCESS` | Evidence of a profile setup or app access. |
| `PROOF_OF_AUTHORIZED_SIGNER` | Evidence the transaction was completed by an authorized signer that the cardholder knows. |
| `PROOF_OF_DELIVERY_EMP_ADDRESS` | Proof of delivery to the cardholder's company address. |
| `PROOF_OF_DELIVERY` | Proof of delivery to the address on the AVS match. |
| `PROOF_OF_POSSESSION_OR_USAGE` | Proof that the customer is in possession of and/or using the merchandise. |
| `SIGNED_DELIVERY_FORM` | A signed delivery form, or a copy of the cardholder's ID as proof that the goods were picked up at your business location. |
| `SIGNED_ORDER_FORM` | A signed order form for a mail or phone transaction. |
| `TICKET_PROOF` | Evidence the ticket was received or scanned at gate, or evidence of other transactions related to the original (e.g. frequent flyer miles). |

#### Compelling text evidence categories

To submit evidence under the following categories, the evidence must be text-based and added to the dispute in a [`Dispute: Add Text Evidence`](https://developer.paypal.com/braintree/docs/reference/request/dispute/add-text-evidence) request.

| Category | Description |
| --- | --- |
| `CARRIER_NAME` | Supply a carrier name with any relevant tracking details. [List of Carriers](https://developer.paypal.com/docs/tracking/reference/carriers). |
| `DEVICE_ID` | The identifier of the device that downloaded the digital goods. |
| `DEVICE_NAME` | The name of the device that downloaded the digital goods. |
| `DOWNLOAD_DATE_TIME` | The date and time the digital goods were downloaded. Also requires at least 2 of the following bulleted items:<br>- `DEVICE_ID` + `DEVICE_NAME`<br>- `MERCHANT_WEBSITE_OR_APP_ACCESS`[(file-based evidence)](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/java#compelling-file-evidence-categories)<br>- `PRIOR_DIGITAL_GOODS_TRANSACTION_ID` + `PRIOR_DIGITAL_GOODS_TRANSACTION_DATE_TIME`<br>- `PROFILE_SETUP_OR_APP_ACCESS`[(file-based evidence)](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/java#compelling-file-evidence-categories)<br>- `PURCHASER_IP_ADDRESS` + `GEOGRAPHICAL_LOCATION`<br>- `PURCHASER_NAME` + `PURCHASER_EMAIL_ADDRESS`<br>- Note:The IP address that purchased the digital goods. If supplying, it is also required to include GEOGRAPHICAL_LOCATION. |
| `GEOGRAPHICAL_LOCATION` | The latitude and longitude location of the device that downloaded the digital goods. Maximum 50 characters. |
| `PRIOR_DIGITAL_GOODS_TRANSACTION_ID` | The ID of a previous non-disputed digital goods transaction for the same merchandise or service. |
| `PRIOR_DIGITAL_GOODS_TRANSACTION_DATE_TIME` | The date and time of the `PRIOR_DIGITAL_GOODS_TRANSACTION_ID`. |
| `PRIOR_NON_DISPUTED_TRANSACTION_ID` | The ID of a previous non-disputed transaction for the same merchandise or service. Also requires `PRIOR_NON_DISPUTED_TRANSACTION_DATE_TIME` and at least one of the following bulleted items:<br>- `PRIOR_NON_DISPUTED_TRANSACTION_EMAIL_ADDRESS`<br>- `PRIOR_NON_DISPUTED_TRANSACTION_IP_ADDRESS`<br>- `PRIOR_NON_DISPUTED_TRANSACTION_PHONE_NUMBER`<br>- `PRIOR_NON_DISPUTED_TRANSACTION_PHYSICAL_ADDRESS`<br>- `PROOF_OF_DELIVERY`[(file-based evidence)](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/java#compelling-file-evidence-categories) |
| `PRIOR_NON_DISPUTED_TRANSACTION_DATE_TIME` | The date and time of the `PRIOR_NON_DISPUTED_TRANSACTION_ID`. |
| `PRIOR_NON_DISPUTED_TRANSACTION_EMAIL_ADDRESS` | Email address used with the `PRIOR_NON_DISPUTED_TRANSACTION_ID`. Maximum 50 characters. |
| `PRIOR_NON_DISPUTED_TRANSACTION_IP_ADDRESS` | IP address of the `PRIOR_NON_DISPUTED_TRANSACTION_ID`. |
| `PRIOR_NON_DISPUTED_TRANSACTION_PHONE_NUMBER` | Phone number used with the `PRIOR_NON_DISPUTED_TRANSACTION_ID`. |
| `PRIOR_NON_DISPUTED_TRANSACTION_PHYSICAL_ADDRESS` | Physical address used with the `PRIOR_NON_DISPUTED_TRANSACTION_ID`. |
| `PURCHASER_EMAIL_ADDRESS` | The email address used for the digital goods. |
| `PURCHASER_IP_ADDRESS` | The IP address that purchased the digital goods. |
| `PURCHASER_NAME` | The name used for the digital goods. |
| `RECURRING_TRANSACTION_ID` | The ID of a previous undisputed recurring transaction for the same merchandise or service. Also requires `RECURRING_TRANSACTION_DATE_TIME`. |
| `RECURRING_TRANSACTION_DATE_TIME` | The date and time of the `RECURRING_TRANSACTION_ID`. |
| `TRACKING_NUMBER` | Supply any tracking details like shipping number or tracking number. Maximum 50 characters. |
| `TRACKING_URL` | Supply a publicly available tracking URL. Tracking URL starts with  **ftp://**  or  **http://**  or  **https://**  followed by carrier's website. |

### Submitting compelling evidence

When adding compelling evidence to a dispute, be sure to specify the appropriate `category` for the piece of evidence you are submitting.

**Java**

```java
TextEvidenceRequest textEvidenceRequest = new TextEvidenceRequest().
  content("2016-01-01T22:00:00+0000").
  category("PRIOR_NON_DISPUTED_TRANSACTION_DATE_TIME");

Result<DisputeEvidence> result = gateway.dispute().addTextEvidence(
  "a_dispute_id",
  textEvidenceRequest
);

TextEvidenceRequest textEvidenceRequest = new TextEvidenceRequest().
  content("a_transaction_id").
  category("PRIOR_NON_DISPUTED_TRANSACTION_ID");

Result<DisputeEvidence> result = gateway.dispute().addTextEvidence(
  "a_dispute_id",
  textEvidenceRequest
);

FileEvidenceRequest fileEvidenceRequest = new FileEvidenceRequest().
  documentId(documentResult.getTarget().getId()).
  category("MERCHANT_WEBSITE_OR_APP_ACCESS");

result = gateway.dispute().addFileEvidence(
  "a_dispute_id",
  fileEvidenceRequest
);

Result<Dispute> result = gateway.dispute().finalize("a_dispute_id");
```

When you're done adding evidence, you must call [`Dispute: Finalize`](https://developer.paypal.com/braintree/docs/reference/request/dispute/finalize) before the reply-by date indicated in the dispute details. Braintree will not forward your response to the bank unless you have finalized it before the reply-by date passes.

### Dispute Evidence Recommendations

In addition to the above guidance for disputes, we provide a Dispute Evidence Recommendations offering (currently in beta) that uses numerous machine learning models to guide you in deciding which kinds of evidence will likely help you win a given dispute. [Learn more about Dispute Evidence Recommendations.](https://developer.paypal.com/braintree/articles/risk-and-security/chargebacks-retrievals/disputing-chargebacks#dispute-evidence-recommendations)

## See also

- [Dispute validation errors](https://developer.paypal.com/braintree/docs/reference/general/validation-errors/all#dispute)
- [Support articles on chargebacks](https://developer.paypal.com/braintree/articles/risk-and-security/chargebacks-retrievals/overview)
