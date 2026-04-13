from pathlib import Path

from .loader import load_dataset
from .utils import build_dataset_summary


def generate_report(file_path: str, output_path: str) -> None:
    df = load_dataset(file_path)
    report_text = build_dataset_summary(df, Path(file_path).name)
    Path(output_path).write_text(report_text, encoding="utf-8")
    print(f"Saved dataset report to: {output_path}")
