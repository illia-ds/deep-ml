import pandas as pd


def count_plans(df):
    """Return (counts per plan, share per plan, plan-by-channel count table)."""
    users_chose = df.groupby('plan').size()
    users_share = users_chose / len(df)

    #table = pd.crosstab(df["plan"], df["channel"])
    table = df.groupby(['plan', 'channel']).size().unstack(fill_value=0)

    return users_chose, users_share, table
