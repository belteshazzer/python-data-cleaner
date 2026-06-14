import pandas as pd
from pathlib import Path


INPUT_FILE = "input/sales_data.csv"
OUTPUT_FOLDER = "output"

Path(OUTPUT_FOLDER).mkdir(exist_ok=True)


def load_data(file_path):
    """
    Load CSV file into DataFrame.
    """
    return pd.read_csv(file_path)


def clean_data(df):
    """
    Clean dataset.
    """

    original_rows = len(df)

    # Remove duplicates
    duplicates_removed = df.duplicated().sum()
    df = df.drop_duplicates()

    # Remove rows with missing email
    missing_email_rows = df["email"].isnull().sum()
    df = df.dropna(subset=["email"])

    # Fill missing age with average age
    if "age" in df.columns:
        avg_age = round(df["age"].mean())
        df["age"] = df["age"].fillna(avg_age)

    # Fill missing salary with average salary
    if "salary" in df.columns:
        avg_salary = df["salary"].mean()
        df["salary"] = df["salary"].fillna(avg_salary)

    cleaned_rows = len(df)

    report = {
        "original_rows": original_rows,
        "cleaned_rows": cleaned_rows,
        "duplicates_removed": duplicates_removed,
        "missing_email_rows_removed": missing_email_rows
    }

    return df, report


def save_cleaned_data(df):
    output_file = f"{OUTPUT_FOLDER}/cleaned_data.csv"
    df.to_csv(output_file, index=False)
    return output_file


def generate_report(report):
    report_file = f"{OUTPUT_FOLDER}/summary_report.txt"

    with open(report_file, "w") as file:
        file.write("DATA CLEANING SUMMARY REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(
            f"Original Rows: {report['original_rows']}\n"
        )

        file.write(
            f"Rows After Cleaning: {report['cleaned_rows']}\n"
        )

        file.write(
            f"Duplicates Removed: {report['duplicates_removed']}\n"
        )

        file.write(
            f"Rows Removed (Missing Email): "
            f"{report['missing_email_rows_removed']}\n"
        )

    return report_file


def main():
    print("Loading data...")

    df = load_data(INPUT_FILE)

    print("Cleaning data...")

    cleaned_df, report = clean_data(df)

    cleaned_file = save_cleaned_data(cleaned_df)

    report_file = generate_report(report)

    print("Done!")
    print(f"Cleaned Data: {cleaned_file}")
    print(f"Report: {report_file}")


if __name__ == "__main__":
    main()