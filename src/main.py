import argparse
from pathlib import Path

import pandas as pd

from cleaner import clean_data
from reporter import save_report


def load_file(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".csv":
        return pd.read_csv(file_path)

    elif extension in [".xlsx", ".xls"]:
        return pd.read_excel(file_path)

    else:
        raise ValueError(
            "Only CSV and Excel files are supported."
        )


def save_output(df, original_file):
    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "cleaned_data.xlsx"

    df.to_excel(output_file, index=False)

    return output_file


def main():
    parser = argparse.ArgumentParser(
        description="Python Data Cleaner"
    )

    parser.add_argument(
        "file",
        help="Path to CSV or Excel file"
    )

    args = parser.parse_args()

    try:
        print("Loading file...")

        df = load_file(args.file)

        print(f"{len(df)} rows loaded")

        cleaned_df, report = clean_data(df)

        output_file = save_output(
            cleaned_df,
            args.file
        )

        report_file = save_report(
            report,
            "reports"
        )

        print("\nSUCCESS")
        print(f"Output: {output_file}")
        print(f"Report: {report_file}")

    except Exception as ex:
        print(f"ERROR: {ex}")


if __name__ == "__main__":
    main()