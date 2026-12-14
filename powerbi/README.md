# The volcanoes in Power BI

Two tables and one map file:

- `data/volcanoes.csv`: one row per volcanic centre, with its point (`lat`, `lng`), age, height and the people and dwellings within 1, 2 and 5 km.
- `raw/statsnz-sa1-2023-auckland-field.csv`: every SA1 round the field, with its centre, people and dwellings.
- `data/bands.geojson`: the land within 1, 2 and 5 km of a vent, for a map layer.

## Load it

1. **Get data, Text/CSV**, pick `data/volcanoes.csv` (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-auckland-volcanoes/main/data/volcanoes.csv`). In Power Query set `lat`, `lng`, `age_ka` and `summit_m` to Decimal number and the `people_` and `dwellings_` columns to Whole number.
2. Add an **Azure Maps** visual: `lat` in Latitude, `lng` in Longitude, `name` in Tooltips, `people_2km` in Size. Add `data/bands.geojson` as a **Reference layer** to show the bands.

## Measures

```
Vents = COUNTROWS ( volcanoes )
Youngest (thousand years) = MIN ( volcanoes[age_ka] )
Most people within 2 km = MAX ( volcanoes[people_2km] )
```

Don't add up `people_2km` across vents for a total: vents close together share their neighbours. The totals within any vent (595,980 within 2 km) are in `data/summary.json` and the bands.
