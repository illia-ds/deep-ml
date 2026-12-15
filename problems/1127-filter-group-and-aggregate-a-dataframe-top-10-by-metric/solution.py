import pandas as pd

def solution(df):
   completed = df[df.status == 'completed']
   totals = completed.groupby('region').amount.sum().reset_index()
   return totals.sort_values('amount', ascending=False).iloc[:10]
