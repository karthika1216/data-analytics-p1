import pandas as pd



file_path = r"c:\Users\karth\Downloads\Dataset for Data Analytics.xlsx"
df = pd.read_excel(file_path)

print("=" * 50)
print("DATASET LOADED SUCCESSFULLY")
print("=" * 50)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)



print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing CouponCode values
if "CouponCode" in df.columns:
    df["CouponCode"] = df["CouponCode"].fillna("No Coupon")



duplicate_rows = df.duplicated().sum()
print("\nDuplicate Rows:", duplicate_rows)


df = df.drop_duplicates()


if "OrderID" in df.columns:
    duplicate_orderid = df["OrderID"].duplicated().sum()
    print("Duplicate Order IDs:", duplicate_orderid)

    # Remove duplicate Order IDs
    df = df.drop_duplicates(subset="OrderID")



if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\nDate column converted successfully.")



numeric_columns = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nNumeric columns verified.")



if {"Quantity", "UnitPrice", "TotalPrice"}.issubset(df.columns):

    df["CalculatedTotal"] = df["Quantity"] * df["UnitPrice"]

    df["PriceMatch"] = df["CalculatedTotal"] == df["TotalPrice"]

    print("\nPrice Validation:")
    print(df["PriceMatch"].value_counts())


print("\nFinal Missing Values:")
print(df.isnull().sum())



output_file = "Cleaned_Dataset.xlsx"

df.to_excel(output_file, index=False)

print("\nCleaned dataset saved as:", output_file)



print("\n" + "=" * 50)
print("PROJECT SUMMARY")
print("=" * 50)

print("Total Records :", len(df))
print("Total Columns :", len(df.columns))
print("Missing Values Remaining :", df.isnull().sum().sum())
print("Duplicate Rows Remaining :", df.duplicated().sum())

if "OrderID" in df.columns:
    print("Duplicate Order IDs Remaining :", df["OrderID"].duplicated().sum())

print("\nDataset is cleaned and ready for analysis!")