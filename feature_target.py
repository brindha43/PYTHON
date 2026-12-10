import pandas as pd

data = {
    "Customer": ["C101", "C102", "C103", "C104", "C105"],
    "Visits": [8, 1, 5, 2, 7],
    "Spending": [4500, 500, 2800, 900, 4000],
    "Complaints": [0, 2, 0, 1, 0],
    "Churned": ["No", "Yes", "No", "Yes", "No"]
}

df = pd.DataFrame(data)
print(df)

X = df[["Visits", "Spending", "Complaints"]]

y = df["Churned"]

print("Features:")
print(X)

print("Target:")
print(y)

