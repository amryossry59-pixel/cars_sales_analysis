import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# 1. Input data
# ============================================================
df = pd.read_csv("C:\Projects\project 2 cars_sale\cars_sale.csv")
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 800)

# print(df)
# print(df.columns)
# print(df.shape)
# print(df.info())
# print(df.describe(include="all").T)
# print(df.nunique())
# print(df.isnull().sum())

# ============================================================
# 2. Cleaning columns
# ============================================================

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
col_texts = ["car_id", "brand", "model", "fuel_type", "transmission", "color", "city"]
for col in col_texts:
    df[col] = df[col].str.strip()
    df[col] = df[col].replace("nan", np.nan)
    df[col] = df[col].str.title()
car_category = ["transmission", "brand", "color", "city", "model", "fuel_type"]
for col in car_category:
    df[col] = df[col].astype("category")  # for memory
    
# ============================================================
# 3. Types
# ============================================================
df["price_egp"] = pd.to_numeric(df["price_egp"], errors="coerce")
df["mileage_km"] = pd.to_numeric(df["mileage_km"], errors="coerce")
df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")
df["year"] = pd.to_numeric(df["year"], errors="coerce")
# print(df.info())
# print(df.describe(include="all"))
# print(df.isnull().sum())

# ============================================================
# 4. Missing values
# ============================================================
df["price_egp"] = df.groupby(["model", "year"])["price_egp"].transform(lambda x: x.fillna(x.median()))
med = df["price_egp"].median()
df["price_egp"] = df["price_egp"].fillna(med)
df["mileage_km"] = df["mileage_km"].fillna(df.groupby("year")["mileage_km"].transform("median"))
df["mileage_km"] = df["mileage_km"].fillna(df["mileage_km"].median())
# print(df["mileage_km"].isnull().sum())
# print(df["price_egp"].isnull().sum())

# ============================================================
# 5. Duplicates
# ============================================================
car_id_is_duplicated = df[df.duplicated(subset=["car_id"])]
# print(df.duplicated().sum())
# print(df[df["car_id"].duplicated()])
# df = df.drop_duplicates()
# print(df.shape)

# ============================================================
# 6. Outliers (IQR)
# ============================================================

def detect_outlier(df, col):
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    # df_clean = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
    return upper_bound, lower_bound
upper_bound, lower_bound = detect_outlier(df, "price_egp")
print(f"your upper bound is : {upper_bound} and your lower bound is : {lower_bound}")
# print(df["price_egp"].describe())
# print((df["price_egp"] < 0).value_counts())
# print(df["price_egp"].min(), df["price_egp"].max())

# ============================================================
# 7. Log transform for price
# ============================================================
df["log_prices"] = np.log(df["price_egp"])
upper_bound, lower_bound = detect_outlier(df, "log_prices")
# print(f"your upper bound is : {upper_bound} and your lower bound is : {lower_bound}")
# print(df["log_prices"].min(), df["log_prices"].max())

# ============================================================
# 8. Charts: price before and after log
# ============================================================
plt.style.use("seaborn-v0_8")

plt.subplot(1, 2, 1)
plt.boxplot(df["price_egp"], orientation="horizontal")
plt.title("price before solution")
plt.xlabel("price")

plt.subplot(1, 2, 2)
plt.boxplot(df["log_prices"], orientation="horizontal")
plt.title("price after solution")
plt.xlabel("log(price)")
plt.tight_layout()
plt.savefig("price_before_after.png", dpi=300, bbox_inches="tight")
plt.show()
df.to_excel("cars_sale_cleaned.xlsx", index=False)