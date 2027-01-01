<!-- Source URL: https://developer.paypal.com/api/rest/troubleshooting/rest_resource_not_found.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Resource not found
---

# Resource not found (/api/rest/troubleshooting/rest_resource_not_found)



The specified resource does not exist. The following issues may return from a RESOURCE\_NOT\_FOUND error.

> **Info:** **Note:** If an issue persists or if you have further questions, you can reach out to
> [paypal-techsupport.com](https://www.paypal-techsupport.com).

## INVALID\_RESOURCE\_ID [#invalid_resource_id]

Returns from the Payments v1 or Orders v2 APIs.

Cause

Incorrect resource ID: The resource ID provided may be incorrect or
malformed, leading to an inability to locate the resource.

Non-existent resource ID: The resource ID specified in the API request
does not exist in the system.

Insufficient privileges: The API caller does not have the necessary
permissions to access the specified resource.

Impact

The payment is declined, and the payment is not processed. This can lead
to delays in completing the purchase.

Resolution

Verify resource ID: Ensure that the resource ID provided in the API
request is correct and exists in the system. Double-check for any
typos or incorrect formatting.

Review permissions: Ensure that the API caller has the necessary
permissions to access the specified resource. Update the permissions
if necessary to grant the required access.
