import pandas as pd


def load_csv(file):
    df = pd.read_csv(file)

    if "label" in df.columns:
        X = df.drop(columns=["label"]).values
        y = df["label"].astype(str).values
    else:
        X = df.values
        y = None

    return X, y, df
