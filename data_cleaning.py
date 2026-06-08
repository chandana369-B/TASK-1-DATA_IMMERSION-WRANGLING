import pandas as pd

# Replace with your CSV filename
df = pd.read_csv("marketing_campaign.csv")

# 1. Display basic information
print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Info:")
print(df.info())

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Check duplicates
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 4. Remove duplicates
df = df.drop_duplicates()

# 5. Fill missing values
for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown")
    else:
        df[col] = df[col].fillna(df[col].median())

# 6. Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")