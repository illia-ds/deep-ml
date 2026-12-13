import pandas as pd


def top_products_per_store(df, n):
    return (
        df.sort_values(
            ["store", "units", "product"],
            ascending=[True, False, True]
        )
        .groupby("store")
        .head(n)[["store", "product", "units"]]
    )