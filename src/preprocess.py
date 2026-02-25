from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import pandas as pd
import geopandas as gpd

from .config import ProjectConfig
from .io import read_csv
from .utils import to_gdf

@dataclass
class StagedData:
    noise_gdf: gpd.GeoDataFrame
    crime_gdf: gpd.GeoDataFrame

def stage_noise(cfg: ProjectConfig, filename: str) -> gpd.GeoDataFrame:
    """Stage 311 noise complaints: rename, parse datetime, filter by window, to GeoDataFrame."""
    path = cfg.RAW_DIR / filename
    df = read_csv(path)

    # Keep/rename columns (adjust names here if your raw columns differ)
    # The notebook used: created_date/time, latitude, longitude, complaint_type/descriptor
    # We'll do a defensive rename based on common NYC Open Data fields.
    col_map = {}
    for c in df.columns:
        lc = c.lower()
        if lc in {"created_date", "created_datetime", "created date"}:
            col_map[c] = "created_datetime"
        if lc in {"latitude"}:
            col_map[c] = "lat"
        if lc in {"longitude"}:
            col_map[c] = "lon"
        if lc in {"complaint_type", "complaint type"}:
            col_map[c] = "complaint_type"
        if lc in {"descriptor"}:
            col_map[c] = "descriptor"
        if lc in {"borough"}:
            col_map[c] = "borough"
    df = df.rename(columns=col_map)

    if "created_datetime" not in df.columns:
        raise ValueError("Noise dataset missing created datetime column after renaming.")
    if "lon" not in df.columns or "lat" not in df.columns:
        raise ValueError("Noise dataset missing lon/lat columns after renaming.")

    df["created_datetime"] = pd.to_datetime(df["created_datetime"], errors="coerce")
    df = df.dropna(subset=["created_datetime", "lon", "lat"])

    df = df[(df["created_datetime"] >= cfg.DATE_START) & (df["created_datetime"] <= cfg.DATE_END)]
    gdf = to_gdf(df, lon_col="lon", lat_col="lat", epsg=cfg.ANALYSIS_EPSG)
    return gdf

def stage_crime(cfg: ProjectConfig, filename: str, violent_offenses: list[str] | None = None) -> gpd.GeoDataFrame:
    """Stage NYPD complaints: parse datetime, filter to violent offenses, to GeoDataFrame."""
    path = cfg.RAW_DIR / filename
    df = read_csv(path)

    # Defensive renames based on NYPD historic complaint dataset fields
    col_map = {}
    for c in df.columns:
        lc = c.lower()
        if lc in {"cmplnt_fr_dt", "date"}:
            col_map[c] = "date"
        if lc in {"cmplnt_fr_tm", "time"}:
            col_map[c] = "time"
        if lc in {"ofns_desc", "offense"}:
            col_map[c] = "offense"
        if lc in {"latitude"}:
            col_map[c] = "lat"
        if lc in {"longitude"}:
            col_map[c] = "lon"
        if lc in {"boro_nm", "borough"}:
            col_map[c] = "borough"
    df = df.rename(columns=col_map)

    required = {"date","time","offense","lon","lat"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Crime dataset missing columns after renaming: {sorted(missing)}")

    df["datetime"] = pd.to_datetime(df["date"].astype(str) + " " + df["time"].astype(str), errors="coerce")
    df = df.dropna(subset=["datetime", "lon", "lat", "offense"])
    df = df[(df["datetime"] >= cfg.DATE_START) & (df["datetime"] <= cfg.DATE_END)]

    if violent_offenses:
        df = df[df["offense"].isin(violent_offenses)]

    gdf = to_gdf(df, lon_col="lon", lat_col="lat", epsg=cfg.ANALYSIS_EPSG)
    return gdf

def stage_all(
    cfg: ProjectConfig,
    noise_filename: str,
    crime_filename: str,
    violent_offenses: list[str] | None = None
) -> StagedData:
    noise = stage_noise(cfg, noise_filename)
    crime = stage_crime(cfg, crime_filename, violent_offenses=violent_offenses)
    cfg.STAGED_DIR.mkdir(parents=True, exist_ok=True)
    # Optional: save as GPKG for faster reloads
    noise.to_file(cfg.STAGED_DIR / "noise_points.gpkg", driver="GPKG")
    crime.to_file(cfg.STAGED_DIR / "crime_points.gpkg", driver="GPKG")
    return StagedData(noise_gdf=noise, crime_gdf=crime)
