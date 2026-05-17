# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# %%
os.getcwd()

# %%
df = pd.read_csv('E:/ML_portuguese_student_performance/data/unprocessed/student-por.csv')
df.head()
print(df.describe())

# %%
print("Giá trị thiếu:\n", df.isnull().sum())

# %%
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_squared_error, r2_score

# %%
df.duplicated().sum()

# %%
num_cols = df.select_dtypes(include=['int64','float64']).columns
cat_cols = df.select_dtypes(include=['object']).columns

# %%
Q1 = df['absences'].quantile(0.25)
Q3 = df['absences'].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

df['absences'] = df['absences'].clip(lower, upper)

# %%
#xem outlier sau khi xử lý
outliers = df[(df['absences'] < lower) | (df['absences'] > upper)]
print("Số lượng outlier:", len(outliers))

# %%
num_cols = df.select_dtypes(include=['int64', 'float64']).columns

df[num_cols].skew().sort_values(ascending=False)

# %%
#xử lý skewness absense
df['absences'].skew()
df['absences'] = np.log1p(df['absences'])
df['absences'].skew()

# %%
num_cols = df.select_dtypes(include=['int64', 'float64']).columns

df[num_cols].skew().sort_values(ascending=False)

# %%
df.nunique()

# %%
yes_no_cols = ['schoolsup','famsup','paid','activities',
               'nursery','higher','internet','romantic']

for col in yes_no_cols:
    df[col] = df[col].map({'no':0, 'yes':1})

# %%
df['sex'] = df['sex'].map({'F':0, 'M':1})

# %%
df['school'] = df['school'].map({'GP':0, 'MS':1})

# %%
df['address'] = df['address'].map({'U':0, 'R':1})

# %%
df['famsize'] = df['famsize'].map({'LE3':0, 'GT3':1})

# %%
df['Pstatus'] = df['Pstatus'].map({'T':0, 'A':1})

# %%
multi_cols = ['Mjob','Fjob','reason','guardian']

df = pd.get_dummies(df, columns=multi_cols)

# %%
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# %%
#Xác định biến đầu vào (X) và biến mục tiêu (y)
# Biến mục tiêu
y = df['G3']

# Biến đầu vào (loại bỏ G3 khỏi dataset)
X = df.drop('G3', axis=1)

# %%
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,     # 20% làm test
    random_state=42,   # cố định để tái lập kết quả
    shuffle=True       # trộn dữ liệu trước khi chia
)

# %%
print("Tổng số mẫu:", df.shape[0])
print("Số mẫu Train:", X_train.shape[0])
print("Số mẫu Test:", X_test.shape[0])

print("Số đặc trưng:", X_train.shape[1])

# %% [markdown]
# FEATURE SCAILING

# %%
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

# %%
X_train_scaled = scaler.fit_transform(X_train)

# %%
X_test_scaled = scaler.transform(X_test)

# %%
print("Mean sau scaling (train):", X_train_scaled.mean())
print("Std sau scaling (train):", X_train_scaled.std())

# %%
df.to_excel("E:/ML_portuguese_student_performance/data/processed/data_processing.xlsx", index=False)