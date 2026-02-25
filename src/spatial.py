from __future__ import annotations

import geopandas as gpd
from libpysal.weights import Queen
from esda.moran import Moran
from esda import Moran_Local

def queen_weights(gdf: gpd.GeoDataFrame) -> Queen:
    w = Queen.from_dataframe(gdf)
    w.transform = "r"
    return w

def global_moran(y, w) -> Moran:
    return Moran(y, w)

def local_moran(y, w) -> Moran_Local:
    return Moran_Local(y, w)
