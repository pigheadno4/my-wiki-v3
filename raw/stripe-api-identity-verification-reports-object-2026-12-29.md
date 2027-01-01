<!-- Source URL: https://docs.stripe.com/api/identity/verification_reports/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The VerificationReport object

### The VerificationReport object

```json
{
  "id": "vr_1MwBlH2eZvKYlo2C91hOpFMf",
  "object": "identity.verification_report",
  "created": 1681337011,
  "livemode": false,
  "options": {
    "document": {}
  },
  "type": "document",
  "verification_session": "vs_NhaxYCqOE27AqaUTxbIZOnHw",
  "document": {
    "status": "verified",
    "error": null,
    "first_name": "Jenny",
    "last_name": "Rosen",
    "address": {
      "line1": "1234 Main St.",
      "city": "San Francisco",
      "state": "CA",
      "postal_code": "94111",
      "country": "US"
    },
    "type": "driving_license",
    "files": [
      "file_NhaxRCXT8Iuu8apSuci00UC4",
      "file_NhaxDeWKGAOTc8Uec7UY9Ljj"
    ],
    "expiration_date": {
      "month": 12,
      "day": 1,
      "year": 2025
    },
    "issued_date": {
      "month": 12,
      "day": 1,
      "year": 2020
    },
    "issuing_country": "US"
  }
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "identity.verification_report")
  String representing the object’s type. Objects of the same type share the same value.

- `client_reference_id` (string, nullable)
  A string to reference this user. This can be a customer ID, a session ID, or similar, and can be used to reconcile this verification with your internal systems.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- [`document`](https://docs.stripe.com/api/identity/verification_reports/object.md?query=document) (object, nullable)
  Result of the document check for this report.

- [`email`](https://docs.stripe.com/api/identity/verification_reports/object.md?query=email) (object, nullable)
  Result of the email check for this report.

- [`id_number`](https://docs.stripe.com/api/identity/verification_reports/object.md?query=id_number) (object, nullable)
  Result of the id number check for this report.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- [`options`](https://docs.stripe.com/api/identity/verification_reports/object.md?query=options) (object, nullable)
  Configuration options for this report.

- [`phone`](https://docs.stripe.com/api/identity/verification_reports/object.md?query=phone) (object, nullable)
  Result of the phone check for this report.

- [`selfie`](https://docs.stripe.com/api/identity/verification_reports/object.md?query=selfie) (object, nullable)
  Result of the selfie check for this report.

- `type` (enum)
  Type of report.
Possible enum values:
  - `document`
    Perform a document check.

  - `id_number`
    Perform an ID number check.

  - `verification_flow`
    Configuration provided by verification flow

- `verification_flow` (string, nullable)
  The configuration token of a verification flow from the dashboard.

- `verification_session` (string, nullable)
  ID of the VerificationSession that created this report.
