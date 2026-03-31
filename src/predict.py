import pickle
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / 'models'

model = pickle.load(open(MODEL_DIR / 'model.pkl', 'rb'))
scaler = pickle.load(open(MODEL_DIR / 'scaler.pkl', 'rb'))
columns = pickle.load(open(MODEL_DIR / 'columns.pkl', 'rb'))

def predict(data):

    df = pd.DataFrame([data])

    df['education'] = df['education'].map({'Graduate':1,'Not Graduate':0})
    df['self_employed'] = df['self_employed'].map({'Yes':1,'No':0})

    df['cibil_missing'] = df['cibil_score'].isnull().astype(int)
    df['cibil_score'] = df['cibil_score'].fillna(600)

    df['total_assets'] = (
        df['residential_assets_value'] +
        df['commercial_assets_value'] +
        df['luxury_assets_value'] +
        df['bank_asset_value']
    )

    # safer calculations
    df['loan_income_ratio'] = df['loan_amount'] / (df['income_annum'] + 1)
    df['asset_loan_ratio'] = df['total_assets'] / (df['loan_amount'] + 1)
    df['income_per_dependent'] = df['income_annum'] / (df['no_of_dependents'] + 1)

    df = df.reindex(columns=columns, fill_value=0)

    df = scaler.transform(df)

    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]

    return pred, prob