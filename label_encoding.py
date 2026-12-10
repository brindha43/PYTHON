
from sklearn.preprocessing import LabelEncoder

membership = ["Bronze", "Silver", "Gold", "Bronze", "Gold"]

encoder = LabelEncoder()

encoded = encoder.fit_transform(membership)

print(encoded)
