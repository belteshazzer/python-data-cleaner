from pathlib import Path


def save_report(report, output_folder):
    Path(output_folder).mkdir(exist_ok=True)

    report_file = Path(output_folder) / "summary_report.txt"

    with open(report_file, "w") as f:
        f.write("DATA CLEANING REPORT\n")
        f.write("=" * 30 + "\n\n")

        for key, value in report.items():
            f.write(f"{key}: {value}\n")

    return report_file