import pandas as pd
import joblib

# 1. Load model

model = joblib.load("E:/ML_portuguese_student_performance/models/linear_regression_model.pkl")

# 2. Load dữ liệu

df = pd.read_excel("E:/ML_portuguese_student_performance/data/processed/data_processing.xlsx")

X = df.drop("G3", axis=1)

# 3. Predict

predictions = model.predict(X)

# 4. Thêm cột dự đoán

df["Predicted_G3"] = predictions

print(df[["Predicted_G3"]].head())