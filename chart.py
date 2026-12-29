from comparison import comparison_df

import matplotlib.pyplot as plt

# Name and initalize a template for all values to be searched up
x = comparison_df["Year"]
y1 = comparison_df["RS_K%"]
y2 = comparison_df["PS_K%"]
teams = comparison_df["Team"]

# Label points for enhanced readability
plt.plot(x, y1, marker = "o", label = "Regular season K%")
plt.plot(x, y2, marker = "o", label = "Postseason K%")

# Annotate each team based on the year they won the World Series
for team, xi, y1i, in zip(teams, x, y1):
    plt.annotate(f"({team})",
                 xy = (xi, y1i),
                 textcoords = "offset points",
                 xytext = (0,10),
                 ha = "center"
                )

for team, xi, y2i, in zip(teams, x, y2):
    plt.annotate(f"({team})",
                 xy = (xi, y2i),
                 textcoords = "offset points",
                 xytext = (0,10),
                 ha = "center"
                )

# Create title, label axis, and display a legend for visibility
plt.title("Regular season K% vs postseason K%")
plt.xlabel("Year")
plt.ylabel("K%")
plt.legend()
plt.show()