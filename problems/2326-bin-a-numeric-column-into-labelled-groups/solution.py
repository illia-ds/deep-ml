import pandas as pd


def count_by_band(df, edges, labels):
    """Return one row per band with the number of ages in [lower edge, upper edge)."""
    df = df.copy()
    df['band'] = pd.cut(df['age'], bins=edges, labels=labels, right=False)
    return df.groupby('band').size().reset_index(name='count')
