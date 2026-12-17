import pandas as pd


def monthly_totals(df):
    """Return month (YYYY-MM) and total for every month from the first to the last, zeros included."""
    df = df.copy()
    df['month'] = pd.to_datetime(df['date']).dt.to_period('M')

    totals = df.groupby('month').amount.sum()

    all_months = pd.period_range(
        start=totals.index.min(),
        end=totals.index.max(),
        freq='M'
    )

    df = totals.reindex(all_months, fill_value=0).rename_axis('month').reset_index()
    df['month'] = df['month'].astype(str)
    return df.rename(columns={'amount': 'total'})
    
