from scripts.extract import extract
from scripts.transform import transform
from scripts.load import load

df = extract()
df = transform(df)
load(df)

print("AWS Data Lake Pipeline completed successfully.")
print(df.head())