import pandas as pd


def first_look(df):
    return df.shape, pd.DataFrame({
        'column': df.columns.to_numpy(),
        'dtype': df.dtypes.astype(str).to_numpy(),
        'missing': df.isna().sum().to_numpy(),
        'unique': df.nunique().to_numpy()
    })
