import pandas as pd
from pathlib import Path
from clean_validate_data import *

file_name = input("Enter File Name: ")

INPUT_FILE = Path(f"data/{file_name}.csv")
OUTPUT_FILE = Path(f"data/cleaned_data_{file_name}.csv")


def main():

    df = load_data(INPUT_FILE)

    inspect_data(df)

    df = clean_column_names(df)

    df = remove_duplicates(df)

    df = clean_text_columns(df)

    df = handle_missing_values(df)

    df = convert_dates(df)

    validate_data(df)

    save_data(df, OUTPUT_FILE)


if __name__ == "__main__":
    main()