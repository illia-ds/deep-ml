import pandas as pd


def clean_products(df, keyword):
    """Split label into a tidy category and name, then keep rows whose name contains keyword."""
    df = df.copy()

    df['category'] = df['label'].str.split(':').str[0].str.strip().str.lower()
    df['name'] = df['label'].apply(lambda x: x.split(':')[1].strip().replace('_', ' ').title())

    df = df.drop(columns='label')
    return df[df.name.str.lower().str.contains(keyword.lower())]
