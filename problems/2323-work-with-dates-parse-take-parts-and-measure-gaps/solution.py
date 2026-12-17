import pandas as pd


def add_date_parts(df, start, end):
    """Parse the date columns, add year, month, weekday and days_to_ship, keep orders in [start, end]."""
    df = df.copy()

    df['order_date'] = pd.to_datetime( df['order_date'])
    df['ship_date'] = pd.to_datetime( df['ship_date'])

    df['year'] = df['order_date'].dt.year
    df['month'] = df['order_date'].dt.month
    df['weekday'] = df['order_date'].dt.day_name()
    df['days_to_ship'] = (df['ship_date'] - df['order_date']).dt.days
    
    return df[(df.order_date >= pd.to_datetime(start)) & (df.order_date <= pd.to_datetime(end))]
