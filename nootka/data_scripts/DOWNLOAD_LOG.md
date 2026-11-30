# Download log — Nootka Street forest section (E 14th–E 16th Ave)

Site: Nootka Street, Vancouver, between East 14th Avenue and East 16th Avenue
(the forest section of Viola Zhao's Story Editor v2 test site).

Download date: 2026-11-22 21:19 MST (UTC-0700)

This package contains only locally saved extracts. Nothing here was published,
emailed or pushed to a remote repository.

Licences: City of Vancouver datasets are released under the
[Open Government Licence – Vancouver](https://opendata.vancouver.ca/pages/licence/).
Climate data are from Environment and Climate Change Canada. Cite the source
datasets if these files are used in the project or in application materials.

Coordinate reference systems: source City geometries are WGS 84 (EPSG:4326).
All buffers and length measurements were computed in NAD83 / UTM zone 10N
(EPSG:26910). Saved GeoJSON files are in EPSG:4326.

## How the study segment was defined

1. Intersection points were read from the City of Vancouver *Street intersections*
   dataset (`street-intersections`).
2. The north end is **E 14th Ave and Nootka St**
   (49.257197 N, -123.041567 W).
3. *Street intersections* contains **two** points for E 16th Ave and Nootka St,
   about 21.1 m apart:
   - E 16TH AV AND NOOTKA ST at 49.255588 N, -123.041582 W
   - NOOTKA ST AND E 16TH AV at 49.255398 N, -123.041583 W
   The south end of the segment is the **southern** of the two, so the whole
   16th Avenue crossing is included. This looks like a wide or offset
   intersection rather than two different streets; it is recorded here as a
   caveat, not corrected.
4. Official *Public streets* (`public-streets`) centreline segments named
   `NOOTKA ST` were merged in EPSG:26910. The segment is the substring of that
   centreline between the snapped E 14th and southern E 16th intersection
   points (snap distances 0.00 m and 0.00 m).
5. Segment length: **200.1 m**.
6. A **100 m** buffer of that centreline was used to select public trees.
7. A **50 m** buffer of the same centreline was used for streets, parcels,
   1 m contours, water distribution mains and sewer mains.
8. Point layers were selected with a "within" test. Line and polygon layers
   were selected if they intersected the 50 m buffer, then **clipped** to it
   so that the saved geometry stops at the buffer boundary. A feature that
   only just crosses the buffer is therefore present, but only the part inside
   50 m is stored.

Study-area files:

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `study_area/nootka_segment_e14_e16.geojson` | 1 | 875 | `c030afff2bb3eb200467e5f4eaa30f3d56062a4a41d37b852bfa8d21cad5f1d7` | Nootka St centreline substring |
| `study_area/buffer_100m.geojson` | 1 | 4104 | `68cba811b6d8752f2fefcacdf43b58a3c09e118d38792293c655f75cca42761b` | 100 m buffer, EPSG:4326 |
| `study_area/buffer_50m.geojson` | 1 | 4116 | `9458200daaaf671529309a1c65e248bdfa49ddd96d2095a042c891e61e6aa64f` | 50 m buffer, EPSG:4326 |
| `study_area/intersections_e14_e15_e16.geojson` | 4 | 1610 | `452eabdbb6793f52b474e7a45f76d121d052a1ac9047794830a242b0cfaf0f0d` | E 14th, E 15th and both E 16th points |

## 1. Public trees (within 100 m)

- Dataset: **Public trees** (`public-trees`)
- Catalogue: https://opendata.vancouver.ca/explore/dataset/public-trees/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/public-trees
- Dataset last modified (portal, converted to America/Whitehorse): 2026-11-16 07:49 MST (UTC-0700)
- City-wide record count at download: 184074
- Licence: Open Government Licence - Vancouver
- Server-side prefilter: `within_distance(geom, geom'POINT(-123.041575 49.256297)', 350m)` (559 records), then a precise "within 100 m of the segment" test in EPSG:26910.
- Records kept: **112**
- Official fields published on the portal today: asset_id, address, common_name, genus_name, species_name, cultivar_name, height_m, diameter_cm, local_area, geom, geo_point_2d

**Caveat — planting date is not in the current portal schema.** The brief asked to keep `date_planted` (and a height range). On the download date the `public-trees` dataset published these attribute fields: `asset_id`, `address`, `common_name`, `genus_name`, `species_name`, `cultivar_name`, `height_m`, `diameter_cm`, `local_area`, plus `geom` and `geo_point_2d`. There is no `date_planted` field, and height is a single value in metres (`height_m`), not a range. Diameter at breast height is `diameter_cm`. A former or third-party schema that listed `date_planted` does not match the live dataset. No substitute field was invented. All currently published fields were kept.

Common names of the trees in the 100 m extract: BOWHALL RED MAPLE (16), KWANZAN FLOWERING CHERRY (14), KATSURA TREE (11), REDBUD CRABAPPLE (9), GOLDENRAIN TREE (8), GOLDEN WHITEBEAM (8), EASTERN REDBUD (7), TREE LILAC (4), EDDIES WHITE WONDER DOGWOOD (3), PISSARD PLUM (3), BLACK COTTONWOOD (3), HEDGE MAPLE (3), PACIFIC DOGWOOD (3), LAVALLEI HYBRID HAWTHORN (2), RED CAUCASIAN MAPLE (2), PERSIAN IRONWOOD (2), AKEBONO FLOWERING CHERRY (2), JAPANESE FLOWERING CRABAPPLE (2), COLUMNAR NORWAY MAPLE (1), FLOWERING ASH (1), PURPLE HAZE PLUM (1), AUTUMN FLAME RED MAPLE (1), COLORADO SPRUCE (1), TOBA HAWTHORN (1), ENGLISH OAK (1), LILAC SPECIES (1), COMMON HACKBERRY (1), SAUCER MAGNOLIA (1).

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `trees/public_trees_nootka_100m.geojson` | 112 | 57858 | `bc8485995d167c60cec440c02eecb2b4f73ea14a5a18d7929a2096ae10579d26` | All published fields + longitude, latitude |
| `trees/public_trees_nootka_100m.csv` | 112 | 24605 | `5f258c32c112acb33800a5389e59b2d712ff1f004bbeb8b0a9c2ca35354e659f` | Same records; includes longitude, latitude, geometry_wkt |

Private trees are not in this inventory. Attributes may be several years old;
the portal states that some attributes are updated only infrequently. A 0
height or diameter should be read as "no measurement", not as a living tree
of size zero, unless a field note says otherwise. The portal also notes that
records without coordinates are omitted.

## 2. ECCC historical daily climate, Vancouver International Airport

See `climate/STATIONS_NOTE.md` for coverage, overlap, gaps and missing-value
counts. Station IDs were verified against the official inventory dated
Modified Date: 2026-11-17 16:31 MST (UTC-0700) (source stamp: 2026-11-17 23:31 UTC).

Bulk URL pattern (one request per year):

`https://climate.weather.gc.ca/climate_data/bulk_data_e.html?format=csv&stationID={889\|51442}&Year={year}&Month=1&Day=1&timeframe=2&submit=Download+Data`

Requested window: 1990-01-01 to 2026-11-22. Max temperature, min
temperature and total precipitation are present; all other columns returned
by ECCC were also kept. The station change is adjacent and has no overlapping
observation days: Climate ID 1108447 ends on 2013-06-12 and Climate ID 1108395
begins on 2013-06-13. Missing-value counts in each CSV include blank rows
outside that operating window (the rest of calendar 2013, and 2026-11-22);
operating-window counts are given in `climate/STATIONS_NOTE.md`.

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `climate/vancouver_intl_a_1108447_station889_daily_1990-2013.csv` | 8766 | 1016684 | `39e21464fe20c28c027faf070fdb2fd9d1a97a29fe7c7ca427eb4fc9cdcb1857` | Climate ID 1108447, Station ID 889; rows 1990-01-01 to 2013-12-31 |
| `climate/vancouver_intl_a_1108395_station51442_daily_2013-2026.csv` | 5074 | 579215 | `de3d80ce83264280735965b5ad0618e3280c12bcb16b9abb5adfde78123cf341` | Climate ID 1108395, Station ID 51442; rows 2013-01-01 to 2026-11-22 |
| `climate/STATIONS_NOTE.md` | — | 7452 | `93a193084e7e5bdcf847f94f50174761742137b9cf6d05059e32668e174c0656` | Coverage, overlap, gaps, missing counts |
| `climate/Station_Inventory_YVR_excerpt.csv` | 2 | 528 | `a48ecdb0eb07ec1addf5e334280891aae8b51dbe950023357e8c02ebe19153bb` | Inventory rows for Climate ID 1108447 and 1108395 only |
| `climate/Station_Inventory_EN.csv` | 8637 | 1309532 | `737270bbfe956101a97b90e2a77fa76f0a0f8313e453d4f8cfdd67ed5a6c1622` | Full official inventory; Modified Date: 2026-11-17 16:31 MST (UTC-0700) (source stamp: 2026-11-17 23:31 UTC) |

## 3. City of Vancouver layers within 50 m of the segment

Each dataset below was taken from the official catalogue
(opendata.vancouver.ca, Opendatasoft API v2.1). Features were prefiltered
with `within_distance(..., 250m)`, then clipped or selected
against the 50 m buffer in EPSG:26910.

### Public streets (`public-streets`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/public-streets/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/public-streets
- Dataset last modified (America/Whitehorse): 2026-11-02 06:32 MST (UTC-0700)
- City-wide record count at download: 17073
- Licence: Open Government Licence - Vancouver
- Official fields: geom, hblock, streetuse, geo_point_2d
- Filter: intersects_clip the 50 m buffer (geometries clipped to the buffer)
- Records kept: **16** (from 47 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `streets/public_streets_nootka_50m.geojson` | 16 | 5423 | `26a23b88f34cd99996cd1d088caa763ad527af06123857289d9f7a2456a554c7` |  |

### Street intersections (`street-intersections`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/street-intersections/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/street-intersections
- Dataset last modified (America/Whitehorse): 2026-07-27 06:35 MST (UTC-0700)
- City-wide record count at download: 6125
- Licence: Open Government Licence - Vancouver
- Official fields: at_street, on_street, xstreet, geom, geo_local_area, geo_point_2d
- Filter: within the 50 m buffer
- Records kept: **4** (from 14 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `streets/street_intersections_nootka_50m.geojson` | 4 | 1755 | `3b3abe463513bb70a1049534bd5faa799b17c3c1dadc0907d2d22b56eebc54fa` |  |

### Right-of-way widths (`right-of-way-widths`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/right-of-way-widths/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/right-of-way-widths
- Dataset last modified (America/Whitehorse): 2026-11-09 06:32 MST (UTC-0700)
- City-wide record count at download: 26868
- Licence: Open Government Licence - Vancouver
- Official fields: geom, width, geo_point_2d
- Filter: within the 50 m buffer
- Records kept: **12** (from 51 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `streets/right_of_way_widths_nootka_50m.geojson` | 12 | 3656 | `60ddbdccad4fe8902ff001463ba912bc6582681688d81569cd93329246501e41` |  |

**Caveat:** *Right-of-way widths* is published as **points**, each with a `width` attribute (legal property-line-to-property-line width of the City-owned road, not curb-to-curb pavement). It is not a polygon right-of-way layer. *Public streets* provides the centreline. Both were kept, as both were named in the brief.

**Caveat — mixed or unlabelled units in `width`:** the 12 site values are 20, 20, 20, 20, 20, 66, 66, 66, 66, 76, 76 and 92.79, with no unit in the field. Vancouver residential rights-of-way are commonly 66 feet (about 20.1 m), and a city-wide sample from the same dataset included the string `16(m)`. The numbers 20 and 66 therefore likely mix metres and feet. The values were left exactly as published; they were not converted.

### Property parcel polygons (`property-parcel-polygons`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/property-parcel-polygons/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/property-parcel-polygons
- Dataset last modified (America/Whitehorse): 2026-11-16 06:34 MST (UTC-0700)
- City-wide record count at download: 99679
- Licence: Open Government Licence - Vancouver
- Official fields: civic_number, streetname, tax_coord, site_id, geom, geo_point_2d
- Filter: intersects_clip the 50 m buffer (geometries clipped to the buffer)
- Records kept: **38** (from 264 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `parcels/property_parcel_polygons_nootka_50m.geojson` | 38 | 23418 | `fc38fe5e00dc8ed5a7943054215ee86b812fd0a7801c6928412d3e43f55155b2` |  |

### Elevation contour lines - 1-metre contours (`elevation-contour-lines-1-metre-contours`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/elevation-contour-lines-1-metre-contours/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/elevation-contour-lines-1-metre-contours
- Dataset last modified (America/Whitehorse): 2019-05-22 09:09 PDT (UTC-0700)
- City-wide record count at download: 5929
- Licence: Open Government Licence - Vancouver
- Official fields: elevation, geom, geo_point_2d
- Filter: intersects_clip the 50 m buffer (geometries clipped to the buffer)
- Records kept: **25** (from 36 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `elevation/elevation_contour_lines_1m_nootka_50m.geojson` | 25 | 64665 | `76277dbd62e88e7724962036e4222681eed6f7f068ee94cd9c5e71d443fca37f` |  |

### Water distribution mains (`water-distribution-mains`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/water-distribution-mains/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/water-distribution-mains
- Dataset last modified (America/Whitehorse): 2026-11-16 06:35 MST (UTC-0700)
- City-wide record count at download: 67870
- Licence: Open Government Licence - Vancouver
- Official fields: geom, diameter_mm, installation_date, lining_material, material, geo_point_2d
- Filter: intersects_clip the 50 m buffer (geometries clipped to the buffer)
- Records kept: **22** (from 120 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `utilities/water_distribution_mains_nootka_50m.geojson` | 22 | 8433 | `1f81316ac7570070eecc63bdefdd86d6bf9ec6dea5ed2efd48c61fb68f6bf6af` |  |

### Sewer mains (`sewer-mains`)

- Catalogue: https://opendata.vancouver.ca/explore/dataset/sewer-mains/information/
- API: https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/sewer-mains
- Dataset last modified (America/Whitehorse): 2026-11-16 06:33 MST (UTC-0700)
- City-wide record count at download: 39926
- Licence: Open Government Licence - Vancouver
- Official fields: effluent_type, material, geom, geo_point_2d
- Filter: intersects_clip the 50 m buffer (geometries clipped to the buffer)
- Records kept: **35** (from 153 prefiltered records)

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `utilities/sewer_mains_nootka_50m.geojson` | 35 | 12078 | `b5b87427c83dfc1400f07001888e26eac5959615bea7501b859cb9835470fcdb` |  |

## Datasets that were published and used

Water distribution mains (`water-distribution-mains`) and sewer mains
(`sewer-mains`) **are published** on the City of Vancouver Open Data portal
and were downloaded and clipped as requested. No substitute was used.

Related datasets exist in the same catalogue but were **not** downloaded,
because they were not the layers named in the brief and the brief says not
to substitute something else:

- `water-transmission-mains`
- `abandoned-water-mains`
- `dedicated-fire-protection-systems-dfps-water-mains`
- `gvrd-sewer-trunk-mains`
- `water-hydrants`, `water-control-valves`, `sewer-manholes`, `sewer-catch-basins`
- `non-city-streets`, `one-way-streets`
- other elevation products (`elevation-contour-lines-2-metre-contours`,
  `elevation-contour-lines-10-metre-contours`, `digital-elevation-model`,
  `elevation-points`)

No requested layer was missing from the catalogue on the download date.

## Overview map

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
| `maps/nootka_overview.png` | — | 327819 | `784568cd848b073e50f9795d9bfaf89e529dca1614280bf98b2db527105aaf0e` | Trees, parcels, 1 m contours, centrelines, buffers |

The map is a sanity check, not a publication figure. It is drawn in EPSG:26910.
Tree markers are sized by `diameter_cm` when that value is present.

## Intermediate files

Prefiltered (unclipped) GeoJSON extracts used during processing are in
`study_area/_raw_prefilter/`. They are larger than the site clips and are kept
only as a processing record.

## Script

The download and clip steps were run with
`scripts/download_nootka_data.py` on this machine, using the City of Vancouver
Opendatasoft Explore API v2.1 and the ECCC bulk CSV endpoint. Re-running the
script will contact those services again and may produce different counts if
the source datasets have been updated.

## Caveats (summary)

- Public trees: no `date_planted` field, and no height range, in the live
  schema on the download date. Private trees are absent.
- Two official intersection points exist at E 16th Ave and Nootka St; the
  segment uses the southern one as its end.
- Right-of-way widths are points, not polygons, and the `width` values appear to mix feet and metres with no unit label (see that section).
- Line and polygon layers are clipped to the 50 m buffer, so geometries do
  not extend to their full city-wide length.
- The 2013 climate handover is a station change (see `climate/STATIONS_NOTE.md`).
- Tree attributes and some engineering layers may lag the current site condition.
- This package has not been published or sent anywhere.
