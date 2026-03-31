from pathlib import Path
import pandas as pd
import numpy as np


def load_csv(
    filepath: str, sep: str = ";", encoding: str = "utf-8", **kwargs
) -> pd.DataFrame:
    try:
        df = pd.read_csv(filepath, sep=sep, encoding=encoding, **kwargs)
    except UnicodeDecodeError:
        df = pd.read_csv(filepath, sep=sep, encoding="latin-1", **kwargs)
    return df


def normalize_code_insee(code: str) -> str:
    code = str(code).strip()
    if code.startswith("0") and len(code) == 5:
        code = code[1:]
    return code.zfill(5)


def clean_pct(col: pd.Series) -> pd.Series:
    cleaned = col.astype(str).str.replace("%", "").str.replace(",", ".").str.strip()
    return pd.to_numeric(cleaned, errors="coerce")


def clean_votes(col: pd.Series) -> pd.Series:
    cleaned = col.astype(str).str.replace(r"[^\d]", "", regex=True)
    return pd.to_numeric(cleaned, errors="coerce")


def save_processed(df: pd.DataFrame, name: str, fmt: str = "parquet") -> Path:
    from . import DATA_PROCESSED

    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    path = DATA_PROCESSED / f"{name}.{fmt}"
    if fmt == "parquet":
        df.to_parquet(path, index=False)
    else:
        df.to_csv(path, index=False)
    print(f"Saved: {path} ({df.shape[0]:,} rows)")
    return path
