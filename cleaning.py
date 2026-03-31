import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("AirQuality.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# Step 2: Replace invalid values (-200)
df.replace(-200, pd.NA, inplace=True)

# Step 3: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 4: Handle missing values
df.fillna(df.mean(numeric_only=True), inplace=True)

# Step 5: Convert Date column
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Step 6: Combine Date and Time if exists
if 'Time' in df.columns:
    df['DateTime'] = pd.to_datetime(df['Date'].astype(str) + " " + df['Time'].astype(str), errors='coerce')

# Step 7: Remove duplicates
df.drop_duplicates(inplace=True)

# Step 8: Clean column names
df.columns = df.columns.str.strip().str.replace(" ", "_")

# Step 9: Feature Engineering
if 'DateTime' in df.columns:
    df['Year'] = df['DateTime'].dt.year
    df['Month'] = df['DateTime'].dt.month
    df['Day'] = df['DateTime'].dt.day

# Step 10: Final check
print("\nAfter Cleaning:")
print(df.isnull().sum())
print("Shape:", df.shape)

# Step 11: Save cleaned file
df.to_csv("Cleaned_AirQuality.csv", index=False)

print("\n✅ Cleaning complete! File saved as Cleaned_AirQuality.csv")