import pandas as pd
from sklearn.linear_model import LinearRegression
from price_utils import load_price_history, clean_price_series


def predict_price():

    df = load_price_history()

    df["price"] = clean_price_series(df["price"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["price", "date"])

    if df.empty:
        raise ValueError("No valid price history found yet.")

    df["day"] = (df["date"] - df["date"].min()).dt.days

    X = df[["day"]]
    y = df["price"]

    model = LinearRegression()

    model.fit(X, y)

    future_day = pd.DataFrame({"day": [df["day"].max() + 1]})

    predicted_price = model.predict(future_day)[0]

    current_price = float(y.iloc[-1])

    return predicted_price, current_price
