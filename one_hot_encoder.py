import pandas as pd

data = {
    "City": ["Chennai", "Trichy", "Madurai", "Chennai"]
}

df_city = pd.DataFrame(data)

encoded = pd.get_dummies(df_city, columns=["City"], dtype=int)

print(encoded)
