import pandas as pd

data = {
    "Customer_ID": [101, 102, 103, 104],
    "Visits": [8, 1, 5, 2],
    "Spending": [4500, 500, 2800, 900],
    "Complaints": [0, 2, 0, 1],
    "Favourite_Colour": ["Red", "Blue", "Green", "Red"],
    "Churned": ["No", "Yes", "No", "Yes"]
}

df_selection = pd.DataFrame(data)

X = df_selection[
    ["Visits", "Spending", "Complaints"]
]

y = df_selection["Churned"]

print("Selected Features:")
print(X)

print("\nTarget:")
print(y)
