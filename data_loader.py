import pandas as pd


URL = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"


def load_data():
    df = pd.read_csv(URL)

    # Convert date column to datetime
    df["date"] = pd.to_datetime(df["date"])

    # Remove aggregate locations
    df = df[~df["iso_code"].str.startswith("OWID_", na=False)]

    # Replace negative daily cases and deaths with 0
    df["new_cases"] = df["new_cases"].clip(lower=0)
    df["new_deaths"] = df["new_deaths"].clip(lower=0)

    # Sort data
    df = df.sort_values(["location", "date"])

    return df