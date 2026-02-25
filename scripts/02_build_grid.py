from project8520.config import ProjectConfig
import geopandas as gpd
from project8520.grid import build_analysis_grid

def main():
    cfg = ProjectConfig()
    noise = gpd.read_file(cfg.STAGED_DIR / "noise_points.gpkg")
    crime = gpd.read_file(cfg.STAGED_DIR / "crime_points.gpkg")

    res = build_analysis_grid(noise, crime, cell_size=1000.0)
    out = cfg.STAGED_DIR / "nyc_noise_crime_grid.gpkg"
    res.analysis_gdf.to_file(out, driver="GPKG")
    print("Analysis grid written to:", out)

if __name__ == "__main__":
    main()
