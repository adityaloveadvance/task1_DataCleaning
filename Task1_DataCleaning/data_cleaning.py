import pandas as pd

# Load dataset
df = pd.read_csv("netflix_titles.csv")

print("Original Dataset Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Remove duplicate rows
df = df.drop_duplicates()

# Rename column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Standardize text
df["type"] = df["type"].str.title()
df["country"] = df["country"].str.title()

# Convert date column
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# Check data types
print("\nData Types:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("cleaned_netflix.csv", index=False)

print("\nCleaning Completed Successfully!")
print("Cleaned Dataset Saved as cleaned_netflix.csv")