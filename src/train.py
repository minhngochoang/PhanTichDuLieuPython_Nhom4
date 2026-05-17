import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load dữ liệu
df = pd.read_excel("E:/ML_portuguese_student_performance/data/processed/data_processing.xlsx")

print("Dataset shape:", df.shape)

# 2. Tách X và y

X = df.drop("G3", axis=1)
y = df["G3"]

# 3. Train/Test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 4. Khởi tạo mô hình

model = LinearRegression()

# 5. Train model

model.fit(X_train, y_train)

print("Training completed")

# 6. Predict

y_pred = model.predict(X_test)

# 7. Evaluation

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\nEvaluation Results")
print("MAE:", mae)
print("RMSE:", rmse)
print("R2:", r2)

# 8. Lưu model

joblib.dump(model, "E:/ML_portuguese_student_performance/models/linear_regression_model.pkl")