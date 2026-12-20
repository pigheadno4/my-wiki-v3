<!-- Source URL: https://docs.stripe.com/api/v2/meter-event-streams -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Meter Event Streams

## Endpoints

### Create a Meter Event Stream Authentication Session

- [POST /v2/billing/meter_event_session](https://docs.stripe.com/api/v2/meter-event-streams/meter-event-sessions/create.md)

### Create a Meter Event with asynchronous validation

- [POST /v2/billing/meter_event_stream](https://docs.stripe.com/api/v2/billing/meter-event-sessions/create-async.md)

You can send a higher-throughput of meter events using meter event streams. For this flow, you must first create a meter event session, which provides you with a session token. You can then create meter events through the meter event stream endpoint, using the session token for authentication. The session tokens are short-lived and you need to create a new meter event session when the token expires.
