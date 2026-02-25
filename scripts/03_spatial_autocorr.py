from project8520.config import ProjectConfig
import geopandas as gpd
from project8520.spatial import queen_weights, global_moran, local_moran
from project8520.viz import plot_global_moran, plot_lisa_clusters, savefig

def main():
    cfg = ProjectConfig()
    gdf = gpd.read_file(cfg.STAGED_DIR / "nyc_noise_crime_grid.gpkg")

    w = queen_weights(gdf)
    m_noise = global_moran(gdf["noise_count"].values, w)
    m_crime = global_moran(gdf["crime_count"].values, w)

    plot_global_moran(m_noise, "Global Moran's I: Noise").figure
    savefig(cfg.FIG_DIR / "global_moran_noise.png")
    plot_global_moran(m_crime, "Global Moran's I: Crime").figure
    savefig(cfg.FIG_DIR / "global_moran_crime.png")

    lisa_noise = local_moran(gdf["noise_count"].values, w)
    lisa_crime = local_moran(gdf["crime_count"].values, w)
    plot_lisa_clusters(lisa_noise, gdf, "LISA Clusters: Noise").figure
    savefig(cfg.FIG_DIR / "lisa_noise.png")
    plot_lisa_clusters(lisa_crime, gdf, "LISA Clusters: Crime").figure
    savefig(cfg.FIG_DIR / "lisa_crime.png")

    print("Figures saved to:", cfg.FIG_DIR)

if __name__ == "__main__":
    main()
