import pandas as pd

def extract():
    df = pd.read_csv("data/sales_raw.csv")
    return df