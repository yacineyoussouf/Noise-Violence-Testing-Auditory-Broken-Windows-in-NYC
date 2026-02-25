# NYC Noise Complaints vs Violent Crime (Spatial Analysis)

This repository is a refactor of the original course notebook into a reproducible, GitHub-friendly project layout.

## What’s in here

- `src/project8520/` — reusable Python modules (I/O, preprocessing, grid aggregation, spatial stats, GWR)
- `scripts/` — runnable pipeline steps
- `notebooks/` — keep notebooks here (optional; use for exploration / reporting)
- `data/raw/` — **put raw CSVs here** (not committed; see `.gitignore`)
- `data/staged/` — staged GeoPackages (generated)
- `outputs/` — figures + model outputs (generated)

## Data needed (place into `data/raw/`)

Rename (or update script filenames):
- `311_Noise_Complaints_1924.csv`
- `NYPD_Complaint_Data_Historic.csv`

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

## Reproduce the pipeline

```bash
python scripts/01_stage_data.py
python scripts/02_build_grid.py
python scripts/03_spatial_autocorr.py
python scripts/04_fit_gwr.py
```

## Notes on the refactor

- Paths were converted from Colab/Drive locations to repo-relative paths.
- The analytical narrative (audience, story, interpretation) is best kept in `docs/report.md`
  or in a polished notebook under `notebooks/`.
