import pandas as pd
import glob
from pathlib import Path

# Create regular_season database
regular_season = glob.glob("data/raw/regular_season/*.csv")
hitting_df = []
discipline_df = []
contact_df = []

# Read each and extract each file's year and respective dataframe
for file in regular_season:
    df = pd.read_csv(file)
    if Path(file).stem.split("_")[2] == "hitting":
        hitting_df.append(df)
    if Path(file).stem.split("_")[2] == "discipline":
        discipline_df.append(df)
    elif Path(file).stem.split("_")[2] == "contact":
        contact_df.append(df)
    df.insert(0, "Year", Path(file).stem.split("_")[0])
    df["Year"] = df["Year"].astype(int)

# Add respective file's information into appropriate dataframe
hitting_df = pd.concat(hitting_df, ignore_index = True)
discipline_df = pd.concat(discipline_df, ignore_index = True)
contact_df = pd.concat(contact_df, ignore_index = True)

# Combine hitting stats + discipline
contact_and_hit_df = pd.merge(hitting_df, contact_df, on = ["Year", "Team"], how = "outer")
total_hitting_df = pd.merge(contact_and_hit_df, discipline_df, on = ["Year", "Team"], how = "outer")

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
    mask = (total_hitting_df["Year"] == year) & (total_hitting_df["Team"] == team)
    ws_winners_rs_df.append(total_hitting_df[mask])

winners_rs_df = pd.concat(ws_winners_rs_df, ignore_index = True)