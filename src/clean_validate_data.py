import pandas as pd


def load_data(file_path):
    print(f"Loading data from: {file_path}")

    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns.")

    return df


def inspect_data(df):
    print("\n--- Dataset Information ---")
    print(df.info())

    print("\n--- Missing Values ---")
    print(df.isnull().sum())

    print("\n--- Duplicate Rows ---")
    print(df.duplicated().sum())

    print("\n--- Column Names ---")
    print(df.columns.tolist())


def clean_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


def remove_duplicates(df):
    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print(f"\nRemoved {before - after} duplicate rows.")

    return df


def clean_text_columns(df):
    
    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    return df


def handle_missing_values(df):


    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:
        if df[column].isnull().any():
            median_value = df[column].median()

            df[column] = df[column].fillna(median_value)

            print(
                f"Filled missing values in '{column}' "
                f"with median: {median_value}"
            )

    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna("Unknown")

            print(
                f"Filled missing values in '{column}' with 'Unknown'"
            )

    return df


def convert_dates(df):

    date_columns = [
        column
        for column in df.columns
        if "date" in column.lower()
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

        print(f"Converted '{column}' to datetime.")

    return df


def validate_data(df):

    print("\n--- Validation ---")

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print(
        f"Duplicate rows remaining: "
        f"{df.duplicated().sum()}"
    )

    print(
        f"Missing values remaining: "
        f"{df.isnull().sum().sum()}"
    )


def save_data(df, file_path):

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        file_path,
        index=False
    )

    print(f"\nCleaned data saved to: {file_path}")

