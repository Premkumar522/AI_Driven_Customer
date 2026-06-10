import pandas as pd

df = pd.read_csv(
    "data/raw/customer_data.csv",
    sep="\t"
)

df.to_csv(
    "data/raw/customer_data_fixed.csv",
    index=False
)

print("Done")