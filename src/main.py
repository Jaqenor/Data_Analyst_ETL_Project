import pandas as pd
from pathlib import Path
from clean_validate_data import *

def get_input_file():
    while True:
        file_name = input("Enter File Name: ")

        input_file = Path(f"data/{file_name}.csv")
        output_file = Path(f"data/cleaned_data_{file_name}.csv")

        if input_file.exists():
            return input_file, output_file

        print('File not found. Please check the file name, and that the file is located in the "data" folder and try again.')


INPUT_FILE, OUTPUT_FILE = get_input_file()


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