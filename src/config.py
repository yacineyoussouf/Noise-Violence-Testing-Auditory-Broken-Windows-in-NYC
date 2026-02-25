from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class ProjectConfig:
    """Centralized configuration for paths and study window.

    Adjust DATA_DIR if you keep the repo structure but store data elsewhere.
    """
    ROOT: Path = Path(__file__).resolve().parents[2]
    DATA_DIR: Path = ROOT / "data"
    RAW_DIR: Path = DATA_DIR / "raw"
    STAGED_DIR: Path = DATA_DIR / "staged"
    OUTPUT_DIR: Path = ROOT / "outputs"
    FIG_DIR: Path = OUTPUT_DIR / "figures"

    # Analysis window
    DATE_START: str = "2019-01-01"
    DATE_END: str = "2024-12-31"

    # NYC StatePlane (ftUS) – matches your notebook conversion
    ANALYSIS_EPSG: int = 2263
