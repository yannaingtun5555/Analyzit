from .loader import load_dataset, save_dataset


def clean_dataset(
    file_path: str,
    output_path: str,
    drop_nulls: bool = True,
    drop_duplicates: bool = True,
) -> None:
    df = load_dataset(file_path)
    original_rows = len(df)

    if drop_nulls:
        df = df.dropna()
    if drop_duplicates:
        df = df.drop_duplicates()

    save_dataset(df, output_path)
    print(f"Original rows: {original_rows}")
    print(f"Cleaned rows: {len(df)}")
    print(f"Saved cleaned dataset to: {output_path}")
