import pandas as pd


df = pd.read_csv("orders_raw.csv", dtype={"Order ID": str})
#print(df.head())
#print(df.shape)
#print(df.columns)
#print(df.dtypes)


#print(df.duplicated())
#print(df.duplicated().sum())
df = df.drop_duplicates()
#print(df.shape)


#print(df.isna().sum())


df["Order Amount"].str.replace(" ", "").replace(",", ".")
print(df["Order Amount"])
