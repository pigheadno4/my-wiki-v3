> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/request/dispute/add-file-evidence/node/) · Node.js · HTML recovery preview · 2026-12-26

# Dispute: Add File Evidence

**Availability**

Managing disputes via the API is only available to merchants who can access disputes in the Braintree Control Panel.

**Note**

More helpful information regarding disputes can be found in the [dispute guide](https://developer.paypal.com/braintree/docs/guides/disputes/managing) .

If you have text-based evidence like a refund number or shipment tracking number, use [Dispute: Add Text Evidence](https://developer.paypal.com/braintree/docs/reference/request/dispute/add-text-evidence).

If you have file-based evidence like an image or PDF, you must first create a document upload using the [Document Upload: Create request](https://developer.paypal.com/braintree/docs/reference/request/document-upload/create). You will use the document upload id to attach the file to the dispute using the `Dispute: Add File Evidence` request as described later on this page.

 You can only submit evidence for disputes that have a [`status`](https://developer.paypal.com/braintree/docs/reference/response/dispute/node#status) of `"open"`.

**Promise**

```javascript
const result = gateway.dispute.addFileEvidence(
    "a_dispute_id",
    document_result.documentUpload.id
);
```

 If the evidence is successfully added to the dispute, the result will be successful and will include the evidence object. Otherwise, check for validation errors.

**Promise**

```javascript
result.then((response) => {
    if (response.success) {
        // evidence file added successfully
        let evidence = response.evidence;
    } else {
        console.log(response.errors);
    }
});
```

##### Arguments

#### `disputeId` · required, String

The unique dispute identifier.

##### Additional Parameters

#### `category` · String

The [category](https://developer.paypal.com/braintree/docs/reference/request/dispute/add-file-evidence/node/#valid-file-evidence-categories) of this piece of evidence.

#### `documentId` · String

The unique identifier for a `Document Upload` object. The document must have a `kind` of EVIDENCE_DOCUMENT.

## Valid file evidence categories

 If a dispute requires compelling evidence, use the following category codes to indicate what type of evidence you're submitting. [Depending on the dispute reason code, additional validations may apply.](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/node#choosing-what-compelling-evidence-to-submit)

**Note**

Not all disputes require categorized evidence. [See the list of dispute reason codes that do require categorized, compelling evidence.](https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/node#identifying-disputes-that-require-compelling-evidence)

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

## File size limitations

Individual evidence files have a maximum of 4 megabytes (MB). Multiple files can be uploaded per dispute case. For any dispute, you can upload a total of 5 MB.

However, for some disputes you may be able to upload more evidence than the default limit of 5 MB. You can determine how much evidence you can upload at any given time in the Control Panel or in the response object under `remaining_file_evidence_storage`.

## File size limitations

Individual evidence files have a maximum of 4 megabytes (MB). Multiple files can be uploaded per dispute case. For any dispute, you can upload a total of 5 MB.

However, for some disputes you may be able to upload more evidence than the default limit of 5 MB. You can determine how much evidence you can upload at any given time in the Control Panel or in the response object under `remaining_file_evidence_storage`.

## Examples

### Submitting categorized evidence

 When responding to disputes with compelling evidence, specify the appropriate [category](https://developer.paypal.com/braintree/docs/reference/request/dispute/add-file-evidence/node/#valid-file-evidence-categories) for all evidence.

**Node**

```javascript
result = gateway.dispute.addFileEvidence(
    "a_dispute_id",
    {
        'category': 'MERCHANT_WEBSITE_OR_APP_ACCESS',
        'documentId': document_result.documentUpload.id
    }
);
```

### Submitting uncategorized evidence

**Node**

```javascript
let fs = require('fs');
gateway.documentUpload.create({
    kind: DocumentUpload.Kind.EvidenceDocument,
    file: fs.createReadStream('local_file.pdf')
}).then((document_result) => {
    if (document_result.success) {
        result = gateway.dispute.addFileEvidence(
            'a_dispute_id',
            document_result.documentUpload.id
        );
    }
});
```
