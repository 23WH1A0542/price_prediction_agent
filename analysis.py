import pandas as pd
from price_utils import load_price_history, clean_price_series


def find_cheapest(df: pd.DataFrame | None = None):

    if df is None:
        df = load_price_history()
    else:
        df = df.copy()

    if "price" not in df.columns:
        raise ValueError("Price column is missing in the dataset.")

    df["price"] = clean_price_series(df["price"])
    df = df.dropna(subset=["price"])

    if df.empty:
        raise ValueError("No valid price history found yet.")

    cheapest = df.loc[df["price"].idxmin()]

    return cheapest
