import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# PATHS
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(BASE_DIR, "data", "weather.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
PLOTS_DIR = os.path.join(OUTPUT_DIR, "plots")

os.makedirs(PLOTS_DIR, exist_ok=True)

# LOAD DATASET
df = pd.read_csv(DATA_PATH)
print("Dataset loaded successfully.")
print("Shape:", df.shape)
print(df.head())

# BASIC INFO & CLEANING
df["Date"] = pd.to_datetime(df["Date"])
numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns

# Filling Missing Values with mean value
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# adding new Features(addning new columns)
df["TempRange"] = df["MaxTemp"] - df["MinTemp"]
df["Month"] = df["Date"].dt.month

# Summary Statistics
summary = df.describe()
summary_path = os.path.join(OUTPUT_DIR, "summary.csv")
summary.to_csv(summary_path)
print("Summary saved to:", summary_path)

# Visualizations
# 1. Temperature trend
plt.figure(figsize=(10,5))
sns.lineplot(x="Date", y="MaxTemp", data=df, label="Max Temp")
sns.lineplot(x="Date", y="MinTemp", data=df, label="Min Temp")
plt.title("Daily Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "temperature_trend.png"))
plt.close()

# 2. Rainfall distribution
plt.figure(figsize=(7,5))
sns.histplot(df["Rainfall"], bins=20, kde=True)
plt.title("Rainfall Distribution")
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "rainfall_distribution.png"))
plt.close()

# 3. Average temperature by month
plt.figure(figsize=(8,5))
monthly_avg = df.groupby("Month")[["MinTemp","MaxTemp"]].mean()
monthly_avg.plot(kind="bar", figsize=(8,5))
plt.title("Average Temperature by Month")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "monthly_temperature.png"))
plt.close()

# 4. Correlation heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "correlation_heatmap.png"))
plt.close()

# 5. Temp Range vs Humidity
plt.figure(figsize=(8,5))
sns.scatterplot(x="TempRange", y="Humidity", data=df)
plt.title("Temperature Range vs Humidity")
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "temp_vs_humidity.png"))
plt.close()

print("All plots saved to:", PLOTS_DIR)
print("Analysis complete ✅")