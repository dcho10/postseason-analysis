import pandas as pd
import glob
from pathlib import Path

# Create regular_season database
regular_season = glob.glob("data/raw/regular_season/*.csv")
dataframe = []

# Read each and extract each file's year, .stem to remove .csv, and split by _ to get individual year from file name
for file in regular_season:
    df = pd.read_csv(file)
    df.insert(0, "Year", Path(file).stem.split("_")[0])
    df["Year"] = df["Year"].astype(int)
    dataframe.append(df)

# Put all the data together
regular_season_df = pd.concat(dataframe, ignore_index = True)

# List of all World Series winners since 2020
ws_winners = {
    2020: "LAD",
    2021: "ATL",
    2022: "HOU",
    2023: "TEX",
    2024: "LAD",
    2025: "LAD",
    2026: "MIL"
}

ws_winners_rs_df = []

# Filter for World Series winners only with Boolean masking
for year, team in ws_winners.items():
    mask = (regular_season_df["Year"] == year) & (regular_season_df["Team"] == team)
    ws_winners_rs_df.append(regular_season_df[mask])

winners_df = pd.concat(ws_winners_rs_df, ignore_index = True)
print(winners_df)


