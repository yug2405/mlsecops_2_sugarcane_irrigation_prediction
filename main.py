
import pandas as pd

# Read dataset
df = pd.read_csv("sugarcane_data.csv")

print("Original Dataset:")
print(df)

# Handle missing values
df["soil_moisture"] = df["soil_moisture"].fillna(
    df["soil_moisture"].median()
)

df["temperature"] = df["temperature"].fillna(
    df["temperature"].median()
)

df["humidity"] = df["humidity"].fillna(
    df["humidity"].median()
)

# Irrigation prediction
df["prediction"] = df["soil_moisture"].apply(
    lambda x: "Irrigation Required" if x < 40 else "No Irrigation Required"
)

print("\nIrrigation Prediction:")
print(df[["soil_moisture", "temperature", "humidity", "prediction"]])
