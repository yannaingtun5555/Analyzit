from pathlib import Path

from .loader import load_dataset
from .utils import build_dataset_summary


def analyze_dataset(file_path: str) -> None:
    df = load_dataset(file_path)
    print(build_dataset_summary(df, Path(file_path).name))
