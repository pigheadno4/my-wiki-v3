<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/accept-dispute.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# acceptDispute

Mutation · GraphQL API

Accepts a dispute and returns a payload that includes the dispute that was accepted. Only disputes with a status of OPEN can be accepted.

## Authentication

- SERVER

## Input

- `input` (`AcceptDisputeInput!`) — required

## Returns [AcceptDisputePayload](/braintree/graphql/reference/types/accept-dispute-payload)

Top-level field returned when accepting a dispute.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `dispute` (`Dispute`): Information about the dispute that was accepted.

## Examples

### Accept dispute

Top-level input fields for accepting a dispute.

```graphql
mutation acceptDispute($input: AcceptDisputeInput!) {
  acceptDispute(input: $input) {
    clientMutationId
    dispute {
      __typename
      id
      legacyId
      amountDisputed {
        value
        currencyCode
      }
      amountWon {
        value
        currencyCode
      }
      caseNumber
      createdAt
      receivedDate
      referenceNumber
      responseDeadline
      replyByDate
      type
      evidence {
        __typename
        ... on DisputeFileEvidence {
          __typename
          id
          legacyId
          createdAt
          sentToProcessorAt
          url
          category
        }
        ... on DisputeTextEvidence {
          __typename
          id
          legacyId
          createdAt
          sentToProcessorAt
          content
          category
        }
      }
      originalDispute {
        __typename
        id
        legacyId
      }
      processorResponse {
        processorComments
        reason
        reasonCode
        reasonDescription
        receivedDate
        referenceNumber
      }
      status
      statusHistory {
        disbursementDate
        status
        timestamp
        effectiveDate
      }
      transaction {
        __typename
        id
        legacyId
      }
      protectionLevel
      preDisputeProgram
      remainingFileEvidenceStorage
    }
  }
}
```

### Accept an open dispute

Accepts a $25.00 open dispute and returns its accepted status with evidence (union type: DisputeFileEvidence / DisputeTextEvidence).


```graphql
mutation acceptDispute($input: AcceptDisputeInput!) {
  acceptDispute(input: $input) {
    clientMutationId
    dispute {
      id
      legacyId
      amountDisputed {
        value
        currencyCode
      }
      amountWon {
        value
        currencyCode
      }
      caseNumber
      createdAt
      receivedDate
      referenceNumber
      responseDeadline
      replyByDate
      type
      evidence {
        ... on DisputeFileEvidence {
          __typename
          id
          legacyId
          createdAt
          sentToProcessorAt
          url
          category
        }
        ... on DisputeTextEvidence {
          __typename
          id
          legacyId
          createdAt
          sentToProcessorAt
          content
          category
        }
      }
      originalDispute {
        id
        legacyId
      }
      processorResponse {
        processorComments
        reason
        reasonCode
        reasonDescription
        receivedDate
        referenceNumber
      }
      status
      statusHistory {
        disbursementDate
        status
        timestamp
        effectiveDate
      }
      transaction {
        id
        legacyId
      }
      protectionLevel
      preDisputeProgram
    }
  }
}
```

#### Variables

```json
{
  "input": {
    "clientMutationId": "accept-dispute-001",
    "disputeId": "dispute_123"
  }
}
```

#### Response

```json
{
  "data": {
    "acceptDispute": {
      "clientMutationId": "accept-dispute-001",
      "dispute": {
        "id": "dispute_123",
        "legacyId": "legacy_dispute_123",
        "amountDisputed": {
          "value": "25.00",
          "currencyCode": "USD"
        },
        "amountWon": {
          "value": "0.00",
          "currencyCode": "USD"
        },
        "caseNumber": "CASE-2024-001",
        "createdAt": "2024-05-01T10:00:00.000Z",
        "receivedDate": "2024-05-01",
        "referenceNumber": "REF-001",
        "responseDeadline": "2024-05-15T23:59:59.000Z",
        "replyByDate": "2024-05-15",
        "type": "CHARGEBACK",
        "evidence": [
          {
            "__typename": "DisputeTextEvidence",
            "id": "ZXZpZGVuY2VfdGV4dA",
            "legacyId": "text_evidence_001",
            "createdAt": "2024-05-02T08:00:00.000Z",
            "sentToProcessorAt": "2024-05-02T08:05:00.000Z",
            "content": "Order was delivered on 2024-04-28",
            "category": "GENERAL"
          }
        ],
        "processorResponse": {
          "reason": "FRAUD",
          "reasonCode": "10.4",
          "reasonDescription": "Unauthorized transaction",
          "receivedDate": "2024-05-01",
          "referenceNumber": "PROC-REF-001"
        },
        "status": "ACCEPTED",
        "statusHistory": [
          {
            "status": "ACCEPTED",
            "timestamp": "2024-05-10T14:00:00.000Z",
            "effectiveDate": "2024-05-10"
          }
        ],
        "transaction": {
          "id": "dHJhbnNhY3Rpb25fZGlzcHV0ZWQ",
          "legacyId": "disputed_txn_001"
        },
        "protectionLevel": "NO_PROTECTION"
      }
    }
  },
  "extensions": {
    "requestId": "accept-dispute-request-id"
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
