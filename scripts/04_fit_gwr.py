from project8520.config import ProjectConfig
import geopandas as gpd
from project8520.models import fit_gwr_noise_to_crime

def main():
    cfg = ProjectConfig()
    gdf = gpd.read_file(cfg.STAGED_DIR / "nyc_noise_crime_grid.gpkg")
    gdf_out, results = fit_gwr_noise_to_crime(gdf, min_events=1)

    out = cfg.OUTPUT_DIR / "nyc_grid_with_gwr.gpkg"
    gdf_out.to_file(out, driver="GPKG")
    print("GWR output written to:", out)
    print(results.summary())

if __name__ == "__main__":
    main()
