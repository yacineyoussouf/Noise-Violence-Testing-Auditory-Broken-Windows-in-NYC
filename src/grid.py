from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import geopandas as gpd
from shapely.geometry import box

@dataclass
class GridResult:
    grid_gdf: gpd.GeoDataFrame
    analysis_gdf: gpd.GeoDataFrame

def make_grid(base_gdf: gpd.GeoDataFrame, cell_size: float = 1000.0) -> gpd.GeoDataFrame:
    """Create a fishnet grid over the extent of a GeoDataFrame.

    cell_size is in the units of the CRS (ft in EPSG:2263). In the notebook
    you used a grid for aggregation; choose a size that matches that intent.
    """
    minx, miny, maxx, maxy = base_gdf.total_bounds
    xs = np.arange(minx, maxx, cell_size)
    ys = np.arange(miny, maxy, cell_size)

    cells = []
    for x in xs:
        for y in ys:
            cells.append(box(x, y, x + cell_size, y + cell_size))

    grid = gpd.GeoDataFrame({"geometry": cells}, crs=base_gdf.crs)
    grid["grid_id"] = range(len(grid))
    return grid

def aggregate_to_grid(
    noise_gdf: gpd.GeoDataFrame,
    crime_gdf: gpd.GeoDataFrame,
    grid_gdf: gpd.GeoDataFrame,
) -> gpd.GeoDataFrame:
    """Spatial join & counts per grid cell."""
    noise_in = gpd.sjoin(noise_gdf, grid_gdf, how="inner", predicate="within")
    crime_in = gpd.sjoin(crime_gdf, grid_gdf, how="inner", predicate="within")

    noise_counts = noise_in.groupby("grid_id").size().rename("noise_count")
    crime_counts = crime_in.groupby("grid_id").size().rename("crime_count")

    analysis = grid_gdf.join(noise_counts, on="grid_id").join(crime_counts, on="grid_id")
    analysis[["noise_count","crime_count"]] = analysis[["noise_count","crime_count"]].fillna(0).astype(int)
    return analysis

def build_analysis_grid(noise_gdf, crime_gdf, cell_size: float = 1000.0) -> GridResult:
    grid = make_grid(noise_gdf, cell_size=cell_size)
    analysis = aggregate_to_grid(noise_gdf, crime_gdf, grid)
    return GridResult(grid_gdf=grid, analysis_gdf=analysis)
