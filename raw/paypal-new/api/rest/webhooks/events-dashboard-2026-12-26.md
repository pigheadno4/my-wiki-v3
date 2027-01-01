<!-- Source URL: https://developer.paypal.com/api/rest/webhooks/events-dashboard.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Webhooks Events dashboard
---

# Webhooks Events dashboard (/api/rest/webhooks/events-dashboard)



Use the Webhooks Events dashboard to perform these tasks for your sandbox and live apps:

* List webhook events by app. Filter this list by date range, resource, and event type.
* Show status and details for an event.
* Resend an event notification.

> **Info:** **Note:** You can also use the Webhooks API to [list event notifications](/api/webhooks/v1/webhooks-events-list).

## To access the dashboard [#to-access-the-dashboard]

1. Go to either the [Live Webhooks Events](/dashboard/webhooks/live) dashboard or the [Sandbox Webhooks Events](/dashboard/webhooks/sandbox) dashboard.

2. Click **Log into Dashboard**.

3. From the drop-down list, select the app for which to view webhook events.

4. Optionally, you can filter the list of webhook events by:

   * Date range. The range must be in the last 30 days.
   * A resource. Specify the ID for a sale, authorization, or other resource.
   * An event. From the drop-down list, select a specific or all events.

     The dashboard shows events for the app, date range, resource, and event or events.

5. On the Webhooks Events page, you can:

View the status for events

Received events show a green check mark. Pending events show a yellow
exclamation point.

Resend a notification

Click 

**Resend**

 next to any webhook event in the list.

Navigate the results pages

Click the arrows adjacent to the page number at the bottom of the page.

View event details

Click an event. Details include event ID, resource type, and summary.
