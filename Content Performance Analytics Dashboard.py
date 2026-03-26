import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("content_data.csv")

# Data Cleaning
df.drop_duplicates(inplace=True)

# Create Engagement Column
df["engagement"] = df["likes"] + df["comments"] + df["shares"]

# ROI Calculation
df["ROI"] = (df["revenue"] - df["ad_spend"]) / df["ad_spend"]

# Basic Analysis
print("Top Performing Video:")
print(df.sort_values(by="views", ascending=False).head(1))

print("\nBest Platform by Engagement:")
print(df.groupby("platform")["engagement"].mean())

# Visualization 1: Views by Platform
df.groupby("platform")["views"].sum().plot(kind="bar")
plt.title("Total Views by Platform")
plt.xlabel("Platform")
plt.ylabel("Views")
plt.show()

# Visualization 2: ROI Distribution
plt.hist(df["ROI"])
plt.title("ROI Distribution")
plt.xlabel("ROI")
plt.ylabel("Frequency")
plt.show()

# Visualization 3: Upload Day vs Views
df.groupby("upload_day")["views"].mean().plot(kind="line", marker='o')
plt.title("Best Day to Upload")
plt.xlabel("Day")
plt.ylabel("Average Views")
plt.show()
