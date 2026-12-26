from data.processed.regular_season import winners_rs_df
from data.processed.postseason import winners_ps_df

import pandas as pd

# Combine regular season dataframe and postseason dataframe into full season dataframe
full_season_df = []

# Rename the columns to distinguish regular season vs postseason
rs_col = winners_rs_df.rename(columns = {"AVG":"RS_AVG", "OPS":"RS_OPS", "K%":"RS_K%", "BB%":"RS_BB%", "O-Swing%":"RS_O-Swing%", "Z-Swing%":"RS_Z-Swing%"})
ps_col = winners_ps_df.rename(columns = {"AVG":"PS_AVG", "OPS":"PS_OPS", "K%":"PS_K%", "BB%":"PS_BB%", "O-Swing%":"PS_O-Swing%", "Z-Swing%":"PS_Z-Swing%"})

# Merge the renamed columns together
full_season_df = pd.merge(rs_col, ps_col, on = ["Year", "Team"], how = "inner")

# Gather the specific columns that are being compared
comparison_df = full_season_df[["Year", "Team", "RS_AVG","PS_AVG","RS_OPS","PS_OPS","RS_K%","PS_K%","RS_BB%","PS_BB%","RS_O-Swing%","PS_O-Swing%","RS_Z-Swing%","PS_Z-Swing%"]]

# Create categories list
categories = ["AVG", "OPS", "K%", "BB%", "O-Swing%", "Z-Swing%"]

# Calculate the difference between regular season and postseason
for stat in categories:
    comparison_df.columns.get_loc(f"PS_{stat}")
    comparison_df.insert(comparison_df.columns.get_loc(f"PS_{stat}") + 1, f"{stat} diff", comparison_df[f"RS_{stat}"] - comparison_df[f"PS_{stat}"])

print(comparison_df)