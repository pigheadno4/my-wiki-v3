<!-- Source URL: https://docs.stripe.com/api/climate/supplier/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Climate supplier object

### The Climate supplier object

```json
{
  "id": "climsup_charm_industrial",
  "object": "climate.supplier",
  "info_url": "https://frontierclimate.com/portfolio/charm-industrial",
  "livemode": false,
  "locations": [
    {
      "city": "San Francisco",
      "country": "US",
      "latitude": 37.7749,
      "longitude": -122.4194,
      "region": "CA"
    }
  ],
  "name": "Charm Industrial",
  "removal_pathway": "biomass_carbon_removal_and_storage"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "climate.supplier")
  String representing the object’s type. Objects of the same type share the same value.

- `info_url` (string)
  Link to a webpage to learn more about the supplier.

- `livemode` (boolean)
  Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.

- [`locations`](https://docs.stripe.com/api/climate/supplier/object.md?query=locations) (array of objects)
  The locations in which this supplier operates.

- `name` (string)
  Name of this carbon removal supplier.

- `removal_pathway` (enum)
  The scientific pathway used for carbon removal.
Possible enum values:
  - `biomass_carbon_removal_and_storage`
    Biomass carbon removal and storage

  - `direct_air_capture`
    Direct air capture

  - `enhanced_weathering`
    Enhanced weathering

  - `marine_carbon_removal`
    Marine carbon removal
