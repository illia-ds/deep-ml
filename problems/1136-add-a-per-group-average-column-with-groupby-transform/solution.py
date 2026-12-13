import pandas as pd

def solution(df):
    group_avg = df.groupby('group').mean().rename(columns={'value': 'group_avg'})
    return df.join(group_avg, on='group')