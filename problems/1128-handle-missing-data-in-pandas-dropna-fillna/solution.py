import pandas as pd

def solution(df):
    df = df.copy()
    n = len(df)

    # for col in df.columns:
    #     if df[col].isna().sum() > n * 0.5:
    #         df = pd.drop(columns=col)

    # leave out columns where coverage less then 50%
    df = df.loc[:, df.isna().mean() <= 0.5]

    # leave out rows where coverage less than 50%
    df = df[df.isna().mean(axis=1) <= 0.5]

    numeric = df.select_dtypes(include='number').columns
    non_numeric = df.select_dtypes(include=['object', 'string']).columns

    df[numeric] = df[numeric].fillna(df[numeric].mean())
    if len(df[non_numeric].mode()) > 0:
        df[non_numeric] = df[non_numeric].fillna(df[non_numeric].mode().iloc[0])

    return df.reset_index(drop=True)
        
        