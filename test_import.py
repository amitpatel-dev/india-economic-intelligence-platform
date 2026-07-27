from etl.cpi.extract import extract

df = extract()

print(df.head())
print(df.shape)