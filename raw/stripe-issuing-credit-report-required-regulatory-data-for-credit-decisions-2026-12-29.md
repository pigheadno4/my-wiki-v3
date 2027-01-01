<!-- Source URL: https://docs.stripe.com/issuing/credit/report-required-regulatory-data-for-credit-decisions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Report required regulatory data for credit decisions

Learn how to report required regulatory data for credit decisions if your platform is subject to additional reporting for credit programs.

Certain platforms that use the [CreditUnderwritingRecord API](https://docs.stripe.com/api/issuing/credit_underwriting_record.md) are subject to additional required regulatory reporting that’s mandated by regulators. If your platform is subject to this reporting, you must upload a file containing the necessary regulatory reporting data to Stripe’s [Files API](https://docs.stripe.com/api/files.md), then include the uploaded file’s ID in your request to report a credit decision to the CreditUnderwritingRecord API. You must provide a `regulatory_reporting_file` at these endpoints:

- [Application-based credit decisions](https://docs.stripe.com/api/issuing/credit_underwriting_record_api/report_decision.md)
- [Proactive credit decisions](https://docs.stripe.com/api/issuing/credit_underwriting_record_api/create_from_proactive_review.md)
- (Optional, unless you’re correcting previously reported data) [Corrections to existing credit decisions](https://docs.stripe.com/api/issuing/credit_underwriting_record_api/correct.md)

## Upload regulatory data to the Files API 

The [Files API](https://docs.stripe.com/api/files/create.md) allows you to upload files to Stripe’s servers and specify a purpose (in this case, `issuing_regulatory_reporting`). You must upload the file as a JSON file with this schema:

```json
{
  "connect_account_id": "{{CONNECTED_ACCOUNT_ID}}",
  "required_regulatory_reporting": {
    "marketing_channel": "email",
    "digital_native": true,
    "mailing_list_size": 12000,
    ... // and so forth where each key/value pair is a required reporting field and its value
  }
}
```

## Fields that your platform is subject to report 

#### Testing

Looks like your platform is not configured to require additional regulatory reporting. If this is a mistake, please contact support.

#### Live

Looks like your platform is not configured to require additional regulatory reporting. If this is a mistake, please contact support.
