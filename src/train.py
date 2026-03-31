import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

from preprocess import preprocess_data

df = pd.read_csv('C:\\Users\\JANANI\\Documents\\MY PROJECTS\\loan_risk_app\\data\\loan_approval_dataset.csv')

X, y = preprocess_data(df)

columns = X.columns

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    class_weight='balanced',
    random_state=42
)

model.fit(X_scaled, y)

pickle.dump(model, open('C:\\Users\\JANANI\\Documents\\MY PROJECTS\\loan_risk_app\\models/model.pkl', 'wb'))
pickle.dump(scaler, open('C:\\Users\\JANANI\\Documents\\MY PROJECTS\\loan_risk_app\\models/scaler.pkl', 'wb'))
pickle.dump(columns, open('C:\\Users\\JANANI\\Documents\\MY PROJECTS\\loan_risk_app\\models/columns.pkl', 'wb'))

print("Model trained and saved")
