import pandas as pd

df = pd.read_csv("expenses.csv")

print(df.head())
print(df.isna().sum())

df = df.dropna(subset=["Tarih"])
df["Conversion Amount"] = df["Conversion Amount"].fillna(0)

df["ExpenseFeature → DateSuggestedValue"] = pd.to_datetime(df["ExpenseFeature → DateSuggestedValue"], errors="coerce")
bugun = pd.Timestamp.now().normalize()
sinir = bugun - pd.Timedelta(days=14)

guncel = df[df["ExpenseFeature → DateSuggestedValue"] >= sinir]
gecmis = df[df["ExpenseFeature → DateSuggestedValue"] < sinir]

guncel.to_csv("guncel_harcamalar.csv", index=False)
gecmis.to_csv("gecmis_harcamalar.csv", index=False)
