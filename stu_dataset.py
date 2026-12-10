import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 1. DATA
data = {
    'Student_ID': [101, 102, 103],
    'Study_Hours': [3, 5, 2],
    'Attendance': [85, 92, 70],
    'Department': ['IT', 'CSE', 'ECE'],
    'Final_Marks': [72, 88, 61]
}
df = pd.DataFrame(data)
print("--- Original Data ---")
print(df)

# 2. X AND y AH PIRIKKUROM
X = df[['Study_Hours', 'Attendance', 'Department']]
y = df['Final_Marks']
print("\n--- X (Input) ---")
print(X)
print("\n--- y (Output) ---")
print(y)

# 3. DEPARTMENT AH NUMBER AH MAATHUROM
# IT, CSE, ECE - word ah computer ku puriyaadhu, adhanala 0/1 ah maathurom
X = pd.get_dummies(X, columns=['Department'], drop_first=True)
print("\n--- After Encoding X ---")
print(X)

# 4. MODEL TRAIN PANROM
model = LinearRegression()
model.fit(X, y)

# 5. PREDICTION
y_pred = model.predict(X)
print("\n--- Prediction ---")
print("Actual Marks:", list(y))
print("Predicted Marks:", [round(x, 2) for x in y_pred])

# 6. MODEL PERFORMANCE
print("\n--- Model Performance ---")
print("R2 Score:", round(r2_score(y, y_pred), 4))
print("MSE:", round(mean_squared_error(y, y_pred), 2))

# 7. COEFFICIENTS
print("\n--- Coefficients ---")
for col, coef in zip(X.columns, model.coef_):
    print(f"{col} : {coef:.2f}")
print(f"Intercept : {model.intercept_:.2f}")