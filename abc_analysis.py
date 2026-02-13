import pandas as pd

def abc_classification(df):
    df["Annual_Value"] = df["Sales"] * df["Cost"]
    df = df.sort_values("Annual_Value", ascending=False)

    total = df["Annual_Value"].sum()
    df["Cumulative"] = df["Annual_Value"].cumsum() / total

    categories = []
    for value in df["Cumulative"]:
        if value <= 0.7:
            categories.append("A")
        elif value <= 0.9:
            categories.append("B")
        else:
            categories.append("C")

    df["Category"] = categories
    return df

