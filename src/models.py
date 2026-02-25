from __future__ import annotations

import geopandas as gpd
import numpy as np
import statsmodels.api as sm
from mgwr.sel_bw import Sel_BW
from mgwr.gwr import GWR

def fit_gwr_noise_to_crime(
    analysis_gdf: gpd.GeoDataFrame,
    min_events: int = 1,
    kernel: str = "bisquare",
    fixed: bool = False,
) -> tuple[gpd.GeoDataFrame, object]:
    """Fit a simple GWR: crime_count ~ noise_count (with intercept).

    We optionally filter out grid cells with very low counts (mirroring the
    notebook's filtered GWR section).
    """
    gdf = analysis_gdf.copy()

    # Filter to reduce zero-inflation for model stability (tune as needed)
    filt = (gdf["crime_count"] >= min_events) | (gdf["noise_count"] >= min_events)
    gdf_f = gdf.loc[filt].copy()

    y = gdf_f["crime_count"].values.reshape((-1, 1))
    X = gdf_f[["noise_count"]].values
    X = sm.add_constant(X)

    coords = list(zip(gdf_f.geometry.centroid.x, gdf_f.geometry.centroid.y))

    selector = Sel_BW(coords, y, X, kernel=kernel, fixed=fixed)
    bw = selector.search()

    model = GWR(coords, y, X, bw=bw, kernel=kernel, fixed=fixed)
    results = model.fit()

    # Attach outputs back to original gdf
    gdf_f["gwr_local_r2"] = results.localR2
    gdf_f["gwr_coeff_noise"] = results.params[:, 1]
    gdf_f["gwr_t_noise"] = results.tvalues[:, 1]

    gdf = gdf.merge(
        gdf_f[["gwr_local_r2","gwr_coeff_noise","gwr_t_noise"]],
        left_index=True,
        right_index=True,
        how="left"
    )
    gdf[["gwr_local_r2","gwr_coeff_noise","gwr_t_noise"]] = gdf[
        ["gwr_local_r2","gwr_coeff_noise","gwr_t_noise"]
    ].fillna(0)
    return gdf, results
