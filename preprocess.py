import pandas as pd
def load_data():
    df = pd.read_csv("data/house_prices.csv")
    df = df.dropna()
    X = df.drop("price", axis=1)
    y = df["price"]
    return X, y
