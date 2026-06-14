import pandas as pd


def clean_data(df):
    original_rows = len(df)

    duplicates_removed = df.duplicated().sum()
    df = df.drop_duplicates()

    report = {
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "duplicates_removed": duplicates_removed
    }

    return df, report