import pandas as pd
import os

def transform_covid_data(path):
    # Paths
    output_path = os.path.join("data", "covid_transformed.csv")

    #Load csv
    df = pd.read_csv(path)

    # Drop missing or incomplete rows
    df = df.dropna(subset=["Lat","Long"])

    df_long = df.melt(
        id_vars=["Country/Region"],  # Keep country as identifier
        var_name="date",  # New column name for dates
        value_name="confirmed_cases"  # New column name for cases
    )

    # Optional: rename columns for consistency
    df_long = df_long.rename(columns={"Country/Region": "country"})

    # Convert 'date' column to datetime
    df_long["date"] = pd.to_datetime(df_long["date"], format="%m/%d/%y", errors="coerce")

    df_long["confirmed_cases"] = pd.to_numeric(df_long["confirmed_cases"], errors='coerce')
    df_long["confirmed_cases"] = df_long["confirmed_cases"].fillna(0).astype("long")

    # Optional: sort data
    df_long = df_long.sort_values(by=["country", "date"])

    # Save transformed CSV
    df_long.to_csv(output_path, index=False)

    print(f"Transformed data saved to {output_path}")
    print(df_long.head())

    return df

if __name__ == "__main__":
    input_path = os.path.join("data", "time_series_covid19_confirmed_global.csv")
    df = transform_covid_data(input_path)

