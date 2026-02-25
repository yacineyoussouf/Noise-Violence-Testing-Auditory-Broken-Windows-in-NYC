from __future__ import annotations

import matplotlib.pyplot as plt
import geopandas as gpd
from splot.esda import plot_moran, lisa_cluster

def savefig(path, dpi=200):
    plt.tight_layout()
    plt.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close()

def plot_grid_counts(analysis_gdf: gpd.GeoDataFrame, col: str, title: str):
    ax = analysis_gdf.plot(column=col, legend=True)
    ax.set_title(title)
    ax.axis("off")
    return ax

def plot_global_moran(moran_obj, title: str):
    fig, ax = plt.subplots(1, 1, figsize=(6, 6))
    plot_moran(moran_obj, zstandard=True, ax=ax)
    ax.set_title(title)
    return ax

def plot_lisa_clusters(local_moran_obj, gdf: gpd.GeoDataFrame, title: str, p: float = 0.05):
    fig, ax = plt.subplots(1, 1, figsize=(7, 7))
    lisa_cluster(local_moran_obj, gdf, p=p, ax=ax)
    ax.set_title(title)
    ax.axis("off")
    return ax
