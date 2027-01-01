<!-- Source URL: https://docs.stripe.com/api/privacy/redaction-job/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Redaction Job object

### The Redaction Job object

```json
{
  "id": "prj_123",
  "object": "privacy.redaction_job",
  "created": 1234567890,
  "livemode": true,
  "status": "validating",
  "validation_behavior": "error"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "privacy.redaction_job")
  String representing the object’s type. Objects of the same type share the same value.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- [`objects`](https://docs.stripe.com/api/privacy/redaction-job/object.md?query=objects) (object, nullable, includable (not returned by default; request it with the `expand` request parameter))
  The objects to redact in this job.

- `status` (enum)
  The status of the job.
Possible enum values:
  - `canceled`
    The job is canceled. No objects are redacted.

  - `canceling`
    The job is canceling and no objects will be redacted.

  - `created`
    This job is newly created and will begin validating shortly.

  - `failed`
    The job failed to validate. View the job’s validation errors for more information.

  - `ready`
    The job is ready to run or cancel.

  - `redacting`
    The job is running. It is redacting the job’s specified objects.

  - `succeeded`
    The job is complete. The job’s objects are redacted.

  - `validating`
    The job is checking if the objects are eligible for redaction.

- `validation_behavior` (enum, nullable)
  Validation behavior determines how a job validates objects for redaction eligibility. Default is `error`.
Possible enum values:
  - `error`
    The job will generate a validation error for every object that cannot be redacted. If there are any errors, all of them will need to be resolved before the job can run.

  - `fix`
    The job will attempt to fix validation errors whenever possible. Some objects cannot be automatically fixed and will need to be resolved before the job can run.

- [`validation_errors`](https://docs.stripe.com/api/privacy/redaction-job/object.md?query=validation_errors) (object, nullable)
  The first 10 validation errors for the current validation attempt. Use the validation errors list endpoint to paginate through the full list.
