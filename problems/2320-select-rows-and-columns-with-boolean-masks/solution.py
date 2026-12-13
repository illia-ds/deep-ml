import pandas as pd


def select_orders(df, countries, low, high):
    """Return order_id, country, amount for the orders that pass the rule."""
    return df[(df.country.isin(countries)) & (((df.amount >= low) & (df.amount <= high)) | df.vip)][['order_id', 'country', 'amount']]
