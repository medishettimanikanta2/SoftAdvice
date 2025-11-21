import argparse
import os
import sys
import shutil
import pandas as pd

def copy_workbook(in_path, out_path):
    shutil.copyfile(in_path, out_path)
    print(f"Copied {in_path} -> {out_path}")

def extract_expected_sheet(in_path, out_path):
    df = pd.read_excel(in_path, sheet_name="expected output", dtype=object)
    df.to_excel(out_path, index=False)
    print(f"Extracted 'expected output' sheet to {out_path}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--mode", choices=["copy", "extract"], default="copy")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print("Input file not found:", args.input)
        sys.exit(1)

    if args.mode == "copy":
        copy_workbook(args.input, args.output)
    else:
        extract_expected_sheet(args.input, args.output)

if __name__ == "__main__":
    main()
