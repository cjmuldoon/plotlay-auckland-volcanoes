# Auckland's 53 volcanoes

The 53 volcanic centres of the Auckland Volcanic Field, with the people and homes within 1, 2 and 5 km of each vent from the 2023 Census. **Live version, with the video:** [getplotlay.com/showcase/auckland-volcanoes](https://www.getplotlay.com/showcase/auckland-volcanoes/)

![The Auckland Volcanic Field in Plotlay's 3D view: each cone in pale grey rock outlined in red-orange at its foot, the biggest named, the land within 1, 2 and 5 km of a vent shaded orange to brown](visuals/hero_16x9.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=auckland-volcanoes&as=client)

## The numbers

About 596,000 people, 36% of the Auckland region's 1,656,486, live within 2 km of one of the 53 vents. About 1,010,000 (61%) live within 5 km and about 241,000 within 1 km. Rangitoto, the youngest, first erupted about 600 years ago; its summit stands 259 m above the sea in LINZ's LiDAR.

| Within | People | Dwellings |
|---|---:|---:|
| 1 km of a vent | 240,645 | 97,500 |
| 2 km | 595,980 | 227,454 |
| 5 km | 1,010,298 | 367,887 |

The vents with the most people within 2 km (they overlap: an SA1 near two vents counts for both):

| Volcanic centre | Within 1 km | 2 km | 5 km |
|---|---:|---:|---:|
| Grafton | 11,442 | 60,090 | 204,198 |
| Pukekawa (Auckland Domain) | 11,868 | 55,410 | 189,318 |
| Albert Park | 31,065 | 54,054 | 172,686 |
| Ōwairaka / Te Ahi-kā-a-Rakataura / Mount Albert | 10,554 | 45,033 | 227,055 |
| Te Tātua-a-Riukiuta (Three Kings) | 11,037 | 43,377 | 220,110 |
| Maungawhau / Mount Eden | 9,984 | 43,200 | 240,987 |
| Te Pou Hawaiki | 9,237 | 42,057 | 253,515 |
| Puketāpapa / Pukewīwī / Mount Roskill | 8,052 | 41,340 | 191,382 |

![Rangitoto from the Hauraki Gulf](visuals/rangitoto_16x9.jpg)

![The isthmus cones among the houses](visuals/isthmus_16x9.jpg)

![Māngere and the Manukau Harbour](visuals/south_16x9.jpg)

![The report card](visuals/report_4x5.jpg)

In these pictures the ground is drawn 3 times taller than it is (heights x3), so the cones read from far back. The heights in the data are true.

## How it was made

1. **The vents.** The 53 centres in Hopkins and others (2021), as tabled on Wikipedia (the article Auckland volcanic field), each placed on its OpenStreetMap `natural=volcano` point (Hampton Park and the Puhinui craters, which have none, at the middle of Auckland Council's Outstanding Natural Feature outline), with the official New Zealand Gazetteer names and macrons.
2. **The people.** `scripts/fetch.py` downloads the 2023 Census usually resident people and dwellings for every statistical area 1 (SA1) round the field from Stats NZ, into `raw/`.
3. **The counts.** In Plotlay, the vents as a data layer, Analyse > Buffers at 1, 2 and 5 km round each, then a roll-up of the SA1s inside each buffer (each SA1 counted where its centre falls). The bands in `data/bands.geojson` are the buffers merged, for the totals within any vent. Through Plotlay's connector an AI agent does the same with `buffer_shapes` and `edit_data_table` (a roll-up in `add_calcs`).
4. **The heights.** The highest ground within 300 m of each vent, read from Toitū Te Whenua LINZ's 1 m LiDAR elevation model. Plotlay reads it straight from LINZ's open files (Value maps > Ground heights here; the connector's `add_raster` with `terrain: true`).
5. **The check.** `python scripts/check.py` recounts every total from the SA1s and the bands, and each vent's counts against a straight-line distance.

## What's here

| File | What |
|---|---|
| [`data/volcanoes.csv`](data/volcanoes.csv) | The 53 centres: `key`, `name`, `lat`, `lng`, `age` (as Hopkins and others give it), `age_ka` (thousand years, a number for sorting and colour), `summit_m`, `people_1km` to `people_5km`, `dwellings_1km` to `dwellings_5km`, `vent` (where the point came from) |
| [`data/volcanoes.geojson`](data/volcanoes.geojson) | The same as points |
| [`data/bands.geojson`](data/bands.geojson) | The land within 1 km (`B1`), 1 to 2 km (`B2`) and 2 to 5 km (`B5`) of the nearest vent, with the people and dwellings in each band and within each distance |
| [`data/cones.geojson`](data/cones.geojson) | Each cone's foot as an outline, traced on the LINZ 1 m LiDAR from its top out along 72 lines to where the hillside levels out under 5 degrees (Rangitoto's to its shore), with its relief in metres. An outline to draw the cone by, not a geological boundary; vents with under 12 m of relief (Lake Pupuke and the maars) have none |
| [`data/summary.json`](data/summary.json) | The totals and shares on the page |
| [`raw/statsnz-sa1-2023-auckland-field.csv`](raw/statsnz-sa1-2023-auckland-field.csv) | Every SA1 round the field: its centre, people and dwellings |
| [`powerbi/README.md`](powerbi/README.md) | Using the tables in Power BI |

## Read it carefully

- This is not a hazard forecast or a risk assessment. It shows where the existing vents are and who lives near them. The next eruption in the field is expected at a new vent. For hazard and readiness, see Auckland Emergency Management and GNS Science.
- Distances are straight lines from one point for each centre. Some centres are several vents or a wide crater.
- People and dwellings are the 2023 Census by SA1, each counted where its centre falls. Stats NZ randomly rounds counts to a multiple of 3; counts it holds back are taken as 0.
- The counts for each vent overlap; the totals within any vent count each SA1 once.
- Ages are from Hopkins and others (2021), as tabled on Wikipedia. Some are minimum ages (`130+`) and two centres are undated.
- Heights are LINZ's bare-earth model in metres above NZVD2016. For a wide crater or a lake the highest ground within 300 m can be the floor or the water (Lake Pupuke: 5 m); for a quarried cone, what is left.

## Sources

- Vents: (c) OpenStreetMap contributors, ODbL; Auckland Council Outstanding Natural Features overlay, CC BY 4.0.
- Ages: Hopkins, J.L. and others (2021), Auckland Volcanic Field magmatism, volcanism, and hazard: a review, New Zealand Journal of Geology and Geophysics 64 (2-3), 213-234, as tabled on Wikipedia (https://en.wikipedia.org/wiki/Auckland_volcanic_field). Rangitoto: GNS Science.
- Names: New Zealand Gazetteer, Toitū Te Whenua LINZ, CC BY 4.0.
- Heights: Toitū Te Whenua LINZ, New Zealand LiDAR 1 m DEM, CC BY 4.0.
- People and dwellings: Stats NZ, 2023 Census by SA1, CC BY 4.0.
- Base map in the pictures: (c) OpenStreetMap contributors, ODbL, through Protomaps tiles.

Made with [Plotlay](https://www.getplotlay.com). See NOTICE for licences.
