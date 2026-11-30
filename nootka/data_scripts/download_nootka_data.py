#!/usr/bin/env python3
"""Download and clip open data for the Nootka Street forest section
(E 14th Ave to E 16th Ave, Vancouver) used in Story Editor v2.

Outputs are written under /workspace/nootka-data/.
This script is a record of how the files were produced; it is not published.
"""

from __future__ import annotations

import hashlib
import json
import time
import warnings
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import requests
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from pyproj import CRS
from shapely.geometry import LineString, Point, mapping, shape
from shapely.ops import linemerge, unary_union

try:
    from shapely import substring
except ImportError:  # pragma: no cover
    from shapely.ops import substring

ROOT = Path("/workspace/nootka-data")
TZ = ZoneInfo("America/Whitehorse")
NOW = datetime.now(TZ)
TODAY = NOW.date()
DOWNLOAD_DATE = NOW.strftime("%Y-%m-%d")
DOWNLOAD_DATETIME = NOW.strftime("%Y-%m-%d %H:%M %Z (UTC%z)")

COV_BASE = "https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets"
COV_EXPLORE = "https://opendata.vancouver.ca/explore/dataset/{id}/information/"
ECCC_BULK = "https://climate.weather.gc.ca/climate_data/bulk_data_e.html"
ECCC_INVENTORY_URL = (
    "https://collaboration.cmc.ec.gc.ca/cmc/climate/"
    "Get_More_Data_Plus_de_donnees/Station%20Inventory%20EN.csv"
)
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": UA, "Accept": "*/*"})

CRS_WGS84 = "EPSG:4326"
CRS_UTM = "EPSG:26910"  # NAD83 / UTM zone 10N

# Mid-segment point used only for a generous server-side prefilter.
# Precise clips are done locally in EPSG:26910.
PREFILTER_POINT = "POINT(-123.041575 49.256297)"  # roughly mid E14–E16
PREFILTER_TREES_M = "350m"  # generous; 100 m buffer of a ~200 m segment
PREFILTER_SITE_M = "250m"   # generous; 50 m buffer of the same segment


def utc_to_local(iso: str | None) -> str:
    if not iso:
        return "unknown"
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        return dt.astimezone(TZ).strftime("%Y-%m-%d %H:%M %Z (UTC%z)")
    except Exception:
        return iso


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def get_json(url: str, params: dict | None = None, timeout: int = 120) -> dict:
    r = SESSION.get(url, params=params, timeout=timeout)
    r.raise_for_status()
    return r.json()


def dataset_meta(dataset_id: str) -> dict:
    d = get_json(f"{COV_BASE}/{dataset_id}")
    meta = (d.get("metas") or {}).get("default") or {}
    fields = d.get("fields") or []
    return {
        "dataset_id": dataset_id,
        "title": meta.get("title"),
        "records_count": meta.get("records_count"),
        "modified": meta.get("modified"),
        "modified_local": utc_to_local(meta.get("modified")),
        "license": meta.get("license"),
        "fields": [(f.get("name"), f.get("type"), f.get("label")) for f in fields],
        "explore_url": COV_EXPLORE.format(id=dataset_id),
        "api_dataset_url": f"{COV_BASE}/{dataset_id}",
    }


def export_geojson(dataset_id: str, where: str | None, dest: Path) -> Path:
    params = {"timezone": "UTC"}
    if where:
        params["where"] = where
    url = f"{COV_BASE}/{dataset_id}/exports/geojson"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with SESSION.get(url, params=params, timeout=300, stream=True) as r:
        r.raise_for_status()
        with dest.open("wb") as f:
            for chunk in r.iter_content(1024 * 256):
                if chunk:
                    f.write(chunk)
    return dest


def records_all(dataset_id: str, where: str) -> list[dict]:
    """Paginated records (used for small intersection queries)."""
    out: list[dict] = []
    offset = 0
    while True:
        d = get_json(
            f"{COV_BASE}/{dataset_id}/records",
            params={"limit": 100, "offset": offset, "where": where},
        )
        batch = d.get("results") or []
        out.extend(batch)
        if len(out) >= d.get("total_count", 0) or not batch:
            break
        offset += 100
    return out


def gdf_from_records(records: list[dict], geom_field: str = "geom") -> gpd.GeoDataFrame:
    rows = []
    for rec in records:
        geom = rec.get(geom_field)
        if isinstance(geom, dict) and geom.get("type") == "Feature":
            shp = shape(geom["geometry"]) if geom.get("geometry") else None
        elif isinstance(geom, dict) and geom.get("type"):
            shp = shape(geom)
        else:
            shp = None
        props = {k: v for k, v in rec.items() if k not in (geom_field, "geo_point_2d")}
        # flatten geo_point_2d if present
        gpt = rec.get("geo_point_2d")
        if isinstance(gpt, dict):
            props["lon"] = gpt.get("lon")
            props["lat"] = gpt.get("lat")
        rows.append({"geometry": shp, **props})
    return gpd.GeoDataFrame(rows, geometry="geometry", crs=CRS_WGS84)


def clip_or_select(gdf: gpd.GeoDataFrame, buffer_utm: gpd.GeoSeries | "gpd.GeoDataFrame", how: str) -> gpd.GeoDataFrame:
    """Select features against a projected buffer. Points: within. Lines/polygons: clip."""
    if gdf.empty:
        return gdf
    buf = buffer_utm.iloc[0] if hasattr(buffer_utm, "iloc") else buffer_utm
    utm = gdf.to_crs(CRS_UTM)
    if how == "within":
        sel = utm[utm.within(buf)].copy()
    elif how == "intersects_clip":
        sel = utm[utm.intersects(buf)].copy()
        # Clip geometry to the buffer for site-sized files.
        sel["geometry"] = sel.geometry.intersection(buf)
        # Drop empty after clip
        sel = sel[~sel.geometry.is_empty].copy()
        # intersection can yield GeometryCollection; explode if needed later
    else:
        raise ValueError(how)
    return sel.to_crs(CRS_WGS84)


def save_geojson(gdf: gpd.GeoDataFrame, path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    out = gdf.copy()
    # Drop helper columns that are not source fields if they would confuse, but
    # keep lon/lat when we added them from official coordinates? For clipped
    # layers we keep original attribute columns only plus geometry.
    if out.crs is None:
        out = out.set_crs(CRS_WGS84)
    else:
        out = out.to_crs(CRS_WGS84)
    # GeoJSON can't store some types; convert timestamps/dates to str
    for col in out.columns:
        if col == "geometry":
            continue
        if pd.api.types.is_datetime64_any_dtype(out[col]):
            out[col] = out[col].astype(str)
    out.to_file(path, driver="GeoJSON")
    return len(out)


def main() -> None:
    warnings.filterwarnings("ignore", category=UserWarning)
    log: list[dict] = []
    print(f"Download date: {DOWNLOAD_DATETIME}")

    # ------------------------------------------------------------------
    # 1. Build the Nootka St E 14th–E 16th segment from official centrelines
    # ------------------------------------------------------------------
    print("Fetching street intersections and public streets…")
    ix_where = (
        '(xstreet like "%NOOTKA%" or on_street like "%NOOTKA%" or at_street like "%NOOTKA%")'
        ' and (xstreet like "%14TH%" or xstreet like "%15TH%" or xstreet like "%16TH%"'
        ' or on_street like "%14TH%" or on_street like "%15TH%" or on_street like "%16TH%"'
        ' or at_street like "%14TH%" or at_street like "%15TH%" or at_street like "%16TH%")'
    )
    ix_recs = records_all("street-intersections", ix_where)
    ix = gdf_from_records(ix_recs)
    # Keep only the genuine Nootka × E 14th / 15th / 16th crossings
    def is_target(row) -> bool:
        blob = " ".join(
            str(row.get(c) or "") for c in ("xstreet", "on_street", "at_street")
        ).upper()
        return "NOOTKA" in blob and any(a in blob for a in ("14TH", "15TH", "16TH"))

    ix = ix[ix.apply(is_target, axis=1)].copy()
    # Deduplicate identical coordinates
    ix["coord_key"] = ix.geometry.apply(lambda g: (round(g.x, 7), round(g.y, 7)) if g is not None else None)
    ix = ix.drop_duplicates("coord_key").drop(columns=["coord_key"])

    # Identify ends
    def match_ave(gdf, token):
        mask = gdf.apply(
            lambda r: token in " ".join(str(r.get(c) or "") for c in ("xstreet", "on_street", "at_street")).upper(),
            axis=1,
        )
        return gdf[mask]

    ix14 = match_ave(ix, "14TH")
    ix15 = match_ave(ix, "15TH")
    ix16 = match_ave(ix, "16TH")
    if len(ix14) < 1 or len(ix16) < 1:
        raise RuntimeError(f"Failed to find E 14th/E 16th intersections: 14={len(ix14)} 16={len(ix16)}")

    # If 16th has two points (wide / offset crossing), use the southernmost as the south end
    # so the whole intersection is included, and the official E 14th point as the north end.
    p14 = ix14.sort_values(by="lat", ascending=False).iloc[0]  # northern 14th if several
    p16_south = ix16.sort_values(by="lat", ascending=True).iloc[0]
    p16_north = ix16.sort_values(by="lat", ascending=False).iloc[0]

    # Public streets: all Nootka ST centrelines (exclude "N NOOTKA ST")
    st_recs = records_all("public-streets", 'hblock like "%NOOTKA%"')
    streets_nootka = gdf_from_records(st_recs)
    streets_nootka = streets_nootka[
        streets_nootka["hblock"].fillna("").str.upper().str.contains("NOOTKA ST")
        & ~streets_nootka["hblock"].fillna("").str.upper().str.contains(r"N NOOTKA")
    ].copy()

    # Keep segments that sit between slightly north of 14th and slightly south of 16th
    lat_n = float(p14.geometry.y) + 0.0015  # ~150 m north, to have line to project onto
    lat_s = float(p16_south.geometry.y) - 0.0015
    corridor = streets_nootka[
        streets_nootka.geometry.centroid.y.between(min(lat_s, lat_n), max(lat_s, lat_n))
    ].copy()
    if corridor.empty:
        raise RuntimeError("No public-streets centreline segments found along Nootka E14–E16")

    corridor_utm = corridor.to_crs(CRS_UTM)
    merged = linemerge(unary_union(list(corridor_utm.geometry)))
    if merged.geom_type == "MultiLineString":
        # Pick the longest piece (should be the continuous Nootka centreline)
        merged = max(merged.geoms, key=lambda g: g.length)

    p14_utm = gpd.GeoSeries([p14.geometry], crs=CRS_WGS84).to_crs(CRS_UTM).iloc[0]
    p16_utm = gpd.GeoSeries([p16_south.geometry], crs=CRS_WGS84).to_crs(CRS_UTM).iloc[0]
    d14 = merged.project(p14_utm)
    d16 = merged.project(p16_utm)
    # How far did the official intersection points snap?
    snap14 = merged.interpolate(d14)
    snap16 = merged.interpolate(d16)
    snap14_dist = p14_utm.distance(snap14)
    snap16_dist = p16_utm.distance(snap16)
    segment_utm = substring(merged, min(d14, d16), max(d14, d16))
    if segment_utm is None or segment_utm.is_empty or segment_utm.length < 50:
        raise RuntimeError(f"Segment extraction failed, length={getattr(segment_utm, 'length', None)}")

    segment = gpd.GeoDataFrame(
        [{
            "name": "Nootka Street centreline, E 14th Ave to E 16th Ave (inclusive)",
            "source_dataset": "public-streets",
            "north_end": "E 14TH AV AND NOOTKA ST",
            "south_end": str(p16_south.get("xstreet") or ""),
            "length_m": round(float(segment_utm.length), 2),
            "crs_for_length": CRS_UTM,
        }],
        geometry=[segment_utm],
        crs=CRS_UTM,
    ).to_crs(CRS_WGS84)

    buf100_utm = gpd.GeoDataFrame(geometry=[segment_utm.buffer(100.0)], crs=CRS_UTM)
    buf50_utm = gpd.GeoDataFrame(geometry=[segment_utm.buffer(50.0)], crs=CRS_UTM)
    buf100 = buf100_utm.to_crs(CRS_WGS84)
    buf50 = buf50_utm.to_crs(CRS_WGS84)

    # Intersection points to save
    ix_save = ix.copy()
    ix_save["role"] = ix_save.apply(
        lambda r: (
            "E 14th Ave & Nootka St (north end of segment)"
            if "14TH" in " ".join(str(r.get(c) or "") for c in ("xstreet", "on_street", "at_street")).upper()
            else "E 15th Ave & Nootka St"
            if "15TH" in " ".join(str(r.get(c) or "") for c in ("xstreet", "on_street", "at_street")).upper()
            else "E 16th Ave & Nootka St (south end / crossing)"
        ),
        axis=1,
    )

    n = save_geojson(segment, ROOT / "study_area" / "nootka_segment_e14_e16.geojson")
    save_geojson(buf100.assign(buffer_m=100, of="Nootka St E14–E16 centreline"), ROOT / "study_area" / "buffer_100m.geojson")
    save_geojson(buf50.assign(buffer_m=50, of="Nootka St E14–E16 centreline"), ROOT / "study_area" / "buffer_50m.geojson")
    save_geojson(ix_save, ROOT / "study_area" / "intersections_e14_e15_e16.geojson")

    print(f"  Segment length: {segment_utm.length:.1f} m")
    print(f"  Snap distance 14th: {snap14_dist:.2f} m; 16th south: {snap16_dist:.2f} m")
    print(f"  Two E 16th intersection points: {len(ix16)} (lat {[round(x,6) for x in ix16['lat']]})")

    log.append({
        "section": "study_area",
        "notes": {
            "segment_length_m": round(float(segment_utm.length), 2),
            "crs_used_for_buffering": CRS_UTM,
            "north_end": {
                "xstreet": p14.get("xstreet"),
                "lon": p14.geometry.x,
                "lat": p14.geometry.y,
                "snap_distance_m": round(float(snap14_dist), 3),
            },
            "south_end": {
                "xstreet": p16_south.get("xstreet"),
                "lon": p16_south.geometry.x,
                "lat": p16_south.geometry.y,
                "snap_distance_m": round(float(snap16_dist), 3),
            },
            "e16_intersection_count": int(len(ix16)),
            "e16_points": [
                {"xstreet": r.get("xstreet"), "lon": r.geometry.x, "lat": r.geometry.y}
                for _, r in ix16.iterrows()
            ],
        },
    })

    # ------------------------------------------------------------------
    # 2. City of Vancouver layers
    # ------------------------------------------------------------------
    cov_jobs = [
        {
            "dataset_id": "public-trees",
            "folder": "trees",
            "stem": "public_trees_nootka_100m",
            "buffer": "100",
            "how": "within",
            "also_csv": True,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_TREES_M})",
        },
        {
            "dataset_id": "public-streets",
            "folder": "streets",
            "stem": "public_streets_nootka_50m",
            "buffer": "50",
            "how": "intersects_clip",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
        {
            "dataset_id": "street-intersections",
            "folder": "streets",
            "stem": "street_intersections_nootka_50m",
            "buffer": "50",
            "how": "within",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
        {
            "dataset_id": "right-of-way-widths",
            "folder": "streets",
            "stem": "right_of_way_widths_nootka_50m",
            "buffer": "50",
            "how": "within",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
        {
            "dataset_id": "property-parcel-polygons",
            "folder": "parcels",
            "stem": "property_parcel_polygons_nootka_50m",
            "buffer": "50",
            "how": "intersects_clip",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
        {
            "dataset_id": "elevation-contour-lines-1-metre-contours",
            "folder": "elevation",
            "stem": "elevation_contour_lines_1m_nootka_50m",
            "buffer": "50",
            "how": "intersects_clip",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
        {
            "dataset_id": "water-distribution-mains",
            "folder": "utilities",
            "stem": "water_distribution_mains_nootka_50m",
            "buffer": "50",
            "how": "intersects_clip",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
        {
            "dataset_id": "sewer-mains",
            "folder": "utilities",
            "stem": "sewer_mains_nootka_50m",
            "buffer": "50",
            "how": "intersects_clip",
            "also_csv": False,
            "prefilter": f"within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_SITE_M})",
        },
    ]

    cov_results = []
    raw_dir = ROOT / "study_area" / "_raw_prefilter"
    raw_dir.mkdir(parents=True, exist_ok=True)

    for job in cov_jobs:
        ds = job["dataset_id"]
        print(f"Downloading {ds} …")
        meta = dataset_meta(ds)
        raw_path = raw_dir / f"{ds}_prefilter.geojson"
        export_geojson(ds, job["prefilter"], raw_path)
        gdf = gpd.read_file(raw_path)
        prefilter_n = len(gdf)
        print(f"  prefilter records: {prefilter_n}; official fields: {[f[0] for f in meta['fields']]}")
        buf = buf100_utm if job["buffer"] == "100" else buf50_utm
        clipped = clip_or_select(gdf, buf.geometry, job["how"])
        # Restore original attribute columns; add lon/lat for point layers
        if not clipped.empty and clipped.geometry.iloc[0] is not None:
            if clipped.geom_type.isin(["Point", "MultiPoint"]).all():
                clipped = clipped.copy()
                clipped["longitude"] = clipped.to_crs(CRS_WGS84).geometry.x
                clipped["latitude"] = clipped.to_crs(CRS_WGS84).geometry.y
        out_gj = ROOT / job["folder"] / f"{job['stem']}.geojson"
        n = save_geojson(clipped, out_gj)
        csv_path = None
        if job["also_csv"]:
            csv_path = ROOT / job["folder"] / f"{job['stem']}.csv"
            df = clipped.to_crs(CRS_WGS84).copy()
            if df.geometry.notna().any() and df.geom_type.isin(["Point"]).any():
                df["longitude"] = df.geometry.x
                df["latitude"] = df.geometry.y
            # Keep a WKT column so the CSV also carries geometry
            df["geometry_wkt"] = df.geometry.to_wkt()
            df = df.drop(columns=["geometry"])
            df.to_csv(csv_path, index=False)
        print(f"  kept after {job['how']} {job['buffer']} m: {n}")
        cov_results.append({
            "job": job,
            "meta": meta,
            "prefilter_n": prefilter_n,
            "kept_n": n,
            "geojson": out_gj,
            "csv": csv_path,
            "fields": list(clipped.columns) if n else [c for c in (gdf.columns.tolist() if not gdf.empty else [])],
            "gdf": clipped,
        })

    # ------------------------------------------------------------------
    # 3. ECCC daily climate
    # ------------------------------------------------------------------
    print("Downloading ECCC station inventory and daily climate…")
    inv_path = ROOT / "climate" / "Station_Inventory_EN.csv"
    r = SESSION.get(ECCC_INVENTORY_URL, timeout=120)
    r.raise_for_status()
    inv_path.write_bytes(r.content)
    # parse header
    lines = inv_path.read_text(encoding="utf-8", errors="replace").splitlines()
    header_row = next(i for i, l in enumerate(lines[:20]) if "Climate ID" in l and "Station ID" in l)
    inv = pd.read_csv(inv_path, skiprows=header_row)
    inv_mod = lines[0].strip()
    yvr = inv[inv["Climate ID"].astype(str).isin(["1108447", "1108395"])].copy()
    excerpt = ROOT / "climate" / "Station_Inventory_YVR_excerpt.csv"
    yvr.to_csv(excerpt, index=False)

    stations = [
        {
            "name": "VANCOUVER INT'L A",
            "climate_id": "1108447",
            "station_id": 889,
            "start": date(1990, 1, 1),
            "end": date(2013, 12, 31),  # inventory DLY last year; refined after download
        },
        {
            "name": "VANCOUVER INTL A",
            "climate_id": "1108395",
            "station_id": 51442,
            "start": date(2013, 1, 1),
            "end": TODAY,
        },
    ]

    def fetch_year(station_id: int, year: int) -> pd.DataFrame:
        params = {
            "format": "csv",
            "stationID": station_id,
            "Year": year,
            "Month": 1,
            "Day": 1,
            "timeframe": 2,
            "submit": "Download Data",
        }
        last_err = None
        for attempt in range(4):
            try:
                resp = SESSION.get(ECCC_BULK, params=params, timeout=90)
                resp.raise_for_status()
                ctype = resp.headers.get("Content-Type", "")
                text = resp.content
                # Reject HTML error pages
                head = text.lstrip()[:40].lower()
                if head.startswith(b"<!doctype") or head.startswith(b"<html") or "text/html" in ctype and b"Longitude" not in text[:500]:
                    raise RuntimeError(f"HTML received for station {station_id} year {year}")
                # Detect optional preamble (older style skiprows)
                sample = text.decode("utf-8", errors="replace")
                first = sample.splitlines()[0] if sample else ""
                skip = 0
                if "Longitude" not in first and "Station Name" not in first:
                    # find header row
                    for i, line in enumerate(sample.splitlines()[:30]):
                        if "Longitude" in line and "Station Name" in line:
                            skip = i
                            break
                from io import StringIO
                df = pd.read_csv(StringIO(sample), skiprows=skip)
                return df
            except Exception as e:
                last_err = e
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError(f"Failed ECCC station {station_id} year {year}: {last_err}")

    climate_summaries = []
    for st in stations:
        years = list(range(st["start"].year, st["end"].year + 1))
        frames = []
        for y in years:
            print(f"  ECCC station {st['station_id']} ({st['climate_id']}) {y}…")
            df = fetch_year(st["station_id"], y)
            frames.append(df)
            time.sleep(0.15)
        all_df = pd.concat(frames, ignore_index=True)
        # Identify date column
        date_col = next((c for c in all_df.columns if "date/time" in c.lower() or c.lower() == "date"), None)
        if date_col is None:
            raise RuntimeError(f"No date column in ECCC columns: {list(all_df.columns)}")
        all_df[date_col] = pd.to_datetime(all_df[date_col], errors="coerce")
        # Restrict to requested window
        lo = pd.Timestamp(st["start"])
        hi = pd.Timestamp(st["end"])
        all_df = all_df[(all_df[date_col] >= lo) & (all_df[date_col] <= hi)].copy()
        all_df = all_df.sort_values(date_col)
        # Drop completely empty trailing / leading rows (all value cols blank)
        stem = (
            f"vancouver_intl_a_{st['climate_id']}_station{st['station_id']}"
            f"_daily_{st['start'].year}-{st['end'].year}.csv"
        )
        # We'll rename after we know actual data range
        out_tmp = ROOT / "climate" / stem
        all_df.to_csv(out_tmp, index=False)

        # Missing-data counts for the three requested variables
        def find_col(df, options):
            cols = list(df.columns)
            lower = {c.lower().replace(" ", "").replace("°", ""): c for c in cols}
            for opt in options:
                key = opt.lower().replace(" ", "").replace("°", "")
                if key in lower:
                    return lower[key]
                for lc, orig in lower.items():
                    if key in lc:
                        return orig
            return None

        col_max = find_col(all_df, ["Max Temp (°C)", "maxtemp(°c)", "max_temp"])
        col_min = find_col(all_df, ["Min Temp (°C)", "mintemp(°c)", "min_temp"])
        col_ppt = find_col(all_df, ["Total Precip (mm)", "totalprecip(mm)", "total_precip"])
        flag_max = find_col(all_df, ["Max Temp Flag"])
        flag_min = find_col(all_df, ["Min Temp Flag"])
        flag_ppt = find_col(all_df, ["Total Precip Flag"])

        def missing_stats(series, flag_series=None):
            n = len(series)
            # numeric missing
            num = pd.to_numeric(series, errors="coerce")
            n_blank = int(num.isna().sum())
            flag_m = 0
            flag_counts = {}
            if flag_series is not None:
                flags = flag_series.fillna("").astype(str).str.strip()
                flag_m = int((flags.str.upper() == "M").sum())
                flag_counts = flags[flags != ""].value_counts().to_dict()
            return {"n_rows": n, "n_value_missing": n_blank, "n_flag_M": flag_m, "flag_counts": flag_counts}

        # Actual first/last date with any of the three values present
        num_max = pd.to_numeric(all_df[col_max], errors="coerce") if col_max else None
        num_min = pd.to_numeric(all_df[col_min], errors="coerce") if col_min else None
        num_ppt = pd.to_numeric(all_df[col_ppt], errors="coerce") if col_ppt else None
        any_val = pd.Series(False, index=all_df.index)
        for s in (num_max, num_min, num_ppt):
            if s is not None:
                any_val = any_val | s.notna()
        if any_val.any():
            first_obs = all_df.loc[any_val, date_col].min()
            last_obs = all_df.loc[any_val, date_col].max()
        else:
            first_obs = last_obs = None

        # Rename file to observed range if we want; keep planned name plus note
        climate_summaries.append({
            "station": st,
            "path": out_tmp,
            "n_rows": int(len(all_df)),
            "columns": list(all_df.columns),
            "date_col": date_col,
            "col_max": col_max,
            "col_min": col_min,
            "col_ppt": col_ppt,
            "max_stats": missing_stats(all_df[col_max], all_df[flag_max] if flag_max else None),
            "min_stats": missing_stats(all_df[col_min], all_df[flag_min] if flag_min else None),
            "ppt_stats": missing_stats(all_df[col_ppt], all_df[flag_ppt] if flag_ppt else None),
            "first_row_date": str(all_df[date_col].min().date()) if len(all_df) else None,
            "last_row_date": str(all_df[date_col].max().date()) if len(all_df) else None,
            "first_obs_date": str(first_obs.date()) if first_obs is not None else None,
            "last_obs_date": str(last_obs.date()) if last_obs is not None else None,
            "inventory_row": yvr[yvr["Climate ID"].astype(str) == st["climate_id"]].to_dict("records"),
            "df": all_df,
        })

    # Overlap / gap analysis between the two stations
    s_old = climate_summaries[0]
    s_new = climate_summaries[1]
    dcol_o, dcol_n = s_old["date_col"], s_new["date_col"]
    # days with any of 3 values
    def days_with_data(summary):
        df = summary["df"]
        mask = False
        for c in (summary["col_max"], summary["col_min"], summary["col_ppt"]):
            if c:
                mask = mask | pd.to_numeric(df[c], errors="coerce").notna()
        return set(df.loc[mask, summary["date_col"]].dt.date)

    days_old = days_with_data(s_old)
    days_new = days_with_data(s_new)
    overlap_days = sorted(days_old & days_new)
    # gap in the combined 1990–today record
    all_days = days_old | days_new
    start_all = date(1990, 1, 1)
    end_all = TODAY
    expected = set(pd.date_range(start_all, end_all, freq="D").date)
    missing_days = sorted(expected - all_days)

    # ------------------------------------------------------------------
    # 4. Overview map
    # ------------------------------------------------------------------
    print("Drawing overview map…")
    trees = next(c["gdf"] for c in cov_results if c["job"]["dataset_id"] == "public-trees")
    parcels = next(c["gdf"] for c in cov_results if c["job"]["dataset_id"] == "property-parcel-polygons")
    contours = next(c["gdf"] for c in cov_results if c["job"]["dataset_id"] == "elevation-contour-lines-1-metre-contours")
    streets = next(c["gdf"] for c in cov_results if c["job"]["dataset_id"] == "public-streets")

    fig, ax = plt.subplots(figsize=(9.5, 11.5), dpi=160)
    # Plot in UTM so the scale is true and circles are circular
    def to_u(g):
        return g.to_crs(CRS_UTM) if (g is not None and len(g)) else g

    parcels_u = to_u(parcels)
    contours_u = to_u(contours)
    streets_u = to_u(streets)
    trees_u = to_u(trees)
    seg_u = segment.to_crs(CRS_UTM)
    b100_u = buf100.to_crs(CRS_UTM)
    b50_u = buf50.to_crs(CRS_UTM)
    ix_u = ix_save.to_crs(CRS_UTM)

    if parcels_u is not None and len(parcels_u):
        parcels_u.plot(ax=ax, facecolor="#f4ecd8", edgecolor="#b8a98a", linewidth=0.5, zorder=1)
    if contours_u is not None and len(contours_u):
        contours_u.plot(ax=ax, color="#8c5a2b", linewidth=0.7, zorder=2)
        # label a subset of contours
        try:
            for _, row in contours_u.iterrows():
                geom = row.geometry
                if geom is None or geom.is_empty:
                    continue
                elev = row.get("elevation")
                if elev is None:
                    continue
                # label roughly every metre, at midpoint
                mid = geom.interpolate(0.5, normalized=True)
                ax.text(mid.x, mid.y, f"{int(elev) if float(elev).is_integer() else elev}",
                        fontsize=5.5, color="#8c5a2b", ha="center", va="center", zorder=3,
                        bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.6))
        except Exception:
            pass
    if streets_u is not None and len(streets_u):
        streets_u.plot(ax=ax, color="#555555", linewidth=1.1, zorder=4)
    b100_u.plot(ax=ax, facecolor="none", edgecolor="#2a7a3a", linewidth=1.0, linestyle="--", zorder=5)
    b50_u.plot(ax=ax, facecolor="none", edgecolor="#c47b16", linewidth=1.0, linestyle="--", zorder=5)
    seg_u.plot(ax=ax, color="#1b1b1b", linewidth=2.2, zorder=6)
    if trees_u is not None and len(trees_u):
        # size by DBH if available
        dbh = None
        for cand in ("diameter_cm", "diameter"):
            if cand in trees_u.columns:
                dbh = pd.to_numeric(trees_u[cand], errors="coerce").fillna(10)
                break
        ms = 18 if dbh is None else (15 + (dbh / dbh.max() * 40)).clip(12, 55)
        trees_u.plot(ax=ax, color="#1f7a32", markersize=ms, alpha=0.85, zorder=7, edgecolor="white", linewidth=0.3)
    if ix_u is not None and len(ix_u):
        ix_u.plot(ax=ax, color="#1a3d7c", markersize=28, zorder=8, marker="^")
        for _, row in ix_u.iterrows():
            blob = " ".join(str(row.get(c) or "") for c in ("xstreet", "on_street", "at_street")).upper()
            if "14TH" in blob:
                label = "E 14th Ave"
            elif "15TH" in blob:
                label = "E 15th Ave"
            elif "16TH" in blob:
                # two points: label both but offset
                label = "E 16th Ave"
            else:
                label = row.get("xstreet") or ""
            ax.annotate(
                label,
                xy=(row.geometry.x, row.geometry.y),
                xytext=(8, 0),
                textcoords="offset points",
                fontsize=7.5,
                color="#1a3d7c",
                zorder=9,
            )

    # Extent: 100 m buffer plus padding
    minx, miny, maxx, maxy = b100_u.total_bounds
    pad = 40
    ax.set_xlim(minx - pad, maxx + pad)
    ax.set_ylim(miny - pad, maxy + pad)
    ax.set_aspect("equal")
    ax.set_xlabel("Easting (m), NAD83 / UTM zone 10N  —  EPSG:26910")
    ax.set_ylabel("Northing (m)")
    ax.set_title(
        "Nootka Street forest section  ·  E 14th Ave to E 16th Ave, Vancouver\n"
        f"Data overview  ·  downloaded {DOWNLOAD_DATE} (America/Whitehorse)",
        fontsize=11,
        pad=10,
    )
    legend_handles = [
        Patch(facecolor="#f4ecd8", edgecolor="#b8a98a", label="Property parcels (clipped to 50 m)"),
        Line2D([0], [0], color="#8c5a2b", lw=1.2, label="1 m elevation contours (clipped to 50 m)"),
        Line2D([0], [0], color="#555555", lw=1.4, label="Public street centrelines (clipped to 50 m)"),
        Line2D([0], [0], color="#1b1b1b", lw=2.2, label="Nootka St segment (E 14th–E 16th)"),
        Line2D([0], [0], color="#c47b16", lw=1.2, ls="--", label="50 m buffer"),
        Line2D([0], [0], color="#2a7a3a", lw=1.2, ls="--", label="100 m buffer (trees)"),
        Line2D([0], [0], color="#1f7a32", marker="o", ls="", markersize=7, label="Public trees (within 100 m)"),
        Line2D([0], [0], color="#1a3d7c", marker="^", ls="", markersize=7, label="Street intersections"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", fontsize=7.5, framealpha=0.92)
    # 100 m scale bar
    sb_x = minx - pad + 20
    sb_y = miny - pad + 25
    ax.plot([sb_x, sb_x + 100], [sb_y, sb_y], color="black", lw=2.5, solid_capstyle="butt")
    ax.plot([sb_x, sb_x], [sb_y - 4, sb_y + 4], color="black", lw=1.5)
    ax.plot([sb_x + 100, sb_x + 100], [sb_y - 4, sb_y + 4], color="black", lw=1.5)
    ax.text(sb_x + 50, sb_y + 8, "100 m", ha="center", va="bottom", fontsize=7)
    ax.ticklabel_format(style="plain", useOffset=False)
    fig.tight_layout()
    map_path = ROOT / "maps" / "nootka_overview.png"
    fig.savefig(map_path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  Wrote {map_path}")

    # ------------------------------------------------------------------
    # 5. Logs
    # ------------------------------------------------------------------
    print("Writing logs and checksums…")

    def file_entry(path: Path) -> dict:
        path = Path(path)
        return {
            "path": str(path.relative_to(ROOT)),
            "bytes": path.stat().st_size if path.exists() else None,
            "sha256": sha256_file(path) if path.exists() else None,
        }

    # STATIONS_NOTE.md
    inv_old = s_old["inventory_row"][0] if s_old["inventory_row"] else {}
    inv_new = s_new["inventory_row"][0] if s_new["inventory_row"] else {}

    def fmt_flags(stats):
        fc = stats.get("flag_counts") or {}
        if not fc:
            return "none"
        return ", ".join(f"{k}={v}" for k, v in sorted(fc.items(), key=lambda kv: (-kv[1], str(kv[0]))))

    overlap_txt = (
        f"{overlap_days[0].isoformat()} to {overlap_days[-1].isoformat()} "
        f"({len(overlap_days)} calendar days with observations in both stations)"
        if overlap_days else "none (no calendar day with observations in both stations)"
    )
    # summarize missing-day runs
    def runs(days):
        if not days:
            return []
        out = []
        start = prev = days[0]
        for d in days[1:]:
            if (d - prev).days == 1:
                prev = d
                continue
            out.append((start, prev))
            start = prev = d
        out.append((start, prev))
        return out

    missing_runs = runs(missing_days)
    # Do not list thousands of individual days if a large gap exists; summarize
    missing_run_txt = []
    for a, b in missing_runs:
        n = (b - a).days + 1
        if a == b:
            missing_run_txt.append(f"- {a.isoformat()} (1 day)")
        else:
            missing_run_txt.append(f"- {a.isoformat()} to {b.isoformat()} ({n} days)")

    stations_note = f"""# ECCC station coverage note — Vancouver International Airport

Prepared: {DOWNLOAD_DATETIME}

This note describes which Environment and Climate Change Canada (ECCC) stations
were used for daily climate data covering 1990-01-01 to {TODAY.isoformat()}
(the download date; later dates do not exist yet), and where the two station
records meet.

Source of station identifiers: ECCC *Station Inventory EN.csv*,
{inv_mod}. Downloaded from:

{ECCC_INVENTORY_URL}

Daily files were retrieved from the official bulk CSV endpoint
(`climate.weather.gc.ca`, `bulk_data_e.html`, `format=csv`, `timeframe=2`).
A browser-like User-Agent and the parameters `Month=1&Day=1&submit=Download+Data`
were required; requests without those parameters returned the historical-data
HTML search page rather than a CSV.

Station IDs are an internal ECCC index and, as the inventory itself warns, may
change without notice. Climate IDs are the stable identifiers and should be
preferred in citations.

## Stations used

### 1. Older station — VANCOUVER INT'L A

| Item | Value |
|------|-------|
| Station name (inventory) | {inv_old.get('Name')} |
| Climate ID | {inv_old.get('Climate ID')} |
| Station ID (verified in inventory) | {inv_old.get('Station ID')} |
| Province | {inv_old.get('Province')} |
| Latitude, longitude (inventory) | {inv_old.get('Latitude (Decimal Degrees)')}, {inv_old.get('Longitude (Decimal Degrees)')} |
| Elevation | {inv_old.get('Elevation (m)')} m |
| TC ID | {inv_old.get('TC ID')} |
| Inventory first / last year | {inv_old.get('First Year')} / {inv_old.get('Last Year')} |
| Daily (DLY) first / last year | {inv_old.get('DLY First Year')} / {inv_old.get('DLY Last Year')} |

File: `{s_old['path'].name}`

- Rows in the combined CSV (1990-01-01 through 2013-12-31): {s_old['n_rows']}
- First / last row date: {s_old['first_row_date']} to {s_old['last_row_date']}
- First / last date with a value in max temperature, min temperature or total precipitation: {s_old['first_obs_date']} to {s_old['last_obs_date']}

Missing-value counts (value column blank or non-numeric) and quality-flag counts
for the three requested variables:

| Variable | Column name | Rows | Value missing | Flag = M | All flags present |
|----------|-------------|------|---------------|----------|-------------------|
| Max temperature | {s_old['col_max']} | {s_old['max_stats']['n_rows']} | {s_old['max_stats']['n_value_missing']} | {s_old['max_stats']['n_flag_M']} | {fmt_flags(s_old['max_stats'])} |
| Min temperature | {s_old['col_min']} | {s_old['min_stats']['n_rows']} | {s_old['min_stats']['n_value_missing']} | {s_old['min_stats']['n_flag_M']} | {fmt_flags(s_old['min_stats'])} |
| Total precipitation | {s_old['col_ppt']} | {s_old['ppt_stats']['n_rows']} | {s_old['ppt_stats']['n_value_missing']} | {s_old['ppt_stats']['n_flag_M']} | {fmt_flags(s_old['ppt_stats'])} |

All other columns returned by ECCC (for example mean temperature, rain, snow,
degree days, flags) were kept.

### 2. Newer station — VANCOUVER INTL A

| Item | Value |
|------|-------|
| Station name (inventory) | {inv_new.get('Name')} |
| Climate ID | {inv_new.get('Climate ID')} |
| Station ID (verified in inventory) | {inv_new.get('Station ID')} |
| Province | {inv_new.get('Province')} |
| Latitude, longitude (inventory) | {inv_new.get('Latitude (Decimal Degrees)')}, {inv_new.get('Longitude (Decimal Degrees)')} |
| Elevation | {inv_new.get('Elevation (m)')} m |
| TC ID | {inv_new.get('TC ID')} |
| WMO ID | {inv_new.get('WMO ID')} |
| Inventory first / last year | {inv_new.get('First Year')} / {inv_new.get('Last Year')} |
| Daily (DLY) first / last year | {inv_new.get('DLY First Year')} / {inv_new.get('DLY Last Year')} |

File: `{s_new['path'].name}`

- Rows in the combined CSV (2013-01-01 through {TODAY.isoformat()}): {s_new['n_rows']}
- First / last row date: {s_new['first_row_date']} to {s_new['last_row_date']}
- First / last date with a value in max temperature, min temperature or total precipitation: {s_new['first_obs_date']} to {s_new['last_obs_date']}

| Variable | Column name | Rows | Value missing | Flag = M | All flags present |
|----------|-------------|------|---------------|----------|-------------------|
| Max temperature | {s_new['col_max']} | {s_new['max_stats']['n_rows']} | {s_new['max_stats']['n_value_missing']} | {s_new['max_stats']['n_flag_M']} | {fmt_flags(s_new['max_stats'])} |
| Min temperature | {s_new['col_min']} | {s_new['min_stats']['n_rows']} | {s_new['min_stats']['n_value_missing']} | {s_new['min_stats']['n_flag_M']} | {fmt_flags(s_new['min_stats'])} |
| Total precipitation | {s_new['col_ppt']} | {s_new['ppt_stats']['n_rows']} | {s_new['ppt_stats']['n_value_missing']} | {s_new['ppt_stats']['n_flag_M']} | {fmt_flags(s_new['ppt_stats'])} |

All other columns returned by ECCC were kept. Days after the last available
observation in 2026, if any, may appear as blank rows for the remainder of a
requested year; treat the “last date with a value” above as the end of the
usable record.

## Overlap, handover and gaps

The two stations are not a single continuous instrument: the older station
(Climate ID 1108447, Station ID 889) ends in 2013 and the newer station
(Climate ID 1108395, Station ID 51442) begins in 2013. They are about 150 m
apart according to the inventory coordinates (older: 49.20, −123.18; newer:
49.19, −123.18; both at 4.3 m elevation). A join across 2013 should be treated
as a station change, not as one homogeneous series.

- Overlap (calendar days with at least one of max temp, min temp or total
  precipitation present in **both** station files): {overlap_txt}.
- Calendar days from 1990-01-01 to {TODAY.isoformat()} with **no** observation
  of those three variables in either station: {len(missing_days)} day(s).

"""
    if missing_days:
        stations_note += "Missing-day runs:\n\n" + "\n".join(missing_run_txt) + "\n\n"
    else:
        stations_note += "No calendar-day gap was found in the combined record for those three variables.\n\n"

    stations_note += (
        "A third inventory row, VANCOUVER INT'L HWOS (Climate ID 1108425, "
        "Station ID 52218), exists for 2014 only. It was not downloaded and was "
        "not used as a substitute.\n\n"
        "ECCC quality flags commonly include M (missing), E (estimated) and "
        "T (trace, precipitation). Consult ECCC documentation when using flagged values.\n"
    )
    (ROOT / "climate" / "STATIONS_NOTE.md").write_text(stations_note, encoding="utf-8")

    # DOWNLOAD_LOG.md
    # Build file table from everything under ROOT except _raw maybe we keep raw? 
    # I'll keep raw prefilter as provenance but mention them as intermediate.
    def md_file_row(path: Path, records: str, notes: str = "") -> str:
        e = file_entry(path)
        return (
            f"| `{e['path']}` | {records} | {e['bytes']} | `{e['sha256']}` | {notes} |"
        )

    trees_res = next(c for c in cov_results if c["job"]["dataset_id"] == "public-trees")
    tree_fields_official = [f[0] for f in trees_res["meta"]["fields"]]
    date_planted_present = "date_planted" in tree_fields_official

    # unique species etc for the log
    trees_g = trees_res["gdf"]
    n_trees = trees_res["kept_n"]
    species_note = ""
    if n_trees and "common_name" in trees_g.columns:
        vc = trees_g["common_name"].fillna("(blank)").value_counts()
        species_note = ", ".join(f"{k} ({v})" for k, v in vc.items())

    note_old_clim = (
        "Climate ID 1108447, Station ID 889; rows "
        + str(s_old["first_row_date"]) + " to " + str(s_old["last_row_date"])
    )
    note_new_clim = (
        "Climate ID 1108395, Station ID 51442; rows "
        + str(s_new["first_row_date"]) + " to " + str(s_new["last_row_date"])
    )
    note_inv = "Full official inventory; " + str(inv_mod)

    log_md = f"""# Download log — Nootka Street forest section (E 14th–E 16th Ave)

Site: Nootka Street, Vancouver, between East 14th Avenue and East 16th Avenue
(the forest section of Viola Zhao's Story Editor v2 test site).

Download date: {DOWNLOAD_DATETIME}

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
   ({p14.geometry.y:.6f} N, {p14.geometry.x:.6f} W).
3. *Street intersections* contains **two** points for E 16th Ave and Nootka St,
   about {gpd.GeoSeries([p16_north.geometry], crs=CRS_WGS84).to_crs(CRS_UTM).iloc[0].distance(gpd.GeoSeries([p16_south.geometry], crs=CRS_WGS84).to_crs(CRS_UTM).iloc[0]):.1f} m apart:
   - {p16_north.get('xstreet')} at {p16_north.geometry.y:.6f} N, {p16_north.geometry.x:.6f} W
   - {p16_south.get('xstreet')} at {p16_south.geometry.y:.6f} N, {p16_south.geometry.x:.6f} W
   The south end of the segment is the **southern** of the two, so the whole
   16th Avenue crossing is included. This looks like a wide or offset
   intersection rather than two different streets; it is recorded here as a
   caveat, not corrected.
4. Official *Public streets* (`public-streets`) centreline segments named
   `NOOTKA ST` were merged in EPSG:26910. The segment is the substring of that
   centreline between the snapped E 14th and southern E 16th intersection
   points (snap distances {snap14_dist:.2f} m and {snap16_dist:.2f} m).
5. Segment length: **{segment_utm.length:.1f} m**.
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
{md_file_row(ROOT / 'study_area' / 'nootka_segment_e14_e16.geojson', '1', 'Nootka St centreline substring')}
{md_file_row(ROOT / 'study_area' / 'buffer_100m.geojson', '1', '100 m buffer, EPSG:4326')}
{md_file_row(ROOT / 'study_area' / 'buffer_50m.geojson', '1', '50 m buffer, EPSG:4326')}
{md_file_row(ROOT / 'study_area' / 'intersections_e14_e15_e16.geojson', str(len(ix_save)), 'E 14th, E 15th and both E 16th points')}

## 1. Public trees (within 100 m)

- Dataset: **Public trees** (`public-trees`)
- Catalogue: {trees_res['meta']['explore_url']}
- API: {trees_res['meta']['api_dataset_url']}
- Dataset last modified (portal, converted to America/Whitehorse): {trees_res['meta']['modified_local']}
- City-wide record count at download: {trees_res['meta']['records_count']}
- Licence: {trees_res['meta']['license']}
- Server-side prefilter: `within_distance(geom, geom'{PREFILTER_POINT}', {PREFILTER_TREES_M})` ({trees_res['prefilter_n']} records), then a precise "within 100 m of the segment" test in EPSG:26910.
- Records kept: **{n_trees}**
- Official fields published on the portal today: {', '.join(tree_fields_official)}

"""
    if not date_planted_present:
        log_md += (
            "**Caveat — planting date is not in the current portal schema.** "
            "The brief asked to keep `date_planted` (and a height range). On the "
            "download date the `public-trees` dataset published these attribute "
            "fields: `asset_id`, `address`, `common_name`, `genus_name`, "
            "`species_name`, `cultivar_name`, `height_m`, `diameter_cm`, "
            "`local_area`, plus `geom` and `geo_point_2d`. There is no "
            "`date_planted` field, and height is a single value in metres "
            "(`height_m`), not a range. Diameter at breast height is "
            "`diameter_cm`. A former or third-party schema that listed "
            "`date_planted` does not match the live dataset. No substitute "
            "field was invented. All currently published fields were kept.\n\n"
        )
    if species_note:
        log_md += f"Common names of the trees in the 100 m extract: {species_note}.\n\n"

    log_md += f"""| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
{md_file_row(trees_res['geojson'], str(n_trees), 'All published fields + longitude, latitude')}
{md_file_row(trees_res['csv'], str(n_trees), 'Same records; includes longitude, latitude, geometry_wkt')}

Private trees are not in this inventory. Attributes may be several years old;
the portal states that some attributes are updated only infrequently. A 0
height or diameter should be read as "no measurement", not as a living tree
of size zero, unless a field note says otherwise. The portal also notes that
records without coordinates are omitted.

## 2. ECCC historical daily climate, Vancouver International Airport

See `climate/STATIONS_NOTE.md` for coverage, overlap, gaps and missing-value
counts. Station IDs were verified against the official inventory dated
{inv_mod}.

Bulk URL pattern (one request per year):

`{ECCC_BULK}?format=csv&stationID={{889\\|51442}}&Year={{year}}&Month=1&Day=1&timeframe=2&submit=Download+Data`

Requested window: 1990-01-01 to {TODAY.isoformat()}. Max temperature, min
temperature and total precipitation are present; all other columns returned
by ECCC were also kept.

| File | Records | Bytes | SHA256 | Notes |
|------|---------|------:|--------|-------|
{md_file_row(s_old['path'], str(s_old['n_rows']), note_old_clim)}
{md_file_row(s_new['path'], str(s_new['n_rows']), note_new_clim)}
{md_file_row(ROOT / 'climate' / 'STATIONS_NOTE.md', '—', 'Coverage, overlap, gaps, missing counts')}
{md_file_row(excerpt, str(len(yvr)), 'Inventory rows for the two YVR stations (and any other 11084xx rows in the excerpt filter)')}
{md_file_row(inv_path, str(len(inv)), note_inv)}

## 3. City of Vancouver layers within 50 m of the segment

Each dataset below was taken from the official catalogue
(opendata.vancouver.ca, Opendatasoft API v2.1). Features were prefiltered
with `within_distance(..., {PREFILTER_SITE_M})`, then clipped or selected
against the 50 m buffer in EPSG:26910.

"""
    for res in cov_results:
        if res["job"]["dataset_id"] == "public-trees":
            continue
        meta = res["meta"]
        fields = ", ".join(f[0] for f in meta["fields"])
        how = res["job"]["how"]
        log_md += (
            f"### {meta['title']} (`{meta['dataset_id']}`)\n\n"
            f"- Catalogue: {meta['explore_url']}\n"
            f"- API: {meta['api_dataset_url']}\n"
            f"- Dataset last modified (America/Whitehorse): {meta['modified_local']}\n"
            f"- City-wide record count at download: {meta['records_count']}\n"
            f"- Licence: {meta['license']}\n"
            f"- Official fields: {fields}\n"
            f"- Filter: {how} the 50 m buffer"
            f"{' (geometries clipped to the buffer)' if how == 'intersects_clip' else ''}\n"
            f"- Records kept: **{res['kept_n']}** (from {res['prefilter_n']} prefiltered records)\n\n"
            f"| File | Records | Bytes | SHA256 | Notes |\n"
            f"|------|---------|------:|--------|-------|\n"
            f"{md_file_row(res['geojson'], str(res['kept_n']), '')}\n\n"
        )
        if meta["dataset_id"] == "right-of-way-widths":
            log_md += (
                "**Caveat:** *Right-of-way widths* is published as **points**, "
                "each with a `width` attribute (legal property-line-to-property-line "
                "width of the City-owned road, not curb-to-curb pavement). It is not "
                "a polygon right-of-way layer. *Public streets* provides the "
                "centreline. Both were kept, as both were named in the brief.\n\n"
            )

    log_md += f"""## Datasets that were published and used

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
{md_file_row(map_path, '—', 'Trees, parcels, 1 m contours, centrelines, buffers')}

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
- Right-of-way widths are points, not polygons.
- Line and polygon layers are clipped to the 50 m buffer, so geometries do
  not extend to their full city-wide length.
- The 2013 climate handover is a station change (see `climate/STATIONS_NOTE.md`).
- Tree attributes and some engineering layers may lag the current site condition.
- This package has not been published or sent anywhere.
"""

    (ROOT / "DOWNLOAD_LOG.md").write_text(log_md, encoding="utf-8")

    # Write a compact JSON sidecar for the parent agent (not required, helpful)
    summary = {
        "download_datetime": DOWNLOAD_DATETIME,
        "segment_length_m": round(float(segment_utm.length), 2),
        "trees": n_trees,
        "layers": {c["job"]["dataset_id"]: c["kept_n"] for c in cov_results},
        "climate": {
            "old": {
                "climate_id": "1108447",
                "station_id": 889,
                "rows": s_old["n_rows"],
                "first_obs": s_old["first_obs_date"],
                "last_obs": s_old["last_obs_date"],
                "max_missing": s_old["max_stats"]["n_value_missing"],
                "min_missing": s_old["min_stats"]["n_value_missing"],
                "ppt_missing": s_old["ppt_stats"]["n_value_missing"],
            },
            "new": {
                "climate_id": "1108395",
                "station_id": 51442,
                "rows": s_new["n_rows"],
                "first_obs": s_new["first_obs_date"],
                "last_obs": s_new["last_obs_date"],
                "max_missing": s_new["max_stats"]["n_value_missing"],
                "min_missing": s_new["min_stats"]["n_value_missing"],
                "ppt_missing": s_new["ppt_stats"]["n_value_missing"],
            },
            "overlap_days": len(overlap_days),
            "overlap_first": overlap_days[0].isoformat() if overlap_days else None,
            "overlap_last": overlap_days[-1].isoformat() if overlap_days else None,
            "combined_missing_days": len(missing_days),
        },
        "unavailable": [],
        "date_planted_present": date_planted_present,
        "e16_intersection_count": int(len(ix16)),
    }
    (ROOT / "study_area" / "download_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))
    print("Done.")


if __name__ == "__main__":
    main()
