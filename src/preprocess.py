import pandas as pd

def preprocess_data(df):

    df.columns = df.columns.str.strip()

    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.strip()

    df['loan_status'] = df['loan_status'].map({'Approved':1,'Rejected':0})
    df['education'] = df['education'].map({'Graduate':1,'Not Graduate':0})
    df['self_employed'] = df['self_employed'].map({'Yes':1,'No':0})

    df['cibil_missing'] = df['cibil_score'].isnull().astype(int)
    df['cibil_score'] = df['cibil_score'].fillna(df['cibil_score'].median())

    df['total_assets'] = (
        df['residential_assets_value'] +
        df['commercial_assets_value'] +
        df['luxury_assets_value'] +
        df['bank_asset_value']
    )

    df['loan_income_ratio'] = df['loan_amount'] / df['income_annum']
    df['asset_loan_ratio'] = df['total_assets'] / df['loan_amount']
    df['income_per_dependent'] = df['income_annum'] / (df['no_of_dependents'] + 1)

    df = df.drop(['loan_id'], axis=1)

    X = df.drop('loan_status', axis=1)
    y = df['loan_status']

    return X, y