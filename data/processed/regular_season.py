import pandas as pd
import glob
from pathlib import Path

# Create regular_season database
regular_season = glob.glob("data/raw/regular_season/*.csv")
hitting_df = []
discipline_df = []

# Read each and extract each file's year and respective dataframe
for file in regular_season:
    df = pd.read_csv(file)
    if Path(file).stem.split("_")[2] == "discipline":
        discipline_df.append(df)
    elif Path(file).stem.split("_")[2] == "hitting":
        hitting_df.append(df)
    df.insert(0, "Year", Path(file).stem.split("_")[0])
    df["Year"] = df["Year"].astype(int)

# Add respective file's information into appropriate dataframe
hitting_df = pd.concat(hitting_df, ignore_index = True)
discipline_df = pd.concat(discipline_df, ignore_index = True)

# Combine hitting stats + discipline
combined_df = pd.merge(hitting_df, discipline_df, on = ["Year", "Team"], how = "outer")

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
    mask = (combined_df["Year"] == year) & (combined_df["Team"] == team)
    ws_winners_rs_df.append(combined_df[mask])

winners_df = pd.concat(ws_winners_rs_df, ignore_index = True)
print("World Series winners:\n", winners_df)