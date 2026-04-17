def transform(df):
    df["revenue"] = df["quantity"] * df["price"]
    df["load_source"] = "AWS S3 Simulation"
    return df