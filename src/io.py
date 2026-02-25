from __future__ import annotations
from pathlib import Path
import pandas as pd

def read_csv(path: Path, **kwargs) -> pd.DataFrame:
    """Read CSV with a nicer error message."""
    if not path.exists():
        raise FileNotFoundError(
            f"Missing file: {path}\n"
            "Put the raw datasets in data/raw/ (see README), or update config paths."
        )
    return pd.read_csv(path, **kwargs)
