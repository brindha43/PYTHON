import pandas as pd
from sklearn.model_selection import train_test_split

# 1. DATA - DF AH CREATE PANROM
data = {
    'Visits': [10, 2, 15, 3, 8, 20, 1, 12, 5, 18],
    'Spending': [500, 100, 800, 150, 400, 1200, 50, 600, 250, 1000],
    'Complaints': [0, 2, 0, 3, 1, 0, 4, 0, 1, 0],
    'Churned': [0, 1, 0, 1, 0, 0, 1, 0, 0, 0]
}
df = pd.DataFrame(data)

# 2. UN CODE - X AND y
X = df[["Visits", "Spending", "Complaints"]]
y = df["Churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("\nX_train:")
print(X_train)
print("\nX_test:")
print(X_test)
print("\ny_train:", list(y_train))
print("y_test:", list(y_test))