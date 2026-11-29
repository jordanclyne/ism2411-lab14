# 1. Fill feels the most ambiguous. I would want to know why the original data is flawed before rewriting it with new data.
# 2. The comments make sense and explain the decisions well.
# 3. The most important thing I noticed about the dataset after running describe that I didn't notice at first was that the data contained many negative values.
# I had not been expecting there to be so many negative revenue values, but I understand now that this is due to returns.



import pandas as pd

print("---Exercise 1: Inspect---")
df = pd.read_csv("data/messy_sales.csv")
df.info()
df.isnull().sum()

# Each column has missing values. Customer ID has the greatest number of missing values (361).
# Order Date is classified as a str when it should be a datetime. The data types of the columns are not appropriate for analysis. The column names are not descriptive and contain spaces. The data is messy and needs to be cleaned before analysis.
# Column names include capital letters and spaces.

print("---Exercise 2: Standardize Column Names---")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(list(df.columns))

print("---Exercise 3: Handle Missing Values---")
print(df.shape)
df = df.dropna(subset = ["order_id", "order_date"])
# Drops rows missing essential identifiers
# Orders without ID or date cannot be analyzed.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
# Fills missing quantity_sold values with the mean of the column
# Can only be done for quantity_sold because it is a numeric column.
print(df.shape)
print(df.isnull().sum())

print("Exercise 4: Fix Types---")
df["order_date"] = pd.to_datetime(df["order_date"], errors = "coerce")
print("NaT count in order_date:", df["order_date"].isna().sum())

df["unit_price"] = (df["unit_price"].astype(str).str.replace("$", "", regex = False)
                    .str.replace(",", "", regex = False).astype(float))

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

print("---Exercise 5: Check Duplicates---")
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)

print("---Exercise 6: Describe---")
print(df.describe())
# The minimum value is a very low negative number. This is likely because of a return.
# One entry lists a quantity sold of 9999. This is likely a placeholder typed in data entry.
# The maximum value is an absurdly high number. This is due to the quantity sold entry of 9999.
df = df[df["quantity_sold"] != 9999]

print("---Exercise 7: Save---")
df.to_csv("data/clean_sales.csv", index=False)
df_reloaded = pd.read_csv("data/clean_sales.csv")
df_reloaded.info()

df_clean = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df_clean.info()