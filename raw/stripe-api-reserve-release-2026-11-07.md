<!-- Source URL: https://docs.stripe.com/api/reserve/release -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Reserve Releases

## Endpoints

### Create a ReserveRelease

- [POST /v1/reserve/releases](https://docs.stripe.com/api/reserve/release/create.md)

### Update a ReserveRelease

- [POST /v1/reserve/releases/:id](https://docs.stripe.com/api/reserve/release/update.md)

### Retrieve a ReserveRelease

- [GET /v1/reserve/releases/:id](https://docs.stripe.com/api/reserve/release/retrieve.md)

### List ReserveReleases

- [GET /v1/reserve/releases](https://docs.stripe.com/api/reserve/release/list.md)

## Events

- `reserve.release.created`
Occurs when a reserve release is created.

ReserveReleases represent the release of funds from a ReserveHold.
