import pandas as pd

data = {
    "Visits": [8, 1, 5, 2],
    "Spending": [4500, 500, 2800, 900],
    "Account_Closed": [0, 1, 0, 1],
    "Churned": ["No", "Yes", "No", "Yes"]
}

df_leakage = pd.DataFrame(data)

# Wrong: using information that reveals the answer
X_wrong = df_leakage[
    ["Visits", "Spending", "Account_Closed"]
]

# Correct: use information available before churn
X_correct = df_leakage[
    ["Visits", "Spending"]
]

y = df_leakage["Churned"]

print("Wrong features:")
print(X_wrong)

print("\nCorrect features:")
print(X_correct)
