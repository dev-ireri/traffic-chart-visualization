# Visitors by web traffic sources visualization
import matplotlib.pyplot as plt
import numpy as np

# Data
months = ["07/2019", "08/2019", "09/2019", "10/2019", "11/2019"]
searches = [50, 53, 59, 56, 62]
direct = [39, 47, 42, 51, 51]
social_media = [70, 80, 90, 87, 92]

# Bar width
bar_width = 0.25
x = np.arange(len(months))

# Plot bars
plt.bar(x - bar_width, searches, width=bar_width, color="skyblue", label="Searches")
plt.bar(x, direct, width=bar_width, color="lightcoral", label="Direct")
plt.bar(x + bar_width, social_media, width=bar_width, color="gold", label="Social Media")

# Add titles and labels
plt.title("Visitors by web traffic sources", fontsize=14, fontweight="bold")
plt.xlabel("month", fontsize=12)
plt.ylabel("visitors in thousands", fontsize=12)
plt.xticks(x, months)
plt.legend()

# Add values on top of bars
for i in range(len(months)):
    plt.text(x[i] - bar_width, searches[i] + 1, str(searches[i]), ha="center")
    plt.text(x[i], direct[i] + 1, str(direct[i]), ha="center")
    plt.text(x[i] + bar_width, social_media[i] + 1, str(social_media[i]), ha="center")

plt.ylim(0, 110)  # to match your chart scale
plt.show()
