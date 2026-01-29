import pandas as pd
import argparse

def convert_csv_to_excel(input_file, output_file):
    try:
        # Read CSV file
        df = pd.read_csv(input_file)

        # Handle missing values properly
        for column in df.columns:
            if df[column].dtype in ["float64", "int64"]:
                df[column].fillna(0, inplace=True)
            else:
                df[column].fillna("N/A", inplace=True)

        # Clean column names
        df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

        # Save to Excel
        df.to_excel(output_file, index=False)

        print("✅ CSV converted to Excel successfully!")

    except FileNotFoundError:
        print("❌ Error: CSV file not found.")

    except Exception as error:
        print("❌ Error:", error)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CSV to Excel Converter")
    parser.add_argument("--input", required=True, help="Input CSV file path")
    parser.add_argument("--output", required=True, help="Output Excel file path")

    args = parser.parse_args()
    convert_csv_to_excel(args.input, args.output)

