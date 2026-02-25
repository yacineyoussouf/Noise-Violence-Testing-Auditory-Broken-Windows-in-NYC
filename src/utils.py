from __future__ import annotations

import pandas as pd
import geopandas as gpd

def previous_night(date_series: pd.Series, hour_series: pd.Series) -> pd.Series:
    """Shift events between 12am–3:59am to the previous date.

    This matches your notebook logic to treat late-night activity as belonging
    to the prior evening for daily-pattern analyses.
    """
    nd = pd.to_datetime(date_series)
    mask = hour_series < 4
    nd.loc[mask] = nd.loc[mask] - pd.Timedelta(days=1)
    return nd.dt.date

def to_gdf(df: pd.DataFrame, lon_col: str, lat_col: str, epsg: int = 2263) -> gpd.GeoDataFrame:
    """Convert a lon/lat DataFrame into a projected GeoDataFrame."""
    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.points_from_xy(df[lon_col].astype(float), df[lat_col].astype(float)),
        crs=4326,
    )
    return gdf.to_crs(epsg)
