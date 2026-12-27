from comparison import comparison_df

import matplotlib.pyplot as plot


labels = comparison_df["Team"]

fig, ax = plot.subplots(layout = "constrained")

res = ax.grouped_bar(comparison_df["RS_AVG", "PS_AVG"], tick_labels = comparison_df["Year"], group_spacing = 1)
for container in res.bar_containers:
    ax.bar_label(container, padding = 3)

plot.show()