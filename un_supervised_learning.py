from sklearn.cluster import KMeans
import pandas as pd

data = {
    "Visits": [10, 9, 8, 5, 4, 6, 2, 1, 2],
    "Spending": [5000, 4500, 4200,
                 2500, 2000, 2800,
                 800, 500, 900]
}

df = pd.DataFrame(data)

model = KMeans(n_clusters=3, random_state=42, n_init=10)

model.fit(df)

df["Group"] = model.labels_

print(df)

