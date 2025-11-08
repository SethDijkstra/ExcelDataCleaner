import argparse
from pathlib import Path

import pandas as pd


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    # Standardize column names
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # Trim whitespace from string cells
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip()

    # Drop exact duplicate rows
    df = df.drop_duplicates()

    return df


def generate_summary(original_df: pd.DataFrame, cleaned_df: pd.DataFrame) -> str:
    summary_lines = []

    summary_lines.append("Excel Data Cleaning Summary")
    summary_lines.append("-" * 32)
    summary_lines.append(f"Original rows: {len(original_df)}")
    summary_lines.append(f"Cleaned rows:  {len(cleaned_df)}")
    summary_lines.append(f"Columns:       {len(cleaned_df.columns)}")
    summary_lines.append("")
    summary_lines.append("Columns after standardization:")
    for col in cleaned_df.columns:
        summary_lines.append(f" - {col}")

    return "\n".join(summary_lines)


def main():
    parser = argparse.ArgumentParser(
        description="Clean an Excel file (trim text, standardize columns, remove duplicates) "
                    "and generate a summary."
    )
    parser.add_argument(
        "input_file",
        help="Path to the input Excel file (e.g., raw_data.xlsx)"
    )
    parser.add_argument(
        "--output-file",
        default="cleaned_data.xlsx",
        help="Path for the cleaned Excel file (default: cleaned_data.xlsx)"
    )
    parser.add_argument(
        "--summary-file",
        default="summary.txt",
        help="Path for the summary report (default: summary.txt)"
    )

    args = parser.parse_args()

    input_path = Path(args.input_file).expanduser().resolve()
    output_path = Path(args.output_file).expanduser().resolve()
    summary_path = Path(args.summary_file).expanduser().resolve()

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        return

    try:
        original_df = pd.read_excel(input_path)
        cleaned_df = clean_dataframe(original_df)

        cleaned_df.to_excel(output_path, index=False)

        summary_text = generate_summary(original_df, cleaned_df)
        summary_path.write_text(summary_text, encoding="utf-8")

        print("Cleaning complete.")
        print(f"Cleaned file saved to: {output_path}")
        print(f"Summary saved to:      {summary_path}")

    except Exception as e:
        print(f"Error processing file: {e}")


if __name__ == "__main__":
    main()
